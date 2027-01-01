# BLD 0401 — Exact arrival camera restoration

Date: 2026-12-31
Branch: `release`
Baseline: BLD 0400
Status: source and active pointer committed; automated validation/deployment pending; Android runtime verification pending.

## User requirement

Triple-tap must restore the galaxy exactly as it was presented when arrival completed:
- Right ascension (RA)
- Declination (Dec)
- Horizontal field of view (FOV X)
- Vertical field of view snapshot (FOV Y, retained for diagnostics)
- Compass / Aladin rotation

The arrival camera snapshot, not catalogue coordinates or a newly calculated centre, is authoritative.

## Root cause found in BLD 0400 triple-tap code

The code captured the settled camera state into:
`gvActiveArrivalRegistration = { ra, dec, fovX, fovY, rotation, avmRa, avmDec, avmRotation }`.

But triple-tap then restored:
- RA and Dec from `saved.avmRa / saved.avmDec` (or destination catalogue values);
- rotation from `saved.avmRotation` (or destination catalogue orientation);
- FOV X from the captured arrival snapshot.

Therefore the triple-tap did **not** replay the camera state that was actually visible on arrival. It deliberately replaced the captured centre and rotation with catalogue values. This explains why it could recenter/reorient differently from the first-arrival presentation.

## BLD 0401 correction

BLD 0401 is based on BLD 0400 and changes the camera restoration path only:
1. Adds `gvCaptureActiveArrivalCamera(destination)`, which records live Aladin RA, Dec, FOV X, FOV Y, and rotation after the arrival has settled (two animation frames).
2. Calls the same capture helper on both first arrival and subsequent arrivals.
3. Triple-tap requires a snapshot belonging to the current `activeDestination`. If it is missing, it logs an explicit error and does not substitute catalogue coordinates.
4. Triple-tap replays the exact saved RA, Dec, rotation, and FOV X. It does not use AVM RA/Dec/rotation or any alternate recenter equation.
5. Compass north marker and Earth pointer are synchronized from the restored rotation and Aladin readback.
6. Emits a readback diagnostic comparing saved and actual RA, Dec, rotation, and FOV after restoration.

The existing two-frame settle/replay approach is retained. This change does not introduce observers, extra polling, new animation loops, or changes to navigation choreography.

## Validation requirements

Targeted workflow must verify:
- Python source compilation;
- embedded JavaScript syntax with Node;
- exact snapshot capture is called on first and subsequent arrival paths;
- triple-tap reads `saved.ra`, `saved.dec`, `saved.rotation`, and `saved.fovX`;
- no AVM/catalogue fallback remains in the triple-tap restore path;
- exact-arrival readback diagnostic is present;
- no BLD 0399 document/card observer machinery has been reintroduced.

Device acceptance test:
1. Navigate to a galaxy and let arrival fully settle.
2. Record the displayed FOV and compass orientation.
3. Triple-tap the reticle centre.
4. Confirm the same galaxy framing returns, with no shift to a catalogue-derived centre.
5. Confirm FOV and compass orientation match arrival.
6. Repeat on at least three different galaxies, including first trip and subsequent trips.
7. Confirm RA/Dec readback matches the saved arrival snapshot in the console diagnostic.
8. Re-test pinch zoom, two-finger rotation, and navigation stutter.

Source-level checks are not a substitute for Android device verification.

## Rollback

If BLD 0401 causes any regression, restore the active pointer and release manifest to BLD 0400 (the pre-0401 low-stutter build). Keep BLD 0401 in the repository for comparison.

Pointer rollback:
```json
{
  "version": "RC-V1.0.0.9",
  "viewer": "RC-V1.0.0.9-BLD-0400.py",
  "build": "0400"
}
```

## Commit references

- BLD 0400 source baseline: `e87fbaeb882360115475ec60a920c6f9dc98f667`
- BLD 0401 source commit: `a69c4ca1ced57217ff3503209895288918410ed6`
- BLD 0401 validator commit: `2a045f1dcb9d6107be53d380f3cabc5295b2bb85`
- BLD 0401 release manifest commit: `4406828976fdb7e5cd97e476d94215743703932d`
- BLD 0401 active pointer commit: `f3a80c7237d7a7f06cbc0e28e702842dcb29b995`
