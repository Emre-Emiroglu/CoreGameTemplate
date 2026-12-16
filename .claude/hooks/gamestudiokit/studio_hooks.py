#!/usr/bin/env python3
"""GameStudioKit hooks for Claude Code (installed to .claude/hooks/gamestudiokit/).

One script, three subcommands, registered in .claude/settings.json by the GameStudioKit installer:

  session-start  SessionStart  prints the studio's state (profile, active.md, tasks waiting for the Head of
                               Studio, open critical bugs, staged assets without provenance) into the context.
  pre-write      PreToolUse    guards writes: Unity's package cache (deny), ProjectVersion.txt, signing
                               secrets, installer-managed files, .meta GUID changes and studio document
                               ownership by department (ask the Head of Studio).
  post-write     PostToolUse   warns when game content references staged (unapproved) assets and reminds to
                               record provenance for new staged files.

Standard library only. Fail-safe: any error ends with exit code 0 and no output, so a broken hook never
blocks work. Managed by GameStudioKit: local edits stop the installer from updating this file.
"""

import json
import os
import re
import sys

STUDIO_DIR = "Studio"
PROFILE = "Studio/head-of-studio.md"
ACTIVE = "Studio/Production/active.md"
BACKLOG = "Studio/Production/backlog.md"
BUGS = "Studio/QA/bugs.md"
ASSET_LISTS = ("Studio/Art/asset-list.md", "Studio/Audio/asset-list.md")
MANIFEST = ".claude/gamestudiokit/install-manifest.txt"
STAGING = "Assets/_Studio/Staging"

MAX_CONTEXT_CHARS = 6000
MAX_ACTIVE_LINES = 40
MAX_LIST_ITEMS = 12
MAX_SCAN_BYTES = 4 * 1024 * 1024

ID_PATTERN = re.compile(r"^[A-Z][A-Z0-9]*-\d+$")
GUID_PATTERN = re.compile(r"^guid:\s*([0-9a-fA-F]{32})\s*$", re.MULTILINE)

OPEN_BUG_STATES = {"new", "triaged", "in-progress", "reopened"}
REFERENCE_EXTENSIONS = {
    ".prefab", ".unity", ".asset", ".mat", ".controller", ".overridecontroller", ".anim", ".playable",
    ".spriteatlas", ".spriteatlasv2", ".mixer", ".cs", ".uxml", ".uss", ".json",
}
SECRET_EXTENSIONS = {".keystore", ".jks", ".p12", ".pfx", ".p8", ".pem", ".key", ".mobileprovision", ".cer"}
SECRET_NAME_PARTS = ("credential", "secret", "service-account", "serviceaccount")
SECRET_NAME_EXTENSIONS = {"", ".json", ".txt", ".yaml", ".yml", ".xml", ".plist", ".properties", ".cfg", ".ini", ".env"}
SAFE_SECRET_SUFFIXES = (".example", ".sample", ".template", ".md")

LEADERSHIP = {"producer", "creative-director", "technical-director"}
DEPARTMENTS = {
    "Studio/Design/": ("Game Design", {
        "creative-director", "game-designer", "systems-designer", "level-designer", "economy-designer",
        "ux-designer"}),
    "Studio/Technical/": ("Engineering", {
        "technical-director", "lead-programmer", "gameplay-programmer", "ui-programmer", "unity-specialist",
        "tools-programmer", "performance-engineer", "network-programmer", "ai-programmer"}),
    "Studio/Production/": ("Production", {"producer", "lead-programmer"}),
    "Studio/Art/": ("Art and Technical Art", {
        "creative-director", "art-director", "2d-artist", "3d-artist", "animator", "technical-art-lead",
        "shader-artist", "vfx-artist"}),
    "Studio/Audio/": ("Audio", {"creative-director", "audio-director", "sound-designer", "composer"}),
    "Studio/QA/": ("QA", {"qa-lead", "qa-tester", "test-automation-engineer"}),
    "Studio/Publishing/": ("Publishing & LiveOps", {
        "publishing-lead", "monetization-designer", "analytics-engineer", "release-manager",
        "ua-creative-producer"}),
    "Studio/Narrative/": ("Narrative", {
        "creative-director", "narrative-lead", "writer", "localization-specialist"}),
}
STUDIO_AGENTS = set(LEADERSHIP)
for _name, _members in DEPARTMENTS.values():
    STUDIO_AGENTS |= _members


