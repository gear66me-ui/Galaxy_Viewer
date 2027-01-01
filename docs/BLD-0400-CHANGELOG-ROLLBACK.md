# BLD 0400 — Freeze investigation, corrective changes, and rollback record

Date: 2026-12-31
Branch: `release`
Status: source committed; automated validation pending; Android/WebView runtime test pending.

## Incident

The first reported complete Galaxy Viewer freeze occurred after triple-tapping the sky view while running BLD 0399.

This is a user-observed incident. No Android WebView trace, JavaScript stack, ANR report, or device profiler capture was available, so the exact freeze mechanism is **not proven**.

## Investigation findings

1. The triple-tap camera-recenter handler was compared between BLD 0398 and BLD 0399. Its source was unchanged.
2. BLD 0399 introduced additional destination-card layout observers:
   - a document-wide `MutationObserver` observing body subtree child-list changes;
   - a destination-card subtree `MutationObserver` observing attributes, child-list, and character-data changes;
   - a destination-card `ResizeObserver` that called the full live-scale updater.
3. Those observers can cause additional layout reads and scale-update work while the UI is changing. They are a plausible source of main-thread contention, especially alongside camera restoration, but the available evidence does not establish causation.
4. The 0399 targeted validation workflow failed at its independent active-runtime validation because that validator did not support build 0399. The separate active-release deployment workflow reported success. Therefore deployment success was not equivalent to complete validation.

## Corrective build 0400

BLD 0400 is created from the exact BLD 0398 source baseline, not by layering more changes onto 0399.

Baseline:
- File: `viewer/RC-V1.0.0.9-BLD-0398.py`
- Git blob SHA at investigation: `386885a76eb0cd3f6c0e13030cfa163267edb104`

BLD 0400 changes are intentionally limited to:
- build identity markers changed to 0400;
- physical scale ruler CSS starts at a neutral top coordinate;
- ruler position is computed from the rendered destination card top and ruler height;
- final ruler top is `cardTop - rulerHeight - 4px`;
- the existing 250ms live-scale refresh recalculates position;
- viewport resize triggers the same existing updater.

BLD 0400 explicitly does **not** add:
- a document-wide MutationObserver;
- a destination-card MutationObserver;
- a ResizeObserver;
- a new animation-frame loop;
- a new timer for ruler positioning;
- any changes to triple-tap camera restoration.

The Earth-distance banner remains removed, and the yellow AVM-calibrated scale ruler and Earth-bearing pointer remain part of the baseline.

## Automated validation

The targeted release workflow now has an explicit BLD 0400 validation branch. It checks:
- Python source compilation;
- embedded JavaScript syntax with Node;
- build identity markers;
- exact 4px ruler gap calculation;
- use of the existing 250ms refresh and viewport resize;
- absence of the new BLD 0399 destination-card observer machinery;
- continued absence of the Earth-distance banner;
- preservation of the Earth-bearing pointer.

A green workflow run is required before treating automated validation as passed.

## Device test checklist

After deployment, test on the Android device:
1. Launch and confirm the viewer is responsive.
2. Triple-tap once; confirm recentering completes and controls remain responsive.
3. Repeat triple-tap at least 10 times, allowing each recenter to finish.
4. Test manual pinch zoom and two-finger rotation.
5. Test Random Galaxy navigation and automated travel.
6. Confirm the Earth pointer remains visible and updates as expected.
7. Confirm the yellow ruler remains 4px above the destination card as card content/height changes.
8. Confirm no stutter, frozen touch input, or persistent CPU activity after interactions.

Do not infer device stability from syntax checks or successful deployment alone.

## Rollback

If BLD 0400 freezes, stutters, or fails its interaction checks, restore the active pointer to the exact BLD 0398 baseline:

```json
{
  "version": "RC-V1.0.0.9",
  "viewer": "RC-V1.0.0.9-BLD-0398.py",
  "build": "0398"
}
```

Also align `release-manifest.json` to build 0398 and its source file. Do not delete BLD 0399 or BLD 0400; preserve both for forensic comparison.

## Commit record

- BLD 0398 baseline source SHA: `386885a76eb0cd3f6c0e13030cfa163267edb104`
- BLD 0399 source SHA: `39d7ccc505b39c5d3de79275903c2dc0eb21c6bd`
- BLD 0400 source commit: `34e4959a70e3437f0d14cd2513dececdfb9a4303`
- BLD 0400 targeted-validator commit: `2cf4ffe467a2792901bca9339c36ef074c480204`

This record distinguishes observed facts from the suspected cause and preserves a direct rollback route.
