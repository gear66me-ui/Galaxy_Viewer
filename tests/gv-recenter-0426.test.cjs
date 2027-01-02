'use strict';
const fs=require('node:fs');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const sourcePath=process.argv[2]||'viewer/RC-V1.0.0.9-BLD-0426.py';
const source=fs.readFileSync(sourcePath,'utf8');
const start=source.indexOf('async function gvRestoreActiveArrivalCamera(');
const end=source.indexOf('// Triple-tap camera restoration has been retired.',start);
assert(start>=0&&end>start,'production recenter routine not found');
const routine=source.slice(start,end);
async function scenario({delayedAvmReady=false}={}){
 const destination=Object.freeze({name:'AVM test galaxy',ra:10.25,dec:-18.5,aladinRotation:12.75,fovXDegrees:.12,fovYDegrees:.09});
 const overlay={id:'original-overlay'},objectUrl='blob:exact-avm-object';
 const saved=Object.freeze({destination,ra:10.25,dec:-18.5,fovX:.12,fovY:.09,rotation:12.75,viewportWidth:1200,viewportHeight:900,viewportAspect:4/3,avmRa:10.25,avmDec:-18.5,avmRotation:12.75,avmWcs:{CRVAL1:10.25,CRVAL2:-18.5},avmObjectUrl:objectUrl,avmLayerName:'avm-layer-exact',avmOverlay:overlay});
 const calls=[];
 const camera={ra:140,dec:32,fovX:.48,fovY:.36,rotation:93,getRaDec(){return [this.ra,this.dec]},getFov(){return [this.fovX,this.fovY]},getSize(){return [1200,1000]},getRotation(){return this.rotation},stopAnimation(){},setFoV(v){this.fovX=v;this.fovY=v*1000/1200},setRotation(v){this.rotation=v},gotoRaDec(ra,dec){this.ra=ra;this.dec=dec}};
 const context={activeDestination:destination,gvActiveArrivalRegistration:saved,gvActiveArrivalRegistrationPending:null,gvActiveArrivalRegistrationPendingDestination:null,gvNavigationTravelActive:false,gvActiveArrivalRestorePromise:null,directHdDestination:destination,directHdObjectUrl:objectUrl,directHdDisplayWcs:saved.avmWcs,directHdLayerName:saved.avmLayerName,directHdOverlay:delayedAvmReady?null:overlay,gvAuthoritativeRotation:0,aladin:camera,performance:{now:()=>Date.now()},requestAnimationFrame:cb=>setImmediate(cb),setTimeout,gvRestoreDirectHd:({waitForReady}={})=>{calls.push(['reattach',waitForReady]);return delayedAvmReady?new Promise(resolve=>setTimeout(()=>{context.directHdOverlay=overlay;resolve(true)},30)):Promise.resolve(true)},setNorthMarker(){},gvResyncEarthPointerFromAladin(){},gvUpdateLivePhysicalScale(){},gvSyncConstellationCenterLabel(){},console:{info(){},warn(){},error(){}}};
 vm.createContext(context);vm.runInContext(routine,context,{timeout:2000});
 const ok=await vm.runInContext('gvRestoreActiveArrivalCamera("test")',context);
 assert.equal(ok,true,'recenter must complete only after AVM registration replay');
 assert.deepEqual([camera.ra,camera.dec,camera.fovX,camera.rotation],[10.25,-18.5,.12,12.75]);
 assert.deepEqual(calls,[['reattach',true]],'exact AVM reattachment must be requested in await-ready mode');
 camera.ra=201;camera.dec=-42;camera.fovX=.72;camera.fovY=.54;camera.rotation=201;
 assert.equal(await vm.runInContext('gvRestoreActiveArrivalCamera("repeat-press")',context),true,'second press must restore independently');
 assert.deepEqual([camera.ra,camera.dec,camera.fovX,camera.rotation],[10.25,-18.5,.12,12.75]);
}

async function testRestoreHelper(){
 const destination={id:'d'},wcs={CRVAL1:10,CRVAL2:20},layer={id:'recreated-layer'};
 let options=null,attached=null,opacityCalls=0;
 const context={directHdObjectUrl:'blob:exact',directHdDestination:destination,activeDestination:destination,directHdDisplayWcs:wcs,directHdLayerName:'exact-layer',directHdOverlay:null,gvHdTravelRetired:true,A:{image:(url,opts)=>{assert.equal(url,'blob:exact');options=opts;return layer}},aladin:{setOverlayImageLayer:(overlay,name)=>{attached=[overlay,name]}},applyDirectHdOpacity:()=>opacityCalls++,console:{info(){},warn(){}},setTimeout};
 vm.createContext(context);
 const helperStart=source.indexOf('function gvRestoreDirectHd({waitForReady=false}={})');
 const helperEnd=source.indexOf('\\nlet gvForegroundRestoreGeneration',helperStart);
 assert(helperStart>=0&&helperEnd>helperStart,'production AVM restore helper not found');
 vm.runInContext(source.slice(helperStart,helperEnd),context,{timeout:2000});
 const pending=vm.runInContext('gvRestoreDirectHd({waitForReady:true})',context);
 let settled=false;pending.then(()=>{settled=true});
 await new Promise(resolve=>setImmediate(resolve));
 assert.equal(settled,false,'wait-ready restore must not resolve before image success callback');
 assert.deepEqual(attached,[layer,'exact-layer']);
 options.successCallback();
 assert.equal(await pending,true,'success callback must release exact AVM registration wait');
 assert.equal(context.directHdOverlay,layer);
 assert.equal(context.gvHdTravelRetired,false);
 assert(opacityCalls>0,'restored AVM opacity must be applied');
}
(async()=>{await testRestoreHelper();await scenario();await scenario({delayedAvmReady:true});process.stdout.write('BLD 0426 AVM REATTACH-READY + REPEATED RECENTER TEST PASSED (existing and delayed-recreation paths)\n')})().catch(e=>{process.stderr.write(String(e.stack||e)+'\n');process.exitCode=1});