# ---------------------------------------------------------------- utilities

def project_root(payload):
    root = os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or os.getcwd()
    return os.path.abspath(root)


def read_text(path, limit=None):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            return handle.read(limit) if limit else handle.read()
    except OSError:
        return None


def to_relative(root, path):
    """Repository-relative path with '/' separators, or None when the path is outside the repository."""
    if not path:
        return None
    absolute = os.path.abspath(path if os.path.isabs(path) else os.path.join(root, path))
    try:
        relative = os.path.relpath(absolute, root)
    except ValueError:  # another drive on Windows
        return None
    relative = relative.replace(os.sep, "/")
    if relative == ".." or relative.startswith("../"):
        return None
    return relative


def parse_frontmatter(text):
    """Flat dotted keys from a simple YAML frontmatter (scalars, inline lists, nested mappings)."""
    values = {}
    if not text or not text.startswith("---"):
        return values
    lines = text.splitlines()[1:]
    stack = []  # (indent, key)
    for line in lines:
        if line.strip() == "---":
            break
        stripped = line.split(" #", 1)[0].rstrip() if not line.lstrip().startswith("#") else ""
        if not stripped.strip() or ":" not in stripped:
            continue
        indent = len(stripped) - len(stripped.lstrip())
        key, _, value = stripped.strip().partition(":")
        while stack and stack[-1][0] >= indent:
            stack.pop()
        dotted = ".".join([entry[1] for entry in stack] + [key.strip()])
        value = value.strip().strip('"').strip("'")
        if value:
            values[dotted] = value
        else:
            stack.append((indent, key.strip()))
    return values


def parse_tables(text):
    """Yields (headers, rows) for every markdown table; cells are stripped, headers lower-case."""
    if not text:
        return
    lines = text.splitlines()
    index = 0
    while index < len(lines) - 1:
        line = lines[index].strip()
        separator = lines[index + 1].strip()
        if line.startswith("|") and separator.startswith("|") and set(separator) <= set("|-: "):
            headers = [cell.strip().lower() for cell in line.strip("|").split("|")]
            rows = []
            index += 2
            while index < len(lines) and lines[index].strip().startswith("|"):
                rows.append([cell.strip() for cell in lines[index].strip().strip("|").split("|")])
                index += 1
            yield headers, rows
            continue
        index += 1


def column(headers, name):
    return headers.index(name) if name in headers else -1


def cell(row, position):
    return row[position] if 0 <= position < len(row) else ""


def clean(value):
    return value.replace("`", "").replace("*", "").strip()


def unity_roots(root, profile):
    """Unity project folders (repository-relative, '' for the root) that may hold Assets/_Studio/Staging."""
    configured = profile.get("project.unity_project", "").strip().strip("/")
    candidates = []
    if configured:
        candidates.append("" if configured == "." else configured)
    candidates.append("")
    try:
        for name in sorted(os.listdir(root)):
            if not name.startswith(".") and os.path.isdir(os.path.join(root, name, "Assets")):
                candidates.append(name)
    except OSError:
        pass
    seen = []
    for candidate in candidates:
        if candidate not in seen:
            seen.append(candidate)
    return seen


def staging_folders(root, profile):
    """(asset id, repository-relative folder) for every folder directly under a staging root."""
    found = []
    for unity in unity_roots(root, profile):
        staging = os.path.join(root, unity, STAGING) if unity else os.path.join(root, STAGING)
        if not os.path.isdir(staging):
            continue
        for name in sorted(os.listdir(staging)):
            if os.path.isdir(os.path.join(staging, name)):
                found.append((name, to_relative(root, os.path.join(staging, name))))
    return found


