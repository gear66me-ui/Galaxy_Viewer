'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');

const sourcePath = process.argv[2] || 'viewer/RC-V1.0.0.9-BLD-0422.py';
const source = fs.readFileSync(sourcePath, 'utf8');
const start = source.indexOf('async function gvRestoreActiveArrivalCamera(');
const end = source.indexOf('// Triple-tap camera restoration has been retired.', start);
assert(start >= 0 && end > start, 'Could not extract production RECENTER routine');
const routine = source.slice(start, end);

async function runCaptureScenario() {
  const destination = Object.freeze({
    name: 'Mock Galaxy', ra: 10.25, dec: -18.5, aladinRotation: 12.75,
    fovXDegrees: 0.12, fovYDegrees: 0.09
  });
  const context = {
    activeDestination: destination,
    gvActiveArrivalRegistration: null,
    gvActiveArrivalRegistrationPending: null,
    gvActiveArrivalRegistrationPendingDestination: null,
    directHdDestination: destination,
    directHdDisplayWcs: Object.freeze({ CRVAL1: 10.25, CRVAL2: -18.5, marker: 'authoritative-AVM-WCS' }),
    directHdLayerName: 'gv-avm-original-registration',
    directHdOverlay: Object.freeze({ id: 'original-AVM-overlay' }),
    aladin: {
      // Deliberately wrong transient flight-end camera state. It must not be saved.
      getRaDec() { return [140, 32]; },
      getFov() { return [0.48, 0.36]; },
      getSize() { return [1200, 900]; },
      getRotation() { return 93; }
    },
    requestAnimationFrame: callback => callback(),
    console: { info() {}, warn() {}, error() {} }
  };
  const captureStart = source.indexOf('function gvCaptureActiveArrivalCamera(');
  const captureEnd = source.indexOf('let gvActiveArrivalRestorePromise=null;', captureStart);
  assert(captureStart >= 0 && captureEnd > captureStart, 'Could not extract production AVM arrival capture routine');
  vm.createContext(context);
  vm.runInContext(source.slice(captureStart, captureEnd), context, { timeout: 2000 });
  const captured = await vm.runInContext('gvCaptureActiveArrivalCamera(activeDestination)', context);
  assert.equal(captured, true, 'AVM arrival registration must be captured');
  const saved = context.gvActiveArrivalRegistration;
  assert.deepEqual([saved.ra, saved.dec, saved.fovX, saved.fovY, saved.rotation],
    [10.25, -18.5, 0.12, 0.09, 12.75],
    'Snapshot must use AVM WCS center, AVM FOV metadata and AVM orientation, not transient flight camera state');
}

