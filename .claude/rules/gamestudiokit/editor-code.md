---
paths:
  - "**/Editor/**/*.cs"
---

# Unity Editor code (GameStudioKit)

- Lives in an Editor-only assembly (or behind `#if UNITY_EDITOR`); never referenced by runtime assemblies.
- Undo-aware (`Undo.RecordObject`, `Undo.RegisterCreatedObjectUndo`); mark changed assets dirty and save them.
- Logic in plain classes (covered by EditMode tests when the profile's `testing` asks for them); windows and inspectors stay thin.
- Never delete or overwrite user assets or files without an explicit, visible confirmation.
