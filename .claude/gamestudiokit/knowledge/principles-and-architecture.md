# Principles and architecture

Distilled from the Head of Studio's engineering notes. Read the section you need.

## Simplicity first
- **KISS** — choose the simplest solution that fully solves the problem; clever code is a cost.
- **DRY** — every piece of knowledge has one authoritative place. Two code paths that do the same thing
  will drift; merge them. Duplicated constants, formulas and flows are bugs waiting to happen.

## SOLID in Unity
- **Single responsibility** — one class/component, one reason to change. Split behaviour into small
  handlers coordinated by an owner; they talk through events/signals or injected interfaces, not by
  reaching into each other.
- **Open/closed** — extend through interfaces, abstract bases, data (ScriptableObjects) and composition;
  avoid editing a working class for every new variant.
- **Liskov** — a subtype must work wherever its base is expected. Variation goes into overrides, never
  into `if (this is X)` checks in the base.
- **Interface segregation** — small, role-based interfaces (`IDamageable`, `IInteractable`); no class
  implements members it does not use.
- **Dependency inversion** — high-level code depends on abstractions; dependencies are *given* to a
  class (constructor, `Construct`/`Initialize` method, injection), never fetched by it.
  - MonoBehaviours have no usable constructor: use a DI framework, or an `Initialize(...)` method called
    by the owner. Plain C# handlers take dependencies in the constructor into `readonly` fields.
  - On contact/physics events prefer an interface on the other object (`IInteractable`) over tag checks
    plus concrete `GetComponent<T>()`; for many listeners prefer events/signals.

## Getting dependencies (worst → best)
1. **Singleton** — guarantees one instance and global access, but creates a dependency hub, hides
   dependencies, hurts testing and grows god classes. Acceptable only for true app-level services when
   no DI exists.
2. **Service locator** — one registry of services behind interfaces; better than many singletons, but
   callers still depend on the locator and dependencies stay hidden.
3. **Dependency injection** — a container builds the object graph and injects dependencies; classes
   declare what they need and don't know where it comes from. Resolve once at composition time instead
   of searching the scene (`FindObjectsOfType` walks the whole scene; `GetComponent` walks a GameObject's
   components). Avoid circular dependencies; reflection-based injection has a cost at startup.

### DI frameworks (concepts that carry across)
- **Containers and installers / scopes**: bindings live in installers (Zenject) or `LifetimeScope`s
  (VContainer); contexts/scopes nest (project → scene → object/widget) and children resolve from parents.
- **Lifetimes**: single (one per container), cached, transient (new each time); lazy by default, or
  created eagerly (`NonLazy` / entry points).
- **Injection kinds**: constructor (preferred), method, property, field.
- **Non-MonoBehaviour lifecycle**: `IInitializable`, `ITickable`, `IDisposable` hook plain classes into
  the game loop (Zenject and VContainer both).
- **Factories** bring runtime-created objects under the same dependency rules.
- **Signals**: typed pub/sub (Zenject `SignalBus`, VContainer + a signal bus package); declare before use.
- **StrangeIoC** (Robotlegs-style MVCS): context with injection, command and mediation binders; commands
  are short-lived objects bound to signals; views stay ignorant of the system and talk only through their
  mediator; models hold data, services talk to the outside world (server, disk, web).

## Separating data, view and logic
- **MVC** — model = data, view = what the player sees, controller = logic.
- **MVP** — the presenter mediates between model and view so the view does not watch the model.
- **MVCS / mediator** — views are thin MonoBehaviours; a mediator connects a view to the rest of the
  system (signals, commands, models); models and services don't listen to events.
- Rule of thumb for any of them: views have no game logic, models have no scene references, cross-feature
  communication goes through signals/events, and every subscription has a matching unsubscription.

## Encapsulation
Private fields, read-only properties or getters; expose the narrowest API. Validate in setters when a
value has rules. `[SerializeField] private` instead of public fields for inspector data.

## C# keywords worth using
- `sealed` — default for classes not designed for inheritance (clear intent, small perf gain).
- `internal` — hide types inside an assembly (asmdef).
- `partial` — split generated and hand-written parts of one type.
