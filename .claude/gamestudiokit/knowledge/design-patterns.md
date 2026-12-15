# Design patterns for games

Distilled from the Head of Studio's notes. Use a pattern only when it solves a named problem; say which.

## Behavioural
| Pattern | Use it for | Watch out |
|---|---|---|
| Command | Requests as objects: input rebinding, undo/redo, replays, queued actions | Keep commands small; store the data needed to undo |
| State | Behaviour that changes completely with state: AI, menus, turn-based flow, character controllers | One state class per state; transitions in one place |
| Observer (events, signals) | "Something happened" (enemy died, coin collected) with many listeners | Every subscribe needs an unsubscribe; all listeners run at once — use an event queue if order/cost matters |
| Event queue | Decouple when an event is sent from when it is processed; spread work over frames | Queue growth, stale data |
| Chain of responsibility | Let several handlers try a request in order (input layers, damage modifiers) | Unhandled requests at the end of the chain |
| Mediator | Objects interact through a mediator instead of referencing each other (view ↔ system) | Mediator turning into a god class |
| Iterator | Traverse a collection without exposing its structure | Allocations from `IEnumerable` in hot paths |
| Memento | Save/restore state without breaking encapsulation (checkpoints, undo) | Snapshot size |
| Strategy | Interchangeable algorithms (AI behaviours, scoring rules, movement modes) | Prefer data-driven strategies (ScriptableObjects) |
| Template method | Same algorithm skeleton, different steps in subclasses | Deep hierarchies |
| Visitor | Operations over a fixed object structure without changing its classes | Adding new element types is costly |

## Structural
| Pattern | Use it for | Watch out |
|---|---|---|
| Adapter | Wrap an SDK or third-party API behind your interface (ads, analytics, IAP) | Leaking vendor types |
| Bridge | Separate an abstraction from its implementation so both vary | Over-engineering small cases |
| Composite | Tree structures (UI, skill trees, scene graphs, behaviour trees) | Uniform interface for leaves and nodes |
| Decorator | Add behaviour at runtime (buffs, modifiers) instead of subclasses | Order of decorators |
| Facade | One simple entry to a complex subsystem (audio, save, SDK bundle) | Facade becoming a dumping ground |
| Flyweight | Share immutable data between many objects (shared mesh/material, ScriptableObject configs) | Shared data must be immutable; mutate an instance copy instead |
| Proxy | Placeholder controlling access (lazy loading, remote objects, access checks) | Hidden cost of the real object |

## Creational
| Pattern | Use it for | Watch out |
|---|---|---|
| Factory method / abstract factory | Create families of objects without naming concrete types; runtime objects under DI | One factory per family, not per class |
| Builder | Complex objects assembled step by step (level generation, configs) | Not for simple objects |
| Prototype | Clone configured objects (Unity `Instantiate` of prefabs) | Deep vs shallow copies |
| Singleton | Avoid; see principles-and-architecture.md | Hidden dependencies, testing, god classes |

## Game programming patterns
| Pattern | Use it for |
|---|---|
| Game loop | Unity's `Update`/`FixedUpdate`; one central ticker for many objects is cheaper than many `Update`s |
| Component | Reusable behaviour attached to entities (Unity's model) |
| Subclass sandbox | Base class provides protected operations; subclasses compose behaviours from them (abilities) |
| Type object | Define "types" as data instead of classes (enemy types as ScriptableObjects) |
| Service locator | Global services behind interfaces when no DI exists; prefer DI |
| Data locality | Contiguous arrays of data processed in batches (DOTS, jobs) for cache efficiency |
| Dirty flag | Recompute derived data only when inputs changed (UI rebuilds, transforms, cached stats) |
| Object pool | Frequently spawned/despawned objects (bullets, VFX, UI items): no allocation spikes, less fragmentation |
