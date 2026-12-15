# <Working title> — Technical Design Document

> Owner: lead-programmer · Reviewer: technical-director · Status: Draft | In review | Approved (gate: tdd, <date>)
> Stack profile: `<stack_profile>` (`.claude/gamestudiokit/profiles/stacks/<profile>.md`).
> Design source: `Studio/Design/gdd.md` and `Studio/Design/systems/`. Sections marked *(standard+)* may
> be omitted at `minimal` rigor.

## 1. Stack and conventions
Unity version, render pipeline, input system, target platforms, packages that shape the architecture,
assemblies and folder/namespace layout, code style. For `generic-unity`: the conventions discovered in
the project. Deviations from the stack profile link to an ADR.

## 2. Architecture overview
The layers and lifetimes (scopes/contexts, scenes, boot flow) and how features communicate. A diagram
(Mermaid) of scopes/modules and the main signals/events.

## 3. System mapping
One subsection per GDD system (same IDs).

### SYS-<NN> <System>
- **Owner scope / module:** …
- **Data:** settings assets, models, persisted structs (key, version)
- **Presentation:** views, prefabs, panels
- **Logic:** mediators, controllers, handlers (or the project's equivalents) — one responsibility each
- **Signals / events:** name, payload, declared in, fired by, consumed by
- **Pooled / spawned objects:** …
- **Packages used:** …
- **Tests:** per the profile's `testing` — which logic gets EditMode tests (none in `manual`), what is checked manually
- **Editor steps:** assets, prefabs, scene objects, inspector references, dictionaries to fill

## 4. Data and persistence
Save data (what, where, format, versioning and migration), settings assets, remote config keys.

## 5. Content pipeline *(standard+)*
Folder layout for assets, import settings, atlases, Addressables groups (if used), naming. Technical
Art details live in their own documents.

## 6. Performance budgets
Copy or link `Studio/Technical/budgets.md`; state how each system stays inside it (pooling, batching,
zero allocations per frame, update frequency).

## 7. Third-party services *(when used)*
Ads, analytics, IAP, backend, remote config: SDKs, adapters (behind interfaces), initialisation order.

## 8. Testing strategy
The profile's `testing` mode (`manual` / `critical` / `full`) and what it means here: which areas count as
critical, the manual test checklist style, PlayMode/CI only in `full`. How to run tests when they exist
(Unity CLI or batch mode).

## 9. Risks and spikes
| Risk | Impact | Mitigation / spike | Owner |
|---|---|---|---|

## 10. Implementation order
Milestone-sized groups in dependency order; the backlog is generated from this section and §3.

## 11. Open questions
