---
paths:
  - "**/Tests/**/*.cs"
  - "**/*Tests.cs"
---

# Unity tests (GameStudioKit)

- NUnit EditMode tests for logic (models, controllers, rules, formulas, edge cases from the system documents);
  PlayMode only when the behaviour needs the player loop.
- One behaviour per test, named `Method_State_ExpectedResult` or the project's existing convention; no order dependence.
- Clean up everything a test creates (GameObjects, ScriptableObject instances, files, static state).
- Report test results exactly: run them with the Unity CLI when available, otherwise say they were not run.
