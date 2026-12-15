# Unity runtime, content and services

Distilled from the Head of Studio's notes. Reference for engineering agents.

## Time
- `deltaTime` (scaled frame time) vs `unscaledDeltaTime` (UI, pause menus); `fixedDeltaTime` for physics
  (changing `timeScale` usually means scaling `fixedDeltaTime` too); `smoothDeltaTime`, `realtimeSinceStartup`,
  `timeSinceLevelLoad`, `frameCount` (counts after all `Awake`s).
- `timeScale = 0` stops scaled time and physics but not unscaled time or input.
- `maximumDeltaTime` caps a frame's simulated time (Unity suggests 1/10–1/3 s) to stop spiral-of-death
  after spikes.

## Attributes worth using
`[SerializeField]`, `[Header]`, `[Tooltip]`, `[Range]`, `[Min]`, `[Space]`, `[Multiline]`,
`[HideInInspector]`, `[ContextMenu]`, `[ContextMenuItem]`, `[SelectionBase]` (click selects the root),
`[Serializable]` (plain classes in the inspector), `[AddComponentMenu]`, `[MenuItem]` (editor commands),
`[RequireComponent]`, `[DisallowMultipleComponent]`,
`[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]` (reset statics when
Domain Reload is disabled).

## Async and threads
- Coroutines spread work over frames on the main thread; `async`/`await` (UniTask preferred: allocation-
  free, PlayerLoop-based) for non-MonoBehaviour code.
- Always pass a `CancellationToken` tied to the owner's lifetime (`destroyCancellationToken`,
  `GetCancellationTokenOnDestroy`) and cancel on dispose.
- Unity APIs are main-thread only. **Job System** runs work on worker threads with `NativeArray`s (dispose
  them!); **Burst** compiles jobs to fast native code (no managed types, strings or classes).
- IL2CPP converts IL to C++ for platform builds: avoid reflection-heavy code paths, watch code stripping
  (`link.xml`, `[Preserve]`).

## Data-oriented design
DOTS/ECS: entities are IDs, components are pure data, systems process data in batches — far faster for
thousands of similar objects, less friendly to work with. Use when the design needs the scale.

## Content delivery
- **Addressables**: load by address (local or remote/CDN), reference-counted loading and unloading,
  dependency handling, content updates without a new build, smaller initial download. Release what you load.
- **AssetBundles**: the underlying packages; versioned with a manifest (min game version per bundle);
  scripts cannot be in bundles. Addressables manage bundles for you — prefer them.
- **UnityWebRequest** for HTTP (GET/POST/PUT/DELETE/PATCH/HEAD): downloads, uploads, remote data.

## Backend services (Firebase / Unity Gaming Services)
- **Remote Config**: tune values without a store update — keep tunables remote-configurable from day one
  when the game will be live-tuned.
- **Authentication**: guest + platform/Google/Apple sign-in.
- **Realtime Database** bills per connection/bandwidth, **Firestore** per read/write — pick by access pattern.
- **Cloud Functions**: run security-sensitive logic (currency grants, purchases validation) server-side,
  never trust the client for economy.

## Multiplayer basics
- **Dedicated/master server**: authoritative, cheat-resistant, costly. **Peer-to-peer/host**: cheap,
  host's connection limits everyone, easier to cheat.
- Pieces: client, game server instances, lobby/matchmaking, proxy/traffic routing, auth API, database.
- **TCP** (reliable, ordered; WebSocket in browsers) for turn-based/card games; **UDP** (fast, unordered,
  reliable/unreliable channels) for real-time action. Interpolate/extrapolate remote state.
- Mirror-style concepts: server→clients RPCs, server→one client target RPCs, synchronized variables,
  client→server commands.