async function runScenario({ retryOnce = false } = {}) {
  const destination = Object.freeze({ name: 'Mock Galaxy', ra: 10.25, dec: -18.5, aladinRotation: 12.75 });
  const wcs = Object.freeze({ crval1: 10.25, crval2: -18.5, marker: 'original-AVM-WCS' });
  const overlay = Object.freeze({ id: 'original-AVM-overlay' });
  const layerName = 'gv-avm-original-registration';
  const expected = Object.freeze({
    destination, ra: 10.31, dec: -18.42, fovX: 0.12, fovY: 0.09,
    rotation: 12.75, viewportWidth: 1200, viewportHeight: 900,
    viewportAspect: 4 / 3, avmRa: destination.ra, avmDec: destination.dec, avmWcs: wcs, avmLayerName: layerName, avmOverlay: overlay
  });
  const logs = [];
  const camera = {
    ra: 140, dec: 32, fovX: 0.48, fovY: 0.36, rotation: 93,
    rotationCalls: 0,
    getRaDec() { return [this.ra, this.dec]; },
    getFov() { return [this.fovX, this.fovY]; },
    getSize() { return [1200, 1000]; },
    getRotation() { return this.rotation; },
    stopAnimation() {},
    setRotation(value) {
      this.rotationCalls++;
      if (retryOnce && this.rotationCalls === 1) return;
      this.rotation = value;
    },
    setFoV(value) { this.fovX = value; this.fovY = value * (1000 / 1200); },
    gotoRaDec(ra, dec) { this.ra = ra; this.dec = dec; }
  };
  const context = {
    activeDestination: destination,
    gvActiveArrivalRegistration: expected,
    gvActiveArrivalRegistrationPending: Promise.resolve(true),
    gvNavigationTravelActive: false,
    gvActiveArrivalRestorePromise: null,
    directHdDisplayWcs: Object.freeze({ crval1: 10.25, crval2: -18.5, marker: 'recreated-AVM-WCS-wrapper' }),
    directHdLayerName: layerName,
    directHdOverlay: Object.freeze({ id: 'recreated-AVM-overlay' }),
    directHdDestination: destination,
    aladin: camera,
    performance: { now: () => Date.now() },
    requestAnimationFrame: callback => setImmediate(callback),
    setTimeout,
    console: {
      info: (...args) => logs.push(['info', ...args]),
      warn: (...args) => logs.push(['warn', ...args]),
      error: (...args) => logs.push(['error', ...args])
    },
    gvAuthoritativeRotation: 0,
    setNorthMarker() {},
    gvResyncEarthPointerFromAladin() {},
    gvUpdateLivePhysicalScale() {},
    gvSyncConstellationCenterLabel() {}
  };
  vm.createContext(context);
  vm.runInContext(routine, context, { timeout: 2000 });
  const verified = await vm.runInContext('gvRestoreActiveArrivalCamera("mock-device-test")', context);
  assert.equal(verified, true, 'RECENTER must return true only after full camera verification');
  assert.deepEqual([camera.ra, camera.dec, camera.fovX, camera.fovY, camera.rotation],
    [expected.ra, expected.dec, expected.fovX, 0.1, expected.rotation]);
  assert(logs.some(entry => entry[1] === 'GV AVM ARRIVAL SNAPSHOT RESTORE VERIFIED'),
    'Missing complete-state verification log');
  if (retryOnce) {
    assert(logs.some(entry => entry[1] === 'GV AVM ARRIVAL SNAPSHOT RESTORE READBACK MISMATCH'),
      'The failed first readback must be detected before retry');
    assert(logs.some(entry => entry[2]?.attempt === 2),
      'The second application must verify after a first-attempt mismatch');
  }
  // Simulate a second physical press after the user has displaced the camera again.
  camera.ra = 211; camera.dec = -42; camera.fovX = 0.72; camera.fovY = 0.54; camera.rotation = 201;
  const repeatedVerified = await vm.runInContext('gvRestoreActiveArrivalCamera("mock-device-repeat-press")', context);
  assert.equal(repeatedVerified, true, 'A repeated RECENTER press must independently restore the full snapshot');
  assert.deepEqual([camera.ra, camera.dec, camera.fovX, camera.fovY, camera.rotation],
    [expected.ra, expected.dec, expected.fovX, 0.1, expected.rotation]);
  assert.equal(logs.filter(entry => entry[1] === 'GV AVM ARRIVAL SNAPSHOT RESTORE VERIFIED').length, 2,
    'Both physical presses must produce complete-state verification');
  return { verified, repeatedVerified, camera: [camera.ra, camera.dec, camera.fovX, camera.fovY, camera.rotation], logs };
}

(async () => {
  await runCaptureScenario();
  const first = await runScenario({ retryOnce: true });
  process.stdout.write('BLD 0423 AVM-AUTHORITATIVE CAPTURE + MOCK ALADIN RESTORE TEST PASSED\n');
  process.stdout.write('First restoration (forced first-attempt rotation miss, then retry): ' +
    JSON.stringify(first.camera) + '\n');
  process.stdout.write('Repeated press after camera displacement: ' + JSON.stringify(first.camera) + '\n');
  process.stdout.write('Observed verification: ' +
    first.logs.filter(entry => entry[1] === 'GV AVM ARRIVAL SNAPSHOT RESTORE VERIFIED').length +
    ' successful complete-state verifications across two presses.\n');
})().catch(error => {
  process.stderr.write(String(error.stack || error) + '\n');
  process.exitCode = 1;
});
