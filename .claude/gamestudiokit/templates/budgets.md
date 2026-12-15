# Technical budgets

> Owner: technical-director · Status: Draft | Approved (<date>)
> Every number has a target device. Measure on the device, not in the Editor.

## Target devices
| Tier | Device (example) | OS | RAM | Notes |
|---|---|---|---|---|
| Low (budget target) | | | | |
| Mid | | | | |

## Frame
| Metric | Budget | Notes |
|---|---|---|
| Target frame rate | 30 / 60 fps | `Application.targetFrameRate` set explicitly |
| CPU main thread | ≤ <n> ms | |
| GC allocations in gameplay | 0 B per frame | |
| Batches / SetPass calls | ≤ <n> / ≤ <n> | |
| Triangles on screen | ≤ <n> | |

## Memory and size
| Metric | Budget |
|---|---|
| Total memory on low tier | ≤ <n> MB |
| Texture memory | ≤ <n> MB |
| Install size (store) | ≤ <n> MB |
| Initial download / remote content | ≤ <n> MB |

## Loading
| Metric | Budget |
|---|---|
| Cold start to first interaction | ≤ <n> s |
| Level load | ≤ <n> s |

## Assets
Texture sizes and compression per platform, mesh vertex limits per object type, audio formats and
sample rates, atlas sizes. Technical Art refines this section.

## How we measure
Profiler on device (Player Loop), Memory Profiler snapshots, build size report, Frame Debugger.
