---
paths:
  - "**/Assets/**/*.cs"
  - "**/Packages/**/*.cs"
---

# Unity C# code (GameStudioKit)

- Follow the stack profile named in `Studio/head-of-studio.md` (`.claude/gamestudiokit/profiles/stacks/<profile>.md`)
  and the project's own stack skill when it has one; existing project conventions win over general habits.
- Work on code through a backlog task (`/dev-task <ID>`) when the studio has a backlog; change only the task's approved files.
- Read the surrounding code and one similar feature before writing; match its scope, layer, folder, namespace and style.
- Every subscribe/AddListener has its unsubscribe/RemoveListener with the same method; no lambdas as listeners.
- Tunables come from data (settings assets, remote config), never magic numbers.
- Hot paths (`Update`, physics callbacks, per-frame UI) allocate nothing and cache references
  (`.claude/gamestudiokit/knowledge/cpu-memory-optimization.md`).
- Editor APIs only in Editor assemblies or behind `#if UNITY_EDITOR`. Serialized enums are append-only;
  persisted or serialized field names are not renamed without migration.
- Never edit `Library/PackageCache`; packages there are read-only.
