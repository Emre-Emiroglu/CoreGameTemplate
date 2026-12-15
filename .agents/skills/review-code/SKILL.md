---
name: review-code
description: Studio code review of the GameStudioKit studio — the lead-programmer reviews changed Unity C# code (a backlog task, the working-tree diff, a branch or given files) against the stack profile, the task's acceptance criteria and the studio's performance checklists, with an optional performance-engineer pass, and returns APPROVED or CHANGES REQUIRED with findings. Use to review code outside /dev-task, before a commit, or when the user asks whether a change follows the studio's architecture.
argument-hint: "[task ID | branch | paths]"
---

# /review-code

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Reviews write
nothing; fixes are a separate, approved step.

## 1. What to review

- Task ID → its section in `Studio/Production/backlog.md` (acceptance criteria, refs) and the files from
  its log or the working tree.
- Branch → `git diff <default-branch>...<branch>`; paths → those files; nothing → the uncommitted
  changes (`git status`, `git diff`).
- Only `.cs`, `.asmdef`, `.asset`/`.prefab`/`.unity` text changes that matter; say what was skipped.

## 2. Review

Delegate to `lead-programmer`: review with its code review checklist against the stack profile, the
project's stack skill and, if given, the task's acceptance criteria; no files written; verdict
**APPROVED** / **CHANGES REQUIRED**, findings with file:line, issue, consequence, fix, severity
(blocker / major / minor).

In parallel, when the change touches hot paths (`Update`, physics, per-frame UI, spawning), rendering or
loading, or rigor is `full`: `performance-engineer` static review (verdict WITHIN BUDGET / AT RISK / OVER
BUDGET).

## 3. Report

Present the combined verdict and the findings, blockers first, in the Head of Studio's language. Ask
with AskUserQuestion: fix now (through `/dev-task` for a task, or a fix brief to the lead-programmer with
an approved file list) / accept as is / later (add a task to the backlog). A task's status changes only
through `/dev-task`.
