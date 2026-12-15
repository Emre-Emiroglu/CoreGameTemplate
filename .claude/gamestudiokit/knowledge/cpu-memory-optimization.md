# CPU and memory optimisation

Distilled from the Head of Studio's notes and optimisation sessions. Optimisation = **budget** (what the
target device can afford) + **profiling** (where it actually goes). Never optimise without a measurement.

## Mental model
- The CPU runs instructions one at a time per core (fetch → decode → execute → store) and works closely
  with RAM.
- **Stack**: value types and references, LIFO, fast, per thread, fixed size (`StackOverflowException`).
  **Heap**: reference types, dynamic, shared by threads, managed by the garbage collector.
- Value types: `bool`, numeric types, `char`, `enum`, `struct`. Reference types: `class`, `interface`,
  `delegate`, `object`, `string`, arrays.

## Garbage collection
- GC runs when a managed allocation finds no free heap; it scans the heap and frees unreferenced objects.
  It is expensive and the main cause of frame spikes.
- **Incremental GC** (Project Settings, on by default) spreads collection over frames — shorter pauses,
  not less work.
- **Manual collection** at safe moments (loading screens, while an ad shows, scene transitions) keeps
  collections out of gameplay. Advanced: disable GC in gameplay and collect on a schedule — only with
  strict allocation discipline.
- **Fragmentation**: freed holes in the heap that new objects don't fit make the heap grow although free
  memory exists. Pooling and arrays of fixed size reduce it.

## Kinds of cost
- **Spikes** — one frame doing too much (GC, instantiation, loading, big calculations). Spread or prebake.
- **Every-frame costs** — what runs each frame (physics, AI, animation, `Update`s). Makes the whole game
  sluggish and drains battery/heats phones.
- **Loading time** — first load and scene loads. Preload, split work, simplify scenes.

## Tools
- **Profiler** (CPU, GPU, memory, audio, rendering, UI): read the *Player Loop*, ignore *Editor Loop*.
  Profile on the device, not only in the Editor. Deep profile only to locate.
- **Memory Profiler** package: snapshots, tree map of assets by size, compare snapshots to find leaks.
- **Code Coverage**: lines executed by tests; finds dead code.

## Script checklist (hot paths: `Update`, physics callbacks, per-frame UI)
- [ ] Zero GC allocations per frame: no `new` of classes, no string building/concatenation, no LINQ,
      no boxing, no closures/lambdas created per frame, no `foreach` over interfaces that allocate.
- [ ] Cache component and `transform` references; no `GetComponent`, `Find*`, `Camera.main` per frame.
- [ ] Remove empty Unity callbacks (`Update`, `FixedUpdate`, `LateUpdate`) — each one has a native→managed cost.
- [ ] Prefer one central ticker over hundreds of `Update` methods.
- [ ] Hash strings once: `Animator.StringToHash`, `Shader.PropertyToID`.
- [ ] Cache `WaitForSeconds` and other yield instructions in coroutines.
- [ ] `StringBuilder` (or cached strings) for repeated string work; TMP `SetText` with numbers.
- [ ] Avoid `AddComponent` and `Instantiate`/`Destroy` at runtime for frequent objects → pool them.
- [ ] Physics: non-allocating queries (`RaycastNonAlloc`, `OverlapSphereNonAlloc`), layer masks, fixed timestep tuned.
- [ ] Shared data in ScriptableObjects (flyweight) instead of per-instance copies.

## Collections
| Structure | Good for | Cost |
|---|---|---|
| Array | Fixed size, fast index, contiguous memory | Resizing |
| `List<T>` | Dynamic size | Growth reallocations — set capacity |
| `Dictionary<K,V>` | Key lookup | Memory, hash quality; avoid enum keys boxing on old runtimes |
| `LinkedList<T>` | Frequent middle insert/remove | Poor cache locality |
| `Queue<T>` / `Stack<T>` | FIFO / LIFO work | — |
| `Hashtable` | Avoid (non-generic, boxing) | — |
| Binary search / AVL / red-black trees (`SortedDictionary`) | Sorted data, range queries | Overhead vs arrays |

## Unity-specific
- Deep and constantly changing hierarchies are costly; `SetParent` at runtime reorders transform data —
  avoid it in hot paths.
- Everything under `Resources/` ships in the build and loads slowly; prefer direct references or Addressables.
- Jobs + Burst for heavy parallel work (native containers must be disposed manually); DOTS/ECS only when
  entity counts demand it — it trades developer ergonomics for throughput.
- Async: UniTask/`async` with cancellation tokens tied to object lifetime; never leave tasks running after
  the owner is destroyed.