def asset_sections(root):
    """Asset id -> section text, from the art and audio asset lists."""
    sections = {}
    for relative in ASSET_LISTS:
        text = read_text(os.path.join(root, relative))
        if not text:
            continue
        current = None
        buffer = []
        for line in text.splitlines():
            match = re.match(r"^##\s+([A-Z][A-Z0-9]*-\d+)\b", line)
            if match or line.startswith("## "):
                if current:
                    sections[current] = "\n".join(buffer)
                current = match.group(1) if match else None
                buffer = []
            elif current:
                buffer.append(line)
        if current:
            sections[current] = "\n".join(buffer)
    return sections


def has_provenance(section):
    if not section:
        return False
    lines = section.splitlines()
    for position, line in enumerate(lines):
        if "Provenance:" in line:
            for follower in lines[position + 1:]:
                text = follower.strip()
                if not text.startswith("- "):
                    break
                if "<date>" not in text:
                    return True
    return False


def staging_id(relative):
    marker = STAGING + "/"
    position = relative.find(marker)
    if position < 0:
        return None
    rest = relative[position + len(marker):]
    return rest.split("/", 1)[0] if "/" in rest else None


def emit(data):
    sys.stdout.write(json.dumps(data))
    sys.stdout.write("\n")


# ---------------------------------------------------------------- session-start

def session_start(payload):
    root = project_root(payload)
    profile_text = read_text(os.path.join(root, PROFILE))
    out = ["# GameStudioKit — studio state (session-start hook)"]

    if profile_text is None:
        out.append("GameStudioKit is installed but the studio is not set up: there is no Studio/head-of-studio.md. "
                   "Suggest /studio-start to the user before studio work.")
        sys.stdout.write("\n".join(out) + "\n")
        return

    profile = parse_frontmatter(profile_text)
    if not profile.get("head_of_studio") and not profile.get("studio_name"):
        out.append("The Head of Studio profile is still the template: suggest /studio-start before studio work.")

    keys = [("studio", "studio_name"), ("talk in", "language"), ("documents in", "document_language"),
            ("stack", "stack_profile"), ("rigor", "rigor"), ("testing", "testing"),
            ("studio documents", "approvals.studio_documents"), ("code and assets", "approvals.code_and_assets"),
            ("commits", "approvals.commits")]
    summary = ", ".join("{} {}".format(label, profile[key]) for label, key in keys if profile.get(key))
    if summary:
        out.append("Profile (Studio/head-of-studio.md): " + summary + ".")

    active = read_text(os.path.join(root, ACTIVE))
    if active:
        lines = [line for line in active.strip().splitlines() if line.strip()]
        shown = lines[:MAX_ACTIVE_LINES]
        out.append("\n## Studio/Production/active.md")
        out.extend(shown)
        if len(lines) > len(shown):
            out.append("… ({} more lines in the file)".format(len(lines) - len(shown)))

    review = []
    for headers, rows in parse_tables(read_text(os.path.join(root, BACKLOG))):
        id_col, status_col, task_col = column(headers, "id"), column(headers, "status"), column(headers, "task")
        if id_col < 0 or status_col < 0:
            continue
        for row in rows:
            task_id = clean(cell(row, id_col))
            if ID_PATTERN.match(task_id) and clean(cell(row, status_col)).lower() == "review":
                review.append("{} {}".format(task_id, clean(cell(row, task_col))).strip())
    if review:
        out.append("\n## Tasks waiting for the Head of Studio's check (status review)")
        out.extend("- " + item for item in review[:MAX_LIST_ITEMS])
        if len(review) > MAX_LIST_ITEMS:
            out.append("- … {} more in Studio/Production/backlog.md".format(len(review) - MAX_LIST_ITEMS))

    bugs = []
    for headers, rows in parse_tables(read_text(os.path.join(root, BUGS))):
        id_col, status_col = column(headers, "id"), column(headers, "status")
        severity_col, priority_col, title_col = column(headers, "severity"), column(headers, "priority"), column(headers, "title")
        if id_col < 0 or status_col < 0:
            continue
        for row in rows:
            bug_id = clean(cell(row, id_col))
            status = clean(cell(row, status_col)).lower()
            severity = clean(cell(row, severity_col)).lower()
            priority = clean(cell(row, priority_col)).upper()
            if ID_PATTERN.match(bug_id) and status in OPEN_BUG_STATES and (severity == "critical" or priority == "P0"):
                bugs.append("{} {} ({}, {}, {})".format(bug_id, clean(cell(row, title_col)), severity or "?",
                                                        priority or "?", status))
    if bugs:
        out.append("\n## Open critical / P0 bugs (Studio/QA/bugs.md)")
        out.extend("- " + item for item in bugs[:MAX_LIST_ITEMS])

    sections = asset_sections(root)
    missing = []
    for asset_id, folder in staging_folders(root, profile):
        if asset_id not in sections:
            missing.append("{} ({}: not in an asset list)".format(asset_id, folder))
        elif not has_provenance(sections[asset_id]):
            missing.append("{} ({}: no provenance line)".format(asset_id, folder))
    if missing:
        out.append("\n## Staged assets without provenance")
        out.extend("- " + item for item in missing[:MAX_LIST_ITEMS])
        out.append("Record provenance in the asset list or clean up staging with /asset-review.")

    out.append("\nRead Studio/Production/active.md and the profile before acting; the studio-protocol skill has "
               "the rules. Ask the Head of Studio about tasks in review before starting new work.")
    text = "\n".join(out)
    if len(text) > MAX_CONTEXT_CHARS:
        text = text[:MAX_CONTEXT_CHARS] + "\n… (truncated; read the files for the rest)"
    sys.stdout.write(text + "\n")


