# Galaxy Viewer — independent engineering audit (initial pass)

**Audit baseline:** `release` branch, pointer `viewer/gv-current-viewer.json` → `RC-V1.0.0.9-BLD-0386.py` (build 0386).  
**Audit branch:** `audit/ai-code-review-2026-12-30`  
**Scope:** static review of the active Python entry point and its embedded JavaScript/configuration. No production files were changed. No runtime tests have been executed in this audit pass.

## Executive summary

The active entry point is a Python wrapper that emits a large HTML/CSS shell and a substantial JavaScript application. The code is already partly modularized, but the bootstrap still contains embedded provider-artwork logic and large application subsystems. The most actionable initial risks are configuration drift between duplicate module pointers, mixed immutable and moving dependency references, and the absence of an identified automated regression suite in the repository search performed for this pass.

This is an initial static audit, not a claim that every function or every module has been exhaustively inspected.

## Prioritized findings

### P0 — Establish a reproducible baseline before any refactor
**Evidence:** the pointer identifies build 0386 as the active entry point. The application relies on multiple remote JavaScript modules and Aladin Lite 3.9.5.  
**Risk:** without a captured baseline and repeatable smoke tests, a cleanup can silently alter navigation, orientation, AVM placement, overlays, survey selection, or transition performance.  
**Recommendation:** preserve the exact release commit and build 0386 artifact; capture browser console output, startup readiness, navigation traces, and performance measurements before changing code. Keep all experiments on this audit branch.

### P1 — Duplicate module configuration has drifted
**Evidence in build 0386:** top-level Python constants point to galaxy navigator 014 and HUD 0006, while `window.GV_BOOT_CONFIG` points to navigator 013 and HUD 0005. Other module URLs are also declared in more than one place.  
**Risk:** the effective runtime dependency may differ from what a maintainer infers from the Python constants. This makes upgrades and debugging error-prone.  
**Recommendation:** identify the actual loader call sites, then define one authoritative immutable module manifest. Generate any compatibility aliases from that manifest rather than maintaining duplicate URL literals. Do not change versions until runtime behavior is traced and verified.

### P1 — Dependency pinning is inconsistent
**Evidence:** Aladin assets use a commit-pinned jsDelivr URL; several application modules use commit-pinned URLs; other modules use the moving `@release` ref or GitHub Pages URLs.  
**Risk:** a single application build can load a mixture of immutable and moving code. The same build may therefore behave differently after the release branch advances or caches expire.  
**Recommendation:** move toward a generated dependency lock manifest containing module path, exact commit SHA, expected version/export, and fallback URL. Keep intentional live-update dependencies explicitly marked and tested.

### P1 — Embedded implementation duplicates the module architecture
**Evidence:** the Python entry point contains an inline provider-artwork implementation and fallback/source-selection logic, while the boot configuration also exposes a provider-artwork module URL.  
**Risk:** embedded and external implementations can diverge, and fixes may be applied to one copy but not the other.  
**Recommendation:** map the active provider-artwork execution path and compare the embedded fallback with the external module. Consolidate only after proving which path is authoritative and preserving offline/error fallback behavior.

### P2 — Startup and resource loading need targeted measurement
**Evidence:** the script loader deduplicates requests, retries failures, and applies a 12-second timeout; image artwork loading has short per-source timeouts and multiple fallback sources; startup awaits several resource gates and preloads.  
**Risk:** retries and fallback chains can delay startup or create noisy network work. Short image timeouts may trigger avoidable fallback requests on slower mobile connections. These are hypotheses, not confirmed performance defects.  
**Recommendation:** instrument each resource gate and fallback attempt with elapsed time, outcome, and cache status. Tune timeouts only from measured Android and desktop traces.

### P2 — Navigation state deserves focused regression coverage
**Evidence:** navigation behavior is distributed across random, back, forward, search-result, and survey-index flows, with shared mutable state including `navigationInFlight`, history indices, route counters, survey cursors, and prewarm state.  
**Risk:** state transitions and asynchronous cancellation can regress when code is reorganized.  
**Recommendation:** document state invariants and add deterministic tests for navigation success, cancellation, failed destination preparation, survey boundaries, history boundaries, and prewarm cache hit/miss.

### P2 — The Python/JavaScript boundary complicates static analysis
**Evidence:** the Python file embeds HTML/CSS and JavaScript inside display calls.  
**Risk:** ordinary Python linting sees little of the browser application, while JavaScript linting and tests require extracting the embedded script correctly.  
**Recommendation:** add a non-mutating extraction/check tool that extracts the HTML and JavaScript blocks to temporary files, validates delimiters, runs Python syntax checks, and runs JavaScript syntax checks. Do not change the shipped packaging until extraction parity is demonstrated.

## Independent reviewer perspectives

- **Architecture reviewer:** flagged duplicate module declarations, embedded fallback duplication, and the Python/JavaScript packaging boundary.
- **Dependency/release reviewer:** flagged mixed immutable commit pins and moving `@release` / GitHub Pages references.
- **Performance reviewer:** identified resource retry/preload paths as measurement targets; no performance regression is asserted without traces.
- **QA reviewer:** identified navigation, survey, AVM placement, orientation, and transition behavior as critical regression areas.

These are independent review lenses applied during this pass, not separately deployed autonomous services.

## Proposed change sequence (not yet implemented)

1. Add a read-only baseline capture and source-extraction checker.
2. Build a dependency manifest report and identify the effective URL for every loaded module.
3. Add deterministic tests around pure navigation/state helpers where feasible.
4. Add browser smoke tests for startup, first arrival, AVM registration/centering, rotation, zoom, random/next/back, survey navigation, and overlay toggles.
5. Measure startup and transition frame timing on a known device before changing resource scheduling.
6. Only then propose small refactors, one subsystem at a time, each with a before/after diff and test evidence.

## Regression acceptance matrix

| Area | Required evidence before merge |
|---|---|
| Startup | Viewer reaches startup-ready state; no uncaught boot errors; required modules resolve |
| First arrival | Galaxy lands at registered AVM coordinates and expected orientation/FOV |
| Rotation | Manual rotation works before, during, and after navigation as specified |
| Zoom / crossfade | Controls retain direction, sensitivity, deadband, and opacity behavior |
| Navigation | Random, forward, back, search, and survey boundary behavior is unchanged |
| Catalogs | Provider selection, record metadata, distance, and emission-age displays remain correct |
| Overlays / HUD | Constellation, coordinate, destination, and provider UI remain functional |
| Performance | Compare frame-time/stutter and resource timing against baseline on the same device |

## Test status and limitations

- Repository search in this pass did not surface an existing pytest/unittest suite. This does not prove that no tests exist under other names or workflows.
- No browser, Android, or performance test has been run.
- No production code has been edited.
- The branch currently contains this audit report only. It is intentionally not a cleanup PR.
- A refactor should not be merged until the acceptance matrix has executable checks and results.

## Source baseline

- `viewer/gv-current-viewer.json`
- `viewer/RC-V1.0.0.9-BLD-0386.py`
- `viewer/modules/galaxy-navigator/gv-galaxy-navigator-013.js`
- `viewer/modules/galaxy-navigator/gv-galaxy-navigator-014.js`
- `viewer/modules/hud/gv-heads-up-display-0005.js`
- `viewer/modules/hud/gv-heads-up-display-0006.js`
