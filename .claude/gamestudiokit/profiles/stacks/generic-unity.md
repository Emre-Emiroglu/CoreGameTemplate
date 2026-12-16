# Stack profile: generic-unity

For any Unity project that does not use the core-game-template stack. Engineering agents first learn
the project's existing conventions and follow them; these rules fill the gaps.

## Discover before designing

Before the TDD (and before a task in an unfamiliar area) the lead-programmer records in
`Studio/Technical/tdd.md` → "Stack and conventions":

- Unity version, render pipeline (URP/HDRP/Built-in), input system, target platforms.
- Packages in `Packages/manifest.json` that shape architecture: DI (Zenject/Extenject, VContainer,
  none), messaging (events, signals, message bus), async (UniTask, coroutines, Tasks), tweening,
  content (Addressables, Resources), networking.
- Assemblies (`*.asmdef`) and the folder/namespace layout.
- How existing features are structured (pick one representative feature and describe it).
- Code style: naming, `sealed`, regions, comments, serialization style.

**Existing conventions win over this profile.** Propose changing a convention only through an ADR.

## Defaults when the project has none

1. **Composition root.** If there is no DI framework, wire dependencies in one bootstrap/installer
   per scene and pass them in through `Initialize(...)` methods or constructors. No new singletons;
   one service locator at most, behind interfaces.
2. **Separate data, presentation and logic.** Data in plain classes or ScriptableObjects (configs as
   ScriptableObjects, never edited at runtime), MonoBehaviour views without game rules, logic in plain
   C# classes that are easy to test in EditMode.
3. **Events across features.** C# events or a small typed event bus; every subscribe has an unsubscribe
   (`OnEnable`/`OnDisable` or `Initialize`/`Dispose`).
4. **Assemblies.** At least `<Game>.Runtime`, `<Game>.Editor` (Editor platform only) and
   `<Game>.Tests.EditMode` when the testing mode uses tests; reference by name.
5. **Async** with cancellation tied to object lifetime; no fire-and-forget without error handling.
6. **Pooling** for anything spawned repeatedly; **Addressables** when content size or remote updates
   matter; avoid `Resources/`.
7. **Statics**: if Enter Play Mode Options disable Domain Reload, reset statics in a
   `SubsystemRegistration` method.
8. **Editor code** in the editor assembly or behind `#if UNITY_EDITOR`.
9. **Style**: `[SerializeField] private` fields, `sealed` by default, XML summaries on public API,
   one type per file, folder = namespace.

## TDD mapping

For each GDD system: classes/components and their responsibility, data assets, events (name, payload,
publisher, listeners), dependencies and where they are wired, persistence (format, versioning),
performance notes, editor steps.

## Verification

Compile, and run the tests the project has (per the profile's `testing` mode), with the Unity CLI when installed (`unity-cli` skill), or batch mode
(`Unity -batchmode -projectPath <path> -runTests -testPlatform EditMode -testResults <file>`). If
nothing is reachable, say the change is **not verified** and list what to check in the Editor.