# ---------------------------------------------------------------- pre-write

def target_path(payload):
    tool_input = payload.get("tool_input") or {}
    return tool_input.get("file_path") or tool_input.get("notebook_path") or tool_input.get("path")


def subagent_name(payload):
    """The studio agent a subagent runs as, or None for the main session. Claude Code sends agent_type for
    the main session too when it runs with --agent; only subagent calls also carry agent_id."""
    value = payload.get("agent_type")
    if not payload.get("agent_id") or not isinstance(value, str) or not value:
        return None
    return value.split(":")[-1]


def manifest_entries(root):
    text = read_text(os.path.join(root, MANIFEST))
    entries = set()
    if not text:
        return entries
    for line in text.splitlines():
        if line.startswith("#") or "  " not in line:
            continue
        entries.add(line.split("  ", 1)[1].strip())
    return entries


def is_secret(relative):
    name = relative.rsplit("/", 1)[-1].lower()
    if name.endswith(SAFE_SECRET_SUFFIXES):
        return False
    if name == ".env" or name.startswith(".env."):
        return True
    extension = os.path.splitext(name)[1]
    if extension in SECRET_EXTENSIONS:
        return True
    return extension in SECRET_NAME_EXTENSIONS and any(part in name for part in SECRET_NAME_PARTS)


def meta_guid_change(root, relative, payload):
    if not relative.endswith(".meta"):
        return None
    absolute = os.path.join(root, relative)
    if not os.path.isfile(absolute):
        return None
    tool_input = payload.get("tool_input") or {}
    existing = GUID_PATTERN.search(read_text(absolute) or "")
    if not existing:
        return None
    if "content" in tool_input:
        written = GUID_PATTERN.search(tool_input.get("content") or "")
        if written and written.group(1).lower() == existing.group(1).lower():
            return None
        return "rewrites an existing .meta file without its guid {}".format(existing.group(1))
    edits = tool_input.get("edits") if isinstance(tool_input.get("edits"), list) else [tool_input]
    for edit in edits:
        old = (edit or {}).get("old_string") or ""
        new = (edit or {}).get("new_string") or ""
        if "guid:" in old and old.count(existing.group(1)) != new.count(existing.group(1)):
            return "changes the guid of an existing .meta file"
    return None


def ownership(relative, agent):
    if not agent or agent not in STUDIO_AGENTS or not relative.startswith(STUDIO_DIR + "/"):
        return None
    if relative == PROFILE:
        return "Studio/head-of-studio.md belongs to the Head of Studio (written by /studio-start with approval)"
    for prefix, (department, members) in DEPARTMENTS.items():
        if relative.startswith(prefix):
            if agent in members:
                return None
            return ("{} is owned by {} ({}); {} should return the content in its hand-back for the owner to write "
                    "(studio-protocol section 7)").format(prefix, department, ", ".join(sorted(members)), agent)
    if agent == "producer":
        return None
    return "{} is studio-level and owned by the producer (studio-protocol section 7)".format(relative)


def pre_write(payload):
    root = project_root(payload)
    relative = to_relative(root, target_path(payload))
    if not relative:
        return
    lower = relative.lower()

    if lower.startswith("library/packagecache/") or "/library/packagecache/" in lower:
        decide("deny", "GameStudioKit: {} is in Unity's package cache, which Unity regenerates — edit the package's "
                       "source (an embedded package under Packages/ or its repository) instead.".format(relative))
        return

    reasons = []
    if lower.endswith("projectsettings/projectversion.txt"):
        reasons.append("{} pins the Unity Editor version; the Head of Studio changes it (upgrade decision)".format(relative))
    if is_secret(relative):
        reasons.append("{} may hold keys or signing secrets, which the studio never writes or commits".format(relative))
    if relative in manifest_entries(root):
        reasons.append("{} is installed by GameStudioKit; once edited, the installer keeps your version and stops "
                       "updating it — prefer a project rule or CLAUDE.md outside the managed block".format(relative))
    guid = meta_guid_change(root, relative, payload)
    if guid:
        reasons.append("{} {} — every reference to the asset breaks".format(relative, guid))
    owner = ownership(relative, subagent_name(payload))
    if owner:
        reasons.append(owner)

    if reasons:
        decide("ask", "GameStudioKit: " + "; ".join(reasons) + ".")


def decide(decision, reason):
    emit({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                 "permissionDecisionReason": reason}})


# ---------------------------------------------------------------- post-write

def staged_guids(root, profile):
    guids = {}
    for asset_id, folder in staging_folders(root, profile):
        for directory, _dirs, files in os.walk(os.path.join(root, folder)):
            for name in files:
                if name.endswith(".meta"):
                    match = GUID_PATTERN.search(read_text(os.path.join(directory, name), 4096) or "")
                    if match:
                        guids[match.group(1).lower()] = asset_id
    return guids


def post_write(payload):
    root = project_root(payload)
    relative = to_relative(root, target_path(payload))
    if not relative:
        return
    profile = parse_frontmatter(read_text(os.path.join(root, PROFILE)) or "")
    messages = []

    asset_id = staging_id(relative)
    if asset_id:
        if not relative.endswith(".meta") and not has_provenance(asset_sections(root).get(asset_id)):
            messages.append("{} is a staged file for {}: record a provenance line in its asset-list entry "
                            "(provider, operation/model, prompt, seed, job id, credits, date, files, licence)."
                            .format(relative, asset_id))
    elif os.path.splitext(relative)[1].lower() in REFERENCE_EXTENSIONS and not relative.startswith(".claude/"):
        text = read_text(os.path.join(root, relative), MAX_SCAN_BYTES) or ""
        hits = set()
        if STAGING in text:
            hits.add("a path under " + STAGING)
        if "guid:" in text or "guid\"" in text:
            for guid, staged in staged_guids(root, profile).items():
                if guid in text.lower():
                    hits.add(staged)
        if hits:
            messages.append("{} references staged, unapproved assets ({}). Nothing in scenes, prefabs or code "
                            "references a staging file: approve them with /asset-review (promotion keeps the .meta, "
                            "so references survive) or use the promoted asset.".format(relative, ", ".join(sorted(hits))))

    if messages:
        emit({"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                     "additionalContext": "GameStudioKit: " + " ".join(messages)}})


# ---------------------------------------------------------------- entry point

COMMANDS = {"session-start": session_start, "pre-write": pre_write, "post-write": post_write}


def main():
    try:
        command = COMMANDS.get(sys.argv[1] if len(sys.argv) > 1 else "")
        if command is None:
            return 0
        raw = sys.stdin.read() if not sys.stdin.isatty() else ""
        payload = json.loads(raw) if raw.strip() else {}
        if not isinstance(payload, dict):
            payload = {}
        command(payload)
    except Exception:  # fail-safe: a broken hook never blocks the session
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
