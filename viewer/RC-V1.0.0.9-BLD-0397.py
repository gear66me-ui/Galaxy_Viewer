from IPython.display import HTML, Javascript, display
import json

# ============================================================================
# SECTION 001 — FILE IDENTITY / PYTHON IMPORTS
# ECO: GV200-001
# ============================================================================
VIEWER_VERSION = "RC-V1.0.0.9"
# BUILD 0142 — demand-driven constellation and reticle polling. BUILD 0031 THREE-ROW HUD TRIP PLANNER: minimal transient caches and hidden-page polling suspension; preserve 0027 zoom behavior.
# BUILD 0167 — preserve AVM image orientation through the HD WCS and Aladin camera handoff.
BUILD_NUMBER = "0397"
# BLD 0385 — web provider opens a separate tab without navigating or reloading the Galaxy Viewer tab; Android native handoff remains unchanged.
# Build 0022: canonical emission age computed from redshift with one flat-LCDM cosmic-age equation for every galaxy.
# BUILD 0013 — live Earth-distance match constrained to current field of view
# ROLLUP 1.0.0.3 / BUILD 0003 — Galaxy Search result simplification

# ============================================================================
# SECTION 002 — ALADIN MIRROR POINTERS
# ECO: GV200-001
# ============================================================================
ALADIN_VERSION = "3.9.5"
ALADIN_CSS_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@c7f9ab5ec17fa42844a613acfb022a8a36fd6a6c/viewer/vendor/aladin-lite/3.9.5/aladin.css"
ALADIN_JS_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@c7f9ab5ec17fa42844a613acfb022a8a36fd6a6c/viewer/vendor/aladin-lite/3.9.5/aladin.js"

# ============================================================================
# SECTION 003 — GALAXY VIEWER MODULE POINTERS
# ECO: GV200-001
# ============================================================================
HAMBURGER_BASE_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@release/viewer/modules/hamburger-menu/gv-hamburger-menu-0013.js?v=GV200001-0013-RELEASE-0312"
HAMBURGER_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@release/viewer/modules/hamburger-menu/gv-hamburger-menu-0013.js?v=GV200001-0013-RELEASE-0312"
COORDINATE_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@d1727ed792761ee56b6e0b1ea8e470ebd2c04658/viewer/modules/coordinate-overlay/gv-coordinate-overlay-0008.js"
TARGET_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@7dcd8a191372e112b07bb20d0518a739a7c05865/viewer/modules/target-simbad/gv-target-simbad-0007.js"
DIAGNOSTICS_URL = ""
GALAXY_ROUTE_ENGINE_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@3f720a71de542f17979161dc7ea2a09b2e66ff88/viewer/modules/galaxy-route-engine/gv-galaxy-route-engine-002.js?v=GV-ROUTE-002-EXPORT-RETRY-4"
GALAXY_NAVIGATOR_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@release/viewer/modules/galaxy-navigator/gv-galaxy-navigator-014.js?v=GV-SURVEY-POINTERDOWN-0389"
HEADS_UP_DISPLAY_URL = "https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@94d9936896150be4aa9a3038e4e56c25d2af4faf/viewer/modules/hud/gv-heads-up-display-0006.js"

# ============================================================================
# SECTION 004 — HTML APPLICATION ROOT
# ECO: GV200-001
# ============================================================================
display(HTML("""
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@c7f9ab5ec17fa42844a613acfb022a8a36fd6a6c/viewer/vendor/aladin-lite/3.9.5/aladin.css" />
<div id="aladin-cosmic-command-test">

<!-- =======================================================================
     SECTION 005 — MODULE HOST ELEMENTS
     ECO: GV200-001
     ======================================================================= -->
<div id="gv-hamburger-host"></div>
<div id="gv-coordinate-host"></div>
<div id="gv-target-host"></div>
<div id="gv-navigation-host"></div>

<!-- =======================================================================
     SECTION 006 — VIEWER BASE CSS
     ECO: GV200-001
     ======================================================================= -->
<style>
html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#000}
#aladin-cosmic-command-test{position:relative;width:100%;height:100dvh;max-height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 44%,#123d78 0%,#0a2855 42%,#04152f 76%,#011813 100%);padding-bottom:env(safe-area-inset-bottom,0px);box-sizing:border-box;touch-action:none}#aladin-cosmic-command-test .aladin-container,#aladin-cosmic-command-test .aladin-box{background:radial-gradient(ellipse at 50% 44%,#123d78 0%,#0a2855 42%,#04152f 76%,#011813 100%)!important}
#aladin-cosmic-command-test .aladin-logo-container,#aladin-cosmic-command-test .aladin-logo{display:none!important;visibility:hidden!important;opacity:0!important;pointer-events:none!important}
</style>

<!-- =======================================================================
     SECTION 007 — MODULE HOST LAYOUT
     ECO: GV200-001
     ======================================================================= -->
<style>
#gv-hamburger-host{position:absolute;left:50%;top:0;width:390px;height:100%;transform:translateX(-50%);z-index:9000;pointer-events:none}
#gv-coordinate-host{position:absolute;left:50%;top:12px;z-index:7210;width:290px;height:36px;transform:translateX(-145px);pointer-events:auto}
#gv-target-host{position:absolute;left:50%;top:12px;z-index:9101;width:36px;height:36px;transform:translateX(147px);pointer-events:auto}
#gv-navigation-host{position:absolute;left:50%;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:7300;display:flex;gap:5px;width:min(430px,calc(100vw - 20px));transform:translateX(-50%);pointer-events:auto}
#gv-center-reticle{position:absolute;left:50%;top:50%;z-index:7301;width:270px;height:270px;transform:translate(-50%,-50%);pointer-events:none;user-select:none;-webkit-user-select:none}
#gv-center-reticle img{display:block;width:32px;height:32px}
</style>
</div>
"""))

# ============================================================================
# SECTION 010 — BOOT CONFIGURATION
# ECO: GV200-001
# ============================================================================
# Launcher-safe configuration: injected into the single extracted JS block.

# ============================================================================
# SECTION 008 — JAVASCRIPT APPLICATION ENTRY
# ECO: GV200-001
# ============================================================================
display(Javascript(r"""
// BUILD 0374 — fix the CONST cell using a final, highest-priority rule: center the CONST title horizontally and center the constellation value horizontally and vertically in the remaining area from the title's bottom to the cell's bottom boundary. Preserve all dimensions, dividers, other cells, and BLY/MLY/KLY emission formatting.
(async()=>{
'use strict';
const VERSION='RC-V1.0.0.9';
const GV200001_BUILD='0397'
const GV_RUNTIME='0397';
const fresh=url=>`${url}${url.includes('?')?'&':'?'}v=GV200001-${GV200001_BUILD}-RELEASE-1.0.0.9-BUILD-${GV200001_BUILD}`;
const requestPortraitLock=()=>{try{const lock=screen?.orientation?.lock;if(typeof lock==='function')Promise.resolve(lock.call(screen.orientation,'portrait-primary')).catch(()=>{})}catch(_){}};
requestPortraitLock();
document.addEventListener('pointerdown',requestPortraitLock,{once:true,passive:true});
window.GV_BOOT_CONFIG=Object.freeze({
    viewerVersion:'RC-V1.0.0.9',
    aladinVersion:'3.9.5',
    aladinCssUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@c7f9ab5ec17fa42844a613acfb022a8a36fd6a6c/viewer/vendor/aladin-lite/3.9.5/aladin.css',
    aladinJsUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@c7f9ab5ec17fa42844a613acfb022a8a36fd6a6c/viewer/vendor/aladin-lite/3.9.5/aladin.js',
    hamburgerBaseUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@release/viewer/modules/hamburger-menu/gv-hamburger-menu-0013.js?v=GV200001-0013-RELEASE-0312',
    hamburgerUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@release/viewer/modules/hamburger-menu/gv-hamburger-menu-0013.js?v=GV200001-0013-RELEASE-0312',
    constellationOverlayUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@605ddd3be09ead4247f65fc57742729b23481b75/viewer/modules/constellation-overlay/gv-constellation-overlay-0034.js',
    constellationOverlayFallbackUrl:'https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/7d5f17d2e3ca0dbe2c026c18c56fc59085d0b628/viewer/modules/constellation-overlay/gv-constellation-overlay-0033.js',
    coordinateUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@d1727ed792761ee56b6e0b1ea8e470ebd2c04658/viewer/modules/coordinate-overlay/gv-coordinate-overlay-0008.js',
    targetUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@7dcd8a191372e112b07bb20d0518a739a7c05865/viewer/modules/target-simbad/gv-target-simbad-0007.js',
    galaxyRouteEngineUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@3f720a71de542f17979161dc7ea2a09b2e66ff88/viewer/modules/galaxy-route-engine/gv-galaxy-route-engine-002.js?v=GV-ROUTE-002-EXPORT-RETRY-4',
     galaxyRouteEngineFallbackUrl:'https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/3f720a71de542f17979161dc7ea2a09b2e66ff88/viewer/modules/galaxy-route-engine/gv-galaxy-route-engine-002.js',
    galaxyNavigatorUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@b8d23e6c215b350e49b7ffd8ca10c64f9a2a4e26/viewer/modules/galaxy-navigator/gv-galaxy-navigator-014.js',
    headsUpDisplayUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@acd66e473d4d3021b5f7915bb12898d863a489b8/viewer/modules/hud/gv-heads-up-display-0005.js',
    providerArtworkUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@ae9eb4d29f5b0d6190bc72da3bca70b04eea6d23/viewer/modules/provider-artwork/gv-provider-artwork-0005.js',
    providerArtworkFallbackUrl:'https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/ae9eb4d29f5b0d6190bc72da3bca70b04eea6d23/viewer/modules/provider-artwork/gv-provider-artwork-0005.js',
    travelPresentationUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@6289e7c6cc4d186a75d2464777ae27334ac01e6a/viewer/modules/random-galaxy/gv-random-travel-presentation-010.js',
    destinationPresentationUrl:'https://gear66me-ui.github.io/Galaxy_Viewer/viewer/modules/destination-presentation/gv-destination-presentation-0094.js?v=GV-BLD-0385-PAGES',
    fontsReadyUrl:'https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@f8dd73fcf3c97102decf7c30e7dbb52db40cb71e/viewer/modules/font-readiness/gv-fonts-ready-0001.js'
});


// ============================================================================
// SECTION 009 — SCRIPT LOADER
// ECO: GV200-001
// ============================================================================
// BLD 0356: register script events before insertion; deduplicate concurrent requests.
const gvScriptLoadPromises=new Map();
function loadScript(url){
    const requested=new URL(url,window.location.href).href;
    if(gvScriptLoadPromises.has(requested))return gvScriptLoadPromises.get(requested);
    const attempt=()=>new Promise((resolve,reject)=>{
        const existing=[...document.scripts].find(s=>new URL(s.src||'',window.location.href).href===requested);
        if(existing?.dataset.gvReady==='1')return resolve(existing);
        if(existing)existing.remove();
        const script=document.createElement('script');
        script.async=true;
        let settled=false;
        const finish=error=>{
            if(settled)return;
            settled=true;
            clearTimeout(timer);
            if(error){script.remove();reject(error)}
            else{script.dataset.gvReady='1';resolve(script)}
        };
        script.addEventListener('load',()=>finish(),{once:true});
        script.addEventListener('error',()=>finish(new Error(`SCRIPT LOAD FAILED: ${url}`)),{once:true});
        const timer=setTimeout(()=>finish(new Error(`SCRIPT LOAD TIMEOUT: ${url}`)),12000);
        script.src=requested;
        document.head.appendChild(script);
    });
    const promise=attempt().catch(error=>{
        console.warn('GV SCRIPT RETRY',url,error);
        return attempt();
    }).catch(error=>{
        gvScriptLoadPromises.delete(requested);
        throw error;
    });
    gvScriptLoadPromises.set(requested,promise);
    return promise;
}


// ============================================================================
// SECTION 011 — ALADIN CSS RESOURCE GATE
// ECO: GV200-001
// ============================================================================
const config=window.GV_BOOT_CONFIG;
if(!config?.fontsReadyUrl)throw new Error('BOOT CONFIG MISSING: fontsReadyUrl');
await loadScript(config.fontsReadyUrl);
if(window.GVFontsReady?.VERSION!=='0001')throw new Error('GV FONT READINESS SERVICE 0001 EXPORT MISSING');

// PROVIDER ARTWORK 0009 EMBEDDED FALLBACK: resilient constellation sources and preload cache.
(()=>{'use strict';
const VERSION='0009';
const ART='https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/release/viewer/artwork/';
const CDN_ART='https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@release/viewer/artwork/';
const PAGES_ART='https://gear66me-ui.github.io/Galaxy_Viewer/viewer/artwork/';
const PROVIDER_ARTWORK=Object.freeze({HUBBLE:'Hubble/Hubble.jpg',JWST:'JWST/JWST.jpeg',CHANDRA:'Chandra/Chandra.jpg',ESO:'ESO/ESO.jpg',NOIRLAB:'NoirLabs/NOIRLab.jpg',SPITZER:'Spitzer/Spitzer.jpg',EUCLID:'Euclid/Euclid.jpg',HERSCHEL:'Herschel/Herschel.jpg',GALEX:'GALEX/GALEX.jpg',NUSTAR:'NuSTAR/NuSTAR.jpg',NRAO:'NRAO/NRAO.jpg'});
const ALIASES=Object.freeze({'HUBBLE SPACE TELESCOPE':'HUBBLE','JAMES WEBB SPACE TELESCOPE':'JWST','CHANDRA X-RAY OBSERVATORY':'CHANDRA','NSF NOIRLAB':'NOIRLAB','SPITZER SPACE TELESCOPE':'SPITZER'});
function key(provider){const raw=String(provider??'').trim().toUpperCase();return ALIASES[raw]||raw}
function path(provider){const k=key(provider);return Object.prototype.hasOwnProperty.call(PROVIDER_ARTWORK,k)?PROVIDER_ARTWORK[k]:''}
function icon(provider){const p=path(provider);return p?CDN_ART+p:''}
function iconSources(provider){const p=path(provider);return p?[CDN_ART+p,ART+p,PAGES_ART+p]:[]}
const CONSTELLATION_ALIASES=Object.freeze({AND:'ANDROMEDA',ANT:'ANTLIA',APS:'APUS',AQR:'AQUARIUS',AQL:'AQUILA',ARA:'ARA',ARI:'ARIES',AUR:'AURIGA',BOO:'BOOTES',CAE:'CAELUM',CAM:'CAMELOPARDALIS',CNC:'CANCER',CVN:'CANES_VENATICI',CMA:'CANIS_MAJOR',CMI:'CANIS_MINOR',CAP:'CAPRICORNUS',CAR:'CARINA',CAS:'CASSIOPEIA',CEN:'CENTAURUS',CEP:'CEPHEUS',CET:'CETUS',CHA:'CHAMAELEON',CIR:'CIRCINUS',COL:'COLUMBA',COM:'COMA_BERENICES',CRA:'CORONA_AUSTRALIS',CRB:'CORONA_BOREALIS',CRV:'CORVUS',CRT:'CRATER',CRU:'CRUX',CYG:'CYGNUS',DEL:'DELPHINUS',DOR:'DORADO',DRA:'DRACO',EQU:'EQUULEUS',ERI:'ERIDANUS',FOR:'FORNAX',GEM:'GEMINI',GRU:'GRUS',HER:'HERCULES',HOR:'HOROLOGIUM',HYA:'HYDRA',HYI:'HYDRUS',IND:'INDUS',LAC:'LACERTA',LEO:'LEO',LMI:'LEO_MINOR',LEP:'LEPUS',LIB:'LIBRA',LUP:'LUPUS',LYN:'LYNX',LYR:'LYRA',MEN:'MENSA',MIC:'MICROSCOPIUM',MON:'MONOCEROS',MUS:'MUSCA',NOR:'NORMA',OCT:'OCTANS',OPH:'OPHIUCHUS',OPHICUS:'OPHIUCHUS',OPHIUCUS:'OPHIUCHUS',ORI:'ORION',PAV:'PAVO',PEG:'PEGASUS',PER:'PERSEUS',PHE:'PHOENIX',PIC:'PICTOR',PSC:'PISCES',PSA:'PISCIS_AUSTRINUS',PUP:'PUPPIS',PYX:'PYXIS',RET:'RETICULUM',SGE:'SAGITTA',SGR:'SAGITTARIUS',SCO:'SCORPIUS',SCL:'SCULPTOR',SCT:'SCUTUM',SER:'SERPENS',SEX:'SEXTANS',TAU:'TAURUS',TEL:'TELESCOPIUM',TRI:'TRIANGULUM',TRA:'TRIANGULUM_AUSTRALE',TUC:'TUCANA',UMA:'URSA_MAJOR',UMI:'URSA_MINOR',VEL:'VELA',VIR:'VIRGO',VOL:'VOLANS',VUL:'VULPECULA'});
function constellationSources(name){const raw=String(name??'').trim().toUpperCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^A-Z0-9]+/g,'_').replace(/^_+|_+$/g,'');if(!raw)return[];const k=CONSTELLATION_ALIASES[raw]||raw;const p='Constellations/'+encodeURIComponent(k)+'.SVG';return [...new Set([CDN_ART+p,ART+p,PAGES_ART+p])];}
const IMAGE_CACHE_LIMIT=36;const imageCache=new Map();function trimImageCache(){while(imageCache.size>IMAGE_CACHE_LIMIT)imageCache.delete(imageCache.keys().next().value)}
function loadSource(url){if(imageCache.has(url)){const cached=imageCache.get(url);imageCache.delete(url);imageCache.set(url,cached);return cached}const promise=new Promise((resolve,reject)=>{const probe=new Image();let settled=false;const timeout=setTimeout(()=>{if(settled)return;settled=true;if(imageCache.get(url)===promise)imageCache.delete(url);reject(new Error('GV ARTWORK LOAD TIMEOUT '+url))},900);probe.onload=()=>{if(settled)return;settled=true;clearTimeout(timeout);resolve(url)};probe.onerror=()=>{if(settled)return;settled=true;clearTimeout(timeout);if(imageCache.get(url)===promise)imageCache.delete(url);reject(new Error('GV ARTWORK LOAD FAILED '+url))};probe.src=url;if(probe.complete&&probe.naturalWidth>0){settled=true;clearTimeout(timeout);resolve(url)}});imageCache.set(url,promise);trimImageCache();return promise}
const imageRequestTokens=new WeakMap();function firstSuccessful(promises){return new Promise((resolve,reject)=>{let pending=promises.length;const errors=[];if(!pending){reject(new Error('GV ARTWORK HAS NO SOURCES'));return}promises.forEach(promise=>Promise.resolve(promise).then(resolve,error=>{errors.push(error);if(--pending===0)reject(new Error('GV ARTWORK SOURCES ALL FAILED: '+errors.map(e=>String(e?.message||e)).join(' | ')))}))})}
function loadImage(img,sources,onReady,onFail){
  const urls=[...new Set((sources||[]).filter(Boolean))];
  const token=(imageRequestTokens.get(img)||0)+1;
  imageRequestTokens.set(img,token);
  const active=()=>imageRequestTokens.get(img)===token;
  let index=0,finished=false,sourceTimer=0;
  img.onload=null;img.onerror=null;
  const clearSourceTimer=()=>{if(sourceTimer){clearTimeout(sourceTimer);sourceTimer=0}};
  const finish=url=>{if(!active()||finished)return;finished=true;clearSourceTimer();onReady?.(url)};
  const fail=()=>{
    if(!active()||finished)return;
    clearSourceTimer();
    if(index>=urls.length){finished=true;img.removeAttribute('src');console.error('GV ARTWORK ALL SOURCES FAILED',{alt:img.alt||'',sources:urls});onFail?.();return}
    const url=urls[index++];
    img.onload=()=>finish(url);
    img.onerror=()=>{if(!active()||finished)return;clearSourceTimer();console.warn('GV ARTWORK IMAGE REQUEST FAILED',{alt:img.alt||'',url,remaining:urls.length-index});fail()};
    // Advance even when Android WebView leaves an image request pending.
    sourceTimer=setTimeout(()=>{if(!active()||finished)return;console.warn('GV ARTWORK IMAGE REQUEST TIMEOUT',{alt:img.alt||'',url,remaining:urls.length-index});fail()},1100);
    img.src=url;
    if(img.complete&&img.naturalWidth>0)finish(url);
  };
  if(!urls.length){onFail?.();return}
  fail();
}
const CONSTELLATION_NAMES=Object.freeze([...new Set(Object.values(CONSTELLATION_ALIASES))]);const constellationPreloadJobs=new Map();function preloadConstellation(name){const urls=constellationSources(name);if(!urls.length)return Promise.reject(new Error('GV CONSTELLATION NAME MISSING: '+String(name??'')));const jobKey=urls[0];if(constellationPreloadJobs.has(jobKey))return constellationPreloadJobs.get(jobKey);const job=(async()=>{const errors=[];for(const url of urls){try{return await loadSource(url)}catch(error){errors.push(error)}}throw new Error('GV CONSTELLATION ALL SOURCES FAILED '+String(name)+': '+errors.map(e=>String(e?.message||e)).join(' | '))})();constellationPreloadJobs.set(jobKey,job);job.catch(()=>{if(constellationPreloadJobs.get(jobKey)===job)constellationPreloadJobs.delete(jobKey)});return job}function preloadConstellations(limit=88){const parsed=Number(limit);const count=Math.max(0,Math.min(88,Number.isFinite(parsed)?Math.floor(parsed):88));const names=CONSTELLATION_NAMES.slice(0,count);let cursor=0,loaded=0,failed=0;const worker=async()=>{while(cursor<names.length){const name=names[cursor++];try{await preloadConstellation(name);loaded++}catch(error){failed++;console.warn('GV CONSTELLATION PRELOAD FAILED',{name,error:String(error?.message||error)})}}};return Promise.all(Array.from({length:Math.min(4,names.length)},worker)).then(()=>Object.freeze({started:true,queued:names.length,loaded,failed}))}function preloadAllConstellations(){return preloadConstellations(88)}
globalThis.GVProviderArtwork=Object.freeze({VERSION,ART,CDN_ART,PAGES_ART,PROVIDER_ARTWORK,key,path,icon,iconSources,constellationSources,loadImage,preloadConstellation,preloadConstellations,preloadAllConstellations,constellationNames:CONSTELLATION_NAMES,cacheDiagnostics:()=>Object.freeze({entries:imageCache.size,limit:IMAGE_CACHE_LIMIT})});})();

// ============================================================================
// SECTION 012 — BOOT CONFIGURATION VALIDATION
// ECO: GV200-001
// ============================================================================
for(const key of [
    'viewerVersion','aladinVersion','aladinCssUrl','aladinJsUrl',
    'hamburgerBaseUrl','hamburgerUrl','coordinateUrl','targetUrl',
    'galaxyRouteEngineUrl','galaxyNavigatorUrl','headsUpDisplayUrl','providerArtworkUrl','travelPresentationUrl','destinationPresentationUrl','fontsReadyUrl'
]){
    if(!config?.[key])throw new Error(`BOOT CONFIG MISSING: ${key}`);
}


// ============================================================================
 // SECTION 012A — PARALLEL MODULE LOAD / RECOVERY
 // ECO: GV200-001
 // ============================================================================
 // Define this promise before the first await. The launch readiness gate waits
 // for this same binding later in boot; leaving it undefined aborts the entire
 // viewer before the initial destination can be shown.
 const gvModuleLoadPromise=Promise.all([
     loadScript(config.fontsReadyUrl),
     loadScript(config.hamburgerBaseUrl).then(()=>{
       if(window.GalaxyViewerHamburgerMenu?.version==='0013'&&typeof window.GalaxyViewerHamburgerMenu.init==='function')return;
       console.warn('HAMBURGER EXPORT MISSING AFTER CDN LOAD; RETRYING PINNED RELEASE SOURCE');
       const loaded=[...document.scripts].find(script=>script.src&&script.src.includes('/gv-hamburger-menu-0013.js'));
       if(loaded)loaded.remove();
       return loadScript('https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/release/viewer/modules/hamburger-menu/gv-hamburger-menu-0013.js').then(()=>{
         if(window.GalaxyViewerHamburgerMenu?.version!=='0013'||typeof window.GalaxyViewerHamburgerMenu.init!=='function')throw new Error('HAMBURGER 0013 EXPORT MISSING ON CDN AND RAW GITHUB');
       });
     }).catch(error=>{console.error('HAMBURGER MODULE LOAD FAILED ON BOTH SOURCES',error);throw error}),
     loadScript(config.constellationOverlayUrl)
       .catch(error=>{console.error('CONSTELLATION CDN LOAD FAILED; RETRYING RAW GITHUB',error);return loadScript(config.constellationOverlayFallbackUrl)})
       .catch(error=>{console.error('CONSTELLATION MODULE LOAD FAILED ON BOTH SOURCES',error)}),
     // Provider artwork is fully embedded above; do not make boot depend on remote script hosts.
     loadScript(config.coordinateUrl).catch(error=>{console.error('COORDINATE OVERLAY LOAD FAILED',error)}),
     loadScript(config.targetUrl).catch(error=>{console.error('TARGET SURVEY LOAD FAILED',error)}),
     loadScript(config.galaxyRouteEngineUrl).then(()=>{
        if(window.GalaxyRouteEngine?.VERSION==='0002')return;
        console.warn('ROUTE ENGINE EXPORT MISSING AFTER CDN LOAD; RETRYING PINNED GITHUB ORIGIN');
        const loaded=[...document.scripts].find(script=>script.src&&script.src.includes('/gv-galaxy-route-engine-002.js'));
        if(loaded)loaded.remove();
        return loadScript(config.galaxyRouteEngineFallbackUrl).then(()=>{
          if(window.GalaxyRouteEngine?.VERSION!=='0002')throw new Error('ROUTE ENGINE EXPORT MISSING ON CDN AND RAW GITHUB');
        });
      }).catch(error=>{console.error('ROUTE ENGINE LOAD FAILED ON BOTH SOURCES',error)}),
     loadScript(config.galaxyNavigatorUrl).catch(error=>{console.error('GALAXY NAVIGATOR LOAD FAILED',error)}),
     loadScript(config.headsUpDisplayUrl).catch(error=>{console.error('HEADS-UP DISPLAY LOAD FAILED',error)}),
     loadScript(config.travelPresentationUrl).catch(error=>{console.error('TRAVEL PRESENTATION LOAD FAILED',error)}),
     loadScript(config.destinationPresentationUrl).then(()=>{
        if(window.GalaxyDestinationPresentation?.VERSION==='0094'&&window.GalaxyDestinationPresentation?.BUILD==='0385'&&typeof window.GalaxyDestinationPresentation.mount==='function')return;
        throw new Error('DESTINATION PRESENTATION 0094 BUILD 0385 EXPORT MISSING AFTER PRIMARY LOAD');
      }).catch(async primaryError=>{
        console.error('DESTINATION PRESENTATION PRIMARY CDN FAILED; RETRYING INDEPENDENT EDGE HOSTS',primaryError);
        const urls=[
          'https://fastly.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@872b38994140dba40aabb09cd690a2b0689118f2/viewer/modules/destination-presentation/gv-destination-presentation-0094.js?v=GV-BLD-0385-FASTLY',
          'https://gcore.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@872b38994140dba40aabb09cd690a2b0689118f2/viewer/modules/destination-presentation/gv-destination-presentation-0094.js?v=GV-BLD-0385-GCORE',
          'https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/872b38994140dba40aabb09cd690a2b0689118f2/viewer/modules/destination-presentation/gv-destination-presentation-0094.js?v=GV-BLD-0385-RAW'
        ];
        let lastError=primaryError;
        for(const url of urls){
          try{
            await loadScript(url);
            if(window.GalaxyDestinationPresentation?.VERSION==='0094'&&window.GalaxyDestinationPresentation?.BUILD==='0385'&&typeof window.GalaxyDestinationPresentation.mount==='function')return;
            throw new Error('DESTINATION PRESENTATION 0094 BUILD 0385 EXPORT MISSING FROM '+url);
          }catch(error){
            lastError=error;
            console.error('DESTINATION PRESENTATION MIRROR FAILED; TRYING NEXT HOST',url,error);
          }
        }
        throw new Error('DESTINATION PRESENTATION FAILED ON PRIMARY CDN, FASTLY, GCORE, AND RAW GITHUB: '+String(lastError));
      })
 ]);

// ============================================================================
// SECTION 013 — ALADIN JAVASCRIPT LOAD
// ECO: GV200-001
// ============================================================================
await loadScript(config.aladinJsUrl);
const A=globalThis.A;
if(!A?.init)throw new Error('ALADIN CDS GLOBAL MISSING: A.init');
await A.init;


// ============================================================================
// SECTION 014 — ALADIN VIEWER INITIALIZATION
// ECO: GV200-001
// ============================================================================
const aladin=A.aladin('#aladin-cosmic-command-test',{
    backgroundColor:'rgb(5, 22, 52)',
    survey:'https://stpubdata.s3.us-east-1.amazonaws.com/mast/skybackgrounds/DSSColor',
    projection:'MOL',
    fov:360,
    showReticle:false,
    showZoomControl:false,
    showFullscreenControl:false,
    showLayersControl:false,
    showGotoControl:false,
    showCooGridControl:false,
    showSettingsControl:false,
    showSelectionModeControl:false,
    showColorPickerControl:false,
    showShareControl:false,
    showSimbadPointerControl:false,
    showProjectionControl:false,
    showStatusBar:false,
    showFrame:false,
    showFov:false,
    showCooLocation:false,
    showContextMenu:false,
    showCatalog:false,
    showCooGrid:false
});

// Aladin 3.9.5 dispatches background changes to the WASM renderer asynchronously.
// Re-apply after construction and after renderer startup so the first background
// request cannot be lost during WASM initialization.
const GV_SKY_BACKGROUND='rgb(5, 22, 52)';
const gvApplySkyBackground=()=>{
    try{aladin.setBackgroundColor(GV_SKY_BACKGROUND)}catch(error){
        console.warn('GV SKY BACKGROUND APPLY FAILED',error);
    }
};
requestAnimationFrame(gvApplySkyBackground);
setTimeout(gvApplySkyBackground,500);
setTimeout(gvApplySkyBackground,1500);

// Galaxy Viewer owns the sky interaction surface. Aladin Lite 3.9.5 starts an
// independent 800 ms one-finger long-touch timer whose callback calls
// contextMenu._show() directly, even when showContextMenu is false.
// Disable that presentation path without intercepting touchstart/touchmove,
// so normal pan, pinch-zoom and rotation remain under Aladin control.
if(aladin.contextMenu){
    try{aladin.contextMenu._hide?.()}catch(_){}
    aladin.contextMenu._show=()=>{};
}
const gvSkyRoot=document.getElementById('aladin-cosmic-command-test');
gvSkyRoot?.addEventListener('contextmenu',event=>{
    event.preventDefault();
    event.stopImmediatePropagation();
},{capture:true});


// ============================================================================
// SECTION 015 — HOME DEFINITION
// ECO: GV200-001
// ============================================================================


const HOME=Object.freeze({
    name:'EARTH — MILKY WAY',
    ra:266.41683,
    dec:-29.00781,
    fov:360,
    rotation:0
});

const gvSpaceAgeReady=window.GVFontsReady.ensure('navigator');
const gvNavigatorSpaceAgeReady=gvSpaceAgeReady;
const gvTravelSpaceAgeReady=window.GVFontsReady.ensure('travel');
const gvCoordinateSpaceAgeReady=window.GVFontsReady.ensure('coordinate');
const gvDestinationSpaceAgeReady=window.GVFontsReady.ensure('destination');

// Top observable-universe callout. Geometry is copied from Random Galaxy 0166.
async function installUniverseContext(){
    if(document.getElementById('gv-universe-context'))return;
    await gvSpaceAgeReady;
    const style=document.createElement('style');
    style.id='gv200001-universe-context-style';    style.textContent=`
#gv-universe-context{position:absolute;left:50%;top:auto;bottom:calc(50% + min(25vw,50dvh) + 32px);z-index:7095;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;width:min(240px,66vw);pointer-events:none;transition:opacity .2s ease;font-family:"GV Space Age",sans-serif}
#gv-universe-context .gv-universe-label{position:relative;overflow:hidden;padding:8px 10px 9px;border:1px solid rgba(124,203,255,.78);border-radius:6px;background:linear-gradient(145deg,rgba(8,27,58,.94),rgba(11,49,119,.88),rgba(41,109,189,.78)) padding-box,linear-gradient(135deg,#DDF8FF,#58BFFF,#296DBD) border-box;box-shadow:inset 0 2px 2px rgba(225,251,255,.82),inset 0 -3px 5px rgba(0,0,0,.52),inset 0 0 13px rgba(41,153,255,.34),0 0 3px #DDF8FF,0 0 9px rgba(50,190,255,.72),0 0 18px rgba(20,116,219,.35);color:#DDF8FF;text-align:center;text-transform:uppercase;text-shadow:0 0 6px rgba(88,191,255,.42);font:400 9px/1.35 "GV Space Age",sans-serif;letter-spacing:.65px}
#gv-universe-context .gv-universe-label::before{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(180deg,rgba(255,255,255,.34) 0%,rgba(118,225,255,.08) 25%,transparent 44%);pointer-events:none}\n#gv-universe-context .gv-universe-count{display:block;margin-top:2px;color:#7CCBFF;font-size:10px;letter-spacing:.8px}
#gv-universe-context .gv-universe-size{display:block;margin-top:2px;color:#7CCBFF;font-size:9px;letter-spacing:.8px}
#gv-universe-context .gv-universe-leader{position:relative;width:1px;height:18px;background:rgba(124,203,255,.86);box-shadow:0 0 7px rgba(88,191,255,.48)}
#gv-universe-context .gv-universe-leader::after{content:"";position:absolute;left:50%;bottom:-1px;width:0;height:0;transform:translateX(-50%);border-left:5px solid transparent;border-right:5px solid transparent;border-top:8px solid #7CCBFF;filter:drop-shadow(0 0 4px rgba(88,191,255,.68))}
`;
    document.head.appendChild(style);
    const universe=document.createElement('div');
    universe.id='gv-universe-context';
    universe.setAttribute('aria-live','polite');
    universe.innerHTML=
      '<div class="gv-universe-label">'+
        'THIS IS OUR MAP OF THE OBSERVABLE UNIVERSE'+
        '<span class="gv-universe-count">OVER 2 TRILLION GALAXIES</span>'+
        '<span class="gv-universe-size">93 BILLION LIGHT-YEARS ACROSS</span>'+
      '</div>'+
      '<div class="gv-universe-leader" aria-hidden="true"></div>';
    document.getElementById('aladin-cosmic-command-test').appendChild(universe);
}
gvSpaceAgeReady.then(()=>installUniverseContext()).catch(error=>console.error('GV SPACE AGE FONT LOAD FAILURE',error));

// ============================================================================
// SECTION 041 — COMPASS / CENTER RETICLE / NORTH ROTATION
// ECO: GV200-001
// ============================================================================
const RETICLE_URL='https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@d85d91201ea52aa6524a62394fc81b450b15ac23/viewer/artwork/compass/compass.png';

function createCenterReticle(root){
    const SIZE=270;
    const reticle=document.createElement('div');
    reticle.id='gv-center-reticle';
    reticle.setAttribute('aria-hidden','true');
    const compass=document.createElement('img');
    compass.id='gv-compass-reticle';
    compass.src=fresh(RETICLE_URL); compass.alt=''; compass.width=SIZE; compass.height=SIZE;
    Object.assign(compass.style,{position:'absolute',inset:'0',width:`${SIZE}px`,height:`${SIZE}px`,objectFit:'contain',opacity:'0.6',transform:'rotate(0deg)',transformOrigin:'50% 50%',pointerEvents:'none',willChange:'transform'});
    reticle.appendChild(compass);
    reticle.gvDirectional={northRotor:compass,lastNorthBearing:null};
    root.appendChild(reticle);
    return reticle;
}

let gvAuthoritativeRotation=HOME.rotation;
let gvReticleEnabled=true;
let gvReticleComputationAllowed=true;
let directionalReticleTimer=0;
let gvEarthBearingTimer=0;
function gvStartReticlePolling(){
    if(!gvReticleEnabled)return;
    if(!directionalReticleTimer)directionalReticleTimer=setInterval(()=>{if(gvReticleEnabled&&gvReticleComputationAllowed&&document.visibilityState==='visible')updateDirectionalReticle()},500);
    if(!gvEarthBearingTimer)gvEarthBearingTimer=setInterval(()=>{if(gvReticleEnabled&&gvReticleComputationAllowed&&document.visibilityState==='visible')gvUpdateEarthBearingPointer()},50);
}
function gvStopReticlePolling(){
    if(directionalReticleTimer){clearInterval(directionalReticleTimer);directionalReticleTimer=0}
    if(gvEarthBearingTimer){clearInterval(gvEarthBearingTimer);gvEarthBearingTimer=0}
}
function gvSetReticleEnabled(enabled){
    gvReticleEnabled=!!enabled;
    reticle.style.display=gvReticleEnabled?'block':'none';
    if(gvReticleEnabled){gvResyncEarthPointerFromAladin();updateDirectionalReticle();gvStartReticlePolling()}
    else{gvStopReticlePolling();const rotor=document.getElementById('gv-earth-bearing-rotor');if(rotor)rotor.style.display='none'}
}
function readCelestialNorthBearing(aladin,root){
    return ((-gvAuthoritativeRotation%360)+360)%360;
}

const compassRoot=document.getElementById('aladin-cosmic-command-test');
if(!compassRoot)throw new Error('GALAXY VIEWER ROOT MISSING');
const reticle=createCenterReticle(compassRoot);

function setNorthMarker(bearing){
    const state=reticle.gvDirectional;
    if(!state||!state.northRotor||!Number.isFinite(bearing))return;
    const northBearing=((bearing%360)+360)%360;
    state.lastNorthBearing=northBearing;
    state.northRotor.style.transform=`rotate(${northBearing}deg)`;
    state.northRotor.dataset.northBearing=northBearing.toFixed(3);
}

aladin.on('rotationChanged',rotation=>{
    const liveRotation=Number(rotation);
    if(!Number.isFinite(liveRotation))return;
    gvAuthoritativeRotation=liveRotation;
    if(gvReticleEnabled&&(!gvNavigationTravelActive||gvReticleComputationAllowed)){
        setNorthMarker(-liveRotation);
        if(!gvNavigationTravelActive)gvUpdateEarthBearingPointer();
    }
});

window.GV_NAV_BACKGROUND_SUSPENDED=false;
try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}
window.GV_NAV_HIPS_ZOOM_SUSPENDED=false;
window.GV_NAV_HIPS_ZOOM_RESUME_TIMER=0;
// BUILD 0263: native Android response-stream limiter controls actual HiPS tile bytes during travel.
// BUILD 0031: gate only HiPS tile traffic independently of app polling.
// Restrict the gate to standard HiPS tile paths; survey metadata and app APIs remain available.
// Native Android WebView owns HiPS network throttling. Never fake, queue, pause,
// cancel, or replace tile requests in JavaScript.
try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}
window.GV_NAV_HIPS_GATE_DIAGNOSTICS=()=>({native:true,throttling:'GVNative response-stream limiter'});
;
const updateDirectionalReticle=()=>{
    if(!gvReticleComputationAllowed||window.GV_NAV_BACKGROUND_SUSPENDED)return;
    const state=reticle.gvDirectional;
    if(!state)return;
    const northBearing=readCelestialNorthBearing(aladin,compassRoot);
    if(Number.isFinite(northBearing))setNorthMarker(northBearing);
    else if(Number.isFinite(state.lastNorthBearing))setNorthMarker(state.lastNorthBearing);
};

// BLD 0113: rotationChanged is primary; retain a 250 ms recovery poll only.
gvStartReticlePolling();
updateDirectionalReticle();

// ============================================================================
// SECTION 041B — EARTH BEARING POINTER / ARRIVAL DISTANCE
// ECO: GV200-028 BUILD 0001
// ============================================================================
const GV_EARTH_POINTER_URL='https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/release/viewer/artwork/compass/gv-earth-pointer-yellow-final-1080-crisp.png';
function gvInstallEarthBearingPointer(){
    if(document.getElementById('gv-earth-bearing-rotor'))return;
    const rotor=document.createElement('div');
    rotor.id='gv-earth-bearing-rotor';
    rotor.setAttribute('aria-hidden','true');
    Object.assign(rotor.style,{position:'absolute',inset:'0',width:'270px',height:'270px',pointerEvents:'none',transformOrigin:'50% 50%',willChange:'transform',zIndex:'10',overflow:'visible'});
    const pointer=document.createElement('img');
    pointer.id='gv-earth-bearing-pointer-image';
    pointer.src=fresh(GV_EARTH_POINTER_URL);
    pointer.alt='';
    pointer.width=270;
    pointer.height=270;
    Object.assign(pointer.style,{position:'absolute',inset:'0',width:'270px',height:'270px',objectFit:'contain',opacity:'1',filter:'none',imageRendering:'auto',pointerEvents:'none',userSelect:'none',WebkitUserDrag:'none',zIndex:'20'});
    rotor.appendChild(pointer);
    reticle.appendChild(rotor);
}
let gvEarthPointerActive=true;
let gvEarthPointerArrivalPresentationReady=false;
let gvStartupMollweideScreen=true;
let gvEarthPointerRa=HOME.ra,gvEarthPointerDec=HOME.dec;
let gvEarthLastValidBearing=null;
function gvSetEarthPointerPosition(ra,dec,activate=false){
    const r=Number(ra),d=Number(dec);
    if(Number.isFinite(r)&&Number.isFinite(d)){gvEarthPointerRa=r;gvEarthPointerDec=d}
    if(activate)gvEarthPointerActive=true;
}
function gvEarthScreenBearing(){
    try{
        if(!gvEarthPointerActive)return null;
        const ra=gvEarthPointerRa,dec=gvEarthPointerDec;
        if(!Number.isFinite(ra)||!Number.isFinite(dec))return gvEarthLastValidBearing;
        const rad=Math.PI/180,p1=dec*rad,p2=Number(HOME.dec)*rad,dl=(Number(HOME.ra)-ra)*rad;
        const celestialBearing=Math.atan2(Math.sin(dl)*Math.cos(p2),Math.cos(p1)*Math.sin(p2)-Math.sin(p1)*Math.cos(p2)*Math.cos(dl))*180/Math.PI;
        const screenBearing=((celestialBearing+readCelestialNorthBearing(aladin,compassRoot))%360+360)%360;
        if(Number.isFinite(screenBearing))gvEarthLastValidBearing=screenBearing;
        return gvEarthLastValidBearing;
    }catch(_){return gvEarthLastValidBearing}}
function gvEarthPointerFovVisible(){
    // BUILD 0109: Earth pointer and distance banner have no FOV visibility cutoff.
    // Keep this compatibility helper true whenever the sky view is initialized.
    return true;
}
function gvApplyEarthPointerFovVisibility(){
    const visible=gvEarthPointerActive&&gvEarthPointerFovVisible();
    const rotor=document.getElementById('gv-earth-bearing-rotor');
    if(rotor){rotor.style.display=visible?'block':'none';rotor.style.opacity=visible?'1':'0'}
    const banner=document.getElementById('gv-earth-distance-banner');
    if(banner){
        if(visible&&!gvNavigationTravelActive&&gvEarthDistanceLinearLabel){
            banner.innerHTML=`<span class="gv-earth-distance-icon" aria-hidden="true">🌎</span><span>≈ ${gvEarthDistanceLinearLabel.label}</span><span class="gv-earth-distance-tick" aria-hidden="true"></span>`;
            banner.classList.add('gv-visible');
        }else if(visible&&!gvNavigationTravelActive&&gvEarthDistanceTarget){
            const t=gvFormatEarthDistance(gvEarthDistanceTarget);
            banner.innerHTML=`<span class="gv-earth-distance-icon" aria-hidden="true">🌎</span><span>${t}</span><span class="gv-earth-distance-tick" aria-hidden="true"></span>`;
            banner.classList.add('gv-visible');
        }else banner.classList.remove('gv-visible');
    }
    return visible;
}
function gvUpdateEarthBearingPointer(){
    if(!gvReticleEnabled)return;
    if(!gvReticleComputationAllowed&&!gvNativePinchZoomActive&&!gvNavigationTravelActive)return;
    if(window.GV_NAV_BACKGROUND_SUSPENDED&&!gvNavigationTravelActive&&!gvNativePinchZoomActive)return;
    const rotor=document.getElementById('gv-earth-bearing-rotor');if(!rotor)return;
    try{
        const p=aladin.getRaDec?.(),ra=Number(Array.isArray(p)?p[0]:p?.ra),dec=Number(Array.isArray(p)?p[1]:p?.dec);
        if(Number.isFinite(ra)&&Number.isFinite(dec)){gvEarthPointerRa=ra;gvEarthPointerDec=dec}
        const liveRotation=Number(aladin.getRotation?.()??aladin.view?.rotation);
        if(Number.isFinite(liveRotation))gvAuthoritativeRotation=liveRotation;
    }catch(_){}
    const a=gvEarthScreenBearing();
    if(!gvApplyEarthPointerFovVisibility())return
    rotor.style.display='block';
    rotor.style.opacity='1';
    if(Number.isFinite(a))rotor.style.transform=`rotate(${a}deg)`;
}
gvInstallEarthBearingPointer();
// Earth-pointer polling is managed by gvStartReticlePolling/gvStopReticlePolling.
function gvResyncEarthPointerFromAladin(){
    if(!gvReticleEnabled)return;
    try{
        if(!document.getElementById('gv-earth-bearing-rotor'))gvInstallEarthBearingPointer();
        const p=aladin.getRaDec?.(),ra=Number(Array.isArray(p)?p[0]:p?.ra),dec=Number(Array.isArray(p)?p[1]:p?.dec);
        if(Number.isFinite(ra)&&Number.isFinite(dec))gvSetEarthPointerPosition(ra,dec,gvEarthPointerActive);
        const rotation=Number(aladin.getRotation?.()??aladin.view?.rotation);
        if(Number.isFinite(rotation)){gvAuthoritativeRotation=rotation;setNorthMarker(-rotation)}
        gvUpdateEarthBearingPointer();
    }catch(error){console.error('GV EARTH POINTER RESYNC FAILED',error)}
}
function gvRecoverViewerAfterNativeReturn(){
    const redraw=()=>{
        try{
            window.dispatchEvent(new Event('resize'));
            if(typeof aladin.resize==='function')aladin.resize();
            else if(typeof aladin.requestRedraw==='function')aladin.requestRedraw();
            else if(typeof aladin.redraw==='function')aladin.redraw();
        }catch(error){console.error('GV ALADIN RESUME REDRAW FAILED',error)}
    };
    requestAnimationFrame(()=>{
        try{
            redraw();
            gvResyncEarthPointerFromAladin();
            setTimeout(redraw,400);
        }catch(error){console.error('GV VIEWER RETURN RECOVERY FAILED',error)}
    });
}
// BUILD 0051 — Aladin WebGL context-loss guard.
// Android WebView can reclaim the GPU context during long sessions. Aladin Lite 3.9.5
// does not install its own webglcontextlost recovery, so a lost context can otherwise
// leave the HiPS canvas permanently black while the rest of the UI remains alive.
const GV_WEBGL_RECOVERY_WINDOW_MS=60000;
const GV_WEBGL_RECOVERY_DELAY_MS=900;
const gvWebglBoundCanvases=new WeakSet();
let gvWebglReloadTimer=0;
let gvWebglObserver=null;
window.GV_WEBGL_HEALTH=window.GV_WEBGL_HEALTH||{losses:0,restores:0,lastLoss:null,lastRestore:null,reloads:0,suppressedReloads:0};
function gvScheduleWebglHardRecovery(canvas){
    const now=Date.now();
    let previous=0;
    try{previous=Number(sessionStorage.getItem('gv-webgl-last-hard-recovery')||0)}catch(_){}
    if(previous>0&&now-previous<GV_WEBGL_RECOVERY_WINDOW_MS){
        window.GV_WEBGL_HEALTH.suppressedReloads++;
        console.error('GV WEBGL CONTEXT LOST AGAIN INSIDE RECOVERY WINDOW — RELOAD SUPPRESSED');
        return;
    }
    try{sessionStorage.setItem('gv-webgl-last-hard-recovery',String(now))}catch(_){}
    clearTimeout(gvWebglReloadTimer);
    gvWebglReloadTimer=setTimeout(()=>{
        window.GV_WEBGL_HEALTH.reloads++;
        console.warn('GV WEBGL HARD RECOVERY — RELOADING VIEWER');
        location.reload();
    },GV_WEBGL_RECOVERY_DELAY_MS);
}
function gvBindAladinWebglGuards(){
    const host=document.getElementById('aladin-cosmic-command-test');
    if(!host)return;
    for(const canvas of host.querySelectorAll('canvas')){
        if(gvWebglBoundCanvases.has(canvas))continue;
        gvWebglBoundCanvases.add(canvas);
        canvas.addEventListener('webglcontextlost',event=>{
            try{event.preventDefault()}catch(_){}
            window.GV_WEBGL_HEALTH.losses++;
            window.GV_WEBGL_HEALTH.lastLoss=new Date().toISOString();
            console.error('GV ALADIN WEBGL CONTEXT LOST',{losses:window.GV_WEBGL_HEALTH.losses,width:canvas.width,height:canvas.height});
            gvScheduleWebglHardRecovery(canvas);
        },false);
        canvas.addEventListener('webglcontextrestored',()=>{
            window.GV_WEBGL_HEALTH.restores++;
            window.GV_WEBGL_HEALTH.lastRestore=new Date().toISOString();
            console.warn('GV ALADIN WEBGL CONTEXT RESTORED',{restores:window.GV_WEBGL_HEALTH.restores});
            try{gvRecoverViewerAfterNativeReturn()}catch(_){}
        },false);
    }
}
(function gvInstallAladinWebglGuards(){
    const host=document.getElementById('aladin-cosmic-command-test');
    if(!host)return;
    gvBindAladinWebglGuards();
    gvWebglObserver=new MutationObserver(gvBindAladinWebglGuards);
    gvWebglObserver.observe(host,{childList:true,subtree:true});
})();

window.addEventListener('gv-native-viewer-resumed',gvRecoverViewerAfterNativeReturn);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')gvRecoverViewerAfterNativeReturn()});
window.addEventListener('focus',gvRecoverViewerAfterNativeReturn);
window.addEventListener('pageshow',gvRecoverViewerAfterNativeReturn);

function gvFormatEarthDistance(destination){
    // BUILD 0053 — sole distance source: AVM runtime catalog 0004 records[].distanceMly.
    const v=Number(destination?.distanceMly);
    if(!(v>0)||!Number.isFinite(v))throw new Error('AVM runtime distanceMly missing or invalid');
    if(v>=1000)return (v/1000).toFixed(2)+' BLY';
    if(v>=1)return v.toFixed(2)+' MLY';
    return (v*1000).toFixed(2)+' KLY';
}
function gvFormatEarthRedshift(destination){
    // Sole source: AVM runtime catalog 0004 records[].redshift, FLRW-derived upstream.
    const z=Number(destination?.redshift);
    if(!Number.isFinite(z)||z<0)throw new Error('AVM runtime redshift missing or invalid');
    return 'Z='+z.toFixed(6);
}
function gvInstallEarthDistanceBanner(){
    if(document.getElementById('gv-earth-distance-banner')&&document.getElementById('gv-live-physical-scale'))return;
    const style=document.createElement('style');style.textContent=`
#gv-earth-distance-banner{position:fixed;left:50%;top:0;z-index:7362;transform:translate(-50%,-50%);box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;gap:4px;width:max-content;max-width:calc(100vw - 24px);min-width:0;min-height:0;padding:3px 5px;border:1px solid #58BFFF;border-radius:5px;background:linear-gradient(145deg,rgba(4,20,48,.94),rgba(12,52,116,.94));box-shadow:0 0 5px rgba(88,191,255,.48);font:400 11px/1 "GV Space Age",sans-serif;letter-spacing:1px;white-space:nowrap;color:#FFD84A;text-align:center;text-shadow:0 0 3px rgba(255,216,74,.78);pointer-events:none;opacity:0;visibility:hidden;transition:opacity .12s linear}
#gv-earth-distance-banner .gv-earth-distance-icon{display:inline-block;font:11px/1 system-ui,sans-serif;letter-spacing:0;filter:drop-shadow(0 0 2px rgba(88,191,255,.55))}
#gv-earth-distance-banner.gv-visible{opacity:1;visibility:visible}
#gv-earth-distance-banner .gv-earth-distance-tick{display:inline-block;margin-left:7px;width:0;height:0;border-top:5px solid transparent;border-bottom:5px solid transparent;border-left:9px solid #FFD84A;filter:drop-shadow(0 0 4px rgba(255,216,74,.9));vertical-align:-1px}
#gv-live-physical-scale{position:fixed;left:50%;z-index:7362;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;justify-content:flex-end;pointer-events:none;opacity:0;visibility:hidden;transition:opacity .12s linear;font:400 11px/1 "GV Space Age",sans-serif;letter-spacing:1px;color:#FFD84A;text-align:center;text-shadow:0 0 3px rgba(255,216,74,.78);white-space:normal;width:min(50vw,60%);max-width:60%;overflow:hidden}
#gv-live-physical-scale.gv-visible{opacity:1;visibility:visible}
#gv-live-physical-scale .gv-live-scale-label{margin-bottom:4px}
#gv-live-physical-scale .gv-live-scale-line{position:relative;height:1px;background:#FFD84A;box-shadow:0 0 4px rgba(255,216,74,.9);min-width:4px}
#gv-live-physical-scale .gv-live-scale-line::before,#gv-live-physical-scale .gv-live-scale-line::after{content:"";position:absolute;top:50%;width:1px;height:9px;background:#FFD84A;box-shadow:0 0 4px rgba(255,216,74,.9);transform:translateY(-50%)}
#gv-live-physical-scale .gv-live-scale-line::before{left:0}
#gv-live-physical-scale .gv-live-scale-line::after{right:0}`;document.head.appendChild(style);
    const b=document.createElement('div');b.id='gv-earth-distance-banner';document.body.appendChild(b);
    const s=document.createElement('div');s.id='gv-live-physical-scale';s.innerHTML='<span class="gv-live-scale-label"></span><span class="gv-live-scale-line"></span>';document.body.appendChild(s);
}
let gvNavigationTravelActive=false;
let gvLiveScaleValueLy=null;
let gvEarthDistanceTarget=null;
let gvEarthDistanceTargetKey='';
const gvLiveScaleNominalPx=25*96/25.4;
function gvEarthDistanceIdentity(destination){
    return String(destination?.archiveId||destination?.id||destination?.imageUrl||destination?.designation||destination?.name||[destination?.ra,destination?.dec].join(',')).trim().toLowerCase();
}
function gvFormatLiveScale(ly){
 if(!(ly>0))return '';
 if(ly>=1e9)return `${(ly/1e9).toLocaleString('en-US',{maximumFractionDigits:2})} BLY`;
 if(ly>=1e6)return `${(ly/1e6).toLocaleString('en-US',{maximumFractionDigits:2})} MLY`;
 if(ly>=1e3)return `${(ly/1e3).toLocaleString('en-US',{maximumFractionDigits:2})} KLY`;
 return `${ly.toLocaleString('en-US',{maximumFractionDigits:2})} LY`;
}
function gvChooseLiveScaleValue(lyPerPx){
 const target=lyPerPx*gvLiveScaleNominalPx;if(!(target>0))return null;
 const e=Math.floor(Math.log10(target)),values=[];
 for(let n=e-2;n<=e+2;n++)for(const m of [1,2,5])values.push(m*Math.pow(10,n));
 values.sort((x,y)=>Math.abs(x/lyPerPx-gvLiveScaleNominalPx)-Math.abs(y/lyPerPx-gvLiveScaleNominalPx));
 return values[0]||null;
}
function gvUpdateLivePhysicalScale(){
 // BUILD 0109: AVM-anchored physical scale estimate. Use the selected image's
 // AVM FOVX and catalog distance as the calibration; do not extrapolate a
 // cosmological horizon/chord equation. Permit zoom-out only through 4x AVM FOVX.
 const s=document.getElementById('gv-live-physical-scale'),line=s?.querySelector('.gv-live-scale-line'),label=s?.querySelector('.gv-live-scale-label'),banner=document.getElementById('gv-earth-distance-banner');
 if(!s||!line||!label)return;
 if(gvZoomInteractionActive&&gvZoomControllerOwner==='manual'){s.classList.remove('gv-visible');return;}
 const hide=(reason,details={})=>{s.classList.remove('gv-visible');console.info('GV0109 AVM PHYSICAL RULER HIDDEN',{reason,...details})};
 if(gvStartupMollweideScreen||!gvEarthPointerActive||gvNavigationTravelActive){s.classList.remove('gv-visible');return;}
 const size=aladin.getSize?.(),width=Number(size?.[0]);
 const fov=aladin.getFov?.(),rawFovX=Number(Array.isArray(fov)?fov[0]:fov?.x??fov?.fovX);
 const avmFovX=Number(gvEarthDistanceRulerAvmFovXDegrees);
 const distanceMly=Number(gvEarthDistanceRulerReferenceMly);
 if(!(width>1)||!Number.isFinite(rawFovX)||!(rawFovX>0)){hide('invalid viewport or current horizontal FOV',{width,rawFovX});return;}
 if(!Number.isFinite(avmFovX)||!(avmFovX>0)||!Number.isFinite(distanceMly)||!(distanceMly>0)){hide('selected image has no valid AVM FOVX/distance calibration',{avmFovX,distanceMly});return;}
 const maximumFovDegrees=avmFovX*4;
 if(rawFovX>maximumFovDegrees){hide('current FOV exceeds 4x selected image AVM FOVX',{rawFovX,avmFovX,maximumFovDegrees});return;}
 // AVM angular image span at the catalog distance, using the AVM image FOVX.
 // Scale that measured image span by the ratio of current Aladin FOVX to AVM FOVX.
 const avmImageWidthLy=2*distanceMly*1e6*Math.tan(avmFovX*Math.PI/360);
 const screenWidthLy=avmImageWidthLy*(rawFovX/avmFovX);
 const lyPerPx=screenWidthLy/width;
 if(!(screenWidthLy>0)||!Number.isFinite(screenWidthLy)||!(lyPerPx>0)||!Number.isFinite(lyPerPx)){
  hide('AVM-calibrated physical scale invalid',{rawFovX,avmFovX,distanceMly,avmImageWidthLy,screenWidthLy});return;
 }
 const chosen=gvChooseLiveScaleValue(lyPerPx);
 if(!(chosen>0)||!Number.isFinite(chosen)){hide('no valid scale interval',{lyPerPx});return;}
 let barPx=chosen/lyPerPx,scaleValueLy=chosen;
 if(!Number.isFinite(barPx)||barPx<8||barPx>width*.9){barPx=width*.8;scaleValueLy=lyPerPx*barPx;}
 gvLiveScaleValueLy=scaleValueLy;
 line.style.width=`${barPx}px`;label.textContent=gvFormatLiveScale(scaleValueLy);
 if(banner?.classList.contains('gv-visible')){const br=banner.getBoundingClientRect();s.style.top=`${Math.max(8,br.top-s.offsetHeight-8)}px`;s.style.bottom='auto'}
 else{s.style.top='calc(100% - 110px)';s.style.bottom='auto'}
 s.classList.add('gv-visible');
 console.info('GV0109 AVM-CALIBRATED PHYSICAL RULER',{horizontalFovDegrees:rawFovX,avmFovXDegrees:avmFovX,maximumFovDegrees,avmDistanceMly:distanceMly,avmImageWidthLy,screenWidthLy,scaleValueLy,widthPx:barPx,calibration:'AVM image FOVX + AVM catalog distance; linear FOVX ratio within 4x cap'});
}
function gvHideEarthDistance(){document.getElementById('gv-earth-distance-banner')?.classList.remove('gv-visible');document.getElementById('gv-live-physical-scale')?.classList.remove('gv-visible');gvLiveScaleValueLy=null;gvEarthDistanceTarget=null;gvEarthDistanceTargetKey=''}
let gvEarthDistanceDisplayGeneration=0;
async function gvShowEarthDistance(destination,alreadyResolvedRuntimeRecord=false,allowDuringTravel=false){
    gvInstallEarthDistanceBanner();
    const b=document.getElementById('gv-earth-distance-banner');
    if(!b||(gvNavigationTravelActive&&!allowDuringTravel))return;
    if(gvStartupMollweideScreen||!gvEarthPointerActive||!gvEarthPointerArrivalPresentationReady){gvHideEarthDistance();return;}
    const generation=++gvEarthDistanceDisplayGeneration;
    try{
        // Resolve navigation destinations by exact image identity. Live-center matches are already exact records from this same runtime catalog; do not remap them by a possibly colliding archive ID.
        const record=alreadyResolvedRuntimeRecord?destination:await gvRuntimeAvmRecord(destination);
        const distanceMly=Number(record?.distanceMly),redshift=Number(record?.redshift);
        if(!(distanceMly>0)||!Number.isFinite(distanceMly))throw new Error('AVM runtime distanceMly missing or invalid');
        // BUILD 0102: Earth distance requires distanceMly, not redshift. Many valid
        // runtime catalog objects have no redshift; rejecting them froze the previous banner.
        // Preserve the source redshift when valid, but never gate distance display on it.
        if(generation!==gvEarthDistanceDisplayGeneration||(gvNavigationTravelActive&&!allowDuringTravel))return;
        const runtimeDestination={...record,distanceMly,redshift:Number.isFinite(redshift)&&redshift>=0?redshift:record?.redshift};
        // Capture the arrival distance once. Subsequent live-center catalog matches cannot change ruler calibration.
        if(!allowDuringTravel&&gvEarthDistanceArrivalDestination&&(gvEarthDistanceRulerReferenceMly===null||gvEarthDistanceRulerReferenceMly===undefined||!Number.isFinite(Number(gvEarthDistanceRulerReferenceMly)))){
            gvEarthDistanceRulerReferenceMly=distanceMly;
            const avmFov=Number(record?.fovXDegrees??record?.avmHorizontalFovDegrees??record?.fovDegrees);
            gvEarthDistanceRulerAvmFovXDegrees=Number.isFinite(avmFov)&&avmFov>0?avmFov:null;
            console.info('GV0095 FIXED ARRIVAL AVM RULER CALIBRATION',{distanceMly,avmFovXDegrees:gvEarthDistanceRulerAvmFovXDegrees});
        }
        const text=gvFormatEarthDistance(runtimeDestination);
        const key=gvEarthDistanceIdentity(runtimeDestination);
        const previousText=gvEarthDistanceTarget
            ?gvFormatEarthDistance(gvEarthDistanceTarget)
            :'';
        const selectionChanged=key!==gvEarthDistanceTargetKey||text!==previousText;
        gvEarthDistanceTarget=runtimeDestination;
        gvEarthDistanceTargetKey=key;
        if(selectionChanged||!b.querySelector('.gv-earth-distance-icon')){
            b.innerHTML=`<span class="gv-earth-distance-icon" aria-hidden="true">🌎</span><span>${text}</span><span class="gv-earth-distance-tick" aria-hidden="true"></span>`;
            gvLiveScaleValueLy=null;
            console.info('GV0009 AVM RUNTIME DISTANCE UPDATED',{key,distanceMly,redshift,display:text,source:'gv-avm-runtime-catalog-0006.json'});
        }
        const card=document.querySelector('.gvdp-card');
        const place=()=>{const r=card?.getBoundingClientRect();if(r&&r.width>0&&r.height>0){b.style.top=`${r.top}px`;b.style.bottom='auto'}else{b.style.top='calc(100% - 130px)';b.style.bottom='auto'}gvUpdateLivePhysicalScale()};
        place();
        gvApplyEarthPointerFovVisibility();
    }catch(error){
        if(generation!==gvEarthDistanceDisplayGeneration)return;
        b.classList.remove('gv-visible');
        gvEarthDistanceTarget=null;gvEarthDistanceTargetKey='';gvLiveScaleValueLy=null;
        console.error('GV AVM RUNTIME DISTANCE/REDSHIFT DISPLAY FAILED — NO FALLBACK',error);
    }
}
gvInstallEarthDistanceBanner();
// BUILD 0036 STUTTER FIX: skip repeated ruler layout/scale work while manual zoom input is driving setFov.
// The zoom release path schedules one final distance/scale sync.
// BLD 0113: event-driven updates remain primary; 250 ms is a recovery cadence, not a render loop.
setInterval(()=>{if(document.visibilityState==='visible'&&!gvZoomInteractionActive&&!gvNavigationTravelActive)gvUpdateLivePhysicalScale()},250);

// BUILD 0130 — resolve the galaxy nearest Aladin's live center coordinate.
// Distance comes from that galaxy's catalog record; the physical ruler then
// recomputes from its distance and Aladin's current FOV. Never mutate activeDestination.
let gvZoomInteractionActive=false;
let gvZoomSyncTimer=0;
function gvScheduleEarthDistanceAfterZoom(){
    if(gvZoomSyncTimer)clearTimeout(gvZoomSyncTimer);
    gvZoomSyncTimer=setTimeout(()=>{gvZoomSyncTimer=0;gvSyncEarthDistanceToCenter();gvUpdateLivePhysicalScale()},140);
}
let gvEarthDistanceTouchGestureActive=false;
let gvEarthDistanceTouchSyncTimer=0;
let gvEarthDistanceSyncBusy=false;
let gvEarthDistanceSyncGeneration=0;
let gvEarthDistanceSyncPending=false;
let gvEarthDistanceSyncPendingTravel=false;
let gvEarthDistanceSyncLastError='';
let gvEarthDistanceLastTravelSyncAt=0;
const GV_EARTH_DISTANCE_TRAVEL_SYNC_INTERVAL_MS=100;
let gvEarthDistanceLastTouchSyncAt=0;
const GV_EARTH_DISTANCE_TOUCH_SYNC_INTERVAL_MS=33;
// Preserve the catalog-authoritative arrival distance until the user actually changes the sky view.
let gvEarthDistanceArrivalDestination=null;
// Fixed physical-scale reference and selected image AVM FOV captured once per navigation arrival.
// Live-center catalog matches never overwrite either calibration input.
let gvEarthDistanceRulerReferenceMly=null;
let gvEarthDistanceRulerAvmFovXDegrees=null;
let gvEarthDistanceUserAdjustedView=false;
let gvEarthDistanceLastObservedCenter=null;
let gvEarthDistanceInteractionListenersInstalled=false;
// BUILD 0109: use the selected galaxy's AVM distance as a fixed anchor.
// Progress is the fraction of the great-circle arc from that galaxy toward HOME.
// Within one degree of the galaxy, retain the exact AVM distance; then interpolate
// linearly to zero at HOME. This is a navigation estimate, not a physical distance.
function gvGreatCircleDegrees(ra1,dec1,ra2,dec2){
    const rad=Math.PI/180,a=Number(ra1)*rad,d=Number(dec1)*rad,b=Number(ra2)*rad,e=Number(dec2)*rad;
    if(![a,d,b,e].every(Number.isFinite))return null;
    const sd=Math.sin((e-d)/2),sr=Math.sin((b-a)/2);
    const h=Math.max(0,Math.min(1,sd*sd+Math.cos(d)*Math.cos(e)*sr*sr));
    return 2*Math.asin(Math.sqrt(h))/rad;
}
function gvLinearEarthDistanceEstimate(ra,dec){
    const anchor=gvEarthDistanceArrivalDestination;
    const baseMly=Number(anchor?.distanceMly),baseRa=Number(anchor?.ra),baseDec=Number(anchor?.dec);
    if(!(baseMly>0)||![baseRa,baseDec].every(Number.isFinite))return null;
    const totalDegrees=gvGreatCircleDegrees(baseRa,baseDec,HOME.ra,HOME.dec);
    const movedDegrees=gvGreatCircleDegrees(baseRa,baseDec,ra,dec);
    if(!Number.isFinite(totalDegrees)||!Number.isFinite(movedDegrees)||totalDegrees<=1)return null;
    const progress=Math.max(0,Math.min(1,movedDegrees/totalDegrees));
    const distanceMly=baseMly*(1-progress);
    const label=distanceMly<=0?'0.00 MLY':gvFormatEarthDistance({distanceMly});
    return {distanceMly,progress,movedDegrees,totalDegrees,label,anchorName:String(anchor?.name||anchor?.objectName||'selected galaxy')};
}
let gvEarthDistanceLinearLabel=null;
function gvSyncEarthDistanceToCenter(allowDuringTravel=false){
    const banner=document.getElementById('gv-earth-distance-banner');
    if(!banner||gvStartupMollweideScreen||!gvEarthPointerActive)return;
    if(gvNavigationTravelActive&&!allowDuringTravel)return;
    try{
        const center=typeof aladin.getRaDec==='function'?aladin.getRaDec():null;
        const ra=Number(Array.isArray(center)?center[0]:(center?.ra??center?.[0]));
        const dec=Number(Array.isArray(center)?center[1]:(center?.dec??center?.[1]));
        if(!Number.isFinite(ra)||!Number.isFinite(dec))return;
        const result=gvLinearEarthDistanceEstimate(ra,dec);
        if(!result){
            if(gvEarthDistanceArrivalDestination?.distanceMly>0){
                gvEarthDistanceLinearLabel=null;
                const text=gvFormatEarthDistance(gvEarthDistanceArrivalDestination);
                banner.innerHTML='<span class="gv-earth-distance-icon" aria-hidden="true">🌎</span><span>'+text+'</span><span class="gv-earth-distance-tick" aria-hidden="true"></span>';
                gvEarthDistanceTarget=gvEarthDistanceArrivalDestination;
                gvEarthDistanceTargetKey=gvEarthDistanceIdentity(gvEarthDistanceArrivalDestination);
                gvApplyEarthPointerFovVisibility();
            }
            return;
        }
        gvEarthDistanceLinearLabel=result;
        const text=result.label;
        const key='linear-earth:'+String(gvEarthDistanceArrivalDestination?.archiveId||gvEarthDistanceArrivalDestination?.id||'anchor')+':'+ra.toFixed(7)+':'+dec.toFixed(7);
        gvEarthDistanceTarget={...gvEarthDistanceArrivalDestination,distanceMly:result.distanceMly};
        gvEarthDistanceTargetKey=key;
        banner.innerHTML='<span class="gv-earth-distance-icon" aria-hidden="true">🌎</span><span>≈ '+text+'</span><span class="gv-earth-distance-tick" aria-hidden="true"></span>';
        gvApplyEarthPointerFovVisibility();
        console.debug('GV0109 LINEAR AVM-ANCHORED EARTH DISTANCE UPDATED',{ra,dec,anchorRa:gvEarthDistanceArrivalDestination.ra,anchorDec:gvEarthDistanceArrivalDestination.dec,avmDistanceMly:gvEarthDistanceArrivalDestination.distanceMly,progress:result.progress,movedDegrees:result.movedDegrees,totalDegrees:result.totalDegrees,estimatedDistanceMly:result.distanceMly,display:text});
    }catch(error){console.warn('GV0109 LINEAR EARTH DISTANCE UPDATE FAILED',error)}
}
// The Earth-distance banner follows the nearest catalog target in Aladin's live center/FOV.
// Zoom and pan refresh the target match and physical ruler independently.
function gvInstallEarthDistanceInteractionListeners(){
    if(gvEarthDistanceInteractionListenersInstalled)return;
    const host=document.getElementById('aladin-cosmic-command-test');
    if(!host)return;
    gvEarthDistanceInteractionListenersInstalled=true;
    const isHdViewport=event=>!!event?.target?.closest?.('.gvdp-viewport');
    const userChangedView=event=>{
        if(gvNavigationTravelActive||isHdViewport(event))return;
        const type=String(event?.type||'');
        if(type==='touchstart'){
            gvEarthDistanceUserAdjustedView=true;
            gvEarthDistanceTouchGestureActive=true;
            if(gvEarthDistanceTouchSyncTimer){clearTimeout(gvEarthDistanceTouchSyncTimer);gvEarthDistanceTouchSyncTimer=0;}
            return;
        }
        if(type==='touchmove'){
            gvEarthDistanceUserAdjustedView=true;
            gvEarthDistanceTouchGestureActive=true;
            // Refresh during the pan, not only after touchend. Coalesce rapid touch events
            // at 100 ms; an in-flight catalog lookup records a pending latest-center refresh.
            const now=performance.now();
            if(now-gvEarthDistanceLastTouchSyncAt>=GV_EARTH_DISTANCE_TOUCH_SYNC_INTERVAL_MS){
                gvEarthDistanceLastTouchSyncAt=now;
                gvSyncEarthDistanceToCenter();
                gvUpdateLivePhysicalScale();
            }
            return;
        }
        if(type==='touchend'||type==='touchcancel'){
            if(event?.touches?.length)return;
            gvEarthDistanceTouchGestureActive=false;
            if(gvEarthDistanceTouchSyncTimer)clearTimeout(gvEarthDistanceTouchSyncTimer);
            gvEarthDistanceTouchSyncTimer=setTimeout(()=>{
                gvEarthDistanceTouchSyncTimer=0;
                if(!gvNavigationTravelActive){
                    gvSyncEarthDistanceToCenter();
                    gvUpdateLivePhysicalScale();
                }
            },220);
            return;
        }
        const pointerGesture=type==='pointermove'&&Number(event?.buttons)>0;
        if(!pointerGesture&&type!=='wheel')return;
        gvEarthDistanceUserAdjustedView=true;
        gvSyncEarthDistanceToCenter();
        gvUpdateLivePhysicalScale();
    };
    // Capture at the sky root so canvas handlers cannot swallow gesture updates.
    // Touchmove is explicit for Android WebViews that do not deliver useful pointer moves.
    // HD gestures remain excluded and use their own independent transform/scale equation.
    const capturePassive={capture:true,passive:true};
    host.addEventListener('pointerdown',userChangedView,capturePassive);
    host.addEventListener('pointermove',userChangedView,capturePassive);
    host.addEventListener('pointerup',userChangedView,capturePassive);
    host.addEventListener('touchstart',userChangedView,capturePassive);
    host.addEventListener('touchmove',userChangedView,capturePassive);
    host.addEventListener('touchend',userChangedView,capturePassive);
    host.addEventListener('wheel',userChangedView,capturePassive);
}
// Update immediately on Aladin sky position/zoom events and poll every 100 ms.
// HD pan/pinch is intentionally isolated in the destination module.
try{aladin.on('positionChanged',()=>{if(gvZoomInteractionActive||gvNavigationTravelActive)return;gvSyncEarthDistanceToCenter()})}catch(error){console.warn('GV0005 EARTH POSITION EVENT REGISTRATION FAILED',error)}
try{aladin.on('zoomChanged',()=>{if(gvZoomInteractionActive||gvNavigationTravelActive)return;gvSyncEarthDistanceToCenter();gvUpdateLivePhysicalScale()})}catch(error){console.warn('GV0005 EARTH ZOOM EVENT REGISTRATION FAILED',error)}
// BLD 0113: event/gesture handlers are primary. Keep only a 250 ms recovery poll for missed Aladin events.
gvInstallEarthDistanceInteractionListeners();
setInterval(()=>{if(document.visibilityState==='visible'&&!gvZoomInteractionActive&&!gvNavigationTravelActive)gvSyncEarthDistanceToCenter()},250);

// ============================================================================
// SECTION 042 — HOME EARTH POINTER / WE ARE HERE
// ECO: GV200-001
// ============================================================================
function installHomeEarthPointer(){
    if(document.getElementById('gv-we-are-here'))return;
    const style=document.createElement('style');
    style.id='gv200001-home-earth-style';
    style.textContent=`
#gv-we-are-here{position:absolute;inset:0;z-index:7090;pointer-events:none;transition:opacity .2s ease;font-family:"GV Space Age",sans-serif}
#gv-we-are-here .gv-home-leader{position:absolute;left:50%;top:calc(50% + 18px);bottom:auto;height:calc(25% - 18px);width:1px;min-height:36px;transform:translateX(-50%);background:rgba(124,203,255,.88);box-shadow:0 0 8px rgba(88,191,255,.58)}
#gv-we-are-here .gv-home-leader::before{content:"";position:absolute;left:50%;top:-8px;transform:translateX(-50%);width:0;height:0;border-left:5px solid transparent;border-right:5px solid transparent;border-bottom:8px solid #7CCBFF;filter:drop-shadow(0 0 4px rgba(88,191,255,.75))}
#gv-we-are-here .gv-home-label{position:absolute;overflow:hidden;left:50%;top:75%;transform:translateX(-50%);width:min(260px,78vw);padding:6px 9px 7px;border:1px solid rgba(124,203,255,.88);border-radius:6px;background:linear-gradient(145deg,rgba(8,27,58,.94),rgba(11,49,119,.88),rgba(41,109,189,.78));color:#EAF8FF;text-align:center;text-transform:uppercase;text-shadow:0 0 8px rgba(88,191,255,.58);box-shadow:inset 0 2px 2px rgba(225,251,255,.82),inset 0 -3px 5px rgba(0,0,0,.52),inset 0 0 13px rgba(41,153,255,.34),0 0 3px #DDF8FF,0 0 9px rgba(50,190,255,.72),0 0 18px rgba(20,116,219,.35)}
#gv-we-are-here .gv-home-label::before{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(180deg,rgba(255,255,255,.34) 0%,rgba(118,225,255,.08) 25%,transparent 44%);pointer-events:none}\n#gv-we-are-here .gv-home-origin{display:flex;align-items:center;justify-content:center;gap:8px;color:#7CCBFF;font:400 15px/1.2 "GV Space Age",sans-serif;letter-spacing:1.25px}
#gv-we-are-here .gv-earth-icon{position:relative;isolation:isolate;display:inline-flex;align-items:center;justify-content:center;font:22px/1 system-ui,sans-serif;filter:drop-shadow(0 0 2px rgba(87,255,147,.34))}
#gv-we-are-here .gv-earth-icon::before{content:"";position:absolute;left:50%;top:50%;width:31px;height:31px;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(87,255,147,.27) 0%,rgba(77,255,143,.13) 46%,rgba(77,255,143,0) 76%);filter:blur(3px);z-index:-1}
#gv-we-are-here .gv-home-sub{margin-top:4px;color:#CDEEFF;font:400 10px/1.3 "GV Space Age",sans-serif;letter-spacing:1px}
#gv-we-are-here .gv-home-hint{margin-top:5px;color:#A6DFFF;font:400 9px/1.3 "GV Space Age",sans-serif;letter-spacing:.8px}
#gv-we-are-here.gv-hidden{opacity:0;visibility:hidden}
`;
    document.head.appendChild(style);
    const home=document.createElement('div');
    home.id='gv-we-are-here';
    home.setAttribute('aria-live','polite');
    home.innerHTML=
      '<div class="gv-home-leader" aria-hidden="true"></div>'+
      '<div class="gv-home-label">'+
        '<div class="gv-home-origin">'+
          '<span class="gv-earth-icon" aria-hidden="true">🌎</span>'+
          '<strong>WE ARE HERE</strong>'+
        '</div>'+
        '<div class="gv-home-sub">EARTH — MILKY WAY</div>'+
        '<div class="gv-home-hint">TAP START TO BEGIN</div>'+
      '</div>';
    document.getElementById('aladin-cosmic-command-test').appendChild(home);
}
gvSpaceAgeReady.then(()=>installHomeEarthPointer()).catch(error=>console.error('GV HOME EARTH POINTER FAILURE',error));




// ============================================================================
// SECTION 016 — INITIAL CAMERA STATE
// ECO: GV200-001
// ============================================================================
if(typeof aladin.setFrame==='function')aladin.setFrame('ICRSd');
if(typeof aladin.setRotation==='function')aladin.setRotation(HOME.rotation);
if(typeof aladin.gotoRaDec==='function')aladin.gotoRaDec(HOME.ra,HOME.dec);
if(typeof aladin.setFov==='function')aladin.setFov(HOME.fov);


// ============================================================================
// SECTION 017 — ALADIN PUBLIC REFERENCE
// ECO: GV200-001
// ============================================================================
window.aladin_cosmic_command_test=aladin;
const gvCosmicReveal=(()=>{
    let prepared=false,fired=false,veil=null,ctx=null,order=null,cols=0,count=0,cell=5;
    const prepare=()=>{
        if(prepared)return true;
        prepared=true;
        veil=document.createElement('canvas');
        veil.id='gv-cosmic-reveal';
        Object.assign(veil.style,{position:'fixed',inset:'0',width:'100vw',height:'100vh',zIndex:'98000',pointerEvents:'none',background:'#000'});
        document.body.appendChild(veil);
        const dpr=window.devicePixelRatio||1,w=Math.max(1,Math.round(innerWidth*dpr)),h=Math.max(1,Math.round(innerHeight*dpr));
        veil.width=w;veil.height=h;ctx=veil.getContext('2d',{alpha:true});
        if(!ctx){veil.remove();veil=null;return false}
        ctx.fillStyle='#000';ctx.fillRect(0,0,w,h);
        veil.style.background='transparent';
        cols=Math.ceil(w/cell);const rows=Math.ceil(h/cell);count=cols*rows;order=new Uint32Array(count);
        for(let i=0;i<count;i++)order[i]=i;
        for(let i=count-1;i>0;i--){const j=(Math.random()*(i+1))|0,t=order[i];order[i]=order[j];order[j]=t}        return true;
    };
    const start=()=>{
        if(fired)return;
        fired=true;
        if(!prepared&&!prepare())return;
        if(!veil||!ctx)return;
        let cursor=0,startTime=0;
        const frame=now=>{
            if(!startTime)startTime=now;
            const elapsed=Math.min(2000,now-startTime),target=Math.floor(count*(elapsed/2000));
            for(;cursor<target;cursor++){const n=order[cursor],x=(n%cols)*cell,y=Math.floor(n/cols)*cell;ctx.clearRect(x,y,cell,cell)}
            if(elapsed<2000)requestAnimationFrame(frame);else veil.remove();
        };
        requestAnimationFrame(frame);
        setTimeout(()=>veil?.remove(),2400);
    };
    return {prepare,start};
})();

// ============================================================================
// SECTION 018 — GALAXY VIEWER MODULE LOAD
// ECO: GV200-001
// ============================================================================
// BLD 0121: all immutable module URLs are commit-pinned, so do not append
// cache-busting query strings. Start the complete module set in parallel so a
// cold CDN fetch for one module cannot serialize the entire boot sequence.
await gvModuleLoadPromise;
if(window.GVProviderArtwork?.VERSION!=='0009')throw new Error('PROVIDER ARTWORK 0009 EXPORT MISSING');
// Warm all 88 constellation icons off the critical startup path so the selected icon is already cached before Random Galaxy travel.
Promise.resolve(window.GVProviderArtwork?.preloadConstellations?.(88)).then(result=>console.info('GV CONSTELLATION PRELOAD',result||'fallback unavailable')).catch(error=>console.warn('GV CONSTELLATION PRELOAD FAILED',error));


// ============================================================================
// SECTION 019 — REQUIRED MODULE EXPORT VALIDATION
// ECO: GV200-001
// ============================================================================
if(window.GalaxyViewerHamburgerMenu?.version!=='0013')throw new Error('HAMBURGER 0013 EXPORT MISSING');
if(window.GalaxyViewerConstellationOverlay?.VERSION!=='0034'||typeof window.GalaxyViewerConstellationOverlay.mount!=='function')throw new Error('CONSTELLATION OVERLAY 0034 EXPORT MISSING');
if(!window.GalaxyCoordinateOverlay||window.GalaxyCoordinateOverlay.VERSION!=='0008'||typeof window.GalaxyCoordinateOverlay.mount!=='function')throw new Error('COORDINATE OVERLAY 0008 EXPORT MISSING');
if(window.GalaxyViewerTargetSimbad?.version!=='0007')throw new Error('TARGET SURVEY 0007 EXPORT MISSING');
/* GV014: diagnostics intentionally not loaded. */
if(window.GalaxyRouteEngine?.VERSION!=='0002')throw new Error('GALAXY ROUTE ENGINE 002 EXPORT MISSING');
if(window.GalaxyNavigator?.VERSION!=='014'||typeof window.GalaxyNavigator.mount!=='function')throw new Error('GALAXY NAVIGATOR 014 EXPORT MISSING');

/* GV IAU CONSTELLATION REGION POLYGONS — BUILD 0042
 * Bundle pinned, closed IAU constellation polygon GeoJSON in the viewer: no runtime fetch/CORS dependency.
 * GeoJSON coordinates are sky longitude/latitude in degrees, longitude [-180,180].
 * Convert longitude to Aladin RA [0,360) only; do not apply a second precession.
 */
(function gvLoadIauConstellationRegions(){
  const GV_IAU_BOUNDARY_COLOR='#C8E4FF';
  const GV_IAU_BOUNDARY_WIDTH=0.4;
  const GV_IAU_BOUNDARY_OPACITY=0.88;
  const data=JSON.parse("{\"type\":\"FeatureCollection\",\"features\":[{\"type\":\"Feature\",\"id\":\"And\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-15.5347,35.1682],[-15.6571,53.168],[-8.5471,53.187],[-8.5343,50.687],[-4.7294,50.6929],[-4.7239,48.6929],[4.1464,48.6949],[4.1433,46.6949],[14.7761,46.6758],[14.7889,48.6757],[18.5884,48.6633],[18.6059,50.6632],[22.4079,50.6479],[26.9685,50.6257],[26.9314,47.6258],[32.6215,47.5928],[32.6738,51.0926],[39.8855,51.0424],[39.6793,37.2932],[31.8711,37.3471],[31.8543,35.5971],[22.9108,35.6453],[22.8974,33.6454],[12.4431,33.6819],[12.4135,24.4319],[14.4241,24.4266],[14.4148,21.6766],[3.7399,21.6952],[3.7406,22.6952],[2.61,22.6958],[2.6128,28.6958],[1.6062,28.696],[1.607,32.0294],[-2.1713,32.0285],[-2.1719,32.7785],[-5.9508,32.7746],[-5.9558,35.1913],[-15.5347,35.1682]]]}},{\"type\":\"Feature\",\"id\":\"Ant\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[141.9043,-24.5425],[141.7716,-37.292],[141.7341,-40.2919],[166.4565,-40.4246],[166.4794,-35.6747],[163.9585,-35.6665],[163.9779,-31.8332],[160.2014,-31.8186],[160.2129,-29.8186],[155.1813,-29.7948],[155.1993,-27.1282],[147.6593,-27.0835],[147.6797,-24.5836],[141.9043,-24.5425]]]}},{\"type\":\"Feature\",\"id\":\"Aps\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-150.8889,-83.1201],[-83.134,-82.4583],[-85.8049,-74.9745],[-86.7199,-67.4801],[-94.2243,-67.5711],[-101.7575,-67.6611],[-101.5293,-70.1597],[-135.8336,-70.5115],[-152.5391,-70.6244],[-152.2186,-75.6236],[-150.8889,-83.1201]]]}},{\"type\":\"Feature\",\"id\":\"Aqr\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-50.4012,0.4362],[-50.4201,2.4361],[-45.9189,2.4773],[-38.4165,2.5394],[-36.4157,2.5544],[-36.4213,3.3044],[-33.4198,3.3257],[-33.4129,2.3257],[-28.4112,2.3576],[-28.4127,2.6076],[-17.1578,2.6622],[-17.1503,0.6622],[-17.1353,-3.3378],[-0.8978,-3.3042],[-0.8967,-6.3042],[-0.8894,-24.8042],[-13.319,-24.825],[-30.2297,-24.904],[-30.3438,-8.4044],[-38.3316,-8.4603],[-38.2835,-14.4601],[-50.2561,-14.5631],[-50.3154,-8.5634],[-50.4012,0.4362]]]}},{\"type\":\"Feature\",\"id\":\"Aql\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-79.6498,0.1155],[-79.6738,2.1153],[-75.4236,2.1659],[-75.474,6.4156],[-78.5414,6.3792],[-78.612,12.1288],[-75.5437,12.1652],[-75.6264,18.6647],[-73.6245,18.6882],[-73.5945,16.3551],[-61.0788,16.4957],[-61.074,16.0791],[-56.441,16.1275],[-56.3633,8.8779],[-53.986,8.9018],[-53.9209,2.4021],[-50.4201,2.4361],[-50.4012,0.4362],[-50.3154,-8.5634],[-58.3063,-8.6431],[-58.2736,-11.6762],[-75.2559,-11.8664],[-75.3527,-3.8337],[-79.6018,-3.8842],[-79.6498,0.1155]]]}},{\"type\":\"Feature\",\"id\":\"Ara\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-110.9653,-60.2645],[-111.4294,-45.7671],[-90.1907,-45.5163],[-87.691,-45.486],[-87.3277,-56.9838],[-94.8318,-57.0748],[-94.2243,-67.5711],[-101.7575,-67.6611],[-104.275,-67.6906],[-104.4576,-65.1916],[-105.7165,-65.2063],[-105.8049,-63.7901],[-108.3237,-63.819],[-108.4622,-61.2365],[-110.9184,-61.2642],[-110.9653,-60.2645]]]}},{\"type\":\"Feature\",\"id\":\"Ari\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[31.6652,10.5144],[26.6557,10.5432],[26.7447,25.6263],[30.5137,25.6051],[30.5306,27.855],[38.0701,27.8048],[38.1032,31.2213],[42.6284,31.1865],[52.4267,31.1004],[52.2906,19.4343],[51.0372,19.4461],[50.9464,10.3632],[31.6652,10.5144]]]}},{\"type\":\"Feature\",\"id\":\"Aur\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[69.4869,30.9219],[69.5738,36.2547],[72.4573,36.2219],[72.8403,52.7196],[77.4848,52.6656],[77.6068,56.1648],[94.1311,55.9658],[94.0574,53.9663],[100.046,53.8938],[99.9195,49.8946],[104.4064,49.841],[104.2653,44.3418],[112.7341,44.2435],[112.5607,35.2445],[100.0903,35.3906],[99.9657,27.8913],[90.2211,28.0094],[90.2289,28.5092],[73.2125,28.7124],[73.2353,30.2123],[69.4768,30.2553],[69.4869,30.9219]]]}},{\"type\":\"Feature\",\"id\":\"Boo\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-132.2185,7.5254],[-155.9362,7.3606],[-155.9711,14.3605],[-156.0461,27.8603],[-149.2112,27.8977],[-149.2291,30.1476],[-148.1111,30.1545],[-148.3013,47.9039],[-148.4156,54.9036],[-142.7488,54.9422],[-130.4089,55.0449],[-130.3426,52.5452],[-122.9155,52.6175],[-122.8754,51.1177],[-122.6346,39.6189],[-127.3563,39.5721],[-127.253,32.5726],[-130.9841,32.5377],[-130.9005,25.5381],[-132.3945,25.5246],[-132.2185,7.5254]]]}},{\"type\":\"Feature\",\"id\":\"Cae\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[65.0764,-39.7007],[64.8824,-48.6997],[68.3622,-48.7384],[68.4241,-46.2388],[73.4021,-46.2959],[73.4824,-42.7964],[75.9744,-42.8256],[76.2549,-27.0772],[73.7593,-27.048],[71.7633,-27.0249],[71.7224,-29.7746],[69.9767,-29.7547],[69.8624,-36.754],[65.1299,-36.701],[65.0764,-39.7007]]]}},{\"type\":\"Feature\",\"id\":\"Cam\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[94.1311,55.9658],[77.6068,56.1648],[77.4848,52.6656],[72.8403,52.7196],[52.3131,52.9366],[52.3819,55.4363],[49.854,55.4597],[49.9135,57.4594],[48.9009,57.4685],[49.3955,68.4663],[54.237,68.4214],[55.3087,77.4163],[56.7262,77.4026],[57.5305,80.3987],[80.4889,80.1479],[84.5361,85.1239],[127.9536,84.6104],[130.4028,86.0975],[-146.977,85.9308],[-143.2171,79.445],[-156.1908,79.3629],[-155.843,76.3638],[-164.1794,76.3289],[174.4348,76.3084],[174.5316,79.3083],[162.8186,79.3402],[163.1054,81.3396],[142.1912,81.4678],[140.6155,72.9741],[123.0862,73.1384],[122.1291,59.6434],[107.7532,59.8037],[107.8516,61.8031],[94.4075,61.9641],[94.1311,55.9658]]]}},{\"type\":\"Feature\",\"id\":\"Cnc\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[140.4043,6.4701],[122.9214,6.6302],[120.5483,6.655],[120.5807,9.6548],[118.8325,9.6734],[118.8716,13.1732],[118.9475,19.6728],[120.0701,19.6608],[120.1716,27.6603],[121.916,27.6419],[121.9932,33.1415],[140.646,32.9691],[140.4043,6.4701]]]}},{\"type\":\"Feature\",\"id\":\"CVn\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-178.4055,33.304],[-178.4086,44.304],[-177.1736,44.3043],[-177.1815,52.3043],[-156.2576,52.3598],[-156.2049,47.8599],[-148.3013,47.9039],[-148.1111,30.1545],[-149.2291,30.1476],[-149.2112,27.8977],[-156.0461,27.8603],[-159.7734,27.8438],[-159.7923,31.3437],[-173.4423,31.3074],[-173.4457,33.3074],[-178.4055,33.304]]]}},{\"type\":\"Feature\",\"id\":\"CMa\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[93.2156,-11.0302],[111.9734,-11.2521],[111.6772,-33.2505],[99.9039,-33.1128],[92.8991,-33.0282],[92.9926,-27.2788],[93.2156,-11.0302]]]}},{\"type\":\"Feature\",\"id\":\"CMi\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[122.849,-0.3694],[109.5997,-0.2243],[109.6169,1.2756],[106.8674,1.3074],[106.9143,5.3072],[106.6643,5.3101],[106.7179,9.8098],[106.7482,12.3096],[114.241,12.2239],[114.2527,13.2238],[118.8716,13.1732],[118.8325,9.6734],[120.5807,9.6548],[120.5483,6.655],[122.9214,6.6302],[122.849,-0.3694]]]}},{\"type\":\"Feature\",\"id\":\"Cap\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-50.3154,-8.5634],[-58.3063,-8.6431],[-58.2736,-11.6762],[-58.084,-27.6419],[-53.102,-27.5913],[-38.1684,-27.4597],[-38.1922,-24.9598],[-30.2297,-24.904],[-30.3438,-8.4044],[-38.3316,-8.4603],[-38.2835,-14.4601],[-50.2561,-14.5631],[-50.3154,-8.5634]]]}},{\"type\":\"Feature\",\"id\":\"Car\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[170.1559,-57.1843],[166.3373,-57.1744],[133.3237,-56.974],[133.3802,-54.9742],[127.5671,-54.9205],[127.6093,-53.4207],[123.3201,-53.3782],[123.3811,-51.1285],[120.8617,-51.1026],[90.7489,-50.7545],[90.6937,-52.5042],[93.1944,-52.5346],[93.1074,-55.034],[98.1143,-55.0946],[97.9951,-58.0938],[103.0111,-58.1537],[102.7033,-64.1519],[136.0947,-64.499],[135.2437,-75.4955],[169.857,-75.684],[170.0848,-64.6843],[170.1559,-57.1843]]]}},{\"type\":\"Feature\",\"id\":\"Cas\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-15.6571,53.168],[-15.696,56.918],[-15.7309,59.7512],[-11.1403,59.7647],[-11.1835,63.6813],[-4.7824,63.6929],[-4.8021,66.6929],[6.7638,66.6924],[6.9229,77.6923],[55.3087,77.4163],[54.237,68.4214],[49.3955,68.4663],[48.9009,57.4685],[38.7623,57.5513],[38.8024,59.0512],[30.7956,59.1046],[30.7736,58.1047],[27.5952,58.1227],[27.5336,54.6229],[22.456,54.6478],[22.4079,50.6479],[18.6059,50.6632],[18.5884,48.6633],[14.7889,48.6757],[14.7761,46.6758],[4.1433,46.6949],[4.1464,48.6949],[-4.7239,48.6929],[-4.7294,50.6929],[-8.5343,50.687],[-8.5471,53.187],[-15.6571,53.168]]]}},{\"type\":\"Feature\",\"id\":\"Cen\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[166.4794,-35.6747],[166.4565,-40.4246],[166.3373,-57.1744],[170.1559,-57.1843],[170.0848,-64.6843],[179.0574,-64.6958],[179.0708,-55.6958],[-165.6655,-55.6771],[-165.5616,-64.677],[-155.3197,-64.6379],[-139.485,-64.539],[-139.7655,-55.5401],[-145.3432,-55.58],[-145.5497,-42.5806],[-134.2037,-42.4942],[-134.3692,-29.9949],[-169.5826,-30.1864],[-169.5728,-33.6864],[-174.6126,-33.6939],[-174.6097,-35.6939],[166.4794,-35.6747]]]}},{\"type\":\"Feature\",\"id\":\"Cep\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-59.4267,59.8511],[-59.5148,61.8506],[-53.1881,61.9144],[-53.4826,67.413],[-49.666,67.449],[-50.427,75.4455],[-58.1266,75.3709],[-59.3262,80.3648],[-46.2941,80.4868],[-51.279,86.4656],[-51.6686,86.6306],[-16.4893,86.8369],[-20.739,88.6639],[0.9483,88.6092],[24.7077,88.3564],[57.6647,88.0063],[135.8325,87.5689],[130.4028,86.0975],[127.9536,84.6104],[84.5361,85.1239],[80.4889,80.1479],[57.5305,80.3987],[56.7262,77.4026],[55.3087,77.4163],[6.9229,77.6923],[6.7638,66.6924],[-4.8021,66.6929],[-4.7824,63.6929],[-11.1835,63.6813],[-11.1403,59.7647],[-15.7309,59.7512],[-15.696,56.918],[-24.0891,56.8826],[-24.0687,55.6326],[-26.8624,55.6178],[-26.8253,53.3679],[-29.3608,53.3533],[-29.3978,55.4365],[-50.1686,55.2753],[-50.3762,61.3577],[-51.3392,61.3486],[-51.2834,59.9322],[-59.4267,59.8511]]]}},{\"type\":\"Feature\",\"id\":\"Cet\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[6.6013,0.6925],[6.6038,2.6925],[31.6153,2.5979],[31.6652,10.5144],[50.9464,10.3632],[50.853,0.447],[50.8367,-1.303],[41.3392,-1.221],[41.1488,-23.8536],[26.466,-23.7563],[26.4589,-24.8729],[-0.8894,-24.8042],[-0.8967,-6.3042],[6.5927,-6.3075],[6.6013,0.6925]]]}},{\"type\":\"Feature\",\"id\":\"Cha\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[111.6521,-82.7759],[-150.8889,-83.1201],[-152.2186,-75.6236],[169.857,-75.684],[135.2437,-75.4955],[114.2147,-75.2899],[111.6521,-82.7759]]]}},{\"type\":\"Feature\",\"id\":\"Cir\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-155.3197,-64.6379],[-155.2925,-65.6379],[-152.732,-65.625],[-152.5391,-70.6244],[-135.8336,-70.5115],[-135.9964,-68.0122],[-133.4429,-67.9909],[-133.6465,-64.0751],[-129.8334,-64.0416],[-129.9454,-61.4587],[-127.4102,-61.4353],[-127.4501,-60.4355],[-127.6181,-55.4363],[-131.9165,-55.4755],[-139.7655,-55.5401],[-139.485,-64.539],[-155.3197,-64.6379]]]}},{\"type\":\"Feature\",\"id\":\"Col\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[75.9744,-42.8256],[76.2549,-27.0772],[92.9926,-27.2788],[92.8991,-33.0282],[99.9039,-33.1128],[99.7089,-43.1116],[90.9518,-43.0058],[75.9744,-42.8256]]]}},{\"type\":\"Feature\",\"id\":\"Com\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[179.6045,13.304],[179.6089,28.304],[-178.4043,28.304],[-178.4055,33.304],[-173.4457,33.3074],[-173.4423,31.3074],[-159.7923,31.3437],[-159.7734,27.8438],[-156.0461,27.8603],[-155.9711,14.3605],[-165.9409,14.3225],[-165.938,13.3225],[179.6045,13.304]]]}},{\"type\":\"Feature\",\"id\":\"CrA\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-90.3745,-37.0175],[-70.4037,-36.7786],[-70.2304,-45.2776],[-87.691,-45.486],[-90.1907,-45.5163],[-90.3745,-37.0175]]]}},{\"type\":\"Feature\",\"id\":\"CrB\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-130.9005,25.5381],[-130.9841,32.5377],[-127.253,32.5726],[-127.3563,39.5721],[-122.6346,39.6189],[-113.9281,39.7117],[-113.7202,26.7129],[-116.2133,26.6855],[-116.1998,25.6856],[-118.1943,25.6641],[-130.9005,25.5381]]]}},{\"type\":\"Feature\",\"id\":\"Crv\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-165.8669,-11.6774],[179.0968,-11.6958],[179.0913,-25.1958],[-169.5955,-25.1864],[-169.6015,-22.6864],[-165.8331,-22.6773],[-165.8669,-11.6774]]]}},{\"type\":\"Feature\",\"id\":\"Crt\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[162.8271,-6.6622],[162.8079,-11.6621],[162.7755,-19.6621],[164.0311,-19.6666],[164.0081,-25.1666],[179.0913,-25.1958],[179.0968,-11.6958],[179.0986,-6.6958],[174.3423,-6.6917],[162.8271,-6.6622]]]}},{\"type\":\"Feature\",\"id\":\"Cru\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[179.0708,-55.6958],[179.0574,-64.6958],[-165.5616,-64.677],[-165.6655,-55.6771],[179.0708,-55.6958]]]}},{\"type\":\"Feature\",\"id\":\"Cyg\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-69.8674,27.7324],[-69.9047,30.2322],[-68.4012,30.2493],[-68.5074,36.7487],[-67.8803,36.7558],[-68.0165,43.755],[-71.5297,43.7149],[-71.6245,47.7144],[-72.8794,47.6999],[-73.1235,55.6984],[-68.0954,55.756],[-68.1904,58.2555],[-62.8994,58.3139],[-62.9608,59.8135],[-59.4267,59.8511],[-51.2834,59.9322],[-51.3392,61.3486],[-50.3762,61.3577],[-50.1686,55.2753],[-29.3978,55.4365],[-29.3608,53.3533],[-29.2373,44.6036],[-30.1214,44.5983],[-30.1184,44.3483],[-30.6234,44.3451],[-30.539,36.5954],[-32.68,36.5815],[-32.6048,28.5818],[-37.3798,28.5481],[-44.9161,28.4872],[-44.9274,29.4871],[-63.7491,29.3011],[-63.7278,27.8012],[-69.8674,27.7324]]]}},{\"type\":\"Feature\",\"id\":\"Del\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-50.4201,2.4361],[-53.9209,2.4021],[-53.986,8.9018],[-56.3633,8.8779],[-56.441,16.1275],[-54.8131,16.144],[-54.866,20.8937],[-50.1031,20.9399],[-50.0923,19.94],[-42.8212,20.0046],[-42.7516,12.3383],[-45.3814,12.3158],[-45.3289,6.4827],[-45.9545,6.4772],[-45.9189,2.4773],[-50.4201,2.4361]]]}},{\"type\":\"Feature\",\"id\":\"Dor\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[58.3188,-52.7968],[60.7979,-52.8228],[60.6929,-56.1556],[65.6505,-56.2094],[65.5546,-58.7089],[69.2745,-58.7507],[68.794,-67.2479],[68.5815,-69.7467],[98.4544,-70.1041],[98.9372,-64.107],[90.1736,-64.0011],[90.3451,-61.0021],[82.8576,-60.9113],[83.0188,-57.4123],[75.5477,-57.323],[75.677,-53.8238],[68.2177,-53.7376],[68.3622,-48.7384],[64.8824,-48.6997],[62.1499,-48.67],[62.0986,-50.6697],[58.3772,-50.6305],[58.3188,-52.7968]]]}},{\"type\":\"Feature\",\"id\":\"Dra\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[140.6155,72.9741],[142.1912,81.4678],[163.1054,81.3396],[162.8186,79.3402],[174.5316,79.3083],[174.4348,76.3084],[-164.1794,76.3289],[-163.9025,69.3294],[-149.3492,69.3991],[-149.1794,65.3997],[-124.6704,65.6023],[-124.9494,69.6009],[-112.1589,69.7383],[-112.7793,74.7348],[-98.4634,74.9033],[-99.7821,79.8953],[-92.344,79.9857],[-98.2778,85.9496],[-51.279,86.4656],[-46.2941,80.4868],[-59.3262,80.3648],[-58.1266,75.3709],[-50.427,75.4455],[-49.666,67.449],[-53.4826,67.413],[-53.1881,61.9144],[-59.5148,61.8506],[-59.4267,59.8511],[-62.9608,59.8135],[-62.8994,58.3139],[-68.1904,58.2555],[-68.0954,55.756],[-73.1235,55.6984],[-72.8794,47.6999],[-85.6576,47.5476],[-85.7423,50.5471],[-104.2136,50.3244],[-104.2432,51.3243],[-122.8754,51.1177],[-122.9155,52.6175],[-130.3426,52.5452],[-130.4089,55.0449],[-142.7488,54.9422],[-142.9547,62.4415],[-156.4264,62.3594],[-156.4495,63.3593],[-178.4184,63.304],[-178.4207,65.804],[171.8493,65.8126],[171.9614,72.8125],[140.6155,72.9741]]]}},{\"type\":\"Feature\",\"id\":\"Equ\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-45.9189,2.4773],[-45.9545,6.4772],[-45.3289,6.4827],[-45.3814,12.3158],[-42.7516,12.3383],[-41.7497,12.3466],[-41.7555,13.0132],[-38.4989,13.0391],[-38.4165,2.5394],[-45.9189,2.4773]]]}},{\"type\":\"Feature\",\"id\":\"Eri\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[55.3529,0.4037],[70.8524,0.2375],[71.6023,0.2289],[71.5564,-3.7708],[77.8044,-3.8437],[77.72,-10.8432],[75.2218,-10.8138],[75.1787,-14.3136],[73.9298,-14.299],[73.7593,-27.048],[71.7633,-27.0249],[71.7224,-29.7746],[69.9767,-29.7547],[69.8624,-36.754],[65.1299,-36.701],[65.0764,-39.7007],[59.1059,-39.6368],[59.0314,-43.6364],[52.3268,-43.5694],[52.289,-45.5692],[46.0908,-45.5125],[46.0345,-48.5122],[41.0853,-48.471],[41.0477,-50.4709],[37.3412,-50.4426],[37.2833,-53.4424],[33.5841,-53.4165],[33.4894,-57.9162],[21.2062,-57.8484],[21.2733,-52.8486],[24.9674,-52.8659],[24.9938,-50.8659],[28.6933,-50.8859],[28.7383,-47.5527],[36.1529,-47.6005],[36.264,-39.4342],[46.1873,-39.5129],[46.1933,-39.0963],[53.6443,-39.1651],[53.6996,-35.582],[57.4305,-35.6192],[57.5889,-24.0034],[41.1488,-23.8536],[41.3392,-1.221],[50.8367,-1.303],[55.3356,-1.3462],[55.3529,0.4037]]]}},{\"type\":\"Feature\",\"id\":\"For\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[26.466,-23.7563],[41.1488,-23.8536],[57.5889,-24.0034],[57.4305,-35.6192],[53.6996,-35.582],[53.6443,-39.1651],[46.1933,-39.0963],[46.1873,-39.5129],[36.264,-39.4342],[26.3507,-39.3726],[26.4589,-24.8729],[26.466,-23.7563]]]}},{\"type\":\"Feature\",\"id\":\"Gem\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[96.3728,11.9333],[96.4439,17.4329],[95.0696,17.4495],[95.1241,21.4492],[90.1252,21.5099],[90.144,22.8431],[90.2211,28.0094],[99.9657,27.8913],[100.0903,35.3906],[112.5607,35.2445],[118.2897,35.1811],[118.2581,33.1812],[121.9932,33.1415],[121.916,27.6419],[120.1716,27.6603],[120.0701,19.6608],[118.9475,19.6728],[118.8716,13.1732],[114.2527,13.2238],[114.241,12.2239],[106.7482,12.3096],[106.7179,9.8098],[105.7185,9.8215],[105.7428,11.8213],[96.3728,11.9333]]]}},{\"type\":\"Feature\",\"id\":\"Gru\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-38.0719,-36.4593],[-37.9577,-44.9589],[-37.8826,-49.4586],[-28.0012,-49.3912],[-27.8863,-56.3908],[-8.2315,-56.3127],[-8.3073,-39.3128],[-8.3166,-36.3128],[-13.2725,-36.325],[-38.0719,-36.4593]]]}},{\"type\":\"Feature\",\"id\":\"Her\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-114.4414,3.7034],[-117.1903,3.6735],[-117.3234,15.6728],[-119.8189,15.6463],[-119.889,21.646],[-118.1434,21.6644],[-118.1943,25.6641],[-116.1998,25.6856],[-116.2133,26.6855],[-113.7202,26.7129],[-113.9281,39.7117],[-122.6346,39.6189],[-122.8754,51.1177],[-104.2432,51.3243],[-104.2136,50.3244],[-85.7423,50.5471],[-85.6576,47.5476],[-86.5331,47.537],[-86.1756,30.0395],[-83.2992,30.074],[-83.2371,26.0744],[-75.7301,26.1641],[-75.7228,25.6641],[-75.6609,21.2478],[-75.6264,18.6647],[-75.5437,12.1652],[-78.612,12.1288],[-84.7969,12.0543],[-84.8267,14.3875],[-99.8231,14.206],[-99.8042,12.7061],[-107.2985,12.6179],[-107.1941,3.7852],[-114.4414,3.7034]]]}},{\"type\":\"Feature\",\"id\":\"Hor\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[65.0764,-39.7007],[64.8824,-48.6997],[62.1499,-48.67],[62.0986,-50.6697],[58.3772,-50.6305],[58.3188,-52.7968],[53.365,-52.7471],[53.2368,-57.0798],[48.7911,-57.0378],[48.3627,-67.0358],[33.2024,-66.9152],[33.4894,-57.9162],[33.5841,-53.4165],[37.2833,-53.4424],[37.3412,-50.4426],[41.0477,-50.4709],[41.0853,-48.471],[46.0345,-48.5122],[46.0908,-45.5125],[52.289,-45.5692],[52.3268,-43.5694],[59.0314,-43.6364],[59.1059,-39.6368],[65.0764,-39.7007]]]}},{\"type\":\"Feature\",\"id\":\"Hya\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[122.849,-0.3694],[122.9214,6.6302],[140.4043,6.4701],[145.3984,6.4328],[145.3489,-0.5671],[145.2703,-11.5668],[162.8079,-11.6621],[162.7755,-19.6621],[164.0311,-19.6666],[164.0081,-25.1666],[179.0913,-25.1958],[-169.5955,-25.1864],[-169.6015,-22.6864],[-165.8331,-22.6773],[-144.4869,-22.5728],[-144.4663,-25.0727],[-134.4234,-24.9951],[-134.3692,-29.9949],[-169.5826,-30.1864],[-169.5728,-33.6864],[-174.6126,-33.6939],[-174.6097,-35.6939],[166.4794,-35.6747],[163.9585,-35.6665],[163.9779,-31.8332],[160.2014,-31.8186],[160.2129,-29.8186],[155.1813,-29.7948],[155.1993,-27.1282],[147.6593,-27.0835],[147.6797,-24.5836],[141.9043,-24.5425],[137.6368,-24.5086],[137.685,-19.5088],[130.1635,-19.4424],[130.1843,-17.4425],[126.9271,-17.4113],[126.9898,-11.4116],[122.7342,-11.3688],[122.849,-0.3694]]]}},{\"type\":\"Feature\",\"id\":\"Hyi\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[68.794,-67.2479],[68.5815,-69.7467],[67.9575,-74.7432],[52.0758,-74.5741],[50.0917,-82.0645],[1.5334,-81.804],[1.5663,-74.304],[12.3324,-74.3186],[12.2954,-75.3185],[20.6541,-75.3472],[21.2062,-57.8484],[33.4894,-57.9162],[33.2024,-66.9152],[48.3627,-67.0358],[68.794,-67.2479]]]}},{\"type\":\"Feature\",\"id\":\"Ind\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-36.8152,-74.4545],[-8.0022,-74.3125],[-8.1386,-66.8126],[-27.6014,-66.89],[-27.8863,-56.3908],[-28.0012,-49.3912],[-37.8826,-49.4586],[-37.9577,-44.9589],[-52.8307,-45.09],[-52.5412,-56.5886],[-52.4352,-59.5881],[-37.6513,-59.4577],[-36.8152,-74.4545]]]}},{\"type\":\"Feature\",\"id\":\"Lac\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-30.539,36.5954],[-30.6234,44.3451],[-30.1184,44.3483],[-30.1214,44.5983],[-29.2373,44.6036],[-29.3608,53.3533],[-26.8253,53.3679],[-26.8624,55.6178],[-24.0687,55.6326],[-24.0891,56.8826],[-15.696,56.918],[-15.6571,53.168],[-15.5347,35.1682],[-16.2908,35.1656],[-16.2935,35.6656],[-28.6404,35.6069],[-28.6495,36.6069],[-30.539,36.5954]]]}},{\"type\":\"Feature\",\"id\":\"Leo\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[162.8497,-0.6622],[162.876,6.3377],[145.3984,6.4328],[140.4043,6.4701],[140.646,32.9691],[150.0844,32.9023],[150.0423,27.9024],[159.2384,27.8529],[159.2109,22.853],[162.9425,22.8376],[162.9515,24.8376],[166.6809,24.825],[166.694,28.325],[179.6089,28.304],[179.6045,13.304],[179.6037,10.304],[174.3657,10.3083],[174.3505,-0.6917],[174.3423,-6.6917],[162.8271,-6.6622],[162.8497,-0.6622]]]}},{\"type\":\"Feature\",\"id\":\"LMi\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[140.646,32.9691],[140.7216,39.2188],[145.682,39.1818],[145.7092,41.4317],[154.3782,41.3774],[154.3594,39.3774],[163.5232,39.3356],[163.4894,33.3357],[166.7142,33.325],[166.694,28.325],[166.6809,24.825],[162.9515,24.8376],[162.9425,22.8376],[159.2109,22.853],[159.2384,27.8529],[150.0423,27.9024],[150.0844,32.9023],[140.646,32.9691]]]}},{\"type\":\"Feature\",\"id\":\"Lep\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[73.7593,-27.048],[76.2549,-27.0772],[92.9926,-27.2788],[93.2156,-11.0302],[88.9658,-10.9785],[77.72,-10.8432],[75.2218,-10.8138],[75.1787,-14.3136],[73.9298,-14.299],[73.7593,-27.048]]]}},{\"type\":\"Feature\",\"id\":\"Lib\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-132.147,-0.4743],[-138.3969,-0.5269],[-138.3329,-8.5267],[-144.5915,-8.5731],[-144.4869,-22.5728],[-144.4663,-25.0727],[-134.4234,-24.9951],[-134.3692,-29.9949],[-123.07,-29.8896],[-123.1869,-20.3902],[-119.4282,-20.3516],[-119.5627,-8.3523],[-119.613,-3.6026],[-132.118,-3.7242],[-132.147,-0.4743]]]}},{\"type\":\"Feature\",\"id\":\"Lup\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-145.3432,-55.58],[-139.7655,-55.5401],[-131.9165,-55.4755],[-131.9433,-54.4756],[-127.6466,-54.4364],[-127.7928,-48.4371],[-122.7527,-48.388],[-122.8754,-42.3886],[-117.8472,-42.3367],[-118.0523,-29.8378],[-123.07,-29.8896],[-134.3692,-29.9949],[-134.2037,-42.4942],[-145.5497,-42.5806],[-145.3432,-55.58]]]}},{\"type\":\"Feature\",\"id\":\"Lyn\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[112.5607,35.2445],[112.7341,44.2435],[104.2653,44.3418],[104.4064,49.841],[99.9195,49.8946],[100.046,53.8938],[94.0574,53.9663],[94.1311,55.9658],[94.4075,61.9641],[107.8516,61.8031],[107.7532,59.8037],[122.1291,59.6434],[128.7991,59.576],[128.4401,46.5777],[139.5907,46.4783],[139.5125,41.4786],[145.7092,41.4317],[145.682,39.1818],[140.7216,39.2188],[140.646,32.9691],[121.9932,33.1415],[118.2581,33.1812],[118.2897,35.1811],[112.5607,35.2445]]]}},{\"type\":\"Feature\",\"id\":\"Lyr\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-75.7228,25.6641],[-75.7301,26.1641],[-83.2371,26.0744],[-83.2992,30.074],[-86.1756,30.0395],[-86.5331,47.537],[-85.6576,47.5476],[-72.8794,47.6999],[-71.6245,47.7144],[-71.5297,43.7149],[-68.0165,43.755],[-67.8803,36.7558],[-68.5074,36.7487],[-68.4012,30.2493],[-69.9047,30.2322],[-69.8674,27.7324],[-69.8387,25.7326],[-75.7228,25.6641]]]}},{\"type\":\"Feature\",\"id\":\"Men\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[109.0197,-85.2614],[48.2329,-84.5554],[50.0917,-82.0645],[52.0758,-74.5741],[67.9575,-74.7432],[68.5815,-69.7467],[98.4544,-70.1041],[97.7707,-75.1],[114.2147,-75.2899],[111.6521,-82.7759],[109.0197,-85.2614]]]}},{\"type\":\"Feature\",\"id\":\"Mic\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-53.102,-27.5913],[-38.1684,-27.4597],[-38.0719,-36.4593],[-37.9577,-44.9589],[-52.8307,-45.09],[-53.102,-27.5913]]]}},{\"type\":\"Feature\",\"id\":\"Mon\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[95.2257,-0.0537],[95.348,9.9455],[96.3477,9.9334],[96.3728,11.9333],[105.7428,11.8213],[105.7185,9.8215],[106.7179,9.8098],[106.6643,5.3101],[106.9143,5.3072],[106.8674,1.3074],[109.6169,1.2756],[109.5997,-0.2243],[122.849,-0.3694],[122.7342,-11.3688],[111.9734,-11.2521],[93.2156,-11.0302],[88.9658,-10.9785],[89.0524,-3.9791],[95.1771,-4.0534],[95.2257,-0.0537]]]}},{\"type\":\"Feature\",\"id\":\"Mus\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[170.0848,-64.6843],[169.857,-75.684],[-152.2186,-75.6236],[-152.5391,-70.6244],[-152.732,-65.625],[-155.2925,-65.6379],[-155.3197,-64.6379],[-165.5616,-64.677],[179.0574,-64.6958],[170.0848,-64.6843]]]}},{\"type\":\"Feature\",\"id\":\"Nor\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-127.4501,-60.4355],[-110.9653,-60.2645],[-111.4294,-45.7671],[-111.5052,-42.2675],[-117.8472,-42.3367],[-122.8754,-42.3886],[-122.7527,-48.388],[-127.7928,-48.4371],[-127.6466,-54.4364],[-131.9433,-54.4756],[-131.9165,-55.4755],[-127.6181,-55.4363],[-127.4501,-60.4355]]]}},{\"type\":\"Feature\",\"id\":\"Oct\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[1.5334,-81.804],[50.0917,-82.0645],[48.2329,-84.5554],[109.0197,-85.2614],[111.6521,-82.7759],[-150.8889,-83.1201],[-83.134,-82.4583],[-85.8049,-74.9745],[-36.8152,-74.4545],[-8.0022,-74.3125],[1.5663,-74.304],[1.5334,-81.804]]]}},{\"type\":\"Feature\",\"id\":\"Oph\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-114.3974,-0.2964],[-114.4414,3.7034],[-107.1941,3.7852],[-107.2985,12.6179],[-99.8042,12.7061],[-99.8231,14.206],[-84.8267,14.3875],[-84.7969,12.0543],[-78.612,12.1288],[-78.5414,6.3792],[-84.7254,6.3048],[-84.704,4.5549],[-82.0789,4.5866],[-82.0608,3.0867],[-84.6858,3.055],[-84.6494,0.0552],[-90.899,-0.0206],[-90.8503,-4.0204],[-88.8503,-3.9961],[-88.7763,-9.9956],[-93.2762,-10.0502],[-93.2553,-11.7168],[-94.5056,-11.7319],[-94.5265,-10.0654],[-100.7779,-10.1404],[-100.7026,-16.14],[-94.1998,-16.0619],[-93.9982,-30.0607],[-106.7647,-30.2123],[-106.8443,-24.7961],[-114.1086,-24.8781],[-114.177,-19.5452],[-112.5493,-19.5272],[-112.5618,-18.5272],[-114.1893,-18.5452],[-114.3088,-8.2959],[-119.5627,-8.3523],[-119.613,-3.6026],[-114.3616,-3.5462],[-114.3974,-0.2964]]]}},{\"type\":\"Feature\",\"id\":\"Ori\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[70.8524,0.2375],[71.034,15.7365],[76.2889,15.6755],[76.2953,16.1755],[81.7987,16.1101],[81.7922,15.6101],[85.7936,15.5619],[85.7551,12.5622],[88.2554,12.5319],[88.3272,18.0314],[87.327,18.0435],[87.3938,22.8765],[90.144,22.8431],[90.1252,21.5099],[95.1241,21.4492],[95.0696,17.4495],[96.4439,17.4329],[96.3728,11.9333],[96.3477,9.9334],[95.348,9.9455],[95.2257,-0.0537],[95.1771,-4.0534],[89.0524,-3.9791],[88.9658,-10.9785],[77.72,-10.8432],[77.8044,-3.8437],[71.5564,-3.7708],[71.6023,0.2289],[70.8524,0.2375]]]}},{\"type\":\"Feature\",\"id\":\"Pav\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-85.8049,-74.9745],[-36.8152,-74.4545],[-37.6513,-59.4577],[-52.4352,-59.5881],[-52.5412,-56.5886],[-87.3277,-56.9838],[-94.8318,-57.0748],[-94.2243,-67.5711],[-86.7199,-67.4801],[-85.8049,-74.9745]]]}},{\"type\":\"Feature\",\"id\":\"Peg\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-38.4165,2.5394],[-38.4989,13.0391],[-41.7555,13.0132],[-41.7497,12.3466],[-42.7516,12.3383],[-42.8212,20.0046],[-39.8116,20.0291],[-39.8483,24.0289],[-37.338,24.0482],[-37.3798,28.5481],[-32.6048,28.5818],[-32.68,36.5815],[-30.539,36.5954],[-28.6495,36.6069],[-28.6404,35.6069],[-16.2935,35.6656],[-16.2908,35.1656],[-15.5347,35.1682],[-5.9558,35.1913],[-5.9508,32.7746],[-2.1719,32.7785],[-2.1713,32.0285],[1.607,32.0294],[1.6062,28.696],[2.6128,28.6958],[2.61,22.6958],[3.7406,22.6952],[3.7399,21.6952],[3.7341,13.1952],[1.6032,13.196],[1.6027,10.696],[-0.9029,10.6958],[-0.902,8.1958],[-17.1786,8.1622],[-17.1578,2.6622],[-28.4127,2.6076],[-28.4112,2.3576],[-33.4129,2.3257],[-33.4198,3.3257],[-36.4213,3.3044],[-36.4157,2.5544],[-38.4165,2.5394]]]}},{\"type\":\"Feature\",\"id\":\"Per\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[42.6284,31.1865],[42.6665,34.5197],[40.4024,34.5375],[40.4347,37.2874],[39.6793,37.2932],[39.8855,51.0424],[32.6738,51.0926],[32.6215,47.5928],[26.9314,47.6258],[26.9685,50.6257],[22.4079,50.6479],[22.456,54.6478],[27.5336,54.6229],[27.5952,58.1227],[30.7736,58.1047],[30.7956,59.1046],[38.8024,59.0512],[38.7623,57.5513],[48.9009,57.4685],[49.9135,57.4594],[49.854,55.4597],[52.3819,55.4363],[52.3131,52.9366],[72.8403,52.7196],[72.4573,36.2219],[69.5738,36.2547],[69.4869,30.9219],[52.4267,31.1004],[42.6284,31.1865]]]}},{\"type\":\"Feature\",\"id\":\"Phe\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-8.3073,-39.3128],[-8.2315,-56.3127],[-8.2216,-57.8127],[21.2062,-57.8484],[21.2733,-52.8486],[24.9674,-52.8659],[24.9938,-50.8659],[28.6933,-50.8859],[28.7383,-47.5527],[36.1529,-47.6005],[36.264,-39.4342],[26.3507,-39.3726],[0.6029,-39.3039],[-8.3073,-39.3128]]]}},{\"type\":\"Feature\",\"id\":\"Pic\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[90.9518,-43.0058],[75.9744,-42.8256],[73.4824,-42.7964],[73.4021,-46.2959],[68.4241,-46.2388],[68.3622,-48.7384],[68.2177,-53.7376],[75.677,-53.8238],[75.5477,-57.323],[83.0188,-57.4123],[82.8576,-60.9113],[90.3451,-61.0021],[90.1736,-64.0011],[98.9372,-64.107],[102.7033,-64.1519],[103.0111,-58.1537],[97.9951,-58.0938],[98.1143,-55.0946],[93.1074,-55.034],[93.1944,-52.5346],[90.6937,-52.5042],[90.7489,-50.7545],[90.9518,-43.0058]]]}},{\"type\":\"Feature\",\"id\":\"Psc\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-17.1503,0.6622],[-17.1578,2.6622],[-17.1786,8.1622],[-0.902,8.1958],[-0.9029,10.6958],[1.6027,10.696],[1.6032,13.196],[3.7341,13.1952],[3.7399,21.6952],[14.4148,21.6766],[14.4241,24.4266],[12.4135,24.4319],[12.4431,33.6819],[22.8974,33.6454],[22.8664,28.6454],[26.7647,28.6263],[26.7447,25.6263],[26.6557,10.5432],[31.6652,10.5144],[31.6153,2.5979],[6.6038,2.6925],[6.6013,0.6925],[6.5927,-6.3075],[-0.8967,-6.3042],[-0.8978,-3.3042],[-17.1353,-3.3378],[-17.1503,0.6622]]]}},{\"type\":\"Feature\",\"id\":\"PsA\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-13.319,-24.825],[-30.2297,-24.904],[-38.1922,-24.9598],[-38.1684,-27.4597],[-38.0719,-36.4593],[-13.2725,-36.325],[-13.319,-24.825]]]}},{\"type\":\"Feature\",\"id\":\"Pup\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[111.9734,-11.2521],[111.6772,-33.2505],[99.9039,-33.1128],[99.7089,-43.1116],[90.9518,-43.0058],[90.7489,-50.7545],[120.8617,-51.1026],[121.0385,-43.3535],[126.5723,-43.4095],[126.6778,-37.16],[126.9271,-17.4113],[126.9898,-11.4116],[122.7342,-11.3688],[111.9734,-11.2521]]]}},{\"type\":\"Feature\",\"id\":\"Pyx\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[126.9271,-17.4113],[130.1843,-17.4425],[130.1635,-19.4424],[137.685,-19.5088],[137.6368,-24.5086],[141.9043,-24.5425],[141.7716,-37.292],[126.6778,-37.16],[126.9271,-17.4113]]]}},{\"type\":\"Feature\",\"id\":\"Ret\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[48.3627,-67.0358],[68.794,-67.2479],[69.2745,-58.7507],[65.5546,-58.7089],[65.6505,-56.2094],[60.6929,-56.1556],[60.7979,-52.8228],[58.3188,-52.7968],[53.365,-52.7471],[53.2368,-57.0798],[48.7911,-57.0378],[48.3627,-67.0358]]]}},{\"type\":\"Feature\",\"id\":\"Sge\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-75.6264,18.6647],[-75.6609,21.2478],[-69.9037,21.3148],[-69.8787,19.3983],[-61.1143,19.4955],[-61.1397,21.5787],[-54.8746,21.6437],[-54.866,20.8937],[-54.8131,16.144],[-56.441,16.1275],[-61.074,16.0791],[-61.0788,16.4957],[-73.5945,16.3551],[-73.6245,18.6882],[-75.6264,18.6647]]]}},{\"type\":\"Feature\",\"id\":\"Sgr\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-75.2559,-11.8664],[-75.2063,-15.8328],[-84.4505,-15.9436],[-94.1998,-16.0619],[-93.9982,-30.0607],[-90.4972,-30.0182],[-90.3745,-37.0175],[-70.4037,-36.7786],[-70.2304,-45.2776],[-52.8307,-45.09],[-53.102,-27.5913],[-58.084,-27.6419],[-58.2736,-11.6762],[-75.2559,-11.8664]]]}},{\"type\":\"Feature\",\"id\":\"Sco\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-119.5627,-8.3523],[-114.3088,-8.2959],[-114.1893,-18.5452],[-112.5618,-18.5272],[-112.5493,-19.5272],[-114.177,-19.5452],[-114.1086,-24.8781],[-106.8443,-24.7961],[-106.7647,-30.2123],[-93.9982,-30.0607],[-90.4972,-30.0182],[-90.3745,-37.0175],[-90.1907,-45.5163],[-111.4294,-45.7671],[-111.5052,-42.2675],[-117.8472,-42.3367],[-118.0523,-29.8378],[-123.07,-29.8896],[-123.1869,-20.3902],[-119.4282,-20.3516],[-119.5627,-8.3523]]]}},{\"type\":\"Feature\",\"id\":\"Scl\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-13.319,-24.825],[-0.8894,-24.8042],[26.4589,-24.8729],[26.3507,-39.3726],[0.6029,-39.3039],[-8.3073,-39.3128],[-8.3166,-36.3128],[-13.2725,-36.325],[-13.319,-24.825]]]}},{\"type\":\"Feature\",\"id\":\"Sct\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-84.4505,-15.9436],[-75.2063,-15.8328],[-75.2559,-11.8664],[-75.3527,-3.8337],[-79.6018,-3.8842],[-84.6009,-3.9445],[-84.4505,-15.9436]]]}},{\"type\":\"Feature\",\"id\":\"Ser\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-132.147,-0.4743],[-132.2185,7.5254],[-132.3945,25.5246],[-130.9005,25.5381],[-118.1943,25.6641],[-118.1434,21.6644],[-119.889,21.646],[-119.8189,15.6463],[-117.3234,15.6728],[-117.1903,3.6735],[-114.4414,3.7034],[-114.3974,-0.2964],[-114.3616,-3.5462],[-119.613,-3.6026],[-132.118,-3.7242],[-132.147,-0.4743]]]}},{\"type\":\"Feature\",\"id\":\"Ser\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-84.6494,0.0552],[-84.6858,3.055],[-82.0608,3.0867],[-82.0789,4.5866],[-84.704,4.5549],[-84.7254,6.3048],[-78.5414,6.3792],[-75.474,6.4156],[-75.4236,2.1659],[-79.6738,2.1153],[-79.6498,0.1155],[-79.6018,-3.8842],[-84.6009,-3.9445],[-84.4505,-15.9436],[-94.1998,-16.0619],[-100.7026,-16.14],[-100.7779,-10.1404],[-94.5265,-10.0654],[-94.5056,-11.7319],[-93.2553,-11.7168],[-93.2762,-10.0502],[-88.7763,-9.9956],[-88.8503,-3.9961],[-90.8503,-4.0204],[-90.899,-0.0206],[-84.6494,0.0552]]]}},{\"type\":\"Feature\",\"id\":\"Sex\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[145.3489,-0.5671],[145.3984,6.4328],[162.876,6.3377],[162.8497,-0.6622],[162.8271,-6.6622],[162.8079,-11.6621],[145.2703,-11.5668],[145.3489,-0.5671]]]}},{\"type\":\"Feature\",\"id\":\"Tau\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[50.8367,-1.303],[50.853,0.447],[50.9464,10.3632],[51.0372,19.4461],[52.2906,19.4343],[52.4267,31.1004],[69.4869,30.9219],[69.4768,30.2553],[73.2353,30.2123],[73.2125,28.7124],[90.2289,28.5092],[90.2211,28.0094],[90.144,22.8431],[87.3938,22.8765],[87.327,18.0435],[88.3272,18.0314],[88.2554,12.5319],[85.7551,12.5622],[85.7936,15.5619],[81.7922,15.6101],[81.7987,16.1101],[76.2953,16.1755],[76.2889,15.6755],[71.034,15.7365],[70.8524,0.2375],[55.3529,0.4037],[55.3356,-1.3462],[50.8367,-1.303]]]}},{\"type\":\"Feature\",\"id\":\"Tel\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-52.5412,-56.5886],[-52.8307,-45.09],[-70.2304,-45.2776],[-87.691,-45.486],[-87.3277,-56.9838],[-52.5412,-56.5886]]]}},{\"type\":\"Feature\",\"id\":\"Tri\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[26.7447,25.6263],[26.7647,28.6263],[22.8664,28.6454],[22.8974,33.6454],[22.9108,35.6453],[31.8543,35.5971],[31.8711,37.3471],[39.6793,37.2932],[40.4347,37.2874],[40.4024,34.5375],[42.6665,34.5197],[42.6284,31.1865],[38.1032,31.2213],[38.0701,27.8048],[30.5306,27.855],[30.5137,25.6051],[26.7447,25.6263]]]}},{\"type\":\"Feature\",\"id\":\"TrA\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-135.8336,-70.5115],[-135.9964,-68.0122],[-133.4429,-67.9909],[-133.6465,-64.0751],[-129.8334,-64.0416],[-129.9454,-61.4587],[-127.4102,-61.4353],[-127.4501,-60.4355],[-110.9653,-60.2645],[-110.9184,-61.2642],[-108.4622,-61.2365],[-108.3237,-63.819],[-105.8049,-63.7901],[-105.7165,-65.2063],[-104.4576,-65.1916],[-104.275,-67.6906],[-101.7575,-67.6611],[-101.5293,-70.1597],[-135.8336,-70.5115]]]}},{\"type\":\"Feature\",\"id\":\"Tuc\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-8.0022,-74.3125],[1.5663,-74.304],[12.3324,-74.3186],[12.2954,-75.3185],[20.6541,-75.3472],[21.2062,-57.8484],[-8.2216,-57.8127],[-8.2315,-56.3127],[-27.8863,-56.3908],[-27.6014,-66.89],[-8.1386,-66.8126],[-8.0022,-74.3125]]]}},{\"type\":\"Feature\",\"id\":\"UMa\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[145.7092,41.4317],[139.5125,41.4786],[139.5907,46.4783],[128.4401,46.5777],[128.7991,59.576],[122.1291,59.6434],[123.0862,73.1384],[140.6155,72.9741],[171.9614,72.8125],[171.8493,65.8126],[-178.4207,65.804],[-178.4184,63.304],[-156.4495,63.3593],[-156.4264,62.3594],[-142.9547,62.4415],[-142.7488,54.9422],[-148.4156,54.9036],[-148.3013,47.9039],[-156.2049,47.8599],[-156.2576,52.3598],[-177.1815,52.3043],[-177.1736,44.3043],[-178.4086,44.304],[-178.4055,33.304],[-178.4043,28.304],[179.6089,28.304],[166.694,28.325],[166.7142,33.325],[163.4894,33.3357],[163.5232,39.3356],[154.3594,39.3774],[154.3782,41.3774],[145.7092,41.4317]]]}},{\"type\":\"Feature\",\"id\":\"UMi\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-164.1794,76.3289],[-163.9025,69.3294],[-149.3492,69.3991],[-149.1794,65.3997],[-124.6704,65.6023],[-124.9494,69.6009],[-112.1589,69.7383],[-112.7793,74.7348],[-98.4634,74.9033],[-99.7821,79.8953],[-92.344,79.9857],[-98.2778,85.9496],[-51.279,86.4656],[-51.6686,86.6306],[-16.4893,86.8369],[-20.739,88.6639],[0.9483,88.6092],[24.7077,88.3564],[57.6647,88.0063],[135.8325,87.5689],[130.4028,86.0975],[-146.977,85.9308],[-143.2171,79.445],[-156.1908,79.3629],[-155.843,76.3638],[-164.1794,76.3289]]]}},{\"type\":\"Feature\",\"id\":\"Vel\",\"properties\":{\"rank\":\"2\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[166.3373,-57.1744],[166.4565,-40.4246],[141.7341,-40.2919],[141.7716,-37.292],[126.6778,-37.16],[126.5723,-43.4095],[121.0385,-43.3535],[120.8617,-51.1026],[123.3811,-51.1285],[123.3201,-53.3782],[127.6093,-53.4207],[127.5671,-54.9205],[133.3802,-54.9742],[133.3237,-56.974],[166.3373,-57.1744]]]}},{\"type\":\"Feature\",\"id\":\"Vir\",\"properties\":{\"rank\":\"1\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[174.3505,-0.6917],[174.3657,10.3083],[179.6037,10.304],[179.6045,13.304],[-165.938,13.3225],[-165.9409,14.3225],[-155.9711,14.3605],[-155.9362,7.3606],[-132.2185,7.5254],[-132.147,-0.4743],[-138.3969,-0.5269],[-138.3329,-8.5267],[-144.5915,-8.5731],[-144.4869,-22.5728],[-165.8331,-22.6773],[-165.8669,-11.6774],[179.0968,-11.6958],[179.0986,-6.6958],[174.3423,-6.6917],[174.3505,-0.6917]]]}},{\"type\":\"Feature\",\"id\":\"Vol\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[98.9372,-64.107],[98.4544,-70.1041],[97.7707,-75.1],[114.2147,-75.2899],[135.2437,-75.4955],[136.0947,-64.499],[102.7033,-64.1519],[98.9372,-64.107]]]}},{\"type\":\"Feature\",\"id\":\"Vul\",\"properties\":{\"rank\":\"3\"},\"geometry\":{\"type\":\"Polygon\",\"coordinates\":[[[-75.6609,21.2478],[-75.7228,25.6641],[-69.8387,25.7326],[-69.8674,27.7324],[-63.7278,27.8012],[-63.7491,29.3011],[-44.9274,29.4871],[-44.9161,28.4872],[-37.3798,28.5481],[-37.338,24.0482],[-39.8483,24.0289],[-39.8116,20.0291],[-42.8212,20.0046],[-50.0923,19.94],[-50.1031,20.9399],[-54.866,20.8937],[-54.8746,21.6437],[-61.1397,21.5787],[-61.1143,19.4955],[-69.8787,19.3983],[-69.9037,21.3148],[-75.6609,21.2478]]]}}]}")
  const wrapRa=ra=>((ra%360)+360)%360;
  try{
    if(data.type!=='FeatureCollection'||!Array.isArray(data.features)||data.features.length!==89)
      throw new Error('Bundled IAU boundary dataset failed validation');
    const overlay=A.graphicOverlay({color:GV_IAU_BOUNDARY_COLOR,lineWidth:GV_IAU_BOUNDARY_WIDTH});
    aladin.addOverlay(overlay);
    // Collect unique boundary edges first, then stitch degree-2 vertices into
    // longer paths. This reduces Aladin polyline objects without simplifying
    // or moving any IAU boundary coordinate.
    let rendered=0,vertices=0,validFeatures=0,closedRingCount=0,openRingCount=0;
    const boundaryEdges=[],boundaryEdgeKeys=new Set(),boundaryAdjacency=new Map(),boundaryPoints=new Map();
    const pointKey=p=>Number(p[0]).toFixed(6)+","+Number(p[1]).toFixed(6);
    const addEdge=(a,b)=>{
      const ka=pointKey(a),kb=pointKey(b);
      if(ka===kb)return;
      const key=ka<kb?ka+"|"+kb:kb+"|"+ka;
      if(boundaryEdgeKeys.has(key))return;
      boundaryEdgeKeys.add(key);
      boundaryPoints.set(ka,a);boundaryPoints.set(kb,b);
      const index=boundaryEdges.length;
      boundaryEdges.push({a:ka,b:kb,used:false});
      if(!boundaryAdjacency.has(ka))boundaryAdjacency.set(ka,[]);
      if(!boundaryAdjacency.has(kb))boundaryAdjacency.set(kb,[]);
      boundaryAdjacency.get(ka).push(index);boundaryAdjacency.get(kb).push(index);
    };
    const addBoundaryLine=line=>{
      let part=[];
      const flush=()=>{
        for(let i=1;i<part.length;i++)addEdge(part[i-1],part[i]);
        part=[];
      };
      for(const point of line){
        if(!Array.isArray(point)||point.length<2)continue;
        const longitude=Number(point[0]),dec=Number(point[1]);
        if(!Number.isFinite(longitude)||!Number.isFinite(dec)||longitude < -180||longitude > 180||dec < -90||dec > 90)continue;
        const ra=wrapRa(longitude);
        if(part.length){
          const prev=part[part.length-1];
          const delta=ra-prev[0];
          if(Math.abs(delta)>180){
            // Keep the 0h/24h seam split exactly as in the original renderer.
            const crossesEast=delta < -180;
            const seam=crossesEast?360:0;
            const otherSeam=crossesEast?0:360;
            const adjustedRa=crossesEast?ra+360:ra-360;
            const fraction=(seam-prev[0])/(adjustedRa-prev[0]);
            const seamDec=prev[1]+fraction*(dec-prev[1]);
            part.push([seam,seamDec]);flush();
            part.push([otherSeam,seamDec],[ra,dec]);
          }else part.push([ra,dec]);
        }else part.push([ra,dec]);
        vertices++;
      }
      flush();
    };
    const renderBoundaryChains=()=>{
      const walk=(start,firstEdge)=>{
        const path=[start];let node=start,edgeIndex=firstEdge;
        while(edgeIndex!==undefined&&!boundaryEdges[edgeIndex].used){
          const edge=boundaryEdges[edgeIndex];edge.used=true;
          node=edge.a===node?edge.b:edge.a;
          path.push(node);
          const available=(boundaryAdjacency.get(node)||[]).filter(i=>!boundaryEdges[i].used);
          if(!available.length)break;
          // Continue through junctions along an unused edge: every source edge
          // is emitted once, with no synthetic connector or repeated segment.
          edgeIndex=available[0];
        }
        return path;
      };
      const emitPath=(start,edge)=>{
        const path=walk(start,edge).map(key=>boundaryPoints.get(key));
        if(path.length>=2){
          overlay.add(A.polyline(path,{color:GV_IAU_BOUNDARY_COLOR,lineWidth:GV_IAU_BOUNDARY_WIDTH,opacity:GV_IAU_BOUNDARY_OPACITY}));
          rendered++;
        }
      };
      // Start trails at odd-degree vertices to minimize path fragmentation.
      for(const [node,edges] of boundaryAdjacency){
        if(edges.length%2===0)continue;
        for(const edge of edges)if(!boundaryEdges[edge].used)emitPath(node,edge);
      }
      // Any remaining edges belong to closed components.
      for(let i=0;i<boundaryEdges.length;i++)if(!boundaryEdges[i].used)emitPath(boundaryEdges[i].a,i);
    };
    let acceptedRingCount=0;
    const addClosedRing=ring=>{
      if(!Array.isArray(ring)||ring.length<4)return;
      const first=ring[0],last=ring[ring.length-1];
      if(!Array.isArray(first)||!Array.isArray(last))return;
      const isClosed=Math.abs(Number(first[0])-Number(last[0]))<1e-8&&Math.abs(Number(first[1])-Number(last[1]))<1e-8;
      if(isClosed)closedRingCount++;else openRingCount++;
      const closed=ring.slice();
      if(!isClosed)closed.push(first);
      addBoundaryLine(closed);acceptedRingCount++;
    };
    for(const feature of data.features){
      const geometry=feature&&feature.geometry;
      if(!geometry||!Array.isArray(geometry.coordinates))continue;
      if(geometry.type==='Polygon'){
        const before=acceptedRingCount;
        geometry.coordinates.forEach(addClosedRing);
        if(acceptedRingCount>before)validFeatures++;
      }else if(geometry.type==='MultiPolygon'){
        const before=acceptedRingCount;
        geometry.coordinates.forEach(poly=>Array.isArray(poly)&&poly.forEach(addClosedRing));
        if(acceptedRingCount>before)validFeatures++;
      }
    }
    renderBoundaryChains();
    if(rendered<80||vertices<1000||validFeatures<80||closedRingCount<80)
      throw new Error('IAU constellation polygons failed closure/geometry validation: segments='+rendered+', vertices='+vertices+', features='+validFeatures+', closedRings='+closedRingCount);
    // Startup Mollweide is a clean sky map; enable IAU zone boundaries on first Random Galaxy.
    overlay.hide();
    const overlays=typeof aladin.getOverlays==='function'?aladin.getOverlays():null;
    const registered=Array.isArray(overlays)?overlays.includes(overlay):null;
    if(registered===false)throw new Error('Aladin did not register the constellation polygon overlay');
    const visibleProbe=data.features.slice(0,20).flatMap(feature=>{
      const rings=feature.geometry?.coordinates||[];
      return rings.flatMap(ring=>ring.map(point=>aladin.world2pix(wrapRa(Number(point[0])),Number(point[1]))).filter(Boolean));
    }).length;
    const constellationNames=Object.freeze({
      And:'ANDROMEDA',Ant:'ANTLIA',Aps:'APUS',Aqr:'AQUARIUS',Aql:'AQUILA',Ara:'ARA',Ari:'ARIES',Aur:'AURIGA',
      Boo:'BOOTES',Cae:'CAELUM',Cam:'CAMELOPARDALIS',Cnc:'CANCER',CVn:'CANES VENATICI',CMa:'CANIS MAJOR',CMi:'CANIS MINOR',
      Cap:'CAPRICORNUS',Car:'CARINA',Cas:'CASSIOPEIA',Cen:'CENTAURUS',Cep:'CEPHEUS',Cet:'CETUS',Cha:'CHAMAELEON',
      Cir:'CIRCINUS',Col:'COLUMBA',Com:'COMA BERENICES',CrA:'CORONA AUSTRALIS',CrB:'CORONA BOREALIS',Crv:'CORVUS',
      Crt:'CRATER',Cru:'CRUX',Cyg:'CYGNUS',Del:'DELPHINUS',Dor:'DORADO',Dra:'DRACO',Equ:'EQUULEUS',Eri:'ERIDANUS',
      For:'FORNAX',Gem:'GEMINI',Gru:'GRUS',Her:'HERCULES',Hor:'HOROLOGIUM',Hya:'HYDRA',Hyi:'HYDRUS',Ind:'INDUS',
      Lac:'LACERTA',Leo:'LEO',LMi:'LEO MINOR',Lep:'LEPUS',Lib:'LIBRA',Lup:'LUPUS',Lyn:'LYNX',Lyr:'LYRA',
      Men:'MENSA',Mic:'MICROSCOPIUM',Mon:'MONOCEROS',Mus:'MUSCA',Nor:'NORMA',Oct:'OCTANS',Oph:'OPHIUCHUS',
      Ori:'ORION',Pav:'PAVO',Peg:'PEGASUS',Per:'PERSEUS',Phe:'PHOENIX',Pic:'PICTOR',Psc:'PISCES',
      PsA:'PISCIS AUSTRINUS',Pup:'PUPPIS',Pyx:'PYXIS',Ret:'RETICULUM',Sge:'SAGITTA',Sgr:'SAGITTARIUS',
      Sco:'SCORPIUS',Scl:'SCULPTOR',Sct:'SCUTUM',Ser:'SERPENS',Sex:'SEXTANS',Tau:'TAURUS',Tel:'TELESCOPIUM',
      Tri:'TRIANGULUM',TrA:'TRIANGULUM AUSTRALE',Tuc:'TUCANA',UMa:'URSA MAJOR',UMi:'URSA MINOR',
      Vel:'VELA',Vir:'VIRGO',Vol:'VOLANS',Vul:'VULPECULA'
    });
    // Official IAU Delporte zones, Roman (1987), CDS VI/42, epoch B1875.
    const GV_IAU_VI42_SPANS=[["0:00:00","24:00:00","88:00","UMi"],["8:00:00","14:30:00","86:30","UMi"],["21:00:00","23:00:00","86:10","UMi"],["18:00:00","21:00:00","86:00","UMi"],["0:00:00","8:00:00","85:00","Cep"],["9:10:00","10:40:00","82:00","Cam"],["0:00:00","5:00:00","80:00","Cep"],["10:40:00","14:30:00","80:00","Cam"],["17:30:00","18:00:00","80:00","UMi"],["20:10:00","21:00:00","80:00","Dra"],["0:00:00","3:30:30","77:00","Cep"],["11:30:00","13:35:00","77:00","Cam"],["16:32:00","17:30:00","75:00","UMi"],["20:10:00","20:40:00","75:00","Cep"],["7:58:00","9:10:00","73:30","Cam"],["9:10:00","11:20:00","73:30","Dra"],["13:00:00","16:32:00","70:00","UMi"],["3:06:00","3:25:00","68:00","Cas"],["20:25:00","20:40:00","67:00","Dra"],["11:20:00","12:00:00","66:30","Dra"],["0:00:00","0:20:00","66:00","Cep"],["14:00:00","15:40:00","66:00","UMi"],["23:35:00","24:00:00","66:00","Cep"],["12:00:00","13:30:00","64:00","Dra"],["13:30:00","14:25:00","63:00","Dra"],["23:10:00","23:35:00","63:00","Cep"],["6:06:00","7:00:00","62:00","Cam"],["20:00:00","20:25:00","61:30","Dra"],["20:32:12","20:36:00","60:55","Cep"],["7:00:00","7:58:00","60:00","Cam"],["7:58:00","8:25:00","60:00","UMa"],["19:46:00","20:00:00","59:30","Dra"],["20:00:00","20:32:12","59:30","Cep"],["22:52:00","23:10:00","59:05","Cep"],["0:00:00","2:26:00","58:30","Cas"],["19:25:00","19:46:00","58:00","Dra"],["1:42:00","1:54:30","57:30","Cas"],["2:26:00","3:06:00","57:00","Cas"],["3:06:00","3:10:00","57:00","Cam"],["22:19:00","22:52:00","56:15","Cep"],["5:00:00","6:06:00","56:00","Cam"],["14:02:00","14:25:00","55:30","UMa"],["14:25:00","19:25:00","55:30","Dra"],["3:10:00","3:20:00","55:00","Cam"],["22:08:00","22:19:00","55:00","Cep"],["20:36:00","21:58:00","54:50","Cep"],["0:00:00","1:42:00","54:00","Cas"],["6:06:00","6:30:00","54:00","Lyn"],["12:05:00","13:30:00","53:00","UMa"],["15:15:00","15:45:00","53:00","Dra"],["21:58:00","22:08:00","52:45","Cep"],["3:20:00","5:00:00","52:30","Cam"],["22:52:00","23:20:00","52:30","Cas"],["15:45:00","17:00:00","51:30","Dra"],["2:02:30","2:31:00","50:30","Per"],["17:00:00","18:14:00","50:30","Dra"],["0:00:00","1:22:00","50:00","Cas"],["1:22:00","1:40:00","50:00","Per"],["6:30:00","6:48:00","50:00","Lyn"],["23:20:00","24:00:00","50:00","Cas"],["13:30:00","14:02:00","48:30","UMa"],["0:00:00","1:07:00","48:00","Cas"],["23:35:00","24:00:00","48:00","Cas"],["18:10:30","18:14:00","47:30","Her"],["18:14:00","19:05:00","47:30","Dra"],["19:05:00","19:10:00","47:30","Cyg"],["1:40:00","2:02:30","47:00","Per"],["8:25:00","9:10:00","47:00","UMa"],["0:10:00","0:52:00","46:00","Cas"],["12:00:00","12:05:00","45:00","UMa"],["6:48:00","7:22:00","44:30","Lyn"],["21:54:30","21:58:00","44:00","Cyg"],["21:52:30","21:54:30","43:45","Cyg"],["19:10:00","19:24:00","43:30","Cyg"],["9:10:00","10:10:00","42:00","UMa"],["10:10:00","10:47:00","40:00","UMa"],["15:26:00","15:45:00","40:00","Boo"],["15:45:00","16:20:00","40:00","Her"],["9:15:00","9:35:00","39:45","Lyn"],["0:00:00","2:31:00","36:45","And"],["2:31:00","2:34:00","36:45","Per"],["19:21:30","19:24:00","36:30","Lyr"],["4:30:00","4:41:30","36:00","Per"],["21:44:00","21:52:30","36:00","Cyg"],["21:52:30","22:00:00","36:00","Lac"],["6:32:00","7:22:00","35:30","Aur"],["7:22:00","7:45:00","35:30","Lyn"],["0:00:00","2:00:00","35:00","And"],["22:00:00","22:49:00","35:00","Lac"],["22:49:00","22:52:00","34:30","Lac"],["22:52:00","23:30:00","34:30","And"],["2:34:00","2:43:00","34:00","Per"],["10:47:00","11:00:00","34:00","UMa"],["12:00:00","12:20:00","34:00","CVn"],["7:45:00","9:15:00","33:30","Lyn"],["9:15:00","9:53:00","33:30","LMi"],["0:43:00","1:24:30","33:00","And"],["15:11:00","15:26:00","33:00","Boo"],["23:30:00","23:45:00","32:05","And"],["12:20:00","13:15:00","32:00","CVn"],["23:45:00","24:00:00","31:20","And"],["13:57:30","14:02:00","30:45","CVn"],["2:25:00","2:43:00","30:40","Tri"],["2:43:00","4:30:00","30:40","Per"],["4:30:00","4:45:00","30:00","Aur"],["18:10:30","19:21:30","30:00","Lyr"],["11:00:00","12:00:00","29:00","UMa"],["19:40:00","20:55:00","29:00","Cyg"],["4:45:00","5:53:00","28:30","Aur"],["9:53:00","10:30:00","28:30","LMi"],["13:15:00","13:57:30","28:30","CVn"],["0:00:00","0:04:00","28:00","And"],["1:24:30","1:40:00","28:00","Tri"],["5:53:00","6:32:00","28:00","Aur"],["7:53:00","8:00:00","28:00","Gem"],["20:55:00","21:44:00","28:00","Cyg"],["19:15:30","19:40:00","27:30","Cyg"],["1:55:00","2:25:00","27:15","Tri"],["16:10:00","16:20:00","27:00","CrB"],["15:05:00","15:11:00","26:00","Boo"],["15:11:00","16:10:00","26:00","CrB"],["18:22:00","18:52:00","26:00","Lyr"],["10:45:00","11:00:00","25:30","LMi"],["18:52:00","19:15:30","25:30","Lyr"],["1:40:00","1:55:00","25:00","Tri"],["0:43:00","0:51:00","23:45","Psc"],["10:30:00","10:45:00","23:30","LMi"],["21:15:00","21:25:00","23:30","Vul"],["5:42:00","5:53:00","22:50","Tau"],["0:04:00","0:08:30","22:00","And"],["15:55:00","16:02:00","22:00","Ser"],["5:53:00","6:13:00","21:30","Gem"],["19:50:00","20:15:00","21:15","Vul"],["18:52:00","19:15:00","21:05","Vul"],["0:08:30","0:51:00","21:00","And"],["20:15:00","20:34:00","20:30","Vul"],["7:48:30","7:53:00","20:00","Gem"],["20:34:00","21:15:00","19:30","Vul"],["19:15:00","19:50:00","19:10","Vul"],["3:17:00","3:22:00","19:00","Ari"],["18:52:00","19:00:00","18:30","Sge"],["5:42:00","5:46:00","18:00","Ori"],["6:13:00","6:18:30","17:30","Gem"],["19:00:00","19:50:00","16:10","Sge"],["4:58:00","5:20:00","16:00","Tau"],["15:55:00","16:05:00","16:00","Her"],["19:50:00","20:15:00","15:45","Sge"],["4:37:00","4:58:00","15:30","Tau"],["5:20:00","5:36:00","15:30","Tau"],["12:50:00","13:30:00","15:00","Com"],["17:15:00","18:15:00","14:20","Her"],["11:52:00","12:50:00","14:00","Com"],["7:30:00","7:48:30","13:30","Gem"],["16:45:00","17:15:00","12:50","Her"],["0:00:00","0:08:30","12:30","Peg"],["5:36:00","5:46:00","12:30","Tau"],["7:00:00","7:30:00","12:30","Gem"],["21:07:00","21:20:00","12:30","Peg"],["6:18:30","6:56:00","12:00","Gem"],["18:15:00","18:52:00","12:00","Her"],["20:52:30","21:03:00","11:50","Del"],["21:03:00","21:07:00","11:50","Peg"],["11:31:00","11:52:00","11:00","Leo"],["6:14:30","6:18:30","10:00","Ori"],["6:56:00","7:00:00","10:00","Gem"],["7:48:30","7:55:30","10:00","Cnc"],["23:50:00","24:00:00","10:00","Peg"],["1:40:00","3:17:00","9:55","Ari"],["20:08:30","20:18:00","8:30","Del"],["13:30:00","15:05:00","8:00","Boo"],["22:45:00","23:50:00","7:30","Peg"],["7:55:30","9:15:00","7:00","Cnc"],["9:15:00","10:45:00","7:00","Leo"],["18:15:00","18:39:44","6:15","Oph"],["18:39:44","18:52:00","6:15","Aql"],["20:50:00","20:52:30","6:00","Del"],["7:00:00","7:01:00","5:30","CMi"],["18:15:00","18:25:30","4:30","Ser"],["16:05:00","16:45:00","4:00","Her"],["18:15:00","18:25:30","3:00","Oph"],["21:28:00","21:40:00","2:45","Peg"],["0:00:00","2:00:00","2:00","Psc"],["18:35:00","18:52:00","2:00","Ser"],["20:18:00","20:50:00","2:00","Del"],["20:50:00","21:20:00","2:00","Equ"],["21:20:00","21:28:00","2:00","Peg"],["22:00:00","22:45:00","2:00","Peg"],["21:40:00","22:00:00","1:45","Peg"],["7:01:00","7:12:00","1:30","CMi"],["3:35:00","4:37:00","0:00","Tau"],["4:37:00","4:40:00","0:00","Ori"],["7:12:00","8:05:00","0:00","CMi"],["14:40:00","15:05:00","0:00","Vir"],["17:50:00","18:15:00","0:00","Oph"],["2:39:00","3:17:00","-1:45","Cet"],["3:17:00","3:35:00","-1:45","Tau"],["15:05:00","16:16:00","-3:15","Ser"],["4:40:00","5:05:00","-4:00","Ori"],["5:50:00","6:14:30","-4:00","Ori"],["17:50:00","17:58:00","-4:00","Ser"],["18:15:00","18:35:00","-4:00","Ser"],["18:35:00","18:52:00","-4:00","Aql"],["22:45:00","23:50:00","-4:00","Psc"],["10:45:00","11:31:00","-6:00","Leo"],["11:31:00","11:50:00","-6:00","Vir"],["0:00:00","0:20:00","-7:00","Psc"],["23:50:00","24:00:00","-7:00","Psc"],["14:15:00","14:40:00","-8:00","Vir"],["15:55:00","16:16:00","-8:00","Oph"],["20:00:00","20:32:00","-9:00","Aql"],["21:20:00","21:52:00","-9:00","Aqr"],["17:10:00","17:58:00","-10:00","Oph"],["5:50:00","8:05:00","-11:00","Mon"],["4:55:00","5:05:00","-11:00","Eri"],["5:05:00","5:50:00","-11:00","Ori"],["8:05:00","8:22:00","-11:00","Hya"],["9:35:00","10:45:00","-11:00","Sex"],["11:50:00","12:50:00","-11:00","Vir"],["17:35:00","17:40:00","-11:40","Oph"],["18:52:00","20:00:00","-12:02","Aql"],["4:50:00","4:55:00","-14:30","Eri"],["20:32:00","21:20:00","-15:00","Aqr"],["17:10:00","18:15:00","-16:00","Ser"],["18:15:00","18:52:00","-16:00","Sct"],["8:22:00","8:35:00","-17:00","Hya"],["16:16:00","16:22:30","-18:15","Oph"],["8:35:00","9:05:00","-19:00","Hya"],["10:45:00","10:50:00","-19:00","Crt"],["16:16:00","16:22:30","-19:15","Sco"],["15:40:00","15:55:00","-20:00","Lib"],["12:35:00","12:50:00","-22:00","Crv"],["12:50:00","14:15:00","-22:00","Vir"],["9:05:00","9:45:00","-24:00","Hya"],["1:40:00","2:39:00","-24:23","Cet"],["2:39:00","3:45:00","-24:23","Eri"],["10:50:00","11:50:00","-24:30","Crt"],["11:50:00","12:35:00","-24:30","Crv"],["14:15:00","14:55:00","-24:30","Lib"],["16:16:00","16:45:00","-24:35","Oph"],["0:00:00","1:40:00","-25:30","Cet"],["21:20:00","21:52:00","-25:30","Cap"],["21:52:00","23:50:00","-25:30","Aqr"],["23:50:00","24:00:00","-25:30","Cet"],["9:45:00","10:15:00","-26:30","Hya"],["4:42:00","4:50:00","-27:15","Eri"],["4:50:00","6:07:00","-27:15","Lep"],["20:00:00","21:20:00","-28:00","Cap"],["10:15:00","10:35:00","-29:10","Hya"],["12:35:00","14:55:00","-29:30","Hya"],["14:55:00","15:40:00","-29:30","Lib"],["15:40:00","16:00:00","-29:30","Sco"],["4:35:00","4:42:00","-30:00","Eri"],["16:45:00","17:36:00","-30:00","Oph"],["17:36:00","17:50:00","-30:00","Sgr"],["10:35:00","10:50:00","-31:10","Hya"],["6:07:00","7:22:00","-33:00","CMa"],["12:15:00","12:35:00","-33:00","Hya"],["10:50:00","12:15:00","-35:00","Hya"],["3:30:00","3:45:00","-36:00","For"],["8:22:00","9:22:00","-36:45","Pyx"],["4:16:00","4:35:00","-37:00","Eri"],["17:50:00","19:10:00","-37:00","Sgr"],["21:20:00","23:00:00","-37:00","PsA"],["23:00:00","23:20:00","-37:00","Scl"],["3:00:00","3:30:00","-39:35","For"],["9:22:00","11:00:00","-39:45","Ant"],["0:00:00","1:40:00","-40:00","Scl"],["1:40:00","3:00:00","-40:00","For"],["3:52:00","4:16:00","-40:00","Eri"],["23:20:00","24:00:00","-40:00","Scl"],["14:10:00","14:55:00","-42:00","Cen"],["15:40:00","16:00:00","-42:00","Lup"],["16:00:00","16:25:15","-42:00","Sco"],["4:50:00","5:00:00","-43:00","Cae"],["5:00:00","6:35:00","-43:00","Col"],["8:00:00","8:22:00","-43:00","Pup"],["3:25:00","3:52:00","-44:00","Eri"],["16:25:15","17:50:00","-45:30","Sco"],["17:50:00","19:10:00","-45:30","CrA"],["19:10:00","20:20:00","-45:30","Sgr"],["20:20:00","21:20:00","-45:30","Mic"],["3:00:00","3:25:00","-46:00","Eri"],["4:30:00","4:50:00","-46:30","Cae"],["15:20:00","15:40:00","-48:00","Lup"],["0:00:00","2:20:00","-48:10","Phe"],["2:40:00","3:00:00","-49:00","Eri"],["4:05:00","4:16:00","-49:00","Hor"],["4:16:00","4:30:00","-49:00","Cae"],["21:20:00","22:00:00","-50:00","Gru"],["6:00:00","8:00:00","-50:45","Pup"],["8:00:00","8:10:00","-50:45","Vel"],["2:25:00","2:40:00","-51:00","Eri"],["3:50:00","4:05:00","-51:00","Hor"],["0:00:00","1:50:00","-51:30","Phe"],["6:00:00","6:10:00","-52:30","Car"],["8:10:00","8:27:00","-53:00","Vel"],["3:30:00","3:50:00","-53:10","Hor"],["3:50:00","4:00:00","-53:10","Dor"],["0:00:00","1:35:00","-53:30","Phe"],["2:10:00","2:25:00","-54:00","Eri"],["4:30:00","5:00:00","-54:00","Pic"],["15:03:00","15:20:00","-54:00","Lup"],["8:27:00","8:50:00","-54:30","Vel"],["6:10:00","6:30:00","-55:00","Car"],["11:50:00","12:50:00","-55:00","Cen"],["14:10:00","15:03:00","-55:00","Lup"],["15:03:00","15:20:00","-55:00","Nor"],["4:00:00","4:20:00","-56:30","Dor"],["8:50:00","11:00:00","-56:30","Vel"],["11:00:00","11:15:00","-56:30","Cen"],["17:30:00","18:00:00","-57:00","Ara"],["18:00:00","20:20:00","-57:00","Tel"],["22:00:00","23:20:00","-57:00","Gru"],["3:12:00","3:30:00","-57:30","Hor"],["5:00:00","5:30:00","-57:30","Pic"],["6:30:00","6:50:00","-58:00","Car"],["0:00:00","1:20:00","-58:30","Phe"],["1:20:00","2:10:00","-58:30","Eri"],["23:20:00","24:00:00","-58:30","Phe"],["4:20:00","4:35:00","-59:00","Dor"],["15:20:00","16:25:15","-60:00","Nor"],["20:20:00","21:20:00","-60:00","Ind"],["5:30:00","6:00:00","-61:00","Pic"],["15:10:00","15:20:00","-61:00","Cir"],["16:25:15","16:35:00","-61:00","Ara"],["14:55:00","15:10:00","-63:35","Cir"],["16:35:00","16:45:00","-63:35","Ara"],["6:00:00","6:50:00","-64:00","Pic"],["6:50:00","9:02:00","-64:00","Car"],["11:15:00","11:50:00","-64:00","Cen"],["11:50:00","12:50:00","-64:00","Cru"],["12:50:00","14:32:00","-64:00","Cen"],["13:30:00","13:40:00","-65:00","Cir"],["16:45:00","16:50:00","-65:00","Ara"],["2:10:00","3:12:00","-67:30","Hor"],["3:12:00","4:35:00","-67:30","Ret"],["14:45:00","14:55:00","-67:30","Cir"],["16:50:00","17:30:00","-67:30","Ara"],["17:30:00","18:00:00","-67:30","Pav"],["22:00:00","23:20:00","-67:30","Tuc"],["4:35:00","6:35:00","-70:00","Dor"],["13:40:00","14:45:00","-70:00","Cir"],["14:45:00","17:00:00","-70:00","TrA"],["0:00:00","1:20:00","-75:00","Tuc"],["3:30:00","4:35:00","-75:00","Hyi"],["6:35:00","9:02:00","-75:00","Vol"],["9:02:00","11:15:00","-75:00","Car"],["11:15:00","13:40:00","-75:00","Mus"],["18:00:00","21:20:00","-75:00","Pav"],["21:20:00","23:20:00","-75:00","Ind"],["23:20:00","24:00:00","-75:00","Tuc"],["0:45:00","1:20:00","-76:00","Tuc"],["0:00:00","3:30:00","-82:30","Hyi"],["7:40:00","13:40:00","-82:30","Cha"],["13:40:00","18:00:00","-82:30","Aps"],["3:30:00","7:40:00","-85:00","Men"],["0:00:00","24:00:00","-90:00","Oct"]];
    const GV_IAU_ABBR_NAMES={"And":"Andromeda","Ant":"Antlia","Aps":"Apus","Aqr":"Aquarius","Aql":"Aquila","Ara":"Ara","Ari":"Aries","Aur":"Auriga","Boo":"Bootes","Cae":"Caelum","Cam":"Camelopardalis","Cnc":"Cancer","CVn":"Canes Venatici","CMa":"Canis Major","CMi":"Canis Minor","Cap":"Capricornus","Car":"Carina","Cas":"Cassiopeia","Cen":"Centaurus","Cep":"Cepheus","Cet":"Cetus","Cha":"Chamaeleon","Cir":"Circinus","Col":"Columba","Com":"Coma Berenices","CrA":"Corona Australis","CrB":"Corona Borealis","Crv":"Corvus","Crt":"Crater","Cru":"Crux","Cyg":"Cygnus","Del":"Delphinus","Dor":"Dorado","Dra":"Draco","Equ":"Equuleus","Eri":"Eridanus","For":"Fornax","Gem":"Gemini","Gru":"Grus","Her":"Hercules","Hor":"Horologium","Hya":"Hydra","Hyi":"Hydrus","Ind":"Indus","Lac":"Lacerta","Leo":"Leo","LMi":"Leo Minor","Lep":"Lepus","Lib":"Libra","Lup":"Lupus","Lyn":"Lynx","Lyr":"Lyra","Men":"Mensa","Mic":"Microscopium","Mon":"Monoceros","Mus":"Musca","Nor":"Norma","Oct":"Octans","Oph":"Ophiuchus","Ori":"Orion","Pav":"Pavo","Peg":"Pegasus","Per":"Perseus","Phe":"Phoenix","Pic":"Pictor","Psc":"Pisces","PsA":"Piscis Austrinus","Pup":"Puppis","Pyx":"Pyxis","Ret":"Reticulum","Sge":"Sagitta","Sgr":"Sagittarius","Sco":"Scorpius","Scl":"Sculptor","Sct":"Scutum","Ser":"Serpens","Sex":"Sextans","Tau":"Taurus","Tel":"Telescopium","Tri":"Triangulum","TrA":"Triangulum Australe","Tuc":"Tucana","UMa":"Ursa Major","UMi":"Ursa Minor","Vel":"Vela","Vir":"Virgo","Vol":"Volans","Vul":"Vulpecula"};
    const gvRad=Math.PI/180,gvArcsec=gvRad/3600,gvT=-1.25;
    const gvZeta=(2306.2181*gvT+.30188*gvT*gvT+.017998*gvT*gvT*gvT)*gvArcsec;
    const gvZ=(2306.2181*gvT+1.09468*gvT*gvT+.018203*gvT*gvT*gvT)*gvArcsec;
    const gvTheta=(2004.3109*gvT-.42665*gvT*gvT-.041833*gvT*gvT*gvT)*gvArcsec;
    function gvJ2000ToB1875(ra,dec){
      const xra=ra*gvRad,xdec=dec*gvRad;
      const x=Math.cos(xdec)*Math.sin(xra+gvZeta);
      const y=Math.cos(gvTheta)*Math.cos(xdec)*Math.cos(xra+gvZeta)-Math.sin(gvTheta)*Math.sin(xdec);
      const z=Math.sin(gvTheta)*Math.cos(xdec)*Math.cos(xra+gvZeta)+Math.cos(gvTheta)*Math.sin(xdec);
      return {ra:((Math.atan2(x,y)+gvZ)/gvRad+360)%360,dec:Math.asin(Math.max(-1,Math.min(1,z)))/gvRad};
    }
    function gvHours(s){const p=String(s).split(':').map(Number);return (p[0]||0)+(p[1]||0)/60+(p[2]||0)/3600;}
    function gvDegrees(s){const raw=String(s),sign=raw.startsWith('-')?-1:1,p=raw.replace(/^[+-]/,'').split(':').map(Number);return sign*((p[0]||0)+(p[1]||0)/60+(p[2]||0)/3600);}
    const gvVi42Rows=GV_IAU_VI42_SPANS.map(v=>({lo:gvHours(v[0]),hi:gvHours(v[1]),dec:gvDegrees(v[2]),abbr:v[3]}));
    function getConstellationAt(ra,dec){
      ra=Number(ra);dec=Number(dec);
      if(!Number.isFinite(ra)||!Number.isFinite(dec)||dec < -90||dec > 90)return null;
      const p=gvJ2000ToB1875(((ra%360)+360)%360,dec),h=p.ra/15;
      for(const row of gvVi42Rows)if(h>=row.lo&&h<row.hi&&p.dec>=row.dec)return GV_IAU_ABBR_NAMES[row.abbr]||row.abbr;
      return null;
    }
    window.GalaxyViewerConstellationRegions=Object.freeze({
      VERSION:'0006',classificationSource:'IAU Roman 1987 CDS VI/42 B1875',featureCount:data.features.length,renderedFeatureCount:validFeatures,getConstellationAt,
      segmentCount:rendered,vertexCount:vertices,closedRingCount,openRingCount,
      visibleProbeCount:visibleProbe,coordinateFrame:'J2000/ICRS',
      geometryType:'closed IAU constellation polygons',lineWidth:GV_IAU_BOUNDARY_WIDTH,
      opacity:GV_IAU_BOUNDARY_OPACITY,overlayRegistered:registered,overlay
    });
    console.info('GV IAU CONSTELLATION POLYGONS RENDERED',window.GalaxyViewerConstellationRegions);
    if(visibleProbe===0)console.info('GV IAU BOUNDARIES: attached successfully; sample points are outside the current field of view. Zoom out to see the full-sky boundaries.');
  }catch(error){
    window.GalaxyViewerConstellationRegions={VERSION:'0003',error:String(error)};
    console.error('GV IAU CONSTELLATION REGIONS FAILED',error);
  }
})();

if(window.GalaxyViewerHeadsUpDisplay?.VERSION!=='0005'||typeof window.GalaxyViewerHeadsUpDisplay.mount!=='function')throw new Error('HEADS-UP DISPLAY 0004 EXPORT MISSING');
if(typeof window.GalaxyRandomTravelPresentation?.mount!=='function')throw new Error('RANDOM TRAVEL PRESENTATION EXPORT MISSING');
if((window.GalaxyDestinationPresentation?.VERSION!=='0094'||window.GalaxyDestinationPresentation?.BUILD!=='0385'||typeof window.GalaxyDestinationPresentation.mount!=='function'))throw new Error('DESTINATION PRESENTATION 0094 BUILD 0385 EXPORT MISSING');
// Navigator is presentation: mount immediately. Route preparation must never block its appearance.
const earlyNavigationHost=document.getElementById('gv-navigation-host');
if(!earlyNavigationHost)throw new Error('REQUIRED HOST MISSING: navigation');
const galaxyNavigator=window.GalaxyNavigator.mount(earlyNavigationHost,{
    onBack:()=>navigateBack(),
    onRandom:()=>{gvSetTripCycle(true);return navigateRandom()},
    onForward:()=>navigateForward(),
    onSelectSurveyIndex:(index)=>gvNavigateSurveyIndex(Number(index)).catch(error=>console.error('GV SURVEY DIRECT SELECT FAILED',error))
});
// References acquired at immediate Navigator mount.
galaxyNavigator.setEnabled({back:false,random:false,forward:false});
galaxyNavigator.setBusy(true);
galaxyNavigator.setStart?.(true);

const gvVersionReadout=document.createElement('div');
gvVersionReadout.id='gv-version-readout';
gvVersionReadout.textContent=`${VERSION.replace(/^GV-beta-/,'')}   BLD ${GV200001_BUILD}   RT ${GV_RUNTIME}`;
Object.assign(gvVersionReadout.style,{position:'fixed',left:'50%',bottom:'59px',transform:'translate(-50%,50%)',display:'block',width:'min(430px,calc(100vw - 20px))',height:'8px',font:'400 8px/8px "GV Space Age",sans-serif',letterSpacing:'.3px',color:'#9edcff',textAlign:'center',margin:'0',padding:'0',border:'0',background:'transparent',boxShadow:'none',pointerEvents:'none',zIndex:'7361'});
document.body.appendChild(gvVersionReadout);


// ============================================================================
// SECTION 020 — MINIMAL ALADIN BOOT GATE
// ECO: GV200-001
// ============================================================================
if(!aladin)throw new Error('ALADIN VIEWER INITIALIZATION FAILED');


// ============================================================================
// SECTION 021 — DOM HOST ACQUISITION
// ECO: GV200-001
// ============================================================================
const hosts=Object.freeze({
    hamburger:document.getElementById('gv-hamburger-host'),
    coordinate:document.getElementById('gv-coordinate-host'),
    target:document.getElementById('gv-target-host'),
    navigation:document.getElementById('gv-navigation-host')
});


// ============================================================================
// SECTION 022 — DOM HOST VALIDATION
// ECO: GV200-001
// ============================================================================
for(const [name,host] of Object.entries(hosts)){
    if(!host)throw new Error(`REQUIRED HOST MISSING: ${name}`);
}


// ============================================================================
// SECTION 023 — HAMBURGER 0007 INITIALIZATION
// ECO: GV200-001
// ============================================================================
const GV_ABOUT_URL='https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@d85d91201ea52aa6524a62394fc81b450b15ac23/viewer/modules/about/gv-about-presentation-0013.js';
let gvAboutPromise=null;
async function gvOpenAbout(){
    hamburger?.close?.();
    if(!gvAboutPromise)gvAboutPromise=loadScript(fresh(GV_ABOUT_URL)).then(()=>{
        if(window.GalaxyViewerAbout?.VERSION!=='0013'||typeof window.GalaxyViewerAbout.mount!=='function')throw new Error('ABOUT PRESENTATION 0013 EXPORT MISSING');
        return window.GalaxyViewerAbout.mount(document.getElementById('aladin-cosmic-command-test'));
    }).catch(error=>{gvAboutPromise=null;throw error});
    (await gvAboutPromise).open();
}

let gvGridEnabled=false;
let gvConstellationPromise=null;
let gvOverlayManualOverride=false;
let gvFirstRandomOverlayRevealPending=true;
function gvSetConstellationsEnabled(enabled){
    if(!gvConstellationPromise)gvConstellationPromise=window.GalaxyViewerConstellationOverlay.mount(aladin).catch(error=>{gvConstellationPromise=null;console.error('CONSTELLATION OVERLAY INIT FAILED',error);throw error});
    gvConstellationPromise.then(layer=>{
        layer.setEnabled(!!enabled);
        const center=aladin.getRaDec?.();
        const ra=Number(Array.isArray(center)?center[0]:(center?.ra??center?.[0]));
        const dec=Number(Array.isArray(center)?center[1]:(center?.dec??center?.[1]));
        const name=Number.isFinite(ra)&&Number.isFinite(dec)?window.GalaxyViewerConstellationRegions?.getConstellationAt?.(ra,dec):null;
        layer.setCenterConstellation(name||null);
    }).catch(error=>console.error('CONSTELLATION TOGGLE FAILED',error));
}
function gvSetSkyOverlaysEnabled(enabled){
    const on=!!enabled;
    gvConstellationsActive=on;
    if(on)gvStartConstellationPolling();else gvStopConstellationPolling();
    gvSetConstellationsEnabled(on);
    const zones=window.GalaxyViewerConstellationRegions?.overlay;
    try{if(on)zones?.show?.();else zones?.hide?.()}catch(error){console.warn('GV IAU ZONE TOGGLE FAILED',error)}
}
const hamburger=window.GalaxyViewerHamburgerMenu.init({
    host:hosts.hamburger,
    onMenuAction(action){
        if(action==='CONSTELLATIONS ON'||action==='CONSTELLATIONS OFF'){
            gvOverlayManualOverride=true;
            gvSetSkyOverlaysEnabled(action==='CONSTELLATIONS ON');
        }
        if(action==='GRID'){
            gvGridEnabled=!gvGridEnabled;
            try{aladin.setCooGrid?.({enabled:gvGridEnabled,color:'#79DFFF',opacity:.64,thickness:1,labelSize:12})}catch(error){console.error('GV GRID TOGGLE FAILED',error)}
        }
        if(action==='RETICLE OFF'||action==='RETICLE ON'){
            gvSetReticleEnabled(action==='RETICLE ON');
        }
        if(action==='ABOUT'){
            gvOpenAbout().catch(error=>console.error('GALAXY VIEWER ABOUT OPEN FAILED',error));
        }
    },
    onProjectionSelected(name,detail){
        if(typeof aladin.setProjection==='function')aladin.setProjection(detail.code);
    }
});
hamburger.root.style.position='absolute';
hamburger.root.style.inset='0';
hamburger.root.style.width='100%';
hamburger.root.style.height='100%';
hamburger.root.style.pointerEvents='none';
hamburger.menuButton.style.pointerEvents='auto';
// BUILD 0162: keep the initial white sky map clean; first Random Galaxy reveals the sky overlays.
hamburger.root.__gvConstellationsEnabled=false;
hamburger.root.querySelector('[data-gv-menu-action="CONSTELLATIONS"] .gv-reticle-mini')?.classList.remove('gv-on');
hamburger.root.querySelector('[data-gv-menu-action="CONSTELLATIONS"] .gv-viewer-menu-label')?.setAttribute('aria-pressed','false');

// ============================================================================
// SECTION 024 — COORDINATE OVERLAY 0008 INITIALIZATION
// ECO: GV200-001
// ============================================================================
let coordinate=null;
try{
    if(window.GalaxyCoordinateOverlay?.mount){
        coordinate=window.GalaxyCoordinateOverlay.mount(hosts.coordinate,{});
        coordinate.ready.then(()=>{
            coordinate.setFrame('ICRSd');
            coordinate.update(HOME.ra,HOME.dec);
        }).catch(error=>console.error('COORDINATE OVERLAY READY FAILED',error));
    }
}catch(error){console.error('COORDINATE OVERLAY MOUNT FAILED',error)}
function gvSyncCoordinateFromAladin(){
    if(window.GV_NAV_BACKGROUND_SUSPENDED)return;
    try{
        const size=aladin.getSize?.(),center=Array.isArray(size)&&size.length>=2?aladin.pix2world?.(Number(size[0])/2,Number(size[1])/2):aladin.getRaDec?.();
        if(coordinate&&Array.isArray(center)&&Number.isFinite(Number(center[0]))&&Number.isFinite(Number(center[1])))coordinate.update(Number(center[0]),Number(center[1]));
    }catch(_){}
}
// BUILD 0013: coordinate readback does not need to poll Aladin every rendered frame.
// Limit getSize/pix2world/DOM updates to 10 Hz to reduce persistent main-thread work.
// BUILD 0036 REPAIR REVISION 2: keep coordinate readback out of the zoom animation hot path.
// Release validation now requires the active coordinate overlay 0008 pin.
// Build identity is validated against the active release pointer 0036.
// Coordinate readback is throttled and suspended while the zoom slider is driving FOV.
setInterval(()=>{if(document.visibilityState!=='visible'||gvZoomInteractionActive||window.GV_NAV_BACKGROUND_SUSPENDED)return;gvSyncCoordinateFromAladin()},250);


// ============================================================================
// SECTION 025 — TARGET / PROVIDER SURVEY 0006 INITIALIZATION
// ECO: GV200-001 BUILD 0072
// ============================================================================
const target=await window.GalaxyViewerTargetSimbad.init({
    host:hosts.target,
    aladin,
    onSelectProvider:(provider)=>gvSelectSurveyProvider(provider).catch(error=>console.error('GV SURVEY SELECT FAILED',error)),
    onExitSurvey:()=>gvExitSurveyMode()
});
if(typeof target.setProviders!=='function')throw new Error('TARGET SURVEY 0007 API MISMATCH: setProviders() MISSING');
target.button.style.pointerEvents='auto';
target.button.tabIndex=0;
target.button.setAttribute('aria-label','TARGET');
target.button.title='TARGET';

// Diagnostics module removed from the production runtime.



// ============================================================================
// SECTION 026 — DIAGNOSTICS 0019 INITIALIZATION
// ECO: GV200-001
// ============================================================================
const diagnostics=null;


// ============================================================================
// SECTION 027 — NAVIGATION RUNTIME CONTRACT
// ECO: GV200-001
// ============================================================================
const navigationRuntime=window.GalaxyRouteEngine;
if(typeof navigationRuntime.initialize!=='function')throw new Error('NAVIGATION initialize() MISSING');
if(typeof navigationRuntime.snapshot!=='function')throw new Error('NAVIGATION snapshot() MISSING');


// ============================================================================
// SECTION 028 — NAVIGATION RUNTIME INITIALIZATION
// ECO: GV200-001
// ============================================================================
const navigationState=await navigationRuntime.initialize();


// ============================================================================
// SECTION 029 — NAVIGATION RUNTIME STATE GATE
// ECO: GV200-001
// ============================================================================
const runtimeState=navigationRuntime.snapshot();
if(runtimeState.phase!=='READY')throw new Error(`NAVIGATION NOT READY: ${runtimeState.phase}`);
if(runtimeState.active!==100)throw new Error(`NAVIGATION ACTIVE INVALID: ${runtimeState.active}`);
if(runtimeState.reserve!==30)throw new Error(`NAVIGATION RESERVE INVALID: ${runtimeState.reserve}`);
if(runtimeState.excluded!==130)throw new Error(`NAVIGATION EXCLUSION INVALID: ${runtimeState.excluded}`);
galaxyNavigator.setBusy(false);
galaxyNavigator.setEnabled({back:false,random:true,forward:false});
galaxyNavigator.setStart?.(true);

// BUILD 0070 — provider Survey source is the already-loaded release master catalog.
// Preserve catalog order by catalogKey/catalogIndex: no Monte Carlo shuffle in Survey mode.
const GV_SURVEY_PROVIDER_META=Object.freeze({
    HUBBLE:Object.freeze({label:'HUBBLE',icon:globalThis.GVProviderArtwork.icon('HUBBLE')}),
    JWST:Object.freeze({label:'JWST',icon:globalThis.GVProviderArtwork.icon('JWST')}),
    CHANDRA:Object.freeze({label:'CHANDRA',icon:globalThis.GVProviderArtwork.icon('CHANDRA')}),
    ESO:Object.freeze({label:'ESO',icon:globalThis.GVProviderArtwork.icon('ESO')}),
    NOIRLAB:Object.freeze({label:'NOIRLAB',icon:globalThis.GVProviderArtwork.icon('NOIRLAB')}),
    SPITZER:Object.freeze({label:'SPITZER',icon:globalThis.GVProviderArtwork.icon('SPITZER')})
});
const GV_SURVEY_PROVIDER_ORDER=Object.freeze(['HUBBLE','JWST','CHANDRA','ESO','NOIRLAB','SPITZER']);
const GV_SURVEY_RUNTIME_CATALOG_URL='https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/release/viewer/image-databases/master-database/avm-metadata/gv-avm-runtime-catalog-0006.json';
const gvSurveyCatalog=new Map();
function gvSurveyProviderKey(record){
    const provider=[record?.provider,record?.providerKey,record?.catalogKey].filter(Boolean).join(' ').toUpperCase();
    if(/HUBBLE|HST/.test(provider))return 'HUBBLE';
    if(/SPITZER/.test(provider))return 'SPITZER';
    if(/JWST|JAMES WEBB/.test(provider))return 'JWST';
    if(/CHANDRA/.test(provider))return 'CHANDRA';
    if(/NOIRLAB|NOIR LAB/.test(provider))return 'NOIRLAB';
    if(/ESO|EUROPEAN SOUTHERN OBSERVATORY/.test(provider))return 'ESO';
    return provider;
}
const gvSurveyRuntimePayload=await fetch(fresh(GV_SURVEY_RUNTIME_CATALOG_URL)+'&gv-json-integrity=20262023-0006',{cache:'no-store'}).then(response=>{
    if(!response.ok)throw new Error('GV SURVEY RUNTIME CATALOG HTTP '+response.status);
    return response.json();
});
const gvSurveyRuntimeRecords=(Array.isArray(gvSurveyRuntimePayload)?gvSurveyRuntimePayload:gvSurveyRuntimePayload?.records);
if(!Array.isArray(gvSurveyRuntimeRecords)||gvSurveyRuntimeRecords.length===0)throw new Error('GV SURVEY RUNTIME CATALOG INVALID: expected non-empty records from 0004');
for(const provider of GV_SURVEY_PROVIDER_ORDER){
    const records=gvSurveyRuntimeRecords
        .map((record,index)=>Object.freeze({
            ...record,
            provider:String(record?.providerKey||record?.provider||'').toUpperCase(),
            providerLabel:String(record?.providerKey||record?.provider||'').toUpperCase(),
            imageUrl:gvCanonicalAvmImageUrl(record?.imageUrl||''),
            selectedImageUrl:gvCanonicalAvmImageUrl(record?.imageUrl||''),
            catalogKey:String(record?.sourceCatalog||'').trim(),
            catalogIndex:Number.isFinite(Number(record?.sourceIndex))?Number(record.sourceIndex):index,
            // NGC 7331's Spitzer AVM registration has authoritative rectangular FOV 2.68 x 2.01 arcmin.
            // The runtime scalar fovDegrees is not valid for both axes; force the published AVM footprint for this asset only.
            fovXDegrees:(String(record?.archiveId||record?.id||'').toLowerCase()==='ssc2004-12a1'||(/NGC\s*7331/i.test(String(record?.name||record?.commonName||record?.designation||''))&&/SPITZER/i.test(String(record?.providerKey||record?.provider||record?.sourceCatalog||''))))?0.21:Number(record?.fovXDegrees??record?.fieldOfViewDegrees?.widthDegrees??record?.fovDegrees),
            fovYDegrees:(String(record?.archiveId||record?.id||'').toLowerCase()==='ssc2004-12a1'||(/NGC\s*7331/i.test(String(record?.name||record?.commonName||record?.designation||''))&&/SPITZER/i.test(String(record?.providerKey||record?.provider||record?.sourceCatalog||''))))?0.13666666666666666:Number(record?.fieldOfViewDegrees?.heightDegrees??record?.fovYDegrees??record?.fovHeightDegrees??record?.fovDegrees),
            fovDegrees:(String(record?.archiveId||record?.id||'').toLowerCase()==='ssc2004-12a1'||(/NGC\s*7331/i.test(String(record?.name||record?.commonName||record?.designation||''))&&/SPITZER/i.test(String(record?.providerKey||record?.provider||record?.sourceCatalog||''))))?0.21:Number(record?.fovXDegrees??record?.fovDegrees),
            avmHorizontalFovDegrees:Number(record?.fovXDegrees??record?.fovDegrees),
            avmVerticalFovDegrees:Number(record?.fovYDegrees??record?.fovDegrees),
            aladinRotation:Number(record?.aladinRotation??record?.spatialRotationDeg)
        }))
        .filter(record=>gvSurveyProviderKey(record)===provider&&Number.isFinite(Number(record?.ra))&&Number.isFinite(Number(record?.dec))&&Number.isFinite(Number(record?.fovDegrees))&&Number(record?.fovDegrees)>0&&String(record?.imageUrl||'').trim())
        .sort((a,b)=>String(a.catalogKey||'').localeCompare(String(b.catalogKey||''))||Number(a.catalogIndex||0)-Number(b.catalogIndex||0));
    if(records.length)gvSurveyCatalog.set(provider,Object.freeze(records));
}
target.setProviders(GV_SURVEY_PROVIDER_ORDER.filter(provider=>gvSurveyCatalog.has(provider)).map(provider=>({
    key:provider,
    label:GV_SURVEY_PROVIDER_META[provider].label,
    count:gvSurveyCatalog.get(provider).length,
    icon:GV_SURVEY_PROVIDER_META[provider].icon
})));
if(target.panel?.parentElement!==document.body)document.body.appendChild(target.panel);

/* BUILD 0001 — Galaxy-wide catalog search. */
const gvSearchStyle=document.createElement('style');
gvSearchStyle.id='gv-catalog-search-style';
gvSearchStyle.textContent=`
#gv-catalog-search-tile{position:relative;display:block;width:100%;box-sizing:border-box;margin:0 0 7px;padding:8px 9px 9px;border:1px solid rgba(124,203,255,.78);border-radius:9px;background:linear-gradient(145deg,rgba(8,30,62,.98),rgba(4,15,34,.98));box-shadow:inset 0 1px 1px rgba(225,251,255,.22),inset 0 -3px 7px rgba(0,0,0,.48),0 0 5px rgba(72,191,255,.20);z-index:20}
#gv-catalog-search-tile .gv-search-line{display:grid;grid-template-columns:minmax(0,1fr) 34px;align-items:center;column-gap:8px;height:34px}
#gv-catalog-search-tile .gv-search-icon{position:relative;display:grid;place-items:center;width:32px;height:32px;border:1px solid rgba(124,203,255,.45);border-radius:8px;background:rgba(5,22,47,.82);font:400 19px/1 "Segoe UI Symbol","Noto Sans Symbols 2",sans-serif;box-shadow:0 0 4px rgba(67,207,255,.22),0 0 11px rgba(67,207,255,.12);text-shadow:0 0 4px rgba(223,251,255,.95),0 0 9px rgba(67,207,255,.75);user-select:none}
#gv-catalog-search-tile .gv-search-icon::before{content:"";position:absolute;inset:5px;border-radius:50%;box-shadow:0 0 7px rgba(80,204,255,.28);pointer-events:none}
#gv-catalog-search-input{width:100%;height:32px;box-sizing:border-box;padding:0 9px;border:1px solid rgba(124,203,255,.52);border-radius:7px;outline:none;background:rgba(1,10,24,.90);color:#E9FBFF;font:400 11.5px/1 "GV Space Age",sans-serif;letter-spacing:.55px;text-transform:uppercase;box-shadow:inset 0 0 6px rgba(0,0,0,.55),0 0 4px rgba(67,207,255,.12);caret-color:#8DDEFF}
#gv-catalog-search-input::placeholder{color:rgba(189,228,245,.76);opacity:1}
#gv-catalog-search-input:focus{border-color:#9BE7FF;box-shadow:inset 0 0 7px rgba(0,0,0,.58),0 0 5px rgba(124,203,255,.38)}
#gv-catalog-search-results{display:none;max-height:min(55vh,420px);overflow-y:auto;margin-top:7px;padding-right:2px;scrollbar-width:thin}
.gv-search-group{margin:6px 0 0}
.gv-search-group-head{padding:4px 7px;color:#9CDEFF;font:400 9px/1 "GV Space Age",sans-serif;letter-spacing:.55px;text-transform:uppercase;text-shadow:0 0 5px rgba(67,207,255,.38)}
.gv-search-result{appearance:none;-webkit-appearance:none;position:relative;width:100%;display:grid;grid-template-columns:32px minmax(0,1fr) 30px;column-gap:7px;align-items:center;min-height:40px;margin:2px 0;padding:3px 6px 3px 3px;box-sizing:border-box;border:1px solid rgba(67,207,255,.72);border-radius:9px;background:linear-gradient(180deg,rgba(23,78,134,.86),rgba(4,27,62,.96) 58%,rgba(13,90,152,.78));color:#F4FDFF;text-align:left;cursor:pointer;touch-action:manipulation;overflow:hidden;box-shadow:inset 0 1px 2px rgba(225,251,255,.32),inset 0 -2px 4px rgba(0,0,0,.42),0 0 4px rgba(50,190,255,.26)}
.gv-search-result:active{transform:translateY(1px);filter:brightness(1.18)}
.gv-search-result-thumb{width:32px;height:32px;display:flex;align-items:center;justify-content:center;overflow:hidden;border:1px solid rgba(158,220,255,.66);border-radius:8px;background:radial-gradient(circle at 50% 45%,#0B2749 0%,#02070F 72%);box-shadow:inset 0 0 5px rgba(0,0,0,.52),0 0 4px rgba(88,191,255,.32)}
.gv-search-result-thumb img{display:block;width:100%;height:100%;object-fit:contain;object-position:center center;background:#000}
.gv-search-result-icon{width:30px;height:30px;object-fit:cover;object-position:center center;display:block;border:1px solid rgba(158,220,255,.66);border-radius:8px;background:#000;box-shadow:inset 0 0 5px rgba(0,0,0,.52),0 0 4px rgba(88,191,255,.32)}
.gv-search-result-copy{min-width:0;display:flex;flex-direction:column;justify-content:center;gap:2px;overflow:hidden}
.gv-search-result-name{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#EAFBFF;font:400 10.5px/13px "GV Space Age",sans-serif;letter-spacing:.25px}
.gv-search-result-match{display:-webkit-box;min-width:0;max-height:20px;overflow:hidden;color:rgba(193,226,245,.88);font:400 8px/10px "GV Space Age",sans-serif;letter-spacing:.25px;white-space:normal;overflow-wrap:anywhere;-webkit-box-orient:vertical;-webkit-line-clamp:2}
.gv-search-empty{padding:10px 7px;color:rgba(181,222,241,.76);font:400 9px/13px "GV Space Age",sans-serif;letter-spacing:.35px;text-align:center}
`;
document.head.appendChild(gvSearchStyle);
const gvSearchTile=document.createElement('div');
gvSearchTile.id='gv-catalog-search-tile';
gvSearchTile.innerHTML='<div class="gv-search-line"><input id="gv-catalog-search-input" type="search" autocomplete="off" autocapitalize="none" spellcheck="false" aria-label="SEARCH GALAXIES" placeholder="SEARCH GALAXIES"><span class="gv-search-icon" aria-hidden="true">🔍</span></div><div id="gv-catalog-search-results" aria-live="polite"></div>';
const gvSearchInput=gvSearchTile.querySelector('#gv-catalog-search-input');
const gvSearchResults=gvSearchTile.querySelector('#gv-catalog-search-results');
let gvSearchIndex=Object.freeze(gvSurveyRuntimeRecords.map(record=>Object.freeze({
    record,
    displayRecord:record,
    text:Object.entries(record||{}).flatMap(([key,value])=>{
        if(value===null||value===undefined)return [];
        if(Array.isArray(value))return [key,...value.map(item=>String(item??''))];
        if(typeof value==='object')return [key,JSON.stringify(value)];
        return [key,String(value)];
    }).join(' ').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase()
})));
let gvFullSearchIndexPromise=null;
function gvSearchFlatten(value,keyPath=''){
    if(value===null||value===undefined)return [];
    if(Array.isArray(value))return [keyPath,...value.flatMap((item,index)=>gvSearchFlatten(item,keyPath+' '+index))];
    if(typeof value==='object')return Object.entries(value).flatMap(([key,child])=>gvSearchFlatten(child,keyPath+' '+key));
    return [keyPath,String(value)];}
function gvSearchDisplayName(record){
    return String(record?.name||record?.commonName||record?.displayName||record?.designation||record?.archiveId||record?.id||record?.sourceIndex||'UNNAMED GALAXY').trim();
}
function gvSearchRecordId(record){
    return String(record?.archiveId||record?.id||record?.sourceId||'').trim().toLowerCase();
}
function gvSearchRecordNames(record){
    return [record?.designation,record?.name,record?.displayName,record?.commonName,record?.title,record?.pseudonym]
        .map(value=>String(value||'').trim().toLowerCase()).filter(Boolean);
}
let gvFullSearchIndexError=null;
function gvSearchCoordinateValues(record){
    const ra=[],dec=[],seen=new Set();
    const walk=(value,path='')=>{
        if(value===null||value===undefined)return;
        if(typeof value==='object'){
            if(seen.has(value))return;seen.add(value);
            if(Array.isArray(value)){value.forEach((child,index)=>walk(child,path+' '+index));return}
            for(const [key,child] of Object.entries(value))walk(child,path+' '+key);
            return;
        }
        const key=String(path.split(/\s+/).pop()||'').toLowerCase().replace(/[^a-z]/g,'');
        const raw=String(value).trim();if(!raw)return;
        const isRa=/^(ra|radeg|radegree|radegrees|rightascension|rightascensiondeg|rightascensiondegrees|alpha)$/.test(key);
        const isDec=/^(dec|decdeg|decdegree|decdegrees|declination|declinationdeg|declinationdegrees|delta)$/.test(key);
        if(!isRa&&!isDec)return;
        let numeric=Number(raw);
        if(!Number.isFinite(numeric)){
            const sex=raw.match(/^\s*([+-]?\d+(?:\.\d+)?)\s*[:h°]\s*(\d+(?:\.\d+)?)?\s*(?:[:m'′]\s*(\d+(?:\.\d+)?)?)?/i);
            if(sex){
                const sign=Number(sex[1])<0?-1:1;
                numeric=sign*(Math.abs(Number(sex[1]))+Number(sex[2]||0)/60+Number(sex[3]||0)/3600);
                if(isRa)numeric*=15;
            }
        }
        if(!Number.isFinite(numeric))return;
        if(isRa&&/(rahours|rightascensionhours|rahour)/.test(key))numeric*=15;
        (isRa?ra:dec).push(numeric);
    };
    walk(record);return {ra,dec};
}
function gvSearchNumericPrefix(value,query){
    if(!Number.isFinite(value))return false;
    const q=String(query).replace(/^\+/,'');
    return [String(value),value.toFixed(2),value.toFixed(3),value.toFixed(4),value.toFixed(5),value.toFixed(6)]
        .some(candidate=>candidate.startsWith(q));
}
function gvSearchCoordinatePairMatches(record,tokens){
    if(tokens.length!==2||!tokens.every(token=>/^[+-]?\d+(?:\.\d*)?$/.test(token)))return false;
    const {ra,dec}=gvSearchCoordinateValues(record);
    return (ra.some(r=>gvSearchNumericPrefix(r,tokens[0]))&&dec.some(d=>gvSearchNumericPrefix(d,tokens[1])))||
        (dec.some(d=>gvSearchNumericPrefix(d,tokens[0]))&&ra.some(r=>gvSearchNumericPrefix(r,tokens[1])));
}
async function gvEnsureFullSearchIndex(){
    if(gvFullSearchIndexPromise)return gvFullSearchIndexPromise;
    gvFullSearchIndexError=null;
    gvFullSearchIndexPromise=(async()=>{
        const catalogKeys=['hubble','jwst','chandra','eso','noirlab','spitzer'];
        const providerByCatalog={hubble:'HUBBLE',jwst:'JWST',chandra:'CHANDRA',eso:'ESO',noirlab:'NOIRLAB',spitzer:'SPITZER'};
        const root='https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/release/';
        const cdnRoot='https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/87f05f4a703b58d9ee02fdd5fee365b339f41075/';
        const masterUrl=root+'viewer/image-databases/master-database/gv-master-catalog.json';
        const fetchSearchJson=async(url,fallbackUrl,label)=>{
            let firstError=null;
            try{
                const response=await fetch(fresh(url),{cache:'no-cache'});
                if(response.ok)return await response.json();
                firstError=new Error(label+' HTTP '+response.status);
            }catch(error){firstError=error}
            if(!fallbackUrl)throw firstError||new Error(label+' unavailable');
            const fallback=await fetch(fresh(fallbackUrl),{cache:'no-cache'});
            if(!fallback.ok)throw new Error(label+' failed on primary and CDN fallback ('+fallback.status+')');
            return await fallback.json();
        };
        const master=await fetchSearchJson(masterUrl,cdnRoot+'viewer/image-databases/master-database/gv-master-catalog.json','GV SEARCH MASTER');
        if(!master?.catalogs)throw new Error('GV SEARCH MASTER POINTER MAP MISSING');
        const runtimeById=new Map(),runtimeByName=new Map();
        for(const record of gvSurveyRuntimeRecords){
            const provider=gvSurveyProviderKey(record),id=gvSearchRecordId(record);
            if(id&&!runtimeById.has(provider+'|'+id))runtimeById.set(provider+'|'+id,record);
            for(const name of gvSearchRecordNames(record)){
                const key=provider+'|'+name;if(!runtimeByName.has(key))runtimeByName.set(key,record);
            }
        }
        const loaded=await Promise.allSettled(catalogKeys.map(async key=>{
            const relative=String(master.catalogs[key]||'').trim();
            if(!relative)throw new Error('Catalog path missing: '+key);
            const primaryUrl=new URL(relative,root).href;
            const payload=await fetchSearchJson(primaryUrl,cdnRoot+relative,'Catalog '+key);
            const entries=Array.isArray(payload)?payload:(Array.isArray(payload?.entries)?payload.entries:[]);
            if(!entries.length)throw new Error('Catalog entries missing: '+key);
            const provider=providerByCatalog[key];
            return entries.map((entry,index)=>{
                const id=gvSearchRecordId(entry);let record=(id&&runtimeById.get(provider+'|'+id))||null;
                if(!record)for(const name of gvSearchRecordNames(entry)){record=runtimeByName.get(provider+'|'+name)||null;if(record)break}
                const navigable=record||Object.freeze({
                    ...entry,provider,providerKey:provider,providerLabel:provider,catalogKey:key,catalogIndex:index,
                    imageUrl:String(entry?.imageUrl||entry?.selectedImageUrl||entry?.hdUrl||entry?.sourceUrl||'').trim(),
                    ra:entry?.ra??entry?.raDeg??entry?.raDegrees??entry?.rightAscension,
                    dec:entry?.dec??entry?.decDeg??entry?.decDegrees??entry?.declination,
                    fovDegrees:Number(entry?.fovXDegrees??entry?.fovDegrees??entry?.fieldOfView),
                    aladinRotation:Number(entry?.aladinRotation??entry?.spatialRotationDeg)
                });
                const allText=(JSON.stringify(entry)+' '+JSON.stringify(record||{}))
                    .normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
                const thumbnailRecord=Object.freeze({...navigable,provider,providerKey:provider,catalogKey:key,catalogIndex:index});
                return Object.freeze({record:navigable,thumbnailRecord,displayRecord:entry,provider,text:allText,matchRecords:Object.freeze([entry,...(record&&record!==entry?[record]:[])])});
            });
        }));
        const full=[],failed=[];
        loaded.forEach((result,index)=>{if(result.status==='fulfilled')full.push(...result.value);else failed.push(catalogKeys[index]+': '+String(result.reason?.message||result.reason))});
        if(failed.length)throw new Error('Catalog load incomplete; no partial search results shown: '+failed.join('; '));
        if(!full.length)throw new Error('All individual survey catalogs failed: '+failed.join('; '));
        const uniqueById=new Map(),unique=[];
        for(const item of full){
            const id=gvSearchRecordId(item.displayRecord);if(!id){unique.push(item);continue}
            const key=item.provider+'|'+id,prior=uniqueById.get(key);
            if(prior)uniqueById.set(key,Object.freeze({...prior,text:prior.text+' '+item.text,matchRecords:Object.freeze([...(prior.matchRecords||[prior.displayRecord,prior.record]),...(item.matchRecords||[item.displayRecord,item.record])])}));
            else{uniqueById.set(key,item);unique.push(item)}
        }
        for(let index=0;index<unique.length;index++){const item=unique[index],id=gvSearchRecordId(item.displayRecord);if(id)unique[index]=uniqueById.get(item.provider+'|'+id)}
        gvSearchIndex=Object.freeze(unique);
        console.info('GV FULL CATALOG SEARCH INDEX READY',{records:unique.length,catalogsLoaded:catalogKeys.length-failed.length,failures:failed});
        if(failed.length)console.warn('GV FULL CATALOG SEARCH PARTIAL',failed);
    })().catch(error=>{gvFullSearchIndexPromise=null;gvFullSearchIndexError=error;console.error('GV FULL CATALOG SEARCH INDEX ERROR',error)});
    return gvFullSearchIndexPromise;
}

function gvSearchNormalizeMatchText(value){
    return String(value??'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
}
function gvSearchMatchedStrings(item,tokens){
    const found=new Map(),records=item?.matchRecords||[item?.displayRecord,item?.record];
    const walk=(value,path='')=>{
        if(value===null||value===undefined)return;
        if(typeof value==='object'){
            if(Array.isArray(value)){value.forEach((child,index)=>walk(child,path?path+'['+index+']':'['+index+']'));return}
            for(const [key,child] of Object.entries(value)){
                const next=path?path+'.'+key:key;
                walk(child,next);
            }
            return;
        }
        if(typeof value!=='string'&&typeof value!=='number'&&typeof value!=='boolean')return;
        const raw=String(value).trim();if(!raw)return;
        const matchingTokens=tokens.filter(token=>gvSearchNormalizeMatchText(raw).includes(token));
        const pathMatches=tokens.some(token=>gvSearchNormalizeMatchText(path).includes(token));
        if(!matchingTokens.length&&!pathMatches)return;
        const label=path?path+': '+raw:raw;
        const key=gvSearchNormalizeMatchText(label);
        if(!found.has(key))found.set(key,{label,score:matchingTokens.length});
    };
    records.forEach(record=>walk(record));
    return [...found.values()].sort((a,b)=>b.score-a.score||a.label.length-b.label.length)
        .slice(0,3).map(item=>item.label);
}

const GV_SEARCH_RESULT_LIMIT=24;
const GV_SEARCH_RENDER_DEBOUNCE_MS=120;
let gvSearchRenderTimer=0;
let gvSearchRenderGeneration=0;

function gvClearSearchResultImages(){
    gvSearchResults.querySelectorAll('img').forEach(img=>{
        try{img.onload=null;img.onerror=null;img.removeAttribute('src');img.removeAttribute('srcset')}catch(_){}
    });
    gvSearchResults.replaceChildren();
}

async function gvSearchRender(query){
    const renderGeneration=++gvSearchRenderGeneration;
    const q=String(query||'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
    gvClearSearchResultImages();
    if(!q){gvSearchResults.style.display='none';return}
    gvSearchResults.style.display='block';
    const loading=document.createElement('div');loading.className='gv-search-empty';loading.textContent='SEARCHING ALL SURVEY CATALOGS…';gvSearchResults.appendChild(loading);
    await gvEnsureFullSearchIndex();
    if(renderGeneration!==gvSearchRenderGeneration)return;
    await gvSurveyThumbnailPackReady;
    if(renderGeneration!==gvSearchRenderGeneration)return;
    gvClearSearchResultImages();
    if(gvFullSearchIndexError){
        const failed=document.createElement('div');failed.className='gv-search-empty';
        failed.textContent='SEARCH CATALOGS FAILED: '+String(gvFullSearchIndexError.message||'CHECK CONNECTION AND RETRY').slice(0,150);
        gvSearchResults.appendChild(failed);
        console.error('GV SEARCH NOT READY; no false NO GALAXIES FOUND message shown');
        return;
    }
    const tokens=q.split(/\s+/).filter(Boolean);
    const matches=gvSearchIndex
        .filter(item=>tokens.every(token=>item.text.includes(token)||JSON.stringify(item.displayRecord||{}).normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().includes(token)||JSON.stringify(item.record||{}).normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().includes(token))||gvSearchCoordinatePairMatches(item.displayRecord,tokens)||gvSearchCoordinatePairMatches(item.record,tokens))
        .sort((a,b)=>{
            const rank=item=>{
                const record=item.displayRecord||item.record;
                const primary=[record?.name,record?.commonName,record?.displayName,record?.title,record?.designation,record?.description,record?.caption,record?.objectName].map(value=>String(value||'').toLowerCase()).join(' ');
                const allNames=gvSearchRecordNames(record).join(' ');
                let score=0;
                if(tokens.every(token=>primary.includes(token)))score+=1000;
                else score+=tokens.filter(token=>primary.includes(token)).length*100;
                if(tokens.every(token=>allNames.includes(token)))score+=200;
                if(tokens.every(token=>gvSearchDisplayName(record).toLowerCase().startsWith(token)))score+=100;
                return score;
            };
            const scoreDiff=rank(b)-rank(a);
            if(scoreDiff)return scoreDiff;
            return gvSearchDisplayName(a.displayRecord||a.record).localeCompare(gvSearchDisplayName(b.displayRecord||b.record));
        });
    gvSearchResults.style.display='block';
    if(!matches.length){
        const empty=document.createElement('div');empty.className='gv-search-empty';empty.textContent='NO GALAXIES FOUND';gvSearchResults.appendChild(empty);return;
    }
    const visibleMatches=matches.slice(0,GV_SEARCH_RESULT_LIMIT);
    const groups=new Map();
    for(const item of visibleMatches){
        const provider=gvSurveyProviderKey(item.record)||'OTHER';
        if(!groups.has(provider))groups.set(provider,[]);
        groups.get(provider).push(item.record);
    }
    const orderedProviders=[...GV_SURVEY_PROVIDER_ORDER,...[...groups.keys()].filter(key=>!GV_SURVEY_PROVIDER_ORDER.includes(key))];
    for(const provider of orderedProviders){
        const records=groups.get(provider);if(!records?.length)continue;
        const group=document.createElement('section');group.className='gv-search-group';
        const head=document.createElement('div');head.className='gv-search-group-head';
        head.textContent=(GV_SURVEY_PROVIDER_META[provider]?.label||provider)+' — '+records.length+' '+(records.length===1?'MATCH':'MATCHES');
        group.appendChild(head);
        for(const record of records){
            const row=document.createElement('button');row.type='button';row.className='gv-search-result';
            const thumbWrap=document.createElement('span');thumbWrap.className='gv-search-result-thumb';
            const thumb=document.createElement('img');
            thumb.alt='';thumb.draggable=false;thumb.loading='lazy';thumb.decoding='async';thumb.fetchPriority='low';
            const searchItem=visibleMatches.find(item=>item.record===record);
            const candidates=gvSurveyThumbnailCandidates(searchItem?.thumbnailRecord||record,provider);
            let thumbIndex=0;
            const loadThumb=()=>{
                if(renderGeneration!==gvSearchRenderGeneration)return;
                const src=candidates[thumbIndex++];
                if(!src){thumb.removeAttribute('src');thumb.style.visibility='hidden';return}
                thumb.style.visibility='visible';
                thumb.src=src;
            };
            thumb.onerror=loadThumb;loadThumb();thumbWrap.appendChild(thumb);
            const icon=document.createElement('img');icon.className='gv-search-result-icon';
            icon.src=GV_SURVEY_PROVIDER_META[provider]?.icon||'';icon.alt=provider+' provider';icon.draggable=false;
            const matchedItem=visibleMatches.find(item=>item.record===record);
            const copy=document.createElement('span');copy.className='gv-search-result-copy';
            const name=document.createElement('span');name.className='gv-search-result-name';name.textContent=gvSearchDisplayName(matchedItem?.displayRecord||record);
            const matchLine=document.createElement('span');matchLine.className='gv-search-result-match';
            const matchedStrings=gvSearchMatchedStrings(matchedItem,tokens);
            matchLine.textContent=matchedStrings.length?matchedStrings.join(' • '):(tokens.length===2&&gvSearchCoordinatePairMatches(matchedItem?.displayRecord||record,tokens)?'MATCHED COORDINATES':'MATCHED CATALOG RECORD');
            matchLine.title=matchLine.textContent;
            copy.append(name,matchLine);
            row.append(thumbWrap,copy,icon);
            row.addEventListener('click',()=>gvNavigateSearchResult(record).catch(error=>console.error('GV GALAXY SEARCH SELECT FAILED',error)));
            group.appendChild(row);
        }
        gvSearchResults.appendChild(group);
    }
    if(matches.length>GV_SEARCH_RESULT_LIMIT){
        console.info('GV SEARCH RESULT CAP',{query:q,total:matches.length,rendered:GV_SEARCH_RESULT_LIMIT});
    }
}

function gvQueueSearchRender(query){
    if(gvSearchRenderTimer)clearTimeout(gvSearchRenderTimer);
    gvSearchRenderTimer=setTimeout(()=>{
        gvSearchRenderTimer=0;
        gvSearchRender(query).catch(error=>{
            gvClearSearchResultImages();
            gvSearchResults.style.display='block';
            const failed=document.createElement('div');
            failed.className='gv-search-empty';
            failed.textContent='SEARCH FAILED: '+String(error?.message||error||'UNKNOWN ERROR').slice(0,150);
            gvSearchResults.appendChild(failed);
            console.error('GV SEARCH RENDER FAILED',error);
        });
    },GV_SEARCH_RENDER_DEBOUNCE_MS);
}

gvSearchInput.addEventListener('input',()=>gvQueueSearchRender(gvSearchInput.value));
gvSearchInput.addEventListener('keydown',event=>{
    if(event.key==='Escape'){
        if(gvSearchRenderTimer)clearTimeout(gvSearchRenderTimer);
        gvSearchRenderTimer=0;
        gvSearchInput.value='';gvSearchRender('');gvSearchInput.blur();
    }
});
gvSearchTile.addEventListener('pointerdown',event=>event.stopPropagation());
gvSearchTile.addEventListener('click',event=>event.stopPropagation());
const gvSearchPanel=target.panel;
if(gvSearchPanel){
    // Replace any prior tile with this invocation's tile so the visible input
    // always owns the input listener attached above (never a detached input).
    const previousSearchTile=gvSearchPanel.querySelector('#gv-catalog-search-tile');
    if(previousSearchTile)previousSearchTile.remove();
    gvSearchPanel.prepend(gvSearchTile);
    gvSearchPanel.style.overflowY='auto';
    gvSearchPanel.style.maxHeight='min(70vh,560px)';
}


// BUILD 0012 — Survey thumbnail lookup bridge.
// The bridge/index remains remote because it is metadata. Native APK image requests do NOT.
// In GVNative mode, thumbnail candidates are rewritten to the WebViewAssetLoader appassets
// origin and therefore resolve directly from assets/survey-thumbnails/* inside the APK.
// Browser mode continues to use the immutable jsDelivr pack URLs.
const GV_SURVEY_THUMBNAIL_BRIDGE_URL='https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@d85d91201ea52aa6524a62394fc81b450b15ac23/viewer/artwork/runtime/gv-survey-thumbnail-bridge-0001.json';
let gvSurveyThumbnailPack=null;
let gvSurveyThumbnailWarmPromise=null;
let gvSurveyThumbnailWarmState={phase:'BRIDGE',loaded:0,failed:0,total:0,bytes:0,packCommit:''};

async function gvWarmSurveyThumbnailPack(pack){
    if(gvSurveyThumbnailWarmPromise)return gvSurveyThumbnailWarmPromise;
    const metas=Object.values(pack?.records||{});
    const urls=[...new Set(metas.map(meta=>String(meta?.path||'').trim()).filter(Boolean).map(path=>pack.baseUrl+path))];
    gvSurveyThumbnailWarmState={phase:'WARMING',loaded:0,failed:0,total:urls.length,bytes:Number(pack?.bridge?.totalThumbnailBytes)||0,packCommit:pack.commit};
    let cursor=0;
    const worker=async()=>{
        for(;;){
            const index=cursor++;
            if(index>=urls.length)return;
            const url=urls[index];
            try{
                const response=await fetch(url,{cache:'no-store'});
                if(!response.ok)throw new Error('HTTP '+response.status);
                await response.blob();
                gvSurveyThumbnailWarmState.loaded++;
            }catch(error){
                gvSurveyThumbnailWarmState.failed++;
                if(gvSurveyThumbnailWarmState.failed<=6)console.warn('GV SURVEY THUMBNAIL WARM FAILED',url,error);
            }
            const done=gvSurveyThumbnailWarmState.loaded+gvSurveyThumbnailWarmState.failed;
            if(done&&done%250===0)console.info('GV SURVEY THUMBNAIL CACHE',done+'/'+urls.length);
        }
    };
    gvSurveyThumbnailWarmPromise=Promise.all(Array.from({length:6},worker)).then(()=>{
        gvSurveyThumbnailWarmState.phase=gvSurveyThumbnailWarmState.failed?'READY_WITH_ERRORS':'READY';
        console.info('GV SURVEY THUMBNAIL CACHE READY',Object.freeze({...gvSurveyThumbnailWarmState}));
        return gvSurveyThumbnailWarmState;
    });
    return gvSurveyThumbnailWarmPromise;
}

const gvSurveyThumbnailPackReady=(async()=>{
    try{
        const response=await fetch(GV_SURVEY_THUMBNAIL_BRIDGE_URL,{cache:'force-cache'});
        if(!response.ok)throw new Error('THUMBNAIL BRIDGE HTTP '+response.status);
        const bridge=await response.json();
        const commit=String(bridge?.packCommit||'').trim();
        const records=bridge?.records&&typeof bridge.records==='object'?bridge.records:{};
        if(!/^[0-9a-f]{40}$/i.test(commit)||!Object.keys(records).length)throw new Error('THUMBNAIL BRIDGE INVALID');
        const baseUrl='https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@'+commit+'/';
        const nativeBaseUrl='https://appassets.androidplatform.net/assets/';
        gvSurveyThumbnailPack=Object.freeze({commit,baseUrl,nativeBaseUrl,bridge:Object.freeze(bridge),records:Object.freeze(records)});
        const recordTotal=Object.keys(records).length;
        gvSurveyThumbnailWarmState={phase:window.GVNative?'READY_LOCAL':'INDEX_READY',loaded:window.GVNative?recordTotal:0,failed:0,total:recordTotal,bytes:Number(bridge?.totalThumbnailBytes)||0,packCommit:commit};
        // BUILD 0004: never pre-warm the entire thumbnail pack in browser mode.
// That downloaded hundreds/thousands of images into the renderer cache before a search.
// Search thumbnails are now lazy, capped, and released when the search changes.
if(!window.GVNative)console.info('GV SURVEY THUMBNAILS LAZY MODE');
        console.info('GV SURVEY THUMBNAIL BRIDGE READY',{records:recordTotal,packCommit:commit,native:Boolean(window.GVNative)});
        return gvSurveyThumbnailPack;
    }catch(error){
        gvSurveyThumbnailWarmState={phase:'FALLBACK',loaded:0,failed:1,total:0,bytes:0,packCommit:''};
        console.error('GV SURVEY THUMBNAIL BRIDGE FAILED',error);
        return null;
    }
})();
window.GalaxySurveyThumbnailCache=Object.freeze({
    ready:gvSurveyThumbnailPackReady,
    get state(){return Object.freeze({...gvSurveyThumbnailWarmState})},
    get packCommit(){return gvSurveyThumbnailPack?.commit||''}
});



// ============================================================================
// SECTION 030 — NAVIGATION RUNTIME PUBLIC EXPOSURE
// ECO: GV200-001
// ============================================================================
window.GalaxyViewerRuntime=Object.freeze({
    viewerVersion:VERSION,
    navigationVersion:navigationRuntime.VERSION,
    get navigationState(){return navigationRuntime.snapshot()}
});


// ============================================================================
// SECTION 031 — NAVIGATION CONTROL MARKUP
// ECO: GV200-001
// ============================================================================
// Mounted immediately after module validation so Route Engine preparation cannot delay UI.


// ============================================================================
// SECTION 032 — NAVIGATION CONTROL REFERENCES
// ECO: GV200-001
// ============================================================================
const backButton=galaxyNavigator.back;
const randomButton=galaxyNavigator.random;
const forwardButton=galaxyNavigator.forward;


// ============================================================================
// SECTION 033 — TEST HISTORY STATE
// ECO: GV200-001
// ============================================================================
const history=[];
let historyIndex=-1;
let routeIndex=0;
let navigationInFlight=false;
let gvRandomNavigationGeneration=0;
let gvRandomNavigationWatchdog=null;
const GV_RANDOM_NO_MOTION_LIMIT_MS=10000;
function gvReadRandomCameraMotionState(){
    try{
        const center=aladin.getRaDec?.()||[];
        const rawFov=aladin.getFov?.();
        const fov=Number(Array.isArray(rawFov)?rawFov[0]:rawFov?.x??rawFov?.fovX??rawFov);
        let rotation=0;try{rotation=Number(aladin.getRotation?.()??aladin.view?.rotation??0)||0}catch(_){}
        return {ra:Number(center[0]),dec:Number(center[1]),fov,rotation};
    }catch(_){return null}
}
function gvRandomCameraMoved(a,b){
    if(!a||!b)return false;
    const raDelta=Math.abs(((b.ra-a.ra+540)%360)-180)*Math.max(.01,Math.cos((a.dec+b.dec)*Math.PI/360));
    const decDelta=Math.abs(b.dec-a.dec);
    const fovDelta=Math.abs(Math.log(Math.max(b.fov,1e-12)/Math.max(a.fov,1e-12)));
    const rotationDelta=Math.abs(((b.rotation-a.rotation+540)%360)-180);
    return raDelta>1e-5||decDelta>1e-5||fovDelta>1e-5||rotationDelta>1e-4;
}
function gvStopRandomNavigationWatchdog(){
    if(gvRandomNavigationWatchdog!==null){clearInterval(gvRandomNavigationWatchdog);gvRandomNavigationWatchdog=null}
}
function gvStartRandomNavigationWatchdog(generation){
    gvStopRandomNavigationWatchdog();
    let lastState=gvReadRandomCameraMotionState(),lastMotionAt=performance.now();
    console.info('GV RANDOM NAVIGATION NO-MOTION WATCHDOG ARMED',{limitMs:GV_RANDOM_NO_MOTION_LIMIT_MS});
    gvRandomNavigationWatchdog=setInterval(()=>{
        if(generation!==gvRandomNavigationGeneration){gvStopRandomNavigationWatchdog();return}
        const now=performance.now(),state=gvReadRandomCameraMotionState();
        if(gvRandomCameraMoved(lastState,state))lastMotionAt=now;
        if(state)lastState=state;
        if(now-lastMotionAt<GV_RANDOM_NO_MOTION_LIMIT_MS)return;
        console.error('GV RANDOM NAVIGATION STALLED — SKIPPING TO NEXT QUEUED GALAXY',{noMotionMs:Math.round(now-lastMotionAt)});
        gvStopRandomNavigationWatchdog();
        ++gvRandomNavigationGeneration;
        try{gvInvalidateNextTripPrewarm('random navigation no-motion watchdog')}catch(error){console.warn('GV WATCHDOG PREWARM INVALIDATION FAILED',error)}
        try{gvSetTravelConstellationGlow(activeDestination?.constellation,Number(activeDestination?.ra),Number(activeDestination?.dec),false)}catch(_){}
        gvNavigationTravelActive=false;
        try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}
        window.GV_NAV_BACKGROUND_SUSPENDED=false;
        navigationInFlight=false;
        gvSetTripCycle(false);
        gvSetDestinationRouteIndicator(null,false);
        galaxyNavigator.setTraveling?.(false);
        galaxyNavigator.setBusy(false);
        updateNavigationAvailability();
        setTimeout(()=>{if(!navigationInFlight)navigateRandom().catch(error=>console.error('GV WATCHDOG NEXT-DESTINATION RETRY FAILED',error))},0);
    },250);
}
let activeDestination=null;
let gvActiveArrivalRegistration=null;

// CENTER-RETICLE RECENTER — three quick taps restore the AVM-registered galaxy
// center and its AVM default orientation. Preserve the user's current FOV.
(()=>{
    const root=document.getElementById('aladin-cosmic-command-test');
    if(!root)return;
    let tapCount=0,lastTapAt=0,tapStart=null,resetTimer=0;
    const TAP_WINDOW_MS=850,TAP_MAX_MS=320,CENTER_RADIUS_PX=42;
    const resetSequence=()=>{tapCount=0;lastTapAt=0;tapStart=null;if(resetTimer){clearTimeout(resetTimer);resetTimer=0}};
    root.addEventListener('pointerdown',event=>{
        if(event.isPrimary===false||event.button!==0)return;
        const rect=root.getBoundingClientRect();
        const dx=event.clientX-(rect.left+rect.width/2);
        const dy=event.clientY-(rect.top+rect.height/2);
        if(Math.hypot(dx,dy)>CENTER_RADIUS_PX){resetSequence();return}
        tapStart={id:event.pointerId,x:event.clientX,y:event.clientY,at:performance.now()};
    },true);
    root.addEventListener('pointerup',event=>{
        if(!tapStart||event.pointerId!==tapStart.id)return;
        const start=tapStart;tapStart=null;
        const now=performance.now();
        if(now-start.at>TAP_MAX_MS||Math.hypot(event.clientX-start.x,event.clientY-start.y)>18){resetSequence();return}
        if(lastTapAt&&now-lastTapAt>TAP_WINDOW_MS)tapCount=0;
        tapCount++;lastTapAt=now;
        if(resetTimer)clearTimeout(resetTimer);
        resetTimer=setTimeout(resetSequence,TAP_WINDOW_MS+50);
        if(tapCount<3)return;
        resetSequence();
        if(gvNavigationTravelActive||navigationInFlight||!activeDestination)return;
        const saved=gvActiveArrivalRegistration?.destination===activeDestination?gvActiveArrivalRegistration:null;
        // The camera center captured after arrival can include a residual framing
        // offset. Recenter on the authoritative AVM galaxy coordinates instead.
        // AVM rotation is the matching default orientation for that same image.
        const ra=Number(saved?.avmRa??activeDestination.ra),dec=Number(saved?.avmDec??activeDestination.dec);
        const rotation=Number(saved?.avmRotation??activeDestination.aladinRotation);
        // Restore the exact horizontal arrival FOV captured after the flight.
        // Fall back to the registered AVM FOV only if the camera snapshot is absent.
        const arrivalFovX=Number(saved?.fovX??activeDestination.fovXDegrees??activeDestination.fovDegrees);
        if(!Number.isFinite(ra)||!Number.isFinite(dec)||!Number.isFinite(rotation)||!(arrivalFovX>0))return;
        try{
            aladin.stopAnimation?.();
            const restore=()=>{
                aladin.gotoRaDec(ra,dec);
                aladin.setRotation(rotation);
                aladin.setFov(arrivalFovX);
                gvResyncEarthPointerFromAladin();
            };
            restore();
            requestAnimationFrame(()=>requestAnimationFrame(()=>{
                try{
                    restore();
                    const actual=aladin.getRaDec?.(),actualFov=aladin.getFov?.();
                    const errorDeg=Array.isArray(actual)?Math.hypot(Number(actual[0])-ra,Number(actual[1])-dec):NaN;
                    const fovError=Array.isArray(actualFov)?Number(actualFov[0])-arrivalFovX:NaN;
                    gvSyncEarthDistanceToCenter();
                    gvUpdateLivePhysicalScale();
                    gvSyncConstellationCenterLabel(true);
                    console.info('GV RETICLE RECENTER VERIFIED',{target:[ra,dec],actual,errorDeg,rotation,arrivalFovX,actualFovX:Array.isArray(actualFov)?actualFov[0]:null,fovError,source:saved?'captured-arrival-camera':'registered-AVM-fallback'});
                }catch(error){console.warn('GV RETICLE RECENTER POST-SYNC FAILED',error)}
            }));
            console.info('GV RETICLE TRIPLE-TAP RECENTER/REORIENT/ARRIVAL-FOV-100%',{name:activeDestination.name||activeDestination.objectName||'',ra,dec,rotation,arrivalFovX,source:saved?'captured-arrival-camera':'registered-AVM-fallback'});
        }catch(error){console.error('GV RETICLE RECENTER FAILED',error)}
    },true);
    root.addEventListener('pointercancel',resetSequence,true);
})();
let gvSurveyMode=null;
const gvSurveyCursors=new Map();

const gvSurveySelectStyle=document.createElement('style');
gvSurveySelectStyle.id='gv-survey-select-galaxy-style';
gvSurveySelectStyle.textContent=`
#gv-survey-select-group{
  position:fixed;z-index:8902;display:none;align-items:center;
  height:38px;margin:0;pointer-events:auto;transform:translateX(-50%)
}
.gv-survey-control-button{
  appearance:none;-webkit-appearance:none;position:relative;height:38px;width:100%;margin:0;overflow:hidden;
  display:grid;grid-template-columns:34px minmax(0,1fr);align-items:center;column-gap:16px;padding:2px;box-sizing:border-box;
  border:1px solid #FFB45A;border-radius:11px;
  background:linear-gradient(180deg,#B96512 0%,#873700 17%,#481600 58%,#A84600 100%);
  color:#FFF0D0;
  box-shadow:inset 0 2px 2px rgba(255,236,198,.55),inset 0 -3px 5px rgba(45,10,0,.66),inset 0 0 10px rgba(255,140,35,.22),0 0 3px rgba(255,226,170,.92),0 0 9px rgba(255,137,28,.68),0 0 18px rgba(255,97,0,.28);
  pointer-events:auto;touch-action:manipulation;outline:none;
  font:400 12.6px/1 "GV Space Age",sans-serif;letter-spacing:.65px;text-transform:uppercase;
  text-shadow:0 0 4px rgba(255,245,220,.95),0 0 10px rgba(255,153,55,.85)
}
.gv-survey-control-button::after{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(180deg,rgba(255,255,255,.24) 0%,rgba(255,205,128,.08) 29%,transparent 48%);pointer-events:none}
.gv-survey-control-button:active:not(:disabled){transform:translateY(1px) scale(.985);filter:brightness(1.13)}
.gv-survey-control-button:disabled{opacity:1!important;filter:saturate(.82) brightness(.88);cursor:default}
.gv-survey-provider-tile{position:relative;z-index:1;display:grid;place-items:center;width:34px;height:34px;grid-column:1;box-sizing:border-box;border:1px solid rgba(67,207,255,.9);border-radius:8px;background:linear-gradient(145deg,#0B2749 0%,#06214A 52%,#02070F 100%);box-shadow:inset 0 1px 1px rgba(225,251,255,.42),inset 0 -2px 4px rgba(0,0,0,.58),0 0 4px rgba(67,207,255,.48)}
.gv-survey-provider-tile::after{content:"";position:absolute;inset:1px;border-radius:7px;background:linear-gradient(180deg,rgba(255,255,255,.18),rgba(118,225,255,.04) 35%,transparent 52%);pointer-events:none}
.gv-survey-provider-icon{position:relative;z-index:2;display:block;width:27px;height:27px;grid-column:1;object-fit:contain;filter:drop-shadow(0 0 3px rgba(255,205,120,.72))}
.gv-survey-select-label{position:relative;z-index:1;display:block;grid-column:2;min-width:0;padding-left:0;padding-right:0;white-space:nowrap;text-align:left;transform:none}
.gv-survey-selector{width:var(--gv-survey-control-width,236px)!important;max-width:calc(100vw - 28px)!important;box-sizing:border-box!important}
#gv-target-host .gv-target-survey-button.gv-open,#gv-target-host .gv-target-survey-button.gv-selected{
  border-color:#7CCBFF!important;
  background:linear-gradient(145deg,#081B3A 0%,#0B3177 42%,#1484DB 76%,#296DBD 100%)!important;
  box-shadow:inset 0 2px 2px rgba(225,251,255,.82),inset 0 -3px 5px rgba(0,0,0,.52),inset 0 0 13px rgba(41,153,255,.34),0 0 3px #DDF8FF,0 0 9px rgba(50,190,255,.72),0 0 18px rgba(20,116,219,.35)!important
}
`;
document.head.appendChild(gvSurveySelectStyle);
const GV_SURVEY_SATELLITE_ICON_URL='https://cdn.jsdelivr.net/gh/gear66me-ui/Galaxy_Viewer@d85d91201ea52aa6524a62394fc81b450b15ac23/viewer/artwork/runtime/navigation/gv-survey-satellite-icon.png';
const gvSurveySelectGroup=document.createElement('div');
gvSurveySelectGroup.id='gv-survey-select-group';const gvSurveySelectButton=document.createElement('button');
gvSurveySelectButton.id='gv-survey-select-galaxy';
gvSurveySelectButton.className='gv-survey-control-button';
gvSurveySelectButton.type='button';
gvSurveySelectButton.setAttribute('aria-label','SELECT SURVEY');
gvSurveySelectButton.innerHTML=`<span class="gv-survey-provider-tile"><img class="gv-survey-provider-icon" src="${GV_SURVEY_SATELLITE_ICON_URL}" alt="" aria-hidden="true" draggable="false"></span><span class="gv-survey-select-label">SELECT SURVEY</span>`;
gvSurveySelectGroup.append(gvSurveySelectButton);
document.body.appendChild(gvSurveySelectGroup);
const gvDestinationRoutePanel=document.createElement('div');
gvDestinationRoutePanel.id='gv-destination-route-panel';gvDestinationRoutePanel.setAttribute('role','status');gvDestinationRoutePanel.setAttribute('aria-live','polite');
Object.assign(gvDestinationRoutePanel.style,{position:'fixed',left:'50%',top:'0px',transform:'translateX(-50%)',zIndex:'8801',display:'none',flexDirection:'column',gap:'2px',width:'236px',boxSizing:'border-box',padding:'2px 5px',border:'1px solid rgba(40,116,255,.90)',borderRadius:'7px',background:'linear-gradient(145deg,rgba(3,18,43,.92),rgba(5,43,91,.88) 58%,rgba(2,16,38,.92))',boxShadow:'inset 0 1px 2px rgba(225,251,255,.16),0 0 5px rgba(40,116,255,.42),0 0 9px rgba(40,116,255,.22)',pointerEvents:'none',userSelect:'none'});
const gvDestinationRouteStyle=document.createElement('style');gvDestinationRouteStyle.id='gv-destination-route-style';
gvDestinationRouteStyle.textContent='#gv-destination-route-panel .gv-destination-route-row{position:relative;display:flex;align-items:center;justify-content:center;gap:0;min-width:0;height:13px;line-height:13px;text-align:center}#gv-destination-route-panel .gv-destination-route-row:first-child{height:26px;min-height:26px;max-height:26px;flex-direction:column;justify-content:center;align-items:center;gap:1px;padding:0;box-sizing:border-box}#gv-destination-route-panel .gv-destination-route-row:first-child .gv-destination-route-label{display:block;flex:0 0 11px;width:100%;height:11px;line-height:11px;text-align:center;color:#DDF5FF;font:400 9.75px/11px "GV Space Age",Arial,sans-serif;letter-spacing:.25px;white-space:nowrap;text-shadow:0 0 2px #FFFFFF,0 0 5px rgba(220,248,255,.95),0 0 9px #168BFF,0 0 15px #006BFF}#gv-destination-route-panel .gv-destination-route-row:first-child .gv-destination-route-name{display:block;flex:0 0 14px;width:100%;height:14px;line-height:14px;min-width:0;max-width:100%;overflow:hidden;text-overflow:clip;white-space:nowrap;text-align:center;color:#F4FCFF;font:400 10.8px/14px "GV Space Age",Arial,sans-serif;letter-spacing:.18px;text-shadow:0 0 1px #FFFFFF,0 0 3px #FFFFFF,0 0 6px rgba(220,248,255,.95),0 0 9px #168BFF,0 0 15px #006BFF,0 0 22px rgba(0,82,255,.82)}#gv-destination-route-panel .gv-destination-route-row:first-child .gv-route-trident{position:absolute;left:3px;top:50%;transform:translateY(-50%);display:flex;align-items:center;justify-content:flex-start;width:22.5px;height:15px;gap:0}#gv-destination-route-panel .gv-destination-route-row:first-child .gv-route-trident-mirror{left:auto;right:3px;transform:translateY(-50%) scaleX(-1)}#gv-destination-route-panel .gv-route-chevron{position:relative;display:block;flex:0 0 7.5px;width:7.5px;height:7.5px;box-sizing:border-box;opacity:0;filter:none}#gv-destination-route-panel .gv-route-chevron i{position:absolute;left:50%;top:50%;width:6.375px;height:6.375px;border-style:solid;border-left:0;border-bottom:0;border-width:2.25px;border-color:#7CCBFF;box-sizing:border-box;filter:drop-shadow(0 0 1.5px rgba(88,191,255,.95));transform:translate(-38%,-50%) rotate(45deg)}#gv-destination-route-panel .gv-route-chevron b{position:absolute;left:50%;top:50%;width:4.875px;height:4.875px;border-style:solid;border-left:0;border-bottom:0;border-width:1.5px;border-color:#F7FDFF;box-sizing:border-box;filter:drop-shadow(0 0 1.1px rgba(220,248,255,.95));transform:translate(-34%,-50%) rotate(45deg)}#gv-destination-route-panel .gv-route-trident.gv-traveling .gv-route-chevron:nth-child(1){animation:gv028TripChevron1 2000ms ease-in-out infinite}#gv-destination-route-panel .gv-route-trident.gv-traveling .gv-route-chevron:nth-child(2){animation:gv028TripChevron2 2000ms ease-in-out infinite}#gv-destination-route-panel .gv-route-trident.gv-traveling .gv-route-chevron:nth-child(3){animation:gv028TripChevron3 2000ms ease-in-out infinite}#gv-destination-route-panel .gv-route-trident.gv-arrived .gv-route-chevron{opacity:1;filter:drop-shadow(0 0 2px #FFFFFF) drop-shadow(0 0 5px #DDF8FF) drop-shadow(0 0 8px #58BFFF)}#gv-destination-route-panel .gv-destination-route-row:nth-child(2){display:none!important}@keyframes gv028TripChevron1{0%,100%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}8%{opacity:1;filter:drop-shadow(0 0 3px rgba(223,251,255,.96)) drop-shadow(0 0 7px rgba(88,191,255,.95))}25%{opacity:.34;filter:drop-shadow(0 0 2px rgba(88,191,255,.38))}42%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}}@keyframes gv028TripChevron2{0%,17%,100%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}25%{opacity:1;filter:drop-shadow(0 0 3px rgba(223,251,255,.96)) drop-shadow(0 0 7px rgba(88,191,255,.95))}42%{opacity:.34;filter:drop-shadow(0 0 2px rgba(88,191,255,.38))}59%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}}@keyframes gv028TripChevron3{0%,34%,100%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}42%{opacity:1;filter:drop-shadow(0 0 3px rgba(223,251,255,.96)) drop-shadow(0 0 7px rgba(88,191,255,.95))}59%{opacity:.34;filter:drop-shadow(0 0 2px rgba(88,191,255,.38))}76%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}}';
document.head.appendChild(gvDestinationRouteStyle);
const gvMakeDestinationRouteRow=(label)=>{const row=document.createElement('div');row.className='gv-destination-route-row';const trident=document.createElement('span');trident.className='gv-route-trident';trident.setAttribute('aria-hidden','true');for(let i=0;i<3;i++){const tooth=document.createElement('span');tooth.className='gv-route-chevron';const outer=document.createElement('i'),inner=document.createElement('b');tooth.append(outer,inner);trident.appendChild(tooth)}const title=document.createElement('span');title.className='gv-destination-route-label';title.textContent=label;const name=document.createElement('span');name.className='gv-destination-route-name';name.textContent='—';const mirror=trident.cloneNode(true);mirror.classList.add('gv-route-trident-mirror');row.append(trident,mirror,title,name);gvDestinationRoutePanel.appendChild(row);return {row,trident,mirror,name}};
const gvDestinationConstellationRow=gvMakeDestinationRouteRow('CONSTELLATION'),gvDestinationGalaxyRow=gvMakeDestinationRouteRow('GALAXY');let gvDestinationRouteState=null;document.body.appendChild(gvDestinationRoutePanel);
const gvConstellationCenterLabel=document.createElement('div');
gvConstellationCenterLabel.id='gv-constellation-center-label';
gvConstellationCenterLabel.textContent='CONSTELLATION —';
gvConstellationCenterLabel.setAttribute('role','status');
gvConstellationCenterLabel.setAttribute('aria-live','polite');
Object.assign(gvConstellationCenterLabel.style,{
    position:'fixed',left:'50%',top:'0px',zIndex:'8800',display:'none',width:'calc(100vw - 28px)',maxWidth:'430px',boxSizing:'border-box',
    transform:'translateX(-50%)',textAlign:'center',whiteSpace:'normal',overflowWrap:'anywhere',wordBreak:'normal',textWrap:'balance',lineHeight:'1.42',
    color:'#EAF8FF',font:'400 16px/1.42 "GV Space Age",sans-serif',letterSpacing:'1.05px',
    textShadow:'0 0 1px #FFFFFF, 0 0 3px #FFFFFF, 0 0 5px #FFFFFF, 0 0 8px #087BFF, 0 0 14px #005BFF, 0 0 24px #0055FF, 0 0 19px rgba(0,82,255,.49), 0 0 29px rgba(0,65,255,.44)',
    filter:'drop-shadow(0 0 1px rgba(255,255,255,1)) drop-shadow(0 0 3px rgba(0,112,255,.5)) drop-shadow(0 0 7px rgba(0,88,255,.5)) drop-shadow(0 0 13px rgba(0,70,255,.49)) drop-shadow(0 0 21px rgba(0,55,235,.41))',
    pointerEvents:'none',userSelect:'none'
});
document.body.appendChild(gvConstellationCenterLabel);
let gvConstellationCenterKey='';
let gvConstellationCenterName=undefined;
let gvConstellationLastCheckedCenter=null;
let gvConstellationCheckTimer=0;
let gvConstellationSettleTimer=0;
let gvConstellationsActive=false;
let gvConstellationArtworkWatchdog=0;
function gvStopConstellationPolling(){
    if(gvConstellationCheckTimer){clearTimeout(gvConstellationCheckTimer);gvConstellationCheckTimer=0}
    if(gvConstellationSettleTimer){clearTimeout(gvConstellationSettleTimer);gvConstellationSettleTimer=0}
    if(gvConstellationArtworkWatchdog){clearInterval(gvConstellationArtworkWatchdog);gvConstellationArtworkWatchdog=0}
    gvConstellationCenterLabel.style.display='none';
}
function gvStartConstellationPolling(){
    if(!gvConstellationsActive)return;
    if(!gvConstellationArtworkWatchdog)gvConstellationArtworkWatchdog=setInterval(()=>{if(gvConstellationsActive&&document.visibilityState==='visible')gvRetryMissingTravelConstellationArtwork()},1000);
    gvSyncConstellationCenterLabel(true);
}
const GV_CONSTELLATION_MOVE_THRESHOLD_DEG=1;
const GV_CONSTELLATION_CHECK_DELAY_MS=250;
const GV_CONSTELLATION_SETTLE_DELAY_MS=350;
let gvConstellationPollingSuspended=false;
function gvConstellationAngularMoveDeg(a,b){
    if(!a||!b)return Infinity;
    const rad=Math.PI/180,dec1=a.dec*rad,dec2=b.dec*rad,dDec=(b.dec-a.dec)*rad;
    const dRa=((b.ra-a.ra+540)%360-180)*rad;
    const h=Math.sin(dDec/2)**2+Math.cos(dec1)*Math.cos(dec2)*Math.sin(dRa/2)**2;
    return 2*Math.asin(Math.min(1,Math.sqrt(Math.max(0,h))))/rad;
}
function gvSyncConstellationCenterLabel(force=false){
    const routeBannerActive=gvDestinationRoutePanel.style.display==='flex';
    if((!gvConstellationsActive&&!routeBannerActive)||gvConstellationPollingSuspended)return;
    try{
        if(gvNavigationTravelActive)return;
        const center=aladin.getRaDec?.();
        const ra=Number(Array.isArray(center)?center[0]:(center?.ra??center?.[0]));
        const dec=Number(Array.isArray(center)?center[1]:(center?.dec??center?.[1]));
        if(!Number.isFinite(ra)||!Number.isFinite(dec))return;
        const current={ra,dec};
        if(!force&&gvConstellationAngularMoveDeg(gvConstellationLastCheckedCenter,current)<GV_CONSTELLATION_MOVE_THRESHOLD_DEG)return;
        gvConstellationLastCheckedCenter=current;
        const key=Math.round(ra*100)+':'+Math.round(dec*100);
        if(key===gvConstellationCenterKey)return;
        gvConstellationCenterKey=key;
        const name=window.GalaxyViewerConstellationRegions?.getConstellationAt?.(ra,dec)||null;
        const labelName=String(name||'').trim().toUpperCase();
        const routeBannerActive=gvDestinationRoutePanel.style.display==='flex';
        // BLD 0231: the arrived destination tile follows the live sky center even
        // when the optional constellation overlay/menu is disabled.
        if(routeBannerActive&&gvDestinationConstellationRow?.name){
            gvDestinationConstellationRow.name.textContent=labelName||'—';
            if(gvDestinationConstellationRow.trident){
                gvDestinationConstellationRow.trident.classList.remove('gv-traveling');
                gvDestinationConstellationRow.trident.classList.add('gv-arrived');
                gvDestinationConstellationRow.mirror?.classList.remove('gv-traveling');
                gvDestinationConstellationRow.mirror?.classList.add('gv-arrived');
            }
            if(gvDestinationGalaxyRow?.row)gvDestinationGalaxyRow.row.style.display='none';
        }
        // Do not redraw/reapply the overlay when the center remains in the same constellation.
        if(labelName===gvConstellationCenterName)return;
        gvConstellationCenterName=labelName;
        gvConstellationCenterLabel.replaceChildren();
        const prefix=document.createElement('span');prefix.textContent='CONSTELLATION';Object.assign(prefix.style,{display:'block',textAlign:'center',fontSize:'11px',letterSpacing:'1.5px',lineHeight:'1.5'});
        const constellation=document.createElement('span');constellation.textContent=labelName||'—';Object.assign(constellation.style,{display:'block',width:'100%',textAlign:'center',fontSize:'16px',lineHeight:'1.35',overflowWrap:'anywhere'});
        gvConstellationCenterLabel.append(prefix,constellation);
        if(gvConstellationPromise)gvConstellationPromise.then(layer=>layer.setCenterConstellation(name)).catch(error=>console.warn('GV CENTER HIGHLIGHT FAILED',error));
    }catch(error){console.warn('GV CONSTELLATION CENTER LABEL UPDATE FAILED',error)}
}
function gvQueueConstellationCenterRefresh(){
    const routeBannerActive=gvDestinationRoutePanel.style.display==='flex';
    if((!gvConstellationsActive&&!routeBannerActive)||gvConstellationPollingSuspended||gvNavigationTravelActive||document.visibilityState!=='visible')return;
    const center=aladin.getRaDec?.();
    const ra=Number(Array.isArray(center)?center[0]:(center?.ra??center?.[0]));
    const dec=Number(Array.isArray(center)?center[1]:(center?.dec??center?.[1]));
    if(Number.isFinite(ra)&&Number.isFinite(dec)&&gvConstellationAngularMoveDeg(gvConstellationLastCheckedCenter,{ra,dec})>=GV_CONSTELLATION_MOVE_THRESHOLD_DEG&&!gvConstellationCheckTimer){
        gvConstellationCheckTimer=setTimeout(()=>{gvConstellationCheckTimer=0;gvSyncConstellationCenterLabel(false)},GV_CONSTELLATION_CHECK_DELAY_MS);
    }
    if(gvConstellationSettleTimer)clearTimeout(gvConstellationSettleTimer);
    gvConstellationSettleTimer=setTimeout(()=>{gvConstellationSettleTimer=0;gvSyncConstellationCenterLabel(true)},GV_CONSTELLATION_SETTLE_DELAY_MS);
}
try{aladin.on('positionChanged',gvQueueConstellationCenterRefresh)}catch(error){console.warn('GV CONSTELLATION CENTER POSITION LISTENER FAILED',error)}
try{aladin.on('zoomChanged',gvQueueConstellationCenterRefresh)}catch(error){console.warn('GV CONSTELLATION CENTER ZOOM LISTENER FAILED',error)}
function gvHideSurveySelectButton(){gvSurveySelectGroup.style.display='none';gvConstellationCenterLabel.style.display='none';gvDestinationRoutePanel.style.display='none'}
function gvSurveySelectLabel(){
    const provider=String(gvSurveyMode?.provider||'').toUpperCase();
    const label=provider?(GV_SURVEY_PROVIDER_META[provider]?.label||provider)+' SURVEY':'SELECT SURVEY';
    const e=gvSurveySelectButton.querySelector('.gv-survey-select-label');
    if(e)e.textContent=label;
    gvSurveySelectButton.setAttribute('aria-label',label);
}
function gvSyncSurveyProviderIcon(){
    const img=gvSurveySelectButton.querySelector('.gv-survey-provider-icon');
    if(!img)return;
    const provider=String(gvSurveyMode?.provider||'').toUpperCase();
    const icon=GV_SURVEY_PROVIDER_META[provider]?.icon||GV_SURVEY_SATELLITE_ICON_URL;
    if(img.src!==icon)img.src=icon;
    gvSurveySelectButton.setAttribute('aria-label',provider?provider+' SURVEY':'SELECT SURVEY');
}
function gvPositionProviderSurveyPanel(){
    const panel=target?.panel;
    if(!panel)return;
    if(panel.parentElement!==document.body)document.body.appendChild(panel);
    const r=gvSurveySelectGroup.getBoundingClientRect();
    panel.style.position='fixed';
    panel.style.boxSizing='border-box';
    panel.style.width=Math.round(r.width)+'px';
    panel.style.left=Math.round(r.left+r.width/2)+'px';
    panel.style.right='auto';
    panel.style.top=Math.round(r.bottom+4)+'px';
    panel.style.transform='translateX(-50%)';
    panel.style.zIndex='8901';
}
function gvSyncSurveySelectButton(){
    const coord=document.getElementById('gv-coordinate-host');
    if(!coord){gvHideSurveySelectButton();return}
    const r=coord.getBoundingClientRect();
    if(!r.width||!r.height){gvHideSurveySelectButton();return}
    gvSurveySelectLabel();
    gvSyncSurveyProviderIcon();
    const center=Math.round(r.left+r.width/2);
    const top=Math.round(r.bottom+5);
    const groupWidth=236;
    gvSurveySelectGroup.style.left=center+'px';
    gvSurveySelectGroup.style.top=top+'px';
    gvConstellationCenterLabel.style.left=center+'px';
    gvConstellationCenterLabel.style.top=(top+38+10)+'px';
    // Size to the actual label text, not the selector's fixed width. The
    // fixed-position anchor and translate keep every constellation name centered.
    gvConstellationCenterLabel.style.width='max-content';
    gvConstellationCenterLabel.style.maxWidth='calc(100vw - 32px)';
    gvConstellationCenterLabel.style.whiteSpace='normal';
    gvConstellationCenterLabel.style.textAlign='center';
    gvConstellationCenterLabel.style.textWrap='balance';
    gvConstellationCenterLabel.style.left=center+'px';
    gvConstellationCenterLabel.style.transform='translateX(-50%)';
    gvConstellationCenterLabel.style.textAlign='center';
    gvConstellationCenterLabel.style.display='none';
    gvSyncConstellationCenterLabel();
    gvDestinationRoutePanel.style.left=center+'px';gvDestinationRoutePanel.style.top=(top+43)+'px';gvDestinationRoutePanel.style.width=groupWidth+'px';
    if(gvDestinationRouteState){gvDestinationRoutePanel.style.display='flex';gvConstellationCenterLabel.style.display='none'}else gvDestinationRoutePanel.style.display='none';
    gvSurveySelectGroup.style.width=groupWidth+'px';
    document.documentElement.style.setProperty('--gv-survey-control-width',groupWidth+'px');
    // The selector is a navigation control, not a navigation action. Never
    // leave it disabled by a stale in-flight flag; provider selection itself
    // still checks navigationInFlight before changing survey state.
    gvSurveySelectButton.disabled=false;
    gvSurveySelectGroup.style.display='grid';
    if(target?.open)gvPositionProviderSurveyPanel();
}
// BLD 0389 — open/close the provider panel on pointerdown, not the later
// synthesized click. This removes the mobile tap-dispatch delay. Keep click as
// a keyboard/accessibility fallback and suppress its duplicate after pointerdown.
let gvSurveyPointerHandledAt=0;
const gvToggleSurveyProviderMenu=()=>{
    // Toggle first so the visible panel is opened in the same input task.
    target?.toggle?.();
    try{galaxyNavigator.closeSurveySelector?.()}catch(error){console.warn('GV GALAXY SELECTOR CLOSE FAILED',error)}
    if(target?.open)requestAnimationFrame(gvPositionProviderSurveyPanel);
};
gvSurveySelectButton.addEventListener('pointerdown',event=>{
    if(event.button!==undefined&&event.button!==0)return;
    event.preventDefault();
    event.stopPropagation();
    gvSurveyPointerHandledAt=performance.now();
    gvToggleSurveyProviderMenu();
},{passive:false});
gvSurveySelectButton.addEventListener('click',event=>{
    event.preventDefault();
    event.stopPropagation();
    if(performance.now()-gvSurveyPointerHandledAt<800)return;
    gvToggleSurveyProviderMenu();
});
window.addEventListener('resize',()=>requestAnimationFrame(()=>{gvSyncSurveySelectButton();if(target?.open)gvPositionProviderSurveyPanel()}),{passive:true});
requestAnimationFrame(gvSyncSurveySelectButton);
const randomGalaxyBridge=Object.freeze({
    get activeDestination(){return activeDestination},
    get currentDestination(){return activeDestination},
    getState(){return {
        activeDestination,
        currentDestination:activeDestination,
        surveyProvider:gvSurveyMode?.provider||'',
        surveyRecords:gvSurveyMode?.records||null,
        surveyIndex:Number.isInteger(gvSurveyMode?.index)?gvSurveyMode.index:-1
    }}
});
window.GalaxyRandomGalaxy=randomGalaxyBridge;
const travelPresentation=window.GalaxyRandomTravelPresentation.mount(document.getElementById('aladin-cosmic-command-test'));
const destinationPresentation=window.GalaxyDestinationPresentation.mount(document.getElementById('aladin-cosmic-command-test'),{onBackToSky:()=>requestAnimationFrame(()=>{gvResyncEarthPointerFromAladin();gvSyncSurveySelectButton()})});

const headsUpDisplay=window.GalaxyViewerHeadsUpDisplay.mount(document.getElementById('aladin-cosmic-command-test'),{
    routeEngine:navigationRuntime,
    randomGalaxy:randomGalaxyBridge
});
// GV028: move the existing three-row HUD as one untouched unit and add TRIP as a sibling.
// The HUD's render() owns its children, so the label must never be inserted inside the HUD.
const gvTripHud=headsUpDisplay.root;
if(gvTripHud){
    // The HUD module stylesheet owns top:128px. Override that class rule explicitly.
    const gvTripGeometry=document.createElement('style');
    gvTripGeometry.id='gv028-trip-geometry';
    gvTripGeometry.textContent='.gv-heads-up-display{top:158px!important}.gv-hud-row{min-height:16px!important}';
    document.head.appendChild(gvTripGeometry);
    const gvTripLabel=document.createElement('div');
    gvTripLabel.id='gv-trip-label';
    gvTripLabel.textContent='TRIP';
    Object.assign(gvTripLabel.style,{
        position:'absolute',
        right:'8px',
        top:'145px',
        zIndex:'7211',
        width:'48px',
        textAlign:'center',
        color:'#DDF8FF',
        font:'400 8px/8px "GV Space Age",Arial,sans-serif',
        letterSpacing:'1px',
        textShadow:'0 0 5px rgba(88,191,255,.65)',
        pointerEvents:'none',
        userSelect:'none'
    });
    gvTripHud.parentElement?.appendChild(gvTripLabel);

    // GV028 TRIP cue — exact UHD provider-prompt sequence adapted horizontally.
    // Same directional cascade: first -> second -> third -> destination flash -> reset.
    // Same approved cyan/white double-chevron visual; only uniformly scaled and rotated horizontal.
    const gvTripPointerStyle=document.createElement('style');
    gvTripPointerStyle.id='gv028-trip-pointer-style';
    gvTripPointerStyle.textContent='#gv-trip-pointer .gv-trip-chevron{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}#gv-trip-pointer.gv-traveling .gv-trip-chevron:nth-child(1){animation:gv028TripChevron1 2000ms ease-in-out infinite}#gv-trip-pointer.gv-traveling .gv-trip-chevron:nth-child(2){animation:gv028TripChevron2 2000ms ease-in-out infinite}#gv-trip-pointer.gv-traveling .gv-trip-chevron:nth-child(3){animation:gv028TripChevron3 2000ms ease-in-out infinite}.gv-heads-up-display.gv-trip-destination-cycle .gv-hud-row[data-state="current"]{animation:gv028TripDestination 2000ms ease-in-out infinite}@keyframes gv028TripChevron1{0%,100%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}8%{opacity:1;filter:drop-shadow(0 0 3px rgba(223,251,255,.96)) drop-shadow(0 0 7px rgba(88,191,255,.95))}25%{opacity:.34;filter:drop-shadow(0 0 2px rgba(88,191,255,.38))}42%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}}@keyframes gv028TripChevron2{0%,17%,100%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}25%{opacity:1;filter:drop-shadow(0 0 3px rgba(223,251,255,.96)) drop-shadow(0 0 7px rgba(88,191,255,.95))}42%{opacity:.34;filter:drop-shadow(0 0 2px rgba(88,191,255,.38))}59%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}}@keyframes gv028TripChevron3{0%,34%,100%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}42%{opacity:1;filter:drop-shadow(0 0 3px rgba(223,251,255,.96)) drop-shadow(0 0 7px rgba(88,191,255,.95))}59%{opacity:.34;filter:drop-shadow(0 0 2px rgba(88,191,255,.38))}76%{opacity:0;filter:drop-shadow(0 0 0 rgba(88,191,255,0))}}@keyframes gv028TripDestination{0%,70%,75%,95%,100%{filter:none}83%{filter:brightness(1.48) drop-shadow(0 0 5px rgba(221,248,255,.94)) drop-shadow(0 0 10px rgba(88,191,255,.88))}89%{filter:none}}';
    document.head.appendChild(gvTripPointerStyle);
    const gvTripPointer=document.createElement('div');
    gvTripPointer.id='gv-trip-pointer';
    gvTripPointer.setAttribute('aria-hidden','true');
    Object.assign(gvTripPointer.style,{
        position:'absolute',
        right:'61px',
        top:'161px',
        zIndex:'7212',
        display:'none',
        alignItems:'center',
        gap:'0px',
        width:'18px',
        height:'12px',
        visibility:'hidden',
        pointerEvents:'none',
        userSelect:'none'
    });
    for(let i=0;i<3;i++){
        const tooth=document.createElement('span');
        tooth.className='gv-trip-chevron';
        Object.assign(tooth.style,{position:'relative',display:'block',width:'6px',height:'6px',boxSizing:'border-box'});
        const outer=document.createElement('i');
        const inner=document.createElement('b');
        Object.assign(outer.style,{position:'absolute',left:'50%',top:'50%',width:'5.1px',height:'5.1px',borderStyle:'solid',borderLeft:'0',borderBottom:'0',borderWidth:'1.8px',borderColor:'#7CCBFF',boxSizing:'border-box',filter:'drop-shadow(0 0 1.2px rgba(88,191,255,.90))',transform:'translate(-38%,-50%) rotate(45deg)'});
        Object.assign(inner.style,{position:'absolute',left:'50%',top:'50%',width:'3.9px',height:'3.9px',borderStyle:'solid',borderLeft:'0',borderBottom:'0',borderWidth:'1.2px',borderColor:'#DFFBFF',boxSizing:'border-box',filter:'drop-shadow(0 0 .9px rgba(98,216,255,.80))',transform:'translate(-34%,-50%) rotate(45deg)'});
        tooth.append(outer,inner);
        gvTripPointer.appendChild(tooth);
    }
    document.getElementById('aladin-cosmic-command-test')?.appendChild(gvTripPointer);
}
function gvSetTripCycle(active){
    const p=document.getElementById('gv-trip-pointer');
    if(!p)return;
    const on=Boolean(active);
    if(on){
        p.style.visibility='visible';
        p.style.display='flex';
        p.classList.remove('gv-traveling');
        void p.offsetWidth;
        p.classList.add('gv-traveling');
    }else{
        p.classList.remove('gv-traveling');
        p.style.visibility='hidden';
        p.style.display='none';
    }
    document.querySelector('.gv-heads-up-display')?.classList.toggle('gv-trip-destination-cycle',on);
}
function gvSetDestinationRouteIndicator(destination=null,traveling=false){
 if(destination){const ra=Number(destination.ra??destination.imageCenter?.[0]),dec=Number(destination.dec??destination.imageCenter?.[1]);const constellation=String(destination.constellation||window.GalaxyViewerConstellationRegions?.getConstellationAt?.(ra,dec)||'UNKNOWN CONSTELLATION').trim().toUpperCase();const galaxy=String(destination.name||destination.designation||destination.objectName||destination.target||destination.id||'DESTINATION GALAXY').replace(/\s+/g,' ').trim();gvDestinationRouteState=Object.freeze({constellation,galaxy})}
 if(!gvDestinationRouteState)return;
 gvDestinationConstellationRow.name.textContent=gvDestinationRouteState.constellation;gvDestinationGalaxyRow.name.textContent=gvDestinationRouteState.galaxy;
 const trident=gvDestinationConstellationRow.trident;
 if(trident){
    trident.classList.toggle('gv-traveling',Boolean(traveling));
    trident.classList.toggle('gv-arrived',!traveling);
    gvDestinationConstellationRow.mirror?.classList.toggle('gv-traveling',Boolean(traveling));
    gvDestinationConstellationRow.mirror?.classList.toggle('gv-arrived',!traveling);
 }
 gvDestinationGalaxyRow.row.style.display='none';
 gvDestinationRoutePanel.style.display='flex';gvConstellationCenterLabel.style.display='none';gvSyncSurveySelectButton();
}
// GV028 FIRST-TRIP GUARANTEE: start the TRIP cue directly from the physical
// Random/START button press, before the click callback enters navigation.
galaxyNavigator?.random?.addEventListener('pointerdown',event=>{
    if(event.button!==undefined&&event.button!==0)return;
    if(galaxyNavigator.random.disabled)return;
    gvSetTripCycle(true);
    try{hamburger?.selectProjection?.('SPHERICAL');console.info('GV STARTUP PROJECTION SWITCHED TO SPHERICAL')}catch(error){console.error('GV STARTUP SPHERICAL PROJECTION SWITCH FAILED',error)}
    gvSetDestinationRouteIndicator(null,true);
},true);

// ============================================================================
// SECTION 033A — DIRECT ARRIVAL HD OVERLAY / VIGNETTE LAB
// ECO: GV200-001 BUILD 0037
// Presentation only: vignette + CROSS FADE + spring-loaded ZOOM.
// Navigation remains sole owner of destination RA/Dec/FOV/orientation.
// ============================================================================
const DIRECT_HD_LAYER='GV_DIRECT_HD_0059';
let directHdLayerSequence=0;
let directHdLayerName=DIRECT_HD_LAYER;
const CANVAS_IMAGE_PROXY='https://gv-cloudflare-auto-astrometry-curator-0015.gear66me.workers.dev/api/image?url=';
const MAX_BLEND_DIMENSION=768;
const VIGNETTE=Object.freeze({diameter:1.04,core:0.72,mid1:0.42,mid2:0.72,mid3:0.90,alpha1:0.90,alpha2:0.52,alpha3:0.16});
const GV_VIGNETTE_EXCEPTIONS=Object.freeze({
    potw1947a:Object.freeze({mode:'edge-only',edgeBlend:0.10,decay:1.25})
});
function gvVignetteException(destination,record){
    const values=[
        record?.archiveId,record?.id,record?.imageUrl,record?.selectedImageUrl,record?.sourceUrl,
        destination?.archiveId,destination?.id,destination?.imageUrl,destination?.selectedImageUrl,destination?.sourceUrl
    ].map(value=>String(value||'').toLowerCase());
    for(const [key,config] of Object.entries(GV_VIGNETTE_EXCEPTIONS)){
        if(values.some(value=>value===key||value.includes(key)))return config;
    }
    return null;
}
let directHdOverlay=null;
let directHdDestination=null;
// BUILD 0007 — capture Android touch gestures at document level so Aladin's
// canvas handlers cannot swallow the second pointer before Galaxy Viewer sees it.
const gvSkyPinch={startGap:0,startFov:0,active:false};
function gvSkyTouchGap(touches){
    if(!touches||touches.length<2)return 0;
    return Math.hypot(touches[0].clientX-touches[1].clientX,touches[0].clientY-touches[1].clientY);
}
function gvSkyReadFov(){
    const value=aladin.getFov?.();
    return Number(Array.isArray(value)?value[0]:(value?.x??value?.fovX??value));
}
// BUILD 0012 ROOT-CAUSE FIX: do not capture and stopImmediatePropagation on
// touchstart/touchmove. Aladin Lite 3.9.5 already implements native pinch zoom;
// the previous document-capture handler intercepted both touch events before
// Aladin could process them, and the custom path did not reliably reach the
// active HD image surface. Keep touch gestures enabled for Aladin's own handler.
if(gvSkyRoot){
    gvSkyRoot.style.touchAction='none';
    gvSkyRoot.querySelectorAll('canvas').forEach(canvas=>{canvas.style.touchAction='none'});
}
console.info('GV0012 PINCH HANDLER: delegated to Aladin Lite native touch implementation');

let directHdObjectUrl=null;
let directHdStaged=null;
let directHdPresentationObjectUrl=null;
// BUILD 0031: three-row HUD limits image readiness probes to three galaxies; these are not in the HD overlay URL registry.
const gvCleanImageObjectUrls=[];
function gvTrackCleanImageObjectUrl(url){
    const value=String(url||'').trim();if(!value||gvCleanImageObjectUrls.includes(value))return value;
    gvCleanImageObjectUrls.push(value);
    while(gvCleanImageObjectUrls.length>2){
        const staleIndex=gvCleanImageObjectUrls.findIndex(item=>item!==directHdPresentationObjectUrl);
        if(staleIndex<0)break;
        const [stale]=gvCleanImageObjectUrls.splice(staleIndex,1);
        try{URL.revokeObjectURL(stale)}catch(_){}
    }
    return value;
}
function gvReleaseCleanImageObjectUrl(url){
    const value=String(url||'').trim();if(!value)return;
    const index=gvCleanImageObjectUrls.indexOf(value);if(index>=0)gvCleanImageObjectUrls.splice(index,1);
    try{URL.revokeObjectURL(value)}catch(_){}
    if(directHdPresentationObjectUrl===value)directHdPresentationObjectUrl=null;
}
const GV_HD_RETIRE_FOV=50;
let gvHdTravelRetired=false;
// BUILD 0004 — bounded HD resource ownership: maximum three tracked object URLs; stale resources are explicitly revoked.
// BUILD 0094: HD URLs are bounded and navigation history is capped below.
const GV_HD_RESOURCE_WINDOW=2;
let directHdDisplayWcs=null;
const gvHdObjectUrls=[];
function gvTrackHdObjectUrl(url){
    const value=String(url||'').trim();
    if(!value||gvHdObjectUrls.includes(value))return;
    gvHdObjectUrls.push(value);
    while(gvHdObjectUrls.length>GV_HD_RESOURCE_WINDOW){
        const staleIndex=gvHdObjectUrls.findIndex(item=>item!==directHdObjectUrl);
        if(staleIndex<0)break;
        const [stale]=gvHdObjectUrls.splice(staleIndex,1);
        try{URL.revokeObjectURL(stale)}catch(_){}
    }
}
// BUILD 0032 — mandatory bounded image cleanup, targeted CacheStorage purge, and per-arrival memory diagnostics.
const GV_MEMORY_DIAGNOSTIC_MS=30*1000;
let gvMemoryDiagnosticTimer=0;
function gvMemoryDiagnosticSnapshot(reason='periodic'){
    let heap=null;
    try{const m=performance?.memory;if(m&&Number.isFinite(m.usedJSHeapSize))heap={usedMB:Math.round(m.usedJSHeapSize/1048576),totalMB:Math.round(m.totalJSHeapSize/1048576),limitMB:Math.round(m.jsHeapSizeLimit/1048576)}}catch(_){}
    let imageNodes=0,canvasNodes=0,searchThumbnails=0;
    try{imageNodes=document.querySelectorAll('img').length;canvasNodes=document.querySelectorAll('canvas').length;searchThumbnails=document.querySelectorAll('.gv-search-result-thumb img').length}catch(_){}
    let pendingPrewarm=!!gvNextTripPrewarm;
    let navigatorThumbnails=null,providerArtworkCache=null;try{if(typeof window.GV_NAVIGATOR_MEMORY_SNAPSHOT==='function')navigatorThumbnails=window.GV_NAVIGATOR_MEMORY_SNAPSHOT()}catch(_){}try{if(window.GVProviderArtwork&&typeof window.GVProviderArtwork.cacheDiagnostics==='function')providerArtworkCache=window.GVProviderArtwork.cacheDiagnostics()}catch(_){}const snapshot={build:GV200001_BUILD,reason,at:Math.round(performance.now()),heap,hd:typeof gvHdResourceSnapshot==='function'?gvHdResourceSnapshot():null,prewarm:pendingPrewarm,prewarmGeneration:typeof gvNextTripPrewarmGeneration!=='undefined'?gvNextTripPrewarmGeneration:null,prewarmPrepared:typeof gvNextTripPrewarm!=='undefined'&&!!gvNextTripPrewarm?.preparedValue,objectUrls:typeof gvHdObjectUrls!=='undefined'?gvHdObjectUrls.length:null,cleanObjectUrls:typeof gvCleanImageObjectUrls!=='undefined'?gvCleanImageObjectUrls.length:null,constellationArtwork:typeof gvConstellationArtworkPrewarm!=='undefined'?gvConstellationArtworkPrewarm.size:null,providerOrigins:typeof gvProviderPortalOrigins!=='undefined'?gvProviderPortalOrigins.length:null,images:imageNodes,searchThumbnails,canvases:canvasNodes,navigatorThumbnails,providerArtworkCache,travel:!!gvNavigationTravelActive,hipsSuspended:!!window.GV_NAV_HIPS_FETCH_SUSPENDED};
    console.info('GV MEMORY WORKLOAD SNAPSHOT',snapshot);
    return snapshot;
}

const GV_IMAGE_CACHE_NAME_RE=/(survey|thumbnail|galaxy[-_]?image|image[-_]?cache|avm[-_]?image)/i;
let gvImageCachePurgePromise=Promise.resolve();
async function gvClearObsoleteImageCaches(reason='galaxy-arrival'){
    // CacheStorage is script-managed storage; the browser's private HTTP cache is not exposed to page JavaScript.
    if(!('caches' in window)||typeof caches.keys!=='function')return {supported:false,deleted:0,reason};
    const run=async()=>{
        let deleted=0;
        try{
            const names=await caches.keys();
            for(const name of names){
                if(!GV_IMAGE_CACHE_NAME_RE.test(name))continue;
                try{if(await caches.delete(name))deleted++}catch(error){console.warn('GV IMAGE CACHE DELETE FAILED',name,error)}
            }
        }catch(error){console.warn('GV IMAGE CACHE ENUMERATION FAILED',error)}
        const result={supported:true,deleted,reason,at:Math.round(performance.now())};
        console.info('GV IMAGE CACHE PURGE',result);
        return result;
    };
    gvImageCachePurgePromise=gvImageCachePurgePromise.then(run,run);
    return gvImageCachePurgePromise;
}
function gvMandatoryImageMemorySweep(reason='galaxy-arrival'){
    // Transient canvases are zeroed; decoded bitmaps are closed in gvLoadGate2MImage's finally block.
    try{
        for(const canvas of document.querySelectorAll('canvas[data-gv-transient="1"]')){canvas.width=0;canvas.height=0;canvas.remove()}
    }catch(_){}
    gvMemoryDiagnosticSnapshot('arrival:'+reason);
    gvClearObsoleteImageCaches(reason).then(result=>console.info('GV MEMORY SWEEP CACHE OUTCOME',{reason,...result})).catch(error=>console.warn('GV MEMORY SWEEP CACHE OUTCOME FAILED',{reason,error:String(error)}));
}

function gvStartMemoryDiagnostics(){
    if(gvMemoryDiagnosticTimer)return;
    gvMemoryDiagnosticSnapshot('startup');
    gvMemoryDiagnosticTimer=setInterval(()=>gvMemoryDiagnosticSnapshot('30-second'),GV_MEMORY_DIAGNOSTIC_MS);
}
function gvHdResourceSnapshot(){
    return Object.freeze({
        window:GV_HD_RESOURCE_WINDOW,
        tracked:gvHdObjectUrls.length,
        current:directHdObjectUrl?1:0,
        overlay:directHdOverlay?1:0
    });
}
function gvReleaseHdObjectUrl(url){
    const value=String(url||'').trim();
    if(!value)return;
    const index=gvHdObjectUrls.indexOf(value);
    if(index>=0)gvHdObjectUrls.splice(index,1);
    try{URL.revokeObjectURL(value)}catch(_){}
    if(directHdObjectUrl===value)directHdObjectUrl=null;
}
const GV_MASTER_CATALOG_URL='https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/release/viewer/image-databases/master-database/gv-master-catalog.json';
const GV_AVM_RUNTIME_CATALOG_URL='https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/release/viewer/image-databases/master-database/avm-metadata/gv-avm-runtime-catalog-0006.json';
let gvAvmRuntimePromise=null;
function gvCanonicalAvmImageUrl(value){
    return String(value??'').trim().replace(/^https?:\/\/www\.eso\.org\/public\/archives\/images\/screen\//i,'https://cdn.eso.org/images/screen/');
}
async function gvLoadAvmRuntimeCatalog(){
    if(!gvAvmRuntimePromise){
        gvAvmRuntimePromise=fetch(fresh(GV_AVM_RUNTIME_CATALOG_URL)+'&gv-json-integrity=20262023-0006',{cache:'no-store'})
            .then(response=>{if(!response.ok)throw new Error('GV AVM RUNTIME CATALOG HTTP '+response.status);return response.json()})
            .then(payload=>{
                const records=Array.isArray(payload)?payload:payload?.records;
                if(!Array.isArray(records)||records.length===0)throw new Error('GV AVM RUNTIME CATALOG INVALID: expected non-empty records from 0004');
                const byUrl=new Map(),byId=new Map();
                for(const record of records){
                    const url=gvCanonicalAvmImageUrl(record?.imageUrl).toLowerCase();
                    const id=String(record?.archiveId||'').trim().toLowerCase();
                    if(url)byUrl.set(url,record);
                    if(id)byId.set(id,record);
                }
                return Object.freeze({records,byUrl,byId});
            });
    }
    return gvAvmRuntimePromise;
}
async function gvRuntimeAvmRecord(destination){
    const catalog=await gvLoadAvmRuntimeCatalog();
    const url=gvCanonicalAvmImageUrl(directHdUrl(destination)).toLowerCase();
    const id=String(destination?.archiveId||destination?.id||destination?.providerId||'').trim().toLowerCase();
    const record=catalog.byUrl.get(url)||catalog.byId.get(id);
    if(!record)throw new Error('GV AVM RUNTIME RECORD MISSING: '+(url||id));
    // BUILD 0035 targeted correction: ESO potw1007a / NGC 4945 is rendered 90 deg off.
    // Apply the camera-convention correction only to this archive image.
    // NGC 7331 Spitzer ssc2004-12a1: published source image is 1239x805 px and 12.6x8.2 arcmin.
    // The catalog's 2.68x2.01 arcmin describes the galaxy footprint, not the full image footprint;
    // the runtime scalar FOV had been copied to both axes, causing a horizontally compressed registration.
    const effectiveRecord=id==='potw1007a'
        ?{...record,aladinRotation:45}
        :(id==='ssc2004-12a1'||/ssc2004-12a1/i.test(url))
            ?{...record,fovXDegrees:0.21,fovYDegrees:8.2/60,fovDegrees:0.21,
                fieldOfViewDegrees:{widthDegrees:0.21,heightDegrees:8.2/60,effectiveDegrees:Math.sqrt(0.21*(8.2/60))},
                referenceDimension:[1239,805]}
            :record;
    const recordUrl=gvCanonicalAvmImageUrl(effectiveRecord?.imageUrl).toLowerCase();
    if(url&&recordUrl!==url)throw new Error('GV AVM RUNTIME IMAGE MISMATCH: destination='+url+' record='+recordUrl);
    return effectiveRecord;
}
function gvSyntheticWcsFromRuntimeRecord(record,width,height){
    const ra=Number(record?.ra),dec=Number(record?.dec);
    const fovX=Number(record?.fovXDegrees??record?.fieldOfViewDegrees?.widthDegrees??record?.fovDegrees);
    const fovY=Number(record?.fieldOfViewDegrees?.heightDegrees??record?.fovYDegrees??record?.fovHeightDegrees??record?.fovDegrees);
    const rotation=Number(record?.aladinRotation??record?.spatialRotationDeg);
    if(!Number.isFinite(ra)||!Number.isFinite(dec))throw new Error('GV JSON WCS CENTER INVALID');
    if(!Number.isFinite(fovX)||fovX<=0||!Number.isFinite(fovY)||fovY<=0)throw new Error('GV JSON WCS FOV INVALID');
    if(!Number.isFinite(rotation))throw new Error('GV JSON WCS ROTATION INVALID');
    if(!Number.isFinite(width)||width<=0||!Number.isFinite(height)||height<=0)throw new Error('GV JSON WCS DIMENSION INVALID');
    const sx=fovX/width,sy=fovY/height,t=rotation*Math.PI/180,c=Math.cos(t),s=Math.sin(t);
    const referencePixel=record?.referencePixel,referenceDimension=record?.referenceDimension;
    const rawCrpix1=Number(referencePixel?.[0]),rawCrpix2=Number(referencePixel?.[1]);
    const rawWidth=Number(referenceDimension?.[0]),rawHeight=Number(referenceDimension?.[1]);
    const crpix1=Number.isFinite(rawCrpix1)&&Number.isFinite(rawWidth)&&rawWidth>0?rawCrpix1*(width/rawWidth):(width+1)/2;
    const crpix2=Number.isFinite(rawCrpix2)&&Number.isFinite(rawHeight)&&rawHeight>0?rawCrpix2*(height/rawHeight):(height+1)/2;
    return {
        NAXIS:2,CTYPE1:'RA---TAN',CTYPE2:'DEC--TAN',EQUINOX:2000,LONPOLE:180,LATPOLE:dec,CUNIT1:'deg',CUNIT2:'deg',
        CRVAL1:ra,CRVAL2:dec,CRPIX1:crpix1,CRPIX2:crpix2,
        CD1_1:-sx*c,CD1_2:-sy*s,CD2_1:-sx*s,CD2_2:sy*c,
        NAXIS1:width,NAXIS2:height    };
}
function gvTanPixelToWorld(wcs,x,y){
    const d2r=Math.PI/180,r2d=180/Math.PI;
    const dx=Number(x)-Number(wcs.CRPIX1),dy=Number(y)-Number(wcs.CRPIX2);
    const xi=(Number(wcs.CD1_1)*dx+Number(wcs.CD1_2)*dy)*d2r;
    const eta=(Number(wcs.CD2_1)*dx+Number(wcs.CD2_2)*dy)*d2r;
    const ra0=Number(wcs.CRVAL1)*d2r,dec0=Number(wcs.CRVAL2)*d2r;
    const denom=Math.cos(dec0)-eta*Math.sin(dec0);
    let ra=ra0+Math.atan2(xi,denom);
    const dec=Math.atan2(Math.sin(dec0)+eta*Math.cos(dec0),Math.sqrt(denom*denom+xi*xi));
    ra=((ra*r2d)%360+360)%360;
    return [ra,dec*r2d];
}
function gvRegisteredTravelStateFromRecord(record){
    const ra=Number(record?.ra),dec=Number(record?.dec);
    const fovX=Number(record?.fovXDegrees??record?.fieldOfViewDegrees?.widthDegrees??record?.fovDegrees);
    const fovY=Number(record?.fieldOfViewDegrees?.heightDegrees??record?.fovYDegrees??record?.fovHeightDegrees??record?.fovDegrees);
    const rotation=Number(record?.aladinRotation??record?.spatialRotationDeg);
    if(!Number.isFinite(ra)||!Number.isFinite(dec)||!Number.isFinite(fovX)||fovX<=0||!Number.isFinite(fovY)||fovY<=0||!Number.isFinite(rotation))throw new Error('GV REGISTERED TRAVEL METADATA INVALID');
    let imageCenter=[ra,dec];
    const dims=record?.referenceDimension,width=Number(dims?.[0]),height=Number(dims?.[1]);
    if(Number.isFinite(width)&&width>0&&Number.isFinite(height)&&height>0){
        const wcs=gvSyntheticWcsFromRuntimeRecord(record,width,height);
        imageCenter=gvTanPixelToWorld(wcs,(width+1)/2,(height+1)/2);
    }
    return {imageCenter,finalFov:fovX,rotation};
}
function gvControlPanel(id,title,side){
    const panel=document.createElement('div');
    panel.id=id;
    Object.assign(panel.style,{
        position:'absolute',[side]:'-4px',top:'calc(50% - 79px)',zIndex:'7312',
        width:'57px',height:'158px',borderRadius:'18px',
        background:'rgba(0,22,54,.12)',pointerEvents:'auto',touchAction:'none',
        fontFamily:'"GV Space Age","Space Age",Arial,sans-serif',color:'#9eefff',
        filter:'drop-shadow(0 0 10px rgba(76,205,255,.82))'
    });
    panel.innerHTML='<div class="gv-lab-title">'+title+'</div><div class="gv-lab-rail"></div><div class="gv-lab-thumb"></div><div class="gv-lab-hit"></div>';
    const titleNode=panel.querySelector('.gv-lab-title');
    const rail=panel.querySelector('.gv-lab-rail');
    const thumb=panel.querySelector('.gv-lab-thumb');
    const hit=panel.querySelector('.gv-lab-hit');
    Object.assign(titleNode.style,{position:'absolute',left:side==='left'?'11px':'39px',top:'50%',transform:'translate(-50%,-50%)',height:'108px',display:'flex',alignItems:'center',justifyContent:'center',writingMode:'vertical-rl',textOrientation:'mixed',font:'400 6px/1 "GV Space Age","Space Age",Arial,sans-serif',letterSpacing:'1.5px',color:'#6feaff',textShadow:'0 0 4px rgba(190,250,255,.96),0 0 10px rgba(35,190,255,.9)',userSelect:'none',pointerEvents:'none',whiteSpace:'nowrap'});
    Object.assign(rail.style,{position:'absolute',left:side==='left'?'27px':'20px',top:'14px',width:'10px',height:'131px',borderRadius:'999px',background:'linear-gradient(180deg,rgba(18,187,255,.95),rgba(4,18,58,.82))',boxShadow:'0 0 8px rgba(100,226,255,.88),0 0 18px rgba(18,157,255,.72)',pointerEvents:'none'});
    Object.assign(thumb.style,{position:'absolute',left:side==='left'?'32px':'25px',top:'145px',width:'18px',height:'18px',borderRadius:'50%',transform:'translate(-50%,-50%)',background:'#72e8ff',border:'2px solid rgba(224,255,255,.98)',boxShadow:'0 0 12px rgba(185,250,255,.98),0 0 28px rgba(20,176,255,.82)',pointerEvents:'none'});
    Object.assign(hit.style,{position:'absolute',inset:'0',zIndex:'3',pointerEvents:'auto',touchAction:'none',background:'transparent'});
    document.getElementById('aladin-cosmic-command-test').appendChild(panel);
    return {panel,rail,thumb,hit};}

// BUILD 0321 — replace the former full-size CROSS FADE rail with one compact X FADE control.
const crossFadeControl=gvControlPanel('gv-cross-fade','X FADE','left');
const crossFadePanel=crossFadeControl.panel;
crossFadePanel.replaceChildren();
Object.assign(crossFadePanel.style,{
    left:'8px',right:'auto',top:'50%',transform:'translateY(-50%)',width:'28.8px',height:'152px',
    minWidth:'28.8px',maxWidth:'28.8px',borderRadius:'0',background:'transparent',
    border:'0',boxShadow:'none',filter:'none',overflow:'visible',pointerEvents:'auto',touchAction:'none'
});
// Reuse the exact zoom-wheel artwork, scaled as a compact secondary control.
// Wheel artwork is cloned after gvRotaryFrame has been fully initialized.
Object.assign(crossFadeControl.rail.style,{
    left:'0',top:'0',width:'100%',height:'100%',
    transform:'none',border:'0',background:'transparent',boxShadow:'none',
    pointerEvents:'none'
});
Object.assign(crossFadeControl.thumb.style,{
    left:'50%',top:'165px',width:'0px',height:'0px',opacity:'0'
});
const crossFadeLabel=document.createElement('div');
crossFadeLabel.textContent='X';
Object.assign(crossFadeLabel.style,{
    position:'absolute',left:'50%',top:'155px',transform:'translateX(-50%)',
    width:'70px',textAlign:'center',font:'400 10px/13px "GV Space Age","Space Age",Arial,sans-serif',
    letterSpacing:'.36px',color:'#9ddcf4',
    textShadow:'0 0 3px rgba(224,246,255,.65),0 0 7px rgba(66,170,220,.45)',
    pointerEvents:'none',userSelect:'none',whiteSpace:'nowrap'
});
const crossFadeLabel2=document.createElement('div');
crossFadeLabel2.textContent='FADE';
Object.assign(crossFadeLabel2.style,{
    position:'absolute',left:'50%',top:'166px',transform:'translateX(-50%)',
    width:'70px',textAlign:'center',font:'400 10px/13px "GV Space Age","Space Age",Arial,sans-serif',
    letterSpacing:'.36px',color:'#9ddcf4',
    textShadow:'0 0 3px rgba(224,246,255,.65),0 0 7px rgba(66,170,220,.45)',
    pointerEvents:'none',userSelect:'none',whiteSpace:'nowrap'
});
crossFadePanel.append(crossFadeLabel,crossFadeLabel2);
const crossFadeInput=document.createElement('input');
crossFadeInput.type='range';crossFadeInput.min='0';crossFadeInput.max='100';crossFadeInput.step='1';crossFadeInput.value='0';
crossFadeInput.setAttribute('aria-label','X FADE');
Object.assign(crossFadeInput.style,{position:'absolute',left:'0',top:'0',width:'100%',height:'100%',opacity:'.001',appearance:'none',WebkitAppearance:'none',pointerEvents:'none',touchAction:'none'});
crossFadePanel.appendChild(crossFadeInput);

function directHdUrl(destination){return gvCanonicalAvmImageUrl(destination?.selectedImageUrl??destination?.imageUrl??destination?.hdUrl??'')}
function gvResetCrossFadeToFullOpacity(reason='new galaxy navigation'){
    // Slider 0 maps to native HD opacity 1.0 (100%).
    crossFadeInput.value='0';
    applyDirectHdOpacity();
    console.info('GV CROSSFADE RESET TO 100% OPACITY',{build:GV200001_BUILD,reason,sliderValue:0,opacity:1});
}
function gvCrossfadeOpacity(){
    const raw=Number(crossFadeInput.value);
    const slider=Math.max(0,Math.min(100,Number.isFinite(raw)?raw:0));
    return 1-slider/100;
}
function updateCrossFadeThumb(){
    const v=Math.max(0,Math.min(100,Number(crossFadeInput.value||0)));
    crossFadeControl.thumb.style.top=`${crossFadeControl.rail.offsetTop+(v/100)*crossFadeControl.rail.offsetHeight}px`;
}
function applyDirectHdOpacity(){
    const raw=Number(crossFadeInput.value);
    const sliderValue=Math.max(0,Math.min(100,Number.isFinite(raw)?raw:0));
    const value=gvCrossfadeOpacity();
    const target=directHdOverlay;
    let method='none',readback=null;
    if(target){
        try{
            if(typeof target.setOpacity==='function'){target.setOpacity(value);method='setOpacity'}
            else if(typeof target.setAlpha==='function'){target.setAlpha(value);method='setAlpha'}
            else if(typeof target.setOptions==='function'){target.setOptions({opacity:value});method='setOptions'}
            readback=typeof target.getOpacity==='function'?target.getOpacity():
                (typeof target.getAlpha==='function'?target.getAlpha():target.opacity??null);
        }catch(error){console.warn('GV CROSSFADE OPACITY APPLY FAILED',{layer:directHdLayerName,value,error})}
    }
    const detail={build:GV200001_BUILD,slider:sliderValue,requestedOpacity:value,layerName:directHdLayerName,activeLayerFound:!!target,method,readback};
    if(!target||(readback!==null&&Math.abs(Number(readback)-value)>0.001))console.warn('GV CROSSFADE OPACITY READBACK MISMATCH',detail);
    else console.info('GV CROSSFADE OPACITY APPLIED',detail);
    updateCrossFadeThumb();
    gvUpdateCrossFadeReadout();
    return value;
}
function setCrossFadeFromY(clientY){
    const r=crossFadePanel.getBoundingClientRect();
    const trackTop=r.top+10,trackBottom=r.bottom-10;
    if(trackBottom<=trackTop)return;
    const sliderValue=Math.max(0,Math.min(100,Math.round(((clientY-trackTop)/(trackBottom-trackTop))*100)));
    crossFadeInput.value=String(sliderValue);
    gvRenderCrossFadeRoll(sliderValue*3.6);
    applyDirectHdOpacity();
}
let crossFadePointer=null;
crossFadeInput.addEventListener('input',applyDirectHdOpacity);
updateCrossFadeThumb();

const zoomControl=gvControlPanel('gv-spring-zoom','ZOOM','right');
// BLD 0316: tighter rib pitch, squared light-gray grip scallops, and cylindrical width taper.
const zoomPanel=zoomControl.panel;
zoomPanel.replaceChildren();
Object.assign(zoomPanel.style,{
 width:'28.8px',minWidth:'28.8px',maxWidth:'28.8px',height:'152px',minHeight:'152px',
 right:'8px',top:'50%',transform:'translateY(-50%)',boxSizing:'border-box',padding:'0',background:'transparent',
 border:'0',borderRadius:'0',borderImage:'none',outline:'0',boxShadow:'none',filter:'none',overflow:'visible'
});
for(const node of [zoomPanel.querySelector('.gv-lab-title'),zoomControl.rail,zoomControl.thumb])if(node)node.style.visibility='hidden';
zoomControl.hit.style.pointerEvents='none';

const gvRotaryFrame=document.createElement('div');
Object.assign(gvRotaryFrame.style,{
 position:'absolute',inset:'0',width:'100%',height:'100%',boxSizing:'border-box',borderRadius:'999px',
 border:'1.5px solid rgba(91,224,255,.98)',
 background:'linear-gradient(90deg,#101923 0%,#35414c 12%,#58636d 28%,#303b46 50%,#58636d 72%,#35414c 88%,#101923 100%)',
 boxShadow:'0 0 3px rgba(91,238,255,.98),0 0 8px rgba(45,207,255,.88),0 0 16px rgba(40,116,255,.68),0 0 25px rgba(40,116,255,.38),inset 0 0 0 2px rgba(4,15,28,.92),inset 0 0 8px rgba(0,0,0,.8)',
 pointerEvents:'none'
});
const gvRotaryPlus=document.createElement('div');
gvRotaryPlus.textContent='+';
Object.assign(gvRotaryPlus.style,{
 position:'absolute',top:'3.2%',left:'0',width:'100%',height:'7%',display:'flex',alignItems:'center',justifyContent:'center',
 font:'400 11px/1 "GV Space Age","Space Age",Arial,sans-serif',color:'rgba(75,255,143,.58)',
 textShadow:'0 0 2px rgba(255,255,255,.35),0 0 4px rgba(57,255,120,.28)'
});
const gvRotaryMinus=document.createElement('div');
gvRotaryMinus.textContent='−';
Object.assign(gvRotaryMinus.style,{
 position:'absolute',bottom:'3.2%',left:'0',width:'100%',height:'7%',display:'flex',alignItems:'center',justifyContent:'center',
 font:'400 11px/1 "GV Space Age","Space Age",Arial,sans-serif',color:'rgba(255,82,98,.58)',
 textShadow:'0 0 2px rgba(255,255,255,.35),0 0 4px rgba(255,48,72,.28)'
});
function gvMakeRotaryArrow(direction){
 const arrow=document.createElement('div');
 Object.assign(arrow.style,{
  position:'absolute',left:'27%',width:'46%',height:'5.5%',
  [direction==='up'?'top':'bottom']:'12.2%',
  background:'linear-gradient(135deg,#53f5ff 0%,#18cfff 45%,#2874ff 100%)',
  clipPath:direction==='up'?'polygon(50% 0,100% 100%,50% 68%,0 100%)':'polygon(0 0,50% 32%,100% 0,50% 100%)',
  filter:'drop-shadow(0 0 2px #35dfff) drop-shadow(0 0 4px rgba(40,116,255,.8))',pointerEvents:'none'
 });
 return arrow;
}
const gvRotaryUpArrow=gvMakeRotaryArrow('up');
const gvRotaryDownArrow=gvMakeRotaryArrow('down');
function gvRotaryAccentGroup(position){
 const group=document.createElement('div');
 Object.assign(group.style,{
  position:'absolute',left:'50%',transform:'translateX(-50%)',[position]:'20.2%',width:'46%',height:'5.5%',
  display:'flex',flexDirection:'column',justifyContent:'space-between',pointerEvents:'none'
 });
 for(let i=0;i<3;i++){
  const line=document.createElement('div');
  Object.assign(line.style,{
   width:(58+i*21)+'%',height:'1.5px',margin:'0 auto',borderRadius:'4px',
   background:'linear-gradient(90deg,rgba(22,157,220,.8),#38eaff,rgba(22,157,220,.8))',
   boxShadow:'0 0 3px rgba(39,219,255,.72)'
  });
  group.appendChild(line);
 }
 return group;
}
const gvRotaryUpperAccents=gvRotaryAccentGroup('top');
const gvRotaryLowerAccents=gvRotaryAccentGroup('bottom');

const gvRotaryShell=document.createElement('div');
gvRotaryShell.setAttribute('role','slider');
gvRotaryShell.setAttribute('aria-label','Rotary zoom wheel');
gvRotaryShell.setAttribute('aria-valuemin','0');
gvRotaryShell.setAttribute('aria-valuemax','360');
gvRotaryShell.setAttribute('aria-valuenow','0');
gvRotaryShell.tabIndex=0;
Object.assign(gvRotaryShell.style,{
 position:'absolute',left:'6%',top:'25%',width:'88%',height:'50%',boxSizing:'border-box',borderRadius:'999px',overflow:'hidden',
 border:'2px solid #aebbc6',
 background:'linear-gradient(90deg,#0b111a 0%,#202b36 12%,#394550 22%,#202a34 50%,#394550 78%,#202b36 88%,#0b111a 100%)',
 boxShadow:'inset 0 0 0 2px rgba(7,15,25,.98),inset 0 0 12px rgba(0,0,0,.98),0 0 3px rgba(202,230,244,.8),0 0 6px rgba(32,188,255,.42)',
 touchAction:'none',userSelect:'none',WebkitUserSelect:'none',WebkitTapHighlightColor:'transparent',
 perspective:'180px',cursor:'ns-resize',pointerEvents:'auto',outline:'none'
});
const gvRotaryCore=document.createElement('div');
Object.assign(gvRotaryCore.style,{
 position:'absolute',left:'5px',right:'5px',top:'7px',bottom:'7px',
 display:'flex',flexDirection:'column',alignItems:'center',justifyContent:'space-evenly',
 padding:'5px 2px',boxSizing:'border-box',borderRadius:'999px',
 background:'linear-gradient(90deg,#111a24 0%,#263440 13%,#344451 27%,#263541 50%,#344451 73%,#263440 87%,#111a24 100%)',
 transformOrigin:'center center',willChange:'filter',
 boxShadow:'inset 0 0 12px rgba(0,0,0,.98),inset 3px 0 5px rgba(191,209,222,.24),inset -3px 0 5px rgba(191,209,222,.24),0 0 3px rgba(0,0,0,.95)',
 transition:'filter .12s linear,box-shadow .12s linear',pointerEvents:'none'
});
// Twelve circumferential grip scallops: tighter pitch across the curved roller surface.
const gvRotaryRibs=[];
const gvRotaryRibTracks=[];
for(let i=0;i<12;i++){
 const ribTrack=document.createElement('div');
 Object.assign(ribTrack.style,{
  position:'absolute',left:'2%',top:'50%',width:'96%',height:'7.2%',
  display:'flex',alignItems:'center',justifyContent:'center',
  borderRadius:'0',pointerEvents:'none',
  background:'linear-gradient(180deg,rgba(12,17,22,.96),rgba(91,101,110,.82) 48%,rgba(12,17,22,.98))',
  boxShadow:'inset 0 1px 2px rgba(0,0,0,.9),0 1px 1px rgba(205,214,222,.18)',
  willChange:'top,opacity,filter'
 });
 const rib=document.createElement('div');
 Object.assign(rib.style,{
  width:'90%',height:'4px',borderRadius:'0',
  background:'linear-gradient(180deg,#f0f2f4 0%,#cbd1d6 34%,#a7b0b8 68%,#e1e5e8 100%)',
  boxShadow:'0 0 2px rgba(244,247,250,.72),0 1px 2px rgba(12,18,24,.72),inset 0 1px 1px rgba(255,255,255,.92)'
 });
 ribTrack.appendChild(rib);gvRotaryCore.appendChild(ribTrack);
 gvRotaryRibs.push(rib);gvRotaryRibTracks.push(ribTrack);
}
function gvRenderRotaryRoll(angleDeg){
 const phase=angleDeg*Math.PI/180;
 const radius=40.5;
 for(let i=0;i<gvRotaryRibTracks.length;i++){
  const theta=(i/12)*Math.PI*2+phase;
  const front=Math.cos(theta);
  const sinPosition=Math.sin(theta);
  const y=50+sinPosition*radius;
  const visible=Math.max(0,Math.min(1,(front+.12)/.42));
  const depth=.76+.24*Math.max(0,front);
  // The cylinder is broadest at its centerline and tapers symmetrically toward both ends.
  const ribWidth=90-10.8*Math.abs(sinPosition);
  const track=gvRotaryRibTracks[i];
  gvRotaryRibs[i].style.width=ribWidth.toFixed(1)+'%';
  track.style.top=y+'%';
  track.style.opacity=String(visible);
  track.style.filter='brightness('+depth+')';
  track.style.zIndex=String(Math.round((front+1)*10));
 }
}
// Draw the complete rib/scallop layout immediately at launch, before any pointer interaction.
gvRenderRotaryRoll(0);
for(const side of ['left','right']){
 const bevel=document.createElement('div');
 Object.assign(bevel.style,{
  position:'absolute',[side]:'3px',top:'8px',bottom:'8px',width:'3px',borderRadius:'3px',
  background:'linear-gradient(180deg,rgba(214,230,240,.75),rgba(93,111,126,.95) 24%,rgba(38,51,64,.98) 50%,rgba(93,111,126,.95) 76%,rgba(214,230,240,.75))',
  boxShadow:side==='left'?'1px 0 2px rgba(8,12,18,.95),0 0 2px rgba(190,198,207,.32)':'-1px 0 2px rgba(8,12,18,.95),0 0 2px rgba(190,198,207,.32)',
  pointerEvents:'none'
 });
 gvRotaryCore.appendChild(bevel);
}
const gvRotaryTopRim=document.createElement('div');
Object.assign(gvRotaryTopRim.style,{
 position:'absolute',left:'4px',right:'4px',top:'3px',height:'3px',borderRadius:'2px',
 background:'linear-gradient(90deg,transparent,#e8fdff,#2874ff,transparent)',boxShadow:'0 0 5px #39bfff',pointerEvents:'none'
});
const gvRotaryBottomRim=document.createElement('div');
Object.assign(gvRotaryBottomRim.style,{
 position:'absolute',left:'4px',right:'4px',bottom:'3px',height:'3px',borderRadius:'2px',
 background:'linear-gradient(90deg,transparent,#e8fdff,#2874ff,transparent)',boxShadow:'0 0 5px #39bfff',pointerEvents:'none'
});
gvRotaryShell.append(gvRotaryCore,gvRotaryTopRim,gvRotaryBottomRim);
gvRotaryFrame.append(gvRotaryPlus,gvRotaryUpperAccents,gvRotaryUpArrow,gvRotaryShell,gvRotaryDownArrow,gvRotaryLowerAccents,gvRotaryMinus);
zoomPanel.appendChild(gvRotaryFrame);
const crossFadeWheelArtwork=gvRotaryFrame.cloneNode(true);
Object.assign(crossFadeWheelArtwork.style,{
    position:'absolute',left:'0',top:'0',width:'100%',height:'100%',
    transform:'none',transformOrigin:'top left',pointerEvents:'none'
});
crossFadePanel.appendChild(crossFadeWheelArtwork);
// X FADE follows the standard control convention: plus at top, minus at bottom.

const gvCrossFadePlus=crossFadeWheelArtwork.firstElementChild;
const gvCrossFadeMinus=crossFadeWheelArtwork.lastElementChild;
const gvCrossFadeShell=crossFadeWheelArtwork.querySelector('[role="slider"]');
const gvCrossFadeCore=gvCrossFadeShell?.firstElementChild;
const gvCrossFadeRibTracks=gvCrossFadeCore?Array.from(gvCrossFadeCore.children).filter(node=>node.firstElementChild):[];
const gvCrossFadeRibs=gvCrossFadeRibTracks.map(node=>node.firstElementChild);
function gvRenderCrossFadeRoll(angleDeg){
 const phase=angleDeg*Math.PI/180,radius=40.5;
 for(let i=0;i<gvCrossFadeRibTracks.length;i++){
  const theta=(i/12)*Math.PI*2+phase,front=Math.cos(theta),sinPosition=Math.sin(theta);
  const y=50+sinPosition*radius,visible=Math.max(0,Math.min(1,(front+.12)/.42));
  const depth=.76+.24*Math.max(0,front),track=gvCrossFadeRibTracks[i];
  gvCrossFadeRibs[i].style.width=(90-10.8*Math.abs(sinPosition)).toFixed(1)+'%';
  track.style.top=y+'%';track.style.opacity=String(visible);track.style.filter='brightness('+depth+')';track.style.zIndex=String(Math.round((front+1)*10));
 }
}
gvRenderCrossFadeRoll(0);
let gvCrossFadePointerId=null;
function gvSetLedState(plus,minus,active){
 const dimPlus={color:'rgba(75,255,143,.58)',textShadow:'0 0 2px rgba(255,255,255,.35),0 0 4px rgba(57,255,120,.28)'};
 const dimMinus={color:'rgba(255,82,98,.58)',textShadow:'0 0 2px rgba(255,255,255,.35),0 0 4px rgba(255,48,72,.28)'};
 const brightPlus={color:'#39ff78',textShadow:'0 0 2px #fff,0 0 5px #d9ffe6,0 0 10px #39ff78,0 0 16px rgba(35,255,112,1),0 0 22px rgba(35,255,112,.9)'};
 const brightMinus={color:'#ff5262',textShadow:'0 0 2px #fff,0 0 5px #ffe0e3,0 0 10px #ff3048,0 0 16px rgba(255,35,62,1),0 0 22px rgba(255,35,62,.9)'};
 Object.assign(plus.style,active==='plus'?brightPlus:dimPlus);
 Object.assign(minus.style,active==='minus'?brightMinus:dimMinus);
}
function gvSetCrossFadeActive(active,direction=null){
 if(gvCrossFadeShell){
  gvCrossFadeShell.style.borderColor=active?'rgba(183,255,204,.99)':'#aebbc6';
  gvCrossFadeShell.style.boxShadow=active
   ?'inset 0 0 0 2px rgba(7,15,25,.98),inset 0 0 12px rgba(0,0,0,.98),0 0 12px rgba(75,255,143,.95),0 0 20px rgba(39,164,255,.72),inset 0 0 12px rgba(86,255,155,.28)'
   :'inset 0 0 0 2px rgba(7,15,25,.98),inset 0 0 12px rgba(0,0,0,.98),0 0 3px rgba(202,230,244,.8),0 0 6px rgba(32,188,255,.42)';
 }
 if(gvCrossFadeCore)gvCrossFadeCore.style.filter=active?'brightness(1.22) saturate(1.2)':'none';
 gvSetLedState(gvCrossFadePlus,gvCrossFadeMinus,active?direction:null);
}
gvSetCrossFadeActive(false);
let gvCrossFadeStartY=0,gvCrossFadeStartValue=0,gvCrossFadeHasMoved=false;
gvCrossFadeShell?.addEventListener('pointerdown',event=>{
 event.preventDefault();event.stopPropagation();
 if(gvCrossFadePointerId!==null)return;
 // Match ZOOM: pointer-down only arms the gesture; it never changes opacity.
 gvCrossFadePointerId=event.pointerId;
 gvCrossFadeStartY=event.clientY;
 gvCrossFadeStartValue=Math.max(0,Math.min(100,Number(crossFadeInput.value)||0));
 gvCrossFadeHasMoved=false;
 try{gvCrossFadeShell.setPointerCapture(event.pointerId)}catch(_){}
},{passive:false});
gvCrossFadeShell?.addEventListener('pointermove',event=>{
 if(gvCrossFadePointerId!==event.pointerId)return;
 event.preventDefault();event.stopPropagation();
 const deltaY=event.clientY-gvCrossFadeStartY;
 // Touch-down only arms the slider. Ignore taps and sub-3px touch jitter.
 if(!gvCrossFadeHasMoved&&Math.abs(deltaY)<3)return;
 gvCrossFadeHasMoved=true;
 // Absolute, linear rail mapping: top = 0 slider / 100% opacity; bottom = 100 slider / 0% opacity.
 // Both directions therefore use the identical travel distance and sensitivity.
 const r=crossFadePanel.getBoundingClientRect();
 const trackHeight=Math.max(1,r.height-20);
 // BLD 0345: downward drag increases the inverse slider value, so HD opacity decreases; upward drag increases opacity. Symmetric 25% sensitivity increase over the prior 50% gain.
 const sliderValue=Math.max(0,Math.min(100,Math.round(gvCrossFadeStartValue+(deltaY/trackHeight)*62.5)));
 crossFadeInput.value=String(sliderValue);
 gvRenderCrossFadeRoll(sliderValue*3.6);
 applyDirectHdOpacity();
 const b=gvCrossFadeShell.getBoundingClientRect();
 gvSetCrossFadeActive(true,deltaY<0?'plus':deltaY>0?'minus':null);
},{passive:false});
for(const ev of ['pointerup','pointercancel','lostpointercapture'])gvCrossFadeShell?.addEventListener(ev,event=>{
 if(gvCrossFadePointerId!==event.pointerId)return;
 event.stopPropagation();
 try{gvCrossFadeShell.releasePointerCapture(event.pointerId)}catch(_){}
 gvCrossFadePointerId=null;
 gvCrossFadeHasMoved=false;
 gvSetCrossFadeActive(false);
},{passive:false});
const gvCrossFadeReadout=document.createElement('div');
gvCrossFadeReadout.textContent='100%';
Object.assign(gvCrossFadeReadout.style,{position:'absolute',left:'50%',top:'-33.552px',transform:'translateX(-50%)',width:'40.5px',height:'15.552px',boxSizing:'border-box',display:'flex',alignItems:'center',justifyContent:'center',border:'1px solid rgba(124,203,255,.92)',borderRadius:'3.84px',background:'linear-gradient(145deg,rgba(4,20,48,.96),rgba(12,52,116,.96))',boxShadow:'0 0 4px rgba(158,230,255,.95),0 0 9.6px rgba(46,172,255,.72)',color:'#8fe7ff',font:'400 8.256px/15.552px "GV Space Age","Space Age",Arial,sans-serif',letterSpacing:'.288px',textShadow:'0 0 3px #d8f8ff,0 0 6.4px rgba(66,195,255,.95)',pointerEvents:'none',whiteSpace:'nowrap'});
crossFadePanel.appendChild(gvCrossFadeReadout);
function gvUpdateCrossFadeReadout(){gvCrossFadeReadout.textContent=`${Math.round(gvCrossfadeOpacity()*100)}%`;}
gvUpdateCrossFadeReadout();

const gvZoomTitle=document.createElement('div');
gvZoomTitle.textContent='ZOOM';
Object.assign(gvZoomTitle.style,{
 position:'absolute',left:'50%',right:'auto',width:'80px',transform:'translateX(-50%)',
 bottom:'-20px',height:'13px',textAlign:'center',
 font:'400 10px/13px "GV Space Age","Space Age",Arial,sans-serif',
 letterSpacing:'.36px',color:'#9ddcf4',
 textShadow:'0 0 3px rgba(224,246,255,.65),0 0 7px rgba(66,170,220,.45)',pointerEvents:'none'
});
zoomPanel.appendChild(gvZoomTitle);
console.info('GV0319 AUTHORITATIVE HUD READINESS LEDS INSTALLED',{
 bodyHeightPx:190,wheelWidthPercent:88,wheelRibs:8,ribThicknessPx:4,
 interaction:'vertical pointer drag',zoomController:'existing damped log-space controller preserved'
});

const gvFovReadout=document.createElement('div');
gvFovReadout.innerHTML='<span id="gv-fov-title"><span id="gv-fov-f">F</span><span id="gv-fov-rest">OV °</span></span><span id="gv-fov-int">360</span><span id="gv-fov-dot">.</span><span id="gv-fov-frac">000</span>';
Object.assign(gvFovReadout.style,{position:'absolute',right:'2px',top:'calc(50% - 109.552px)',zIndex:'7313',width:'59.52px',height:'15.552px',boxSizing:'border-box',padding:'0',border:'1px solid rgba(124,203,255,.92)',borderRadius:'3.84px',background:'linear-gradient(145deg,rgba(4,20,48,.96),rgba(12,52,116,.96))',boxShadow:'0 0 5px rgba(158,230,255,.95),0 0 9.6px rgba(46,172,255,.72)',font:'400 8.256px/15.552px "GV Space Age","Space Age",Arial,sans-serif',letterSpacing:'.288px',color:'#8fe7ff',textShadow:'0 0 3px #d8f8ff,0 0 8px rgba(66,195,255,.95)',whiteSpace:'nowrap',pointerEvents:'none'});Object.assign(gvFovReadout.querySelector('#gv-fov-title').style,{position:'absolute',left:'50%',top:'-13.44px',transform:'translateX(-50%)',lineHeight:'6.912px',fontSize:'6.912px',color:'#8fe7ff'});Object.assign(gvFovReadout.querySelector('#gv-fov-f').style,{position:'relative',left:'3.84px'});Object.assign(gvFovReadout.querySelector('#gv-fov-rest').style,{position:'relative',left:'3.84px'});Object.assign(gvFovReadout.querySelector('#gv-fov-int').style,{position:'absolute',right:'30.72px',width:'24.192px',textAlign:'right',fontVariantNumeric:'tabular-nums'});Object.assign(gvFovReadout.querySelector('#gv-fov-dot').style,{position:'absolute',left:'27.84px',width:'3.84px',textAlign:'center'});Object.assign(gvFovReadout.querySelector('#gv-fov-frac').style,{position:'absolute',left:'31.68px',width:'20.736px',textAlign:'left',fontVariantNumeric:'tabular-nums'});
document.getElementById('aladin-cosmic-command-test').appendChild(gvFovReadout);
function gvSetFovDigits(element,value,digitWidth){
    if(element.dataset.gvDigits===value)return;
    element.dataset.gvDigits=value;
    element.replaceChildren(...Array.from(value,digit=>{
        const slot=document.createElement('span');
        Object.assign(slot.style,{display:'inline-block',width:digitWidth,textAlign:'center'});
        slot.textContent=digit;
        return slot;
    }));
}
let gvDisplayedFov=null;
const GV_FOV_REPORT_MS=100;
const GV_FOV_REPORT_HYSTERESIS=0.001;
function gvSyncFovReadout(){
    // Keep the FOV readout live during the motion-suspended flight phases.
    try{
        const raw=aladin.getFov?.(),fov=Number(Array.isArray(raw)?raw[0]:raw);
        if(Number.isFinite(fov)&&fov>=0){
            if(gvDisplayedFov===null||Math.abs(fov-gvDisplayedFov)>=GV_FOV_REPORT_HYSTERESIS)gvDisplayedFov=Number(fov.toFixed(3));
            const parts=gvDisplayedFov.toFixed(3).split('.');
            gvSetFovDigits(gvFovReadout.querySelector('#gv-fov-int'),parts[0].padStart(3,' '),'8.064px');
            gvSetFovDigits(gvFovReadout.querySelector('#gv-fov-frac'),parts[1],'6.912px');
        }
    }catch(_){}
}
gvSyncFovReadout();
setInterval(()=>{if(document.visibilityState==='visible')gvSyncFovReadout()},GV_FOV_REPORT_MS);

let zoomCommand=0;
let zoomFrame=0;
let gvAutoZoom=null;
// BLD 0263: one zoom controller owns the camera; newer manual input invalidates stale timed frames.
let gvTimedZoomFrame=0;
let gvZoomControllerGeneration=0;
let gvZoomControllerOwner='idle';
function gvCancelTimedZoomController(){
    gvZoomControllerGeneration++;
    if(gvTimedZoomFrame){cancelAnimationFrame(gvTimedZoomFrame);gvTimedZoomFrame=0;}
    if(gvZoomControllerOwner==='timed')gvZoomControllerOwner='idle';
}
function gvAcquireZoomController(owner){
    gvCancelTimedZoomController();
    gvZoomControllerOwner=owner;
    gvZoomInteractionActive=true;
    return gvZoomControllerGeneration;
}
// SINGLE HD TRAVEL AUTHORITY — keep the active raster registered during
// Random Galaxy travel. Visibility is retired only by the 55° FOV rule below.
let gvHdTravelHoldAt=0;
// RELEASE BUILD 0018: apply the native 1% HiPS response-byte limiter during button, wheel, and pinch zoom.
// Keep camera RAF cadence unchanged; restore normal HiPS throughput 350 ms after the last zoom input.
function gvSuspendHiPSForManualZoom(){
    if(window.GV_NAV_HIPS_ZOOM_RESUME_TIMER){clearTimeout(window.GV_NAV_HIPS_ZOOM_RESUME_TIMER);window.GV_NAV_HIPS_ZOOM_RESUME_TIMER=0;}
    gvZoomInteractionActive=true;
    try{window.GVNative?.setHiPSThrottle(true)}catch(error){console.error('GV NATIVE HIPS ZOOM THROTTLE START FAILED',error)}
}
function gvResumeHiPSAfterManualZoom(){
    if(window.GV_NAV_HIPS_ZOOM_RESUME_TIMER)clearTimeout(window.GV_NAV_HIPS_ZOOM_RESUME_TIMER);
    window.GV_NAV_HIPS_ZOOM_RESUME_TIMER=setTimeout(()=>{
        window.GV_NAV_HIPS_ZOOM_RESUME_TIMER=0;
        gvZoomInteractionActive=false;
        if(!gvNavigationTravelActive){try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS ZOOM THROTTLE RESTORE FAILED',error)}}
        gvScheduleEarthDistanceAfterZoom();
    },350);
}
function gvSetZoomCommand(command){
    const requested=Math.max(-1,Math.min(1,Number(command)||0));
    // BUILD 0030: zoom-out is 30% gentler; preserve the full zoom-in range.
    zoomCommand=requested;
    zoomControl.thumb.style.top=`${zoomControl.rail.offsetTop+((zoomCommand+1)/2)*zoomControl.rail.offsetHeight}px`;
}
// BLD 0287: manual press is a latched binary direction. Read FOV once on press;
// the animation frames only apply the held command and never poll touch state or FOV.
let gvManualZoomState=null;
function zoomStep(){
    zoomFrame=0;
    if(!zoomCommand)return;
    if(gvZoomControllerOwner==='manual'&&gvManualZoomState&&gvZoomButtonPointerId!==null){
        try{
            const held=gvManualZoomState;
            const elapsed=Math.max(0,performance.now()-held.started);
            const zoomRate=.018;
            const exponent=-held.direction*zoomRate*(elapsed/(1000/60));
            const nextFov=Math.max(.0001,Math.min(360,held.startFov*Math.exp(exponent)));
            aladin.setFov(nextFov);
        }catch(error){console.error('GV MANUAL ZOOM FRAME FAILED',{build:GV200001_BUILD,error:String(error)});}
        if(zoomCommand&&gvZoomControllerOwner==='manual'&&gvManualZoomState)zoomFrame=requestAnimationFrame(zoomStep);
        return;
    }
    try{
        const raw=aladin.getFov?.(),current=Number(Array.isArray(raw)?raw[0]:raw);
        if(Number.isFinite(current)&&current>0){
            if(gvAutoZoom){
                const a=gvAutoZoom,elapsed=performance.now()-a.started;
                const attack=Math.min(1,elapsed/a.attackMs);
                const eta=Math.abs(Math.log(current/a.target)/0.018)*(1000/60);
                if(!a.approachStarted&&eta<=a.approachMs){a.approachStarted=true;try{a.onApproach?.()}catch(error){console.error('GV ZOOM APPROACH CALLBACK FAILED',error)}}
                let level=attack;
                if(a.linearLanding&&eta<=a.landingMs)level=Math.min(level,Math.max(0.035,eta/a.landingMs));
                gvSetZoomCommand(a.direction*Math.max(0.035,Math.min(1,level)));
                if((a.direction<0&&current>=a.target)||(a.direction>0&&current<=a.target)||Math.abs(a.target-current)<=Math.max(1e-7,a.target*.001)){
                    aladin.setFov(a.target);const done=a.resolve;gvAutoZoom=null;gvSetZoomCommand(0);gvZoomInteractionActive=false;gvScheduleEarthDistanceAfterZoom();done(true);return;
                }
            }
            // BUILD 0026 TEST: restore the archived RC-V1.0.0.3 per-frame exponential FOV step.
            aladin.setFov(Math.max(.0001,Math.min(360,current*Math.exp(-zoomCommand*.018))));
        }
    }catch(error){console.error('GV ZOOM BUTTON FRAME FAILED',{build:GV200001_BUILD,command:zoomCommand,error:String(error)});}
    zoomFrame=requestAnimationFrame(zoomStep);
}
function gvSettleAutoZoom(result=false){
    if(!gvAutoZoom)return;
    const done=gvAutoZoom.resolve;gvAutoZoom=null;gvZoomInteractionActive=false;gvScheduleEarthDistanceAfterZoom();
    try{done(result)}catch(_){}
}
function gvEnergizeZoomJoystick(command,targetFov,{attackMs=500,landingMs=2500,approachMs=500,linearLanding=true,onApproach=null}={}){
    if(gvZoomControllerOwner==='manual')return Promise.resolve(false);
    const target=Number(targetFov),direction=Math.sign(Number(command));
    if(!Number.isFinite(target)||target<=0||!direction)return Promise.resolve(false);
    const raw=aladin.getFov?.(),start=Number(Array.isArray(raw)?raw[0]:raw);
    if(!Number.isFinite(start)||start<=0)return Promise.resolve(false);
    gvSettleAutoZoom(false);
    gvAcquireZoomController('joystick');
    return new Promise(resolve=>{gvAutoZoom={target,start,direction,started:performance.now(),attackMs,landingMs,approachMs,linearLanding,onApproach,approachStarted:false,resolve};gvSetZoomCommand(direction*.035);if(!zoomFrame)zoomFrame=requestAnimationFrame(zoomStep)});
}
function gvTimedZoomToTarget(targetFov,{durationMs=null,attackMs=500,releaseMs=500}={}){
    if(gvZoomControllerOwner==='manual')return Promise.resolve(false);
    const target=Number(targetFov),raw=aladin.getFov?.(),start=Number(Array.isArray(raw)?raw[0]:raw);
    if(!Number.isFinite(target)||target<=0||!Number.isFinite(start)||start<=0)return Promise.resolve(false);
    gvSettleAutoZoom(false);
    if(zoomFrame){cancelAnimationFrame(zoomFrame);zoomFrame=0}
    const generation=gvAcquireZoomController('timed');
    const direction=target>start?-1:1,logDistance=Math.abs(Math.log(target/start));
    const naturalMs=(logDistance/(.018*60))*1000+(attackMs+releaseMs)/2;
    const totalMs=Math.max(attackMs+releaseMs+1,Number.isFinite(durationMs)?durationMs:naturalMs);
    const cruiseMs=Math.max(0,totalMs-attackMs-releaseMs);
    const totalArea=(attackMs/2)+cruiseMs+(releaseMs/2);
    return new Promise(resolve=>{
        const started=performance.now();
        function frame(now){
            if(generation!==gvZoomControllerGeneration||gvZoomControllerOwner!=='timed')return;
            gvTimedZoomFrame=0;
            const elapsed=Math.min(totalMs,now-started);
            let level,area;
            if(elapsed<attackMs){
                level=elapsed/attackMs;area=elapsed*elapsed/(2*attackMs);
            }else if(elapsed<attackMs+cruiseMs){
                level=1;area=(attackMs/2)+(elapsed-attackMs);
            }else{
                const u=Math.min(releaseMs,elapsed-attackMs-cruiseMs);
                level=Math.max(0,1-u/releaseMs);
                area=(attackMs/2)+cruiseMs+u-u*u/(2*releaseMs);
            }
            const progress=totalArea>0?Math.max(0,Math.min(1,area/totalArea)):1;
            gvSetZoomCommand(direction*Math.min(.8,level));
            aladin.setFov(elapsed>=totalMs?target:start*Math.exp(Math.log(target/start)*progress));
            if(elapsed<totalMs)gvTimedZoomFrame=requestAnimationFrame(frame);
            else{gvSetZoomCommand(0);gvZoomControllerOwner='idle';gvZoomInteractionActive=false;gvScheduleEarthDistanceAfterZoom();resolve(true)}
        }
        gvTimedZoomFrame=requestAnimationFrame(frame);
    });
}
function releaseZoom(){
    // BLD 0287: clear the latched command before cancelling its sole camera frame.
    gvManualZoomState=null;
    if(gvZoomControllerOwner==='manual')gvZoomControllerOwner='idle';
    gvResumeHiPSAfterManualZoom();
    gvSettleAutoZoom(false);
    gvZoomControllerOwner='idle';
    gvZoomInteractionActive=false;
    gvScheduleEarthDistanceAfterZoom();
    gvSetZoomCommand(0);
    if(zoomFrame){cancelAnimationFrame(zoomFrame);zoomFrame=0}
    zoomControl.thumb.style.top=`${zoomControl.rail.offsetTop+zoomControl.rail.offsetHeight/2}px`;
}
let gvZoomButtonPointerId=null;
let gvZoomButtonActive=null;
let gvRotaryStartY=0;
let gvRotaryStartFov=0;
let gvRotaryLastFov=0;
let gvRotaryTargetFov=0;
let gvRotaryAnimationFrame=0;
let gvRotaryLastFrameTime=0;
let gvRotaryLogVelocity=0;
let gvRotaryDeltaY=0;
// BLD 0320: time-based low-pass filtering of raw pointer travel before converting it to FOV.
let gvRotaryRawDeltaY=0;
let gvRotaryFilteredDeltaY=0;
const GV_ROTARY_INPUT_SMOOTHING_MS=58;
let gvRotaryVisualAngle=0;
let gvRotaryVisualStartAngle=0;
const GV_ROTARY_TURN_PIXELS=90;
const GV_ROTARY_TURNS_TO_FULL_RANGE=4;
const GV_ROTARY_LOG_RANGE=Math.log(360/.0001);
const GV_ROTARY_LOG_PER_PIXEL=(GV_ROTARY_LOG_RANGE/(GV_ROTARY_TURN_PIXELS*GV_ROTARY_TURNS_TO_FULL_RANGE))*.45; // BLD 0338: 20% more sensitive than BLD 0337
function gvStartZoomButton(direction,button,event){
    if(gvZoomButtonPointerId!==null)return;
    event.preventDefault();event.stopPropagation();
    const raw=aladin.getFov?.(),startFov=Number(Array.isArray(raw)?raw[0]:raw);
    if(!Number.isFinite(startFov)||startFov<=0)return;
    gvZoomButtonPointerId=event.pointerId;
    gvZoomButtonActive=button;
    gvRotaryStartY=event.clientY;
    gvRotaryStartFov=startFov;
    gvRotaryLastFov=startFov;
    gvRotaryTargetFov=startFov;
    gvRotaryLastFrameTime=performance.now();
    gvRotaryLogVelocity=0;
    gvRotaryDeltaY=0;
    gvRotaryRawDeltaY=0;
    gvRotaryFilteredDeltaY=0;
    gvRotaryVisualStartAngle=gvRotaryVisualAngle;
    try{button.setPointerCapture(event.pointerId)}catch(_){}
    document.getElementById('gv-live-physical-scale')?.classList.remove('gv-visible');
    gvSettleAutoZoom(false);
    if(zoomFrame){cancelAnimationFrame(zoomFrame);zoomFrame=0;}
    gvManualZoomState=null;
    gvSetZoomCommand(0);
    gvAcquireZoomController('manual');
    gvZoomInteractionActive=true;
    gvSuspendHiPSForManualZoom();
    button.style.borderColor='rgba(183,255,204,.99)';
    button.style.boxShadow='0 0 12px rgba(75,255,143,.95),0 0 20px rgba(39,164,255,.72),inset 0 0 12px rgba(86,255,155,.28)';
    gvRotaryCore.style.filter='brightness(1.22) saturate(1.2)';
    gvSetLedState(gvRotaryPlus,gvRotaryMinus,null);
    gvRenderRotaryRoll(gvRotaryVisualAngle);
}
function gvAnimateRotaryZoom(){
    gvRotaryAnimationFrame=0;
    if(gvZoomButtonPointerId===null)return;
    // Log-space damped harmonic spring: smooth target tracking with controlled overshoot suppression.
    const now=performance.now();
    const dt=Math.min(.032,Math.max(.001,(now-(gvRotaryLastFrameTime||now))/1000));
    gvRotaryLastFrameTime=now;
    // Smooth noisy pointer samples with a frame-rate-independent EMA before the spring controller.
    const inputAlpha=1-Math.exp(-dt/(GV_ROTARY_INPUT_SMOOTHING_MS/1000));
    gvRotaryFilteredDeltaY+=(gvRotaryRawDeltaY-gvRotaryFilteredDeltaY)*inputAlpha;
    gvRotaryTargetFov=Math.max(.0001,Math.min(360,gvRotaryStartFov*Math.exp(gvRotaryFilteredDeltaY*GV_ROTARY_LOG_PER_PIXEL)));
    const currentLogFov=Math.log(gvRotaryLastFov);
    const targetLogFov=Math.log(gvRotaryTargetFov);
    const difference=targetLogFov-currentLogFov;
    const omega=15, dampingRatio=1.2;
    const acceleration=(omega*omega*difference)-(2*dampingRatio*omega*gvRotaryLogVelocity);
    gvRotaryLogVelocity+=acceleration*dt;
    const nextLogFov=currentLogFov+gvRotaryLogVelocity*dt;
    if(Math.abs(difference)>1e-6||Math.abs(gvRotaryLogVelocity)>1e-5||Math.abs(gvRotaryRawDeltaY-gvRotaryFilteredDeltaY)>.01){
        const next=Math.exp(nextLogFov);
        try{aladin.setFov(next);gvRotaryLastFov=next;}
        catch(error){console.error('GV ROTARY ZOOM FAILED',{build:GV200001_BUILD,error:String(error)});return;}
        gvRotaryAnimationFrame=requestAnimationFrame(gvAnimateRotaryZoom);
    }else{
        gvRotaryLogVelocity=0;
        try{aladin.setFov(gvRotaryTargetFov);gvRotaryLastFov=gvRotaryTargetFov;}
        catch(error){console.error('GV ROTARY ZOOM SETTLE FAILED',{build:GV200001_BUILD,error:String(error)});}
    }
}
function gvMoveZoomWheel(event){
    if(gvZoomButtonPointerId===null||event.pointerId!==gvZoomButtonPointerId)return;
    event.preventDefault();event.stopPropagation();
    const delta=event.clientY-gvRotaryStartY;
    gvRotaryDeltaY=Math.max(-GV_ROTARY_TURN_PIXELS*GV_ROTARY_TURNS_TO_FULL_RANGE,Math.min(GV_ROTARY_TURN_PIXELS*GV_ROTARY_TURNS_TO_FULL_RANGE,delta));
    gvRotaryRawDeltaY=gvRotaryDeltaY;
    if(!gvRotaryAnimationFrame){
        gvRotaryLastFrameTime=performance.now();
        gvRotaryAnimationFrame=requestAnimationFrame(gvAnimateRotaryZoom);
    }
    // Roll the ribbed cylinder around its horizontal axle: one visible revolution per 90 px of drag.
    gvRotaryVisualAngle=gvRotaryVisualStartAngle+gvRotaryDeltaY*4;
    gvSetLedState(gvRotaryPlus,gvRotaryMinus,delta<0?'plus':delta>0?'minus':null);
    gvRenderRotaryRoll(gvRotaryVisualAngle);
    gvRotaryCore.style.filter='brightness(1.08) saturate(1.15)';
    gvRotaryShell.setAttribute('aria-valuenow',String(Number(gvRotaryTargetFov.toFixed(5))));
}
function gvStopZoomButton(event=null){
    if(gvZoomButtonPointerId===null)return;
    if(event&&event.pointerId!==gvZoomButtonPointerId)return;
    const button=gvZoomButtonActive;
    if(gvRotaryAnimationFrame){cancelAnimationFrame(gvRotaryAnimationFrame);gvRotaryAnimationFrame=0;}
    gvZoomButtonPointerId=null;
    gvZoomButtonActive=null;
    if(button){
        button.style.borderColor='rgba(145,232,255,.92)';
        button.style.boxShadow='0 0 6px rgba(159,242,255,.9),0 0 14px rgba(39,164,255,.75),inset 0 0 10px rgba(125,226,255,.32)';
        gvRotaryCore.style.filter='none';
        gvSetLedState(gvRotaryPlus,gvRotaryMinus,null);
    }
    releaseZoom();
}
// BLD 0332: expanded transparent hotdog hit zones; visual slider artwork is untouched.
const gvSliderTouchLayer=document.createElement('div');
Object.assign(gvSliderTouchLayer.style,{position:'absolute',inset:'0',zIndex:'7314',pointerEvents:'none',touchAction:'none',overflow:'visible'});
const gvMakeSliderTouchZone=(side)=>{
 const zone=document.createElement('div');
 Object.assign(zone.style,{position:'absolute',top:'calc(50% - 92px)',height:'184px',width:'54px',[side]:'0',borderRadius:'999px',background:'transparent',pointerEvents:'auto',touchAction:'none',userSelect:'none',WebkitUserSelect:'none'});
 gvSliderTouchLayer.appendChild(zone);
 return zone;
};
const gvXFadeTouchZone=gvMakeSliderTouchZone('left');
const gvZoomTouchZone=gvMakeSliderTouchZone('right');
document.getElementById('aladin-cosmic-command-test').appendChild(gvSliderTouchLayer);
let gvXFadeTouchPointer=null;
gvXFadeTouchZone.style.pointerEvents='none';gvZoomTouchZone.addEventListener('pointerdown',event=>gvStartZoomButton(0,gvRotaryShell,event),{passive:false});
gvRotaryShell.addEventListener('pointerdown',event=>gvStartZoomButton(0,gvRotaryShell,event),{passive:false});
gvRotaryShell.addEventListener('pointermove',gvMoveZoomWheel,{passive:false});
for(const ev of ['pointerup','pointercancel','lostpointercapture'])gvRotaryShell.addEventListener(ev,event=>gvStopZoomButton(event),{passive:false});
gvRotaryShell.addEventListener('touchstart',event=>{event.preventDefault();event.stopPropagation()},{passive:false});
gvRotaryShell.addEventListener('touchmove',event=>{event.preventDefault();event.stopPropagation()},{passive:false});
window.addEventListener('blur',()=>gvStopZoomButton(),{passive:true});
document.addEventListener('visibilitychange',()=>{if(document.visibilityState!=='visible')gvStopZoomButton()},{passive:true});

// BLD 0268: wheel and pinch are camera commands, not merely HiPS throttle signals.
// Every direct gesture invalidates older slider/joystick/timed RAF writers before applying FOV.
let gvNativePinchZoomActive=false;
let gvPinchPreviousDistance=0;
let gvGestureResumeTimer=0;
function gvApplyGestureZoom(factor,owner){
    const scale=Number(factor);
    if(!Number.isFinite(scale)||scale<=0)return;
    gvSettleAutoZoom(false);
    if(zoomFrame){cancelAnimationFrame(zoomFrame);zoomFrame=0;}
    gvAcquireZoomController(owner);
    zoomCommand=0;
    try{
        const raw=aladin.getFov?.(),current=Number(Array.isArray(raw)?raw[0]:raw);
        if(Number.isFinite(current)&&current>0)aladin.setFov(Math.max(.0001,Math.min(360,current*scale)));
    }catch(error){console.error('GV GESTURE ZOOM FAILED',{build:GV200001_BUILD,owner,error:String(error)});}
    gvSuspendHiPSForManualZoom();
    if(gvGestureResumeTimer)clearTimeout(gvGestureResumeTimer);
    gvGestureResumeTimer=setTimeout(()=>{
        gvGestureResumeTimer=0;
        if(gvZoomControllerOwner===owner)gvZoomControllerOwner='idle';
        gvResumeHiPSAfterManualZoom();
    },350);
}
function gvPinchDistance(touches){
    if(!touches||touches.length<2)return 0;
    const dx=touches[0].clientX-touches[1].clientX,dy=touches[0].clientY-touches[1].clientY;
    return Math.hypot(dx,dy);
}
function gvPinchAngle(touches){
    if(!touches||touches.length<2)return 0;
    return Math.atan2(touches[1].clientY-touches[0].clientY,touches[1].clientX-touches[0].clientX)*180/Math.PI;
}
let gvPinchPreviousAngle=0;
let gvPinchLiveRotation=0;
function gvApplyPinchRotation(touches){
    gvReticleComputationAllowed=true;
    const angle=gvPinchAngle(touches);
    let delta=angle-gvPinchPreviousAngle;
    while(delta>180)delta-=360;
    while(delta<-180)delta+=360;
    if(Math.abs(delta)>0.001){
        // The sky follows the fingers: clockwise finger twist means clockwise view rotation.
        gvPinchLiveRotation-=delta;
        aladin.setRotation(gvPinchLiveRotation);
        gvAuthoritativeRotation=gvPinchLiveRotation;
        setNorthMarker(-gvPinchLiveRotation);
        gvUpdateEarthBearingPointer();
    }
    gvPinchPreviousAngle=angle;
}
compassRoot.addEventListener('wheel',e=>{
    if(!compassRoot.contains(e.target))return;
    e.preventDefault();e.stopPropagation();
    gvApplyGestureZoom(Math.exp(Math.max(-1.2,Math.min(1.2,e.deltaY*.0015))),'wheel');
},{capture:true,passive:false});
compassRoot.addEventListener('touchstart',e=>{
    if(e.touches&&e.touches.length>=2){
        e.preventDefault();e.stopPropagation();
        gvNativePinchZoomActive=true;
        gvReticleComputationAllowed=true;
        gvPinchPreviousDistance=gvPinchDistance(e.touches);
        gvPinchPreviousAngle=gvPinchAngle(e.touches);
        const liveRotation=Number(aladin.getRotation?.());
        gvPinchLiveRotation=Number.isFinite(liveRotation)?liveRotation:0;
        gvSuspendHiPSForManualZoom();
    }
},{capture:true,passive:false});
compassRoot.addEventListener('touchmove',e=>{
    if(gvNativePinchZoomActive&&e.touches&&e.touches.length>=2){
        e.preventDefault();e.stopPropagation();
        const distance=gvPinchDistance(e.touches);
        if(gvPinchPreviousDistance>0&&distance>0){
            // Keep pinch zoom and two-finger twist independent but simultaneous.
            gvApplyGestureZoom(gvPinchPreviousDistance/distance,'pinch');
        }
        gvApplyPinchRotation(e.touches);
        gvPinchPreviousDistance=distance;
    }
},{capture:true,passive:false});
const gvFinishNativePinchZoom=e=>{
    if(gvNativePinchZoomActive&&(!e.touches||e.touches.length<2)){
        e.preventDefault();e.stopPropagation();
        gvNativePinchZoomActive=false;gvPinchPreviousDistance=0;gvPinchPreviousAngle=0;
        gvReticleComputationAllowed=true;
        gvResyncEarthPointerFromAladin();updateDirectionalReticle();gvUpdateEarthBearingPointer();
        if(gvGestureResumeTimer)clearTimeout(gvGestureResumeTimer);
        gvGestureResumeTimer=setTimeout(()=>{gvGestureResumeTimer=0;if(gvZoomControllerOwner==='pinch')gvZoomControllerOwner='idle';gvResumeHiPSAfterManualZoom();},350);
    }
};
compassRoot.addEventListener('touchend',gvFinishNativePinchZoom,{capture:true,passive:false});
compassRoot.addEventListener('touchcancel',gvFinishNativePinchZoom,{capture:true,passive:false});


// Parse common raster dimensions from headers before allocating decoded pixels.
async function gvEncodedImageDimensions(blob){
    const buffer=await blob.slice(0,Math.min(blob.size,2*1024*1024)).arrayBuffer();
    const b=new Uint8Array(buffer),n=b.length;
    if(n>=24&&b[0]===137&&b[1]===80&&b[2]===78&&b[3]===71){
        const v=new DataView(buffer);return {width:v.getUint32(16),height:v.getUint32(20)};
    }
    if(n>=30&&b[0]===82&&b[1]===73&&b[2]===70&&b[3]===70&&b[8]===87&&b[9]===69&&b[10]===66&&b[11]===80){
        const tag=String.fromCharCode(b[12],b[13],b[14],b[15]);
        if(tag==='VP8X')return {width:1+b[24]+(b[25]<<8)+(b[26]<<16),height:1+b[27]+(b[28]<<8)+(b[29]<<16)};
        if(tag==='VP8L'&&n>=25){const bits=(b[21]|(b[22]<<8)|(b[23]<<16)|(b[24]<<24))>>>0;return {width:(bits&0x3fff)+1,height:((bits>>>14)&0x3fff)+1};}
        if(tag==='VP8 '&&n>=30){for(let i=20;i<n-9;i++)if(b[i]===0x9d&&b[i+1]===0x01&&b[i+2]===0x2a)return {width:((b[i+3]|(b[i+4]<<8))&0x3fff),height:((b[i+5]|(b[i+6]<<8))&0x3fff)};}
    }
    if(n>=4&&b[0]===0xff&&b[1]===0xd8){
        let i=2;
        while(i+4<n){
            if(b[i]!==0xff){i++;continue;}
            while(i<n&&b[i]===0xff)i++;
            if(i>=n)break;
            const marker=b[i++];
            if(marker===0xd8||marker===0xd9||(marker>=0xd0&&marker<=0xd7))continue;
            if(i+2>n)break;
            const length=(b[i]<<8)|b[i+1];
            if(length<2||i+length>n)break;
            if([0xc0,0xc1,0xc2,0xc3,0xc5,0xc6,0xc7,0xc9,0xca,0xcb,0xcd,0xce,0xcf].includes(marker)&&length>=7)
                return {height:(b[i+3]<<8)|b[i+4],width:(b[i+5]<<8)|b[i+6]};
            i+=length;
        }
    }
    throw new Error('UNSUPPORTED OR UNREADABLE IMAGE DIMENSIONS; refusing full-size decode');
}
async function gvLoadGate2MImage(url,destination=null,record=null,signal=null){
    if(typeof createImageBitmap!=='function')throw new Error('createImageBitmap unavailable');
    const attempts=[url,CANVAS_IMAGE_PROXY+encodeURIComponent(url)+'&consumer=gv0037'];
    let last='';
    for(const source of attempts){
        try{
            if(signal?.aborted)throw new DOMException('PREWARM ABORTED','AbortError');
            const response=await fetch(source,{mode:'cors',credentials:'omit',cache:'no-store',redirect:'follow',signal:signal||undefined});
            if(!response.ok)throw new Error('HTTP '+response.status);
            const originalBlob=await response.blob();
            if(!originalBlob||originalBlob.size<=0)throw new Error('EMPTY IMAGE BLOB');
            const encoded=await gvEncodedImageDimensions(originalBlob);
            const sourceW=Number(encoded.width),sourceH=Number(encoded.height);
            if(!(sourceW>0&&sourceH>0))throw new Error('INVALID ENCODED IMAGE DIMENSIONS');
            const sourceMax=Math.max(sourceW,sourceH);
            const scale=Math.min(1,MAX_BLEND_DIMENSION/sourceMax);
            const targetW=Math.max(1,Math.round(sourceW*scale)),targetH=Math.max(1,Math.round(sourceH*scale));
            // Decode directly to the bounded dimensions; never create a full-size RGBA bitmap first.
            let bitmap=await createImageBitmap(originalBlob,scale<1?{resizeWidth:targetW,resizeHeight:targetH,resizeQuality:'high'}:undefined);
            let workingBitmap=null,canvas=null,resizeCanvas=null;
            try{
                workingBitmap=bitmap;let w=bitmap.width,h=bitmap.height;
                if(sourceMax>MAX_BLEND_DIMENSION){
                    if(w>MAX_BLEND_DIMENSION||h>MAX_BLEND_DIMENSION)throw new Error('DECODE RESIZE LIMIT NOT HONORED');
                    console.info('GV HD DECODE-BOUNDED',{source:[sourceW,sourceH],target:[w,h]});
                }
                // Decode-time resize already enforced the pixel budget; no second bitmap copy.

                canvas=document.createElement('canvas');canvas.width=w;canvas.height=h;
                const ctx=canvas.getContext('2d');if(!ctx)throw new Error('VIGNETTE 2D CONTEXT UNAVAILABLE');
                ctx.drawImage(workingBitmap,0,0,w,h);
                const exception=gvVignetteException(destination,record);
                const p=VIGNETTE,cx=w/2,cy=h/2,actualAspect=Math.max(w/h,h/w),highAspect=actualAspect>1.3;
                if(exception?.mode==='edge-only'){
                    const imageData=ctx.getImageData(0,0,w,h),d=imageData.data;
                    const edgePixels=Math.max(1,Math.min(w,h)*Number(exception.edgeBlend||0));
                    const decay=Math.max(.1,Number(exception.decay||1));
                    for(let yy=0;yy<h;yy++)for(let xx=0;xx<w;xx++){
                        const i=(yy*w+xx)*4,edgePx=Math.min(xx,yy,w-1-xx,h-1-yy);
                        const t=Math.max(0,Math.min(1,edgePx/edgePixels));
                        const smooth=t*t*(3-2*t);
                        const expTail=(1-Math.exp(-decay*t))/(1-Math.exp(-decay));
                        const alpha=.72*smooth+.28*expTail;
                        d[i+3]=Math.round(d[i+3]*Math.max(0,Math.min(1,alpha)));
                    }
                    ctx.putImageData(imageData,0,0);
                }else if(highAspect){
                    const imageData=ctx.getImageData(0,0,w,h),d=imageData.data,dia=1.31,rx=w*.5*dia,ry=h*.5*dia;
                    const core=0.68,blend=0.24,decay=1.75;
                    for(let yy=0;yy<h;yy++)for(let xx=0;xx<w;xx++){
                        const i=(yy*w+xx)*4,ex=(xx-cx)/rx,ey=(yy-cy)/ry,er=Math.hypot(ex,ey);
                        const edgePx=Math.min(xx,yy,w-1-xx,h-1-yy),edgeNorm=edgePx/Math.max(1,Math.min(w,h)*.5);
                        const rectFade=Math.max(0,Math.min(1,edgeNorm/Math.max(.01,blend)));
                        const ellipseFade=er<=core?1:Math.max(0,1-(er-core)/Math.max(.001,1-core));
                        const t=Math.min(rectFade,ellipseFade),smooth=t*t*(3-2*t);
                        const expTail=(1-Math.exp(-Math.max(.1,decay)*t))/(1-Math.exp(-Math.max(.1,decay)));
                        const mix=Math.max(0,Math.min(1,blend*1.8)),alpha=(1-mix)*smooth+mix*expTail;
                        d[i+3]=Math.round(d[i+3]*Math.max(0,Math.min(1,alpha)));
                    }
                    ctx.putImageData(imageData,0,0);
                }else{
                    const r=Math.min(w,h)*.5*.96,core=0.68,mid1=0.78,mid2=0.88,mid3=0.95;
                    ctx.save();ctx.globalCompositeOperation='destination-in';
                    const mask=ctx.createRadialGradient(cx,cy,0,cx,cy,r);
                    mask.addColorStop(0,'rgba(0,0,0,1)');mask.addColorStop(core,'rgba(0,0,0,1)');
                    mask.addColorStop(mid1,'rgba(0,0,0,0.88)');mask.addColorStop(mid2,'rgba(0,0,0,0.48)');
                    mask.addColorStop(mid3,'rgba(0,0,0,0.12)');mask.addColorStop(1,'rgba(0,0,0,0)');
                    ctx.fillStyle=mask;ctx.fillRect(0,0,w,h);ctx.restore();
                }
                const vignetteBlob=await new Promise((resolve,reject)=>canvas.toBlob(value=>value?resolve(value):reject(new Error('VIGNETTE PNG ENCODE FAILED')),'image/png'));
                return {blob:vignetteBlob,originalBlob,width:w,height:h};
            }finally{
                if(workingBitmap&&workingBitmap!==bitmap){try{workingBitmap.close?.()}catch(_){}}
                if(bitmap){try{bitmap.close?.()}catch(_){}}
                for(const tempCanvas of [canvas,resizeCanvas]){if(tempCanvas){try{tempCanvas.width=0;tempCanvas.height=0}catch(_){}}}
            }
        }catch(error){if(signal?.aborted||error?.name==='AbortError')throw error;last=String(error?.message||error||'')}
    }
    throw new Error('GATE 2M IMAGE SOURCE FAILED: '+last);
}
let gvHdPreparationQueue=Promise.resolve();
async function gvPrepareDirectHd(destination,recordPromise=gvRuntimeAvmRecord(destination),signal=null){
    const run=()=>{if(signal?.aborted)throw new DOMException('PREWARM ABORTED','AbortError');return gvPrepareDirectHdUnlocked(destination,recordPromise,signal)};
    const pending=gvHdPreparationQueue.then(run,run);
    gvHdPreparationQueue=pending.then(()=>undefined,()=>undefined);
    return pending;
}
async function gvPrepareDirectHdUnlocked(destination,recordPromise=gvRuntimeAvmRecord(destination),signal=null){
    if(signal?.aborted)throw new DOMException('PREWARM ABORTED','AbortError');
    const record=await recordPromise;
    const url=directHdUrl(destination);
    if(!url)throw new Error('GV DESTINATION IMAGE URL MISSING');
    const fovX=Number(record.fovXDegrees??record.fieldOfViewDegrees?.widthDegrees??record.fovDegrees);
    const fovY=Number(record.fieldOfViewDegrees?.heightDegrees??record.fovYDegrees??record.fovHeightDegrees??record.fovDegrees);
    const rotation=Number(record.aladinRotation??record.spatialRotationDeg);
    const prepStarted=performance.now();
    const raster=await gvLoadGate2MImage(url,destination,record,signal);
    if(signal?.aborted)throw new DOMException('PREWARM ABORTED','AbortError');
    const imageObjectUrl=URL.createObjectURL(raster.blob);gvTrackHdObjectUrl(imageObjectUrl);
    const cleanImageObjectUrl=gvTrackCleanImageObjectUrl(URL.createObjectURL(raster.originalBlob));
    const displayWcs=gvSyntheticWcsFromRuntimeRecord(record,raster.width,raster.height);
    const imageCenter=gvTanPixelToWorld(displayWcs,(raster.width+1)/2,(raster.height+1)/2);
    const prepared={destination,record,imageUrl:url,imageObjectUrl,cleanImageObjectUrl,displayWcs,imageCenter,rotation,finalFov:fovX};
    console.info('GV HD PREPARED',{ms:Math.round(performance.now()-prepStarted),name:destination?.name||destination?.objectName||'',resources:gvHdResourceSnapshot()});
    return prepared;
}
function gvInstallPreparedHd(prepared,{stage=false}={}){
    if(!stage&&prepared?.cleanImageObjectUrl)directHdPresentationObjectUrl=prepared.cleanImageObjectUrl;
    if(stage&&directHdStaged&&directHdStaged.destination!==prepared?.destination){
        const stale=directHdStaged;directHdStaged=null;
        try{aladin.removeImageLayer?.(stale.layerName)}catch(_){}
        if(stale.objectUrl!==directHdObjectUrl)gvReleaseHdObjectUrl(stale.objectUrl);
    }
    const {destination,imageObjectUrl,displayWcs}=prepared;
    if(!imageObjectUrl)return Promise.reject(new Error('GV PREPARED HD OBJECT URL MISSING'));
    gvHdTravelRetired=false;
    const previous={overlay:directHdOverlay,destination:directHdDestination,objectUrl:directHdObjectUrl,displayWcs:directHdDisplayWcs,layerName:directHdLayerName};
    const layerName=DIRECT_HD_LAYER+'_'+(++directHdLayerSequence);
    let resolveReady,rejectReady;
    const ready=new Promise((resolve,reject)=>{resolveReady=resolve;rejectReady=reject});
    let settled=false;
    const retirePrevious=()=>{
        if(previous.layerName&&previous.overlay){try{aladin.removeImageLayer?.(previous.layerName)}catch(_){}}
        if(previous.objectUrl&&previous.objectUrl!==imageObjectUrl)gvReleaseHdObjectUrl(previous.objectUrl);
    };
    const layer=A.image(imageObjectUrl,{        name:layerName,imgFormat:'png',wcs:displayWcs,opacity:stage?0:1,
        successCallback:()=>{
            if(settled)return;settled=true;
            if(activeDestination!==destination){
                try{aladin.removeImageLayer?.(layerName)}catch(_){}
                gvReleaseHdObjectUrl(imageObjectUrl);
                resolveReady(false);
                return;
            }
            if(stage){
                directHdStaged={overlay:layer,destination,objectUrl:imageObjectUrl,cleanImageObjectUrl:prepared?.cleanImageObjectUrl||null,displayWcs,layerName,previous};
                console.info('GV HD LAYER STAGED BEFORE TRAVEL',{layer:layerName,previousLayer:previous.layerName||null});
                resolveReady(true);return;
            }
            directHdOverlay=layer;
            directHdDestination=destination;
            directHdObjectUrl=imageObjectUrl;
            directHdDisplayWcs=displayWcs;
            directHdLayerName=layerName;
            applyDirectHdOpacity();
            retirePrevious();
            console.info('GV HD LAYER HANDOFF COMPLETE',{layer:layerName,previousLayer:previous.layerName||null});
            gvMandatoryImageMemorySweep('hd-layer-handoff');
            resolveReady(true);
        },
        errorCallback:error=>{
            if(settled)return;settled=true;
            try{aladin.removeImageLayer?.(layerName)}catch(_){}
            gvReleaseHdObjectUrl(imageObjectUrl);
            rejectReady(error);
            console.error('GV DIRECT HD JSON-WCS LAYER LOAD FAILED',error);
        }
    });
    aladin.setOverlayImageLayer(layer,layerName);
    return ready;
}
function gvActivateStagedHd(destination){
    const staged=directHdStaged;
    if(!staged||staged.destination!==destination)return false;
    try{
        if(typeof staged.overlay?.setOpacity==='function')staged.overlay.setOpacity(1);
        else if(typeof staged.overlay?.setAlpha==='function')staged.overlay.setAlpha(1);
        directHdOverlay=staged.overlay;
        directHdPresentationObjectUrl=staged.cleanImageObjectUrl||directHdPresentationObjectUrl;
        directHdDestination=staged.destination;
        directHdObjectUrl=staged.objectUrl;
        directHdDisplayWcs=staged.displayWcs;
        directHdLayerName=staged.layerName;
        directHdStaged=null;
        gvHdTravelRetired=false;
        applyDirectHdOpacity();
        const previous=staged.previous;
        if(previous?.layerName&&previous?.overlay&&previous.layerName!==staged.layerName){try{aladin.removeImageLayer?.(previous.layerName)}catch(_){}}
        if(previous?.objectUrl&&previous.objectUrl!==staged.objectUrl)gvReleaseHdObjectUrl(previous.objectUrl);
        console.info('GV HD STAGED LAYER ACTIVATED AT ARRIVAL',{layer:staged.layerName,previousLayer:previous?.layerName||null});
        console.info('GV MID-TRIP AVM IMAGE ACTIVATED',{layer:staged.layerName,destination:staged.destination?.name||staged.destination?.objectName||''});
        gvMandatoryImageMemorySweep('staged-hd-arrival');
        return true;
    }catch(error){console.error('GV HD STAGED LAYER ACTIVATION FAILED',error);return false}
}
function gvRestoreDirectHd(){
    if(!directHdObjectUrl||!directHdDestination||activeDestination!==directHdDestination)return false;
    try{
        if(directHdOverlay){
            aladin.setOverlayImageLayer(directHdOverlay,directHdLayerName);
            gvHdTravelRetired=false;
            applyDirectHdOpacity();
            console.info('GV HD RESTORED — EXISTING ALADIN LAYER REATTACHED');
            return true;
        }
        if(!directHdDisplayWcs)return false;
        const destination=directHdDestination,objectUrl=directHdObjectUrl;
        let layer;
        layer=A.image(objectUrl,{name:directHdLayerName,imgFormat:'png',wcs:directHdDisplayWcs,opacity:1,successCallback:()=>{
            if(directHdObjectUrl!==objectUrl)return;
            directHdOverlay=layer;gvHdTravelRetired=false;applyDirectHdOpacity();
            console.info('GV HD RESTORED — EXISTING OBJECT URL REINSTALLED');
        },errorCallback:error=>{
            if(directHdObjectUrl===objectUrl)directHdOverlay=null;
            console.warn('GV HD RESTORE FAILED',error);
            setTimeout(()=>gvRestoreAfterForeground('restore-image-error'),350);
        }});
        directHdOverlay=layer;
        aladin.setOverlayImageLayer(layer,directHdLayerName);
        gvHdTravelRetired=false;applyDirectHdOpacity();
        console.info('GV HD RESTORE REATTACH REQUESTED',{layer:directHdLayerName});
        return true;
    }catch(error){console.warn('GV HD RESTORE SKIPPED',error);return false}
}
let gvForegroundRestoreGeneration=0;
function gvRestoreAfterForeground(reason='foreground'){
    const generation=++gvForegroundRestoreGeneration;
    const delays=[0,250,600,1100,1800,2800,4200];
    const attempt=index=>{
        const delay=index===0?delays[0]:delays[index]-delays[index-1];
        setTimeout(()=>{
            if(generation!==gvForegroundRestoreGeneration||document.visibilityState!=='visible')return;
            if(!directHdObjectUrl||!directHdDestination||activeDestination!==directHdDestination)return;
            const restored=gvRestoreDirectHd();
            if(restored){console.info('GV FOREGROUND HD RESTORE REQUEST ACCEPTED',{reason,elapsedMs:delays[index],layer:directHdLayerName});return}
            if(index+1<delays.length)attempt(index+1);
        },delay);
    };
    attempt(0);
}
window.addEventListener('focus',()=>{if(document.visibilityState==='visible')gvRestoreAfterForeground('focus')});
window.addEventListener('pageshow',()=>{if(document.visibilityState==='visible')gvRestoreAfterForeground('pageshow')});
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')gvRestoreAfterForeground('visibilitychange')});
function gvFlightClamp01(value){return Math.max(0,Math.min(1,Number(value)))}
function gvFlightNavigationSmootherstep(value){const t=gvFlightClamp01(value);return 35*t**4-84*t**5+70*t**6-20*t**7}
function gvFlightSmootherstep(value){const t=gvFlightClamp01(value);return t*t*t*(t*(t*6-15)+10)}
function gvFlightNormalizeRotationDelta(value){let angle=Number(value)||0;while(angle>180)angle-=360;while(angle<=-180)angle+=360;return angle}
function gvFlightGreatCirclePosition(ra1,dec1,ra2,dec2,progress){
    const d2r=Math.PI/180,r2d=180/Math.PI,toVec=(ra,dec)=>{const r=Number(ra)*d2r,d=Number(dec)*d2r,cd=Math.cos(d);return [cd*Math.cos(r),cd*Math.sin(r),Math.sin(d)]};
    const a=toVec(ra1,dec1),b=toVec(ra2,dec2),dot=Math.max(-1,Math.min(1,a[0]*b[0]+a[1]*b[1]+a[2]*b[2])),omega=Math.acos(dot),u=gvFlightClamp01(progress);
    let v;if(omega<1e-9)v=b;else{const so=Math.sin(omega),w0=Math.sin((1-u)*omega)/so,w1=Math.sin(u*omega)/so;v=[w0*a[0]+w1*b[0],w0*a[1]+w1*b[1],w0*a[2]+w1*b[2]]}
    let ra=Math.atan2(v[1],v[0])*r2d;if(ra<0)ra+=360;return [ra,Math.atan2(v[2],Math.hypot(v[0],v[1]))*r2d];
}
function gvFlightLogLerp(a,b,u){const x=Math.max(Number(a),1e-12),y=Math.max(Number(b),1e-12),t=gvFlightClamp01(u);return Math.exp(Math.log(x)+(Math.log(y)-Math.log(x))*t)}
function gvFlightStateAt(sec,{firstHomeTrip,startFov,finalFov,maxFov,startRotation,targetRotation}){
    const duration=firstHomeTrip?7.5:25,t=gvFlightClamp01((Math.max(0,Number(sec)||0))/duration);
    if(firstHomeTrip){
        const translateStart=.305,translationComplete=.695;
        let translation;if(t<=translateStart)translation=0;else if(t>=translationComplete)translation=1;else translation=gvFlightNavigationSmootherstep((t-translateStart)/(translationComplete-translateStart));
        let fov;if(t<=.50){const p=gvFlightNavigationSmootherstep(t/.50);fov=gvFlightLogLerp(startFov,maxFov,p)}else{const p=gvFlightNavigationSmootherstep((t-.50)/.50);fov=gvFlightLogLerp(maxFov,finalFov,p)}
        return {translation,fov,rotation:startRotation+gvFlightNormalizeRotationDelta(targetRotation-startRotation)*translation};
    }
    const translateStart=.324,translationComplete=.676;
    let translation;if(t<=translateStart)translation=0;else if(t>=translationComplete)translation=1;else translation=gvFlightNavigationSmootherstep((t-translateStart)/(translationComplete-translateStart));
    let fov;if(t<=.44){const p=gvFlightNavigationSmootherstep(t/.44);fov=gvFlightLogLerp(startFov,maxFov,p)}else if(t>=.56){const p=gvFlightNavigationSmootherstep((t-.56)/.44);fov=gvFlightLogLerp(maxFov,finalFov,p)}else{fov=maxFov}
    return {translation,fov,rotation:startRotation+gvFlightNormalizeRotationDelta(targetRotation-startRotation)*translation};
}
let gvTravelConstellationLastName=null;
let gvTravelConstellationLastCheck=0;
function gvRenderTravelConstellationLabel(name){
    const labelName=String(name||'').trim().toUpperCase();
    gvConstellationCenterName=labelName;
    const letterCount=[...labelName.replace(/\\s/g,'')].length;
    gvConstellationCenterLabel.replaceChildren();
    if(labelName&&letterCount>12){
        const prefix=document.createElement('span');prefix.textContent='CONSTELLATION';prefix.style.display='block';prefix.style.textAlign='center';
        const constellation=document.createElement('span');constellation.textContent=labelName;constellation.style.display='block';constellation.style.textAlign='center';
        gvConstellationCenterLabel.append(prefix,constellation);
    }else gvConstellationCenterLabel.textContent=labelName?'CONSTELLATION '+labelName:'CONSTELLATION —';
}
function gvUpdateTravelConstellationAt(ra,dec,force=false){
    if(!gvNavigationTravelActive||gvConstellationPollingSuspended)return;
    const now=performance.now();
    if(!force&&now-gvTravelConstellationLastCheck<80)return;
    gvTravelConstellationLastCheck=now;
    const name=window.GalaxyViewerConstellationRegions?.getConstellationAt?.(Number(ra),Number(dec))||null;
    const normalized=String(name||'').trim().toUpperCase();
    if(normalized===gvTravelConstellationLastName)return;
    gvTravelConstellationLastName=normalized;
    // BLD 0219: crossing detection is label-only. Do not enqueue Aladin overlay
    // hide/show/highlight mutations while the camera is moving. The arrival path
    // restores the single final center highlight after travel has stopped.
    gvRenderTravelConstellationLabel(name);
}
function gvSetTravelConstellationGlow(constellationName,ra,dec,active){
    // Travel beacons do not depend on the user opening the CONSTELLATIONS menu.
    // Mount once, clear the old reticle highlight, then follow the moving center.
    if(!gvConstellationPromise){
        if(!window.GalaxyViewerConstellationOverlay?.mount){
            console.error('GV CONSTELLATION TRAVEL GLOW UNAVAILABLE: overlay export missing');
            return;
        }
        gvConstellationPromise=window.GalaxyViewerConstellationOverlay.mount(aladin).then(layer=>{
            layer.setEnabled(false);
            return layer;
        }).catch(error=>{
            gvConstellationPromise=null;
            console.error('GV CONSTELLATION OVERLAY INIT FAILED DURING TRAVEL',error);
            throw error;
        });
    }
    gvConstellationPromise.then(layer=>{
        if(!active){
            gvTravelConstellationLastName=null;
            gvTravelConstellationLastCheck=0;
            layer.clearTravelGlow?.();
            setTimeout(()=>gvSyncConstellationCenterLabel(true),0);
            return;
        }
        if(!hamburger.root.__gvConstellationsEnabled){
            layer.clearTravelGlow?.();
            return;
        }
        layer.setCenterConstellation(null);
        gvTravelConstellationLastName=null;
        gvTravelConstellationLastCheck=0;
        const name=String(constellationName||'').trim();
        if(name)layer.setTravelGlowByName?.(name,true);
        else layer.setTravelGlowAt?.(ra,dec,true);
    }).catch(error=>console.warn('GV CONSTELLATION TRAVEL GLOW FAILED',error));
}
async function gvFly130H(prepared,{firstHomeTrip=false,onZoomInStart=null,onZoomOutComplete=null,onTMinusEight=null,onArrival=null,registeredPromise=null,switchToSphericalAtApex=false,constellationName='',isCurrent=()=>true}={}){
    const initialCenter=prepared?.imageCenter;let ra1=Number(initialCenter?.[0]),dec1=Number(initialCenter?.[1]),finalFov=Number(prepared?.finalFov),targetRotation=Number(prepared?.rotation);
    if(!Number.isFinite(ra1)||!Number.isFinite(dec1)||!Number.isFinite(finalFov)||finalFov<=0||!Number.isFinite(targetRotation))throw new Error('GV 130H DESTINATION STATE INVALID');
    // WAVE 1: retain full RAF camera cadence; throttle only non-camera UI work.
    let lastIssuedTravelFov=null,lastTravelCoordinateUpdateAt=0;
    const setTravelFov=(value,force=false)=>{
        // BLD 0264 GLOBAL MANUAL PRIORITY: navigation may continue its path/rotation,
        // but it must not issue FOV writes while the user's slider owns zoom.
        if(gvZoomControllerOwner==='manual')return false;
        const next=Number(value);
        if(!Number.isFinite(next))return;
        if(!force&&lastIssuedTravelFov!==null&&Math.abs(next-lastIssuedTravelFov)<1e-9)return;
        aladin.setFov(next);
        lastIssuedTravelFov=next;
    };
    const updateTravelCoordinate=(ra,dec,now,force=false)=>{
        if(force||now-lastTravelCoordinateUpdateAt>=100){
            coordinate?.update(ra,dec);
            lastTravelCoordinateUpdateAt=now;
        }
    };
    gvNavigationTravelActive=true;
    gvReticleComputationAllowed=false;
    gvConstellationPollingSuspended=true;
    // Keep every real HiPS request active; native response bytes are limited to 1%.
    window.GV_NAV_BACKGROUND_SUSPENDED=true;
    try{window.GVNative?.setHiPSThrottle(true)}catch(error){console.error('GV NATIVE HIPS THROTTLE START FAILED',error)}
    gvSetTravelConstellationGlow(constellationName,ra1,dec1,true);
    gvHideEarthDistance();
    const startRaDec=aladin.getRaDec?.()||[HOME.ra,HOME.dec],ra0=Number(startRaDec[0]),dec0=Number(startRaDec[1]),rawFov=aladin.getFov?.(),startFov=Number(Array.isArray(rawFov)?rawFov[0]:rawFov);
    let startRotation=0;try{startRotation=Number(aladin.getRotation?.()??aladin.view?.rotation??0)||0}catch(_){}
    if(registeredPromise){
            try{
                const registered=await registeredPromise;
                const center=registered?.imageCenter,nra=Number(center?.[0]),ndec=Number(center?.[1]),nfov=Number(registered?.finalFov),nrotation=Number(registered?.rotation);
                if(Number.isFinite(nra)&&Number.isFinite(ndec)&&Number.isFinite(nfov)&&nfov>0&&Number.isFinite(nrotation)){
                    ra1=nra;dec1=ndec;finalFov=nfov;targetRotation=nrotation;
                }
            }catch(error){console.error('GV 130H FIRST-TRIP REGISTERED DESTINATION PREPARE FAILED',error)}
        }
        if(firstHomeTrip){
        // BUILD 0258 — add 2s to first-trip Stage 1; preserve both 2s overlaps.
        const phase1Seconds=8.0,phase2Seconds=7.0,phase3Seconds=9.0;
        const phase2StartSeconds=phase1Seconds-2.0;
        const phase3StartSeconds=phase2StartSeconds+phase2Seconds-2.0;
        const totalSeconds=phase3StartSeconds+phase3Seconds;
        const rotationDelta=gvFlightNormalizeRotationDelta(targetRotation-startRotation);
        let lastSample=-1,tMinusEightStarted=false,zoomInStarted=false,projectionSwitchedAtStageOneEnd=false,movementCompleted=false,firstTripAnimationStopped=false,hipsThrottleRestored=false;
        window.GV_NAV_BACKGROUND_SUSPENDED=true;
        const firstTripStarted=performance.now();
        await new Promise((resolve,reject)=>{
            const guardTimer=setTimeout(()=>{firstTripAnimationStopped=true;reject(new Error('GV BUILD 0176 FIRST-TRIP ANIMATION TIMEOUT'))},totalSeconds*1000+5000);
            const frame=now=>{if(firstTripAnimationStopped)return;try{
                if(!isCurrent())throw new Error('GV RANDOM NAVIGATION SUPERSEDED');
                const elapsed=Math.min(totalSeconds*1000,now-firstTripStarted);travelPresentation.update(elapsed/(totalSeconds*1000));
                const sample=Math.floor(elapsed/20);
                window.GV_NAV_BACKGROUND_SUSPENDED=true;
                if(!hipsThrottleRestored&&elapsed>=(totalSeconds-6)*1000){hipsThrottleRestored=true;try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}}
                if(!tMinusEightStarted&&elapsed>=Math.max(0,totalSeconds-8)*1000){
                    tMinusEightStarted=true;
                    try{console.info('GV T-MINUS-EIGHT WORK WINDOW OPEN',{remainingSeconds:8,firstHomeTrip:true});onTMinusEight?.()}
                    catch(error){console.error('GV T-MINUS-EIGHT CALLBACK FAILED',error)}
                }
                if(sample!==lastSample){
                    // STAGE 1: zoom from the starting FOV to 40° over 8s.
                    if(elapsed<=phase1Seconds*1000){
                        const p=gvFlightNavigationSmootherstep(elapsed/(phase1Seconds*1000));
                        setTravelFov(gvFlightLogLerp(startFov,40,p));
                    }else if(elapsed<phase3StartSeconds*1000){
                        setTravelFov(40);
                    }
                    // Switch on the live FOV reaching 42°; first trip only.
                    const liveProjectionFov=gvSkyReadFov();
                    if(switchToSphericalAtApex&&!projectionSwitchedAtStageOneEnd&&Number.isFinite(liveProjectionFov)&&liveProjectionFov<=42.05){
                        projectionSwitchedAtStageOneEnd=true;
                        setTravelFov(42,true);
                        hamburger?.selectProjection?.('SPHERICAL');
                        setTravelFov(42,true);
                        console.info('GV FIRST-TRIP PROJECTION AUTO-SWITCH MOL→SIN AT LIVE 42° FOV',{fov:Number(liveProjectionFov.toFixed(3))});
                    }
                    // Translation and rotation begin 2s before the 40° zoom stage ends.
                    if(elapsed>=phase2StartSeconds*1000&&elapsed<=(phase2StartSeconds+phase2Seconds)*1000){
                        gvReticleComputationAllowed=true;
                        const movementElapsed=Math.max(0,elapsed-phase2StartSeconds*1000);
                        const u=gvFlightNavigationSmootherstep(movementElapsed/(phase2Seconds*1000));
                        const pos=gvFlightGreatCirclePosition(ra0,dec0,ra1,dec1,u);
                        const rotation=startRotation+rotationDelta*u;
                        if(movementElapsed>0)gvSetEarthPointerPosition(pos[0],pos[1],true);
                        aladin.gotoRaDec(pos[0],pos[1]);
                        updateTravelCoordinate(pos[0],pos[1],now);
                        /* BLD 0220: destination constellation remains fixed during travel. */;
                        aladin.setRotation(rotation);
                    }
                    if(elapsed>=(phase2StartSeconds+phase2Seconds)*1000&&!movementCompleted){
                        movementCompleted=true;
                        gvReticleComputationAllowed=false;
                        aladin.gotoRaDec(ra1,dec1);
                        updateTravelCoordinate(ra1,dec1,now,true);
                        gvSetEarthPointerPosition(ra1,dec1,true);
                        aladin.setRotation(targetRotation);
                    }
                    // STAGE 2: begin final zoom 2s before movement/rotation completes.
                    if(elapsed>=phase3StartSeconds*1000){
                        if(!zoomInStarted){
                            zoomInStarted=true;
                            try{onZoomInStart?.()}catch(error){console.error('GV 130H FIRST-TRIP ZOOM-IN CALLBACK FAILED',error)}
                        }
                        const zoomElapsed=Math.min(phase3Seconds*1000,elapsed-phase3StartSeconds*1000);
                        const p=gvFlightNavigationSmootherstep(zoomElapsed/(phase3Seconds*1000));
                        const fov=gvFlightLogLerp(40,finalFov,p);
                        setTravelFov(fov);
                    }
                    lastSample=sample;
                }
                if(elapsed<totalSeconds*1000){requestAnimationFrame(frame);return}
                firstTripAnimationStopped=true;clearTimeout(guardTimer);
                gvReticleComputationAllowed=false;
                try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}
                window.GV_NAV_BACKGROUND_SUSPENDED=false;
                gvNavigationTravelActive=false;gvConstellationPollingSuspended=false;
                resolve();
            }catch(error){
                firstTripAnimationStopped=true;clearTimeout(guardTimer);
                gvReticleComputationAllowed=true;
                gvNavigationTravelActive=false;gvConstellationPollingSuspended=false;
                gvSetTravelConstellationGlow(constellationName,ra1,dec1,false);
                try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}
                window.GV_NAV_BACKGROUND_SUSPENDED=false;
                reject(error);
            }};requestAnimationFrame(frame);
        });
        setTravelFov(finalFov,true);
        gvNavigationTravelActive=false;gvConstellationPollingSuspended=false;gvSetTravelConstellationGlow(ra1,dec1,false);gvSyncConstellationCenterLabel(true);
        window.GV_NAV_BACKGROUND_SUSPENDED=false;
        gvReticleComputationAllowed=true;gvResyncEarthPointerFromAladin();updateDirectionalReticle();gvUpdateEarthBearingPointer();
        try{onArrival?.()}catch(error){console.error('GV 130H ARRIVAL CALLBACK FAILED',error)}
        return prepared;
    }
    const durationSeconds=25,duration=durationSeconds*1000,started=performance.now(),zoomInThreshold=.52,zoomOutCompleteThreshold=.48,tMinusEightThreshold=Math.max(0,1-8/durationSeconds);let lastSample=-1,destinationCenterApplied=false,birdseyeSettled=false,zoomInStarted=false,zoomOutCompleted=false,projectionSwitchedAtApex=false,tMinusEightStarted=false,hipsThrottleRestored=false;let phaseTwoCompleted=false;
    gvReticleComputationAllowed=false;
    await new Promise((resolve,reject)=>{
        const frame=now=>{try{if(!isCurrent())throw new Error('GV RANDOM NAVIGATION SUPERSEDED');
            const elapsedMs=now-started,t=Math.min(1,elapsedMs/duration),sample=Math.floor(elapsedMs/20);travelPresentation.update(t);
            if(!phaseTwoCompleted&&t>=.716){phaseTwoCompleted=true;gvRenderTravelConstellationLabel(constellationName);gvConstellationCenterLabel.style.visibility='visible';gvConstellationCenterLabel.setAttribute('aria-hidden','false');gvConstellationPromise?.then(layer=>layer.setCenterConstellation(constellationName||null)).catch(error=>console.warn('GV DESTINATION CONSTELLATION HIGHLIGHT FAILED',error));}
            // BUILD 0028: only FOV changes during 0–30% and 70–100%.
            // Suspend application polling in both phases; the FOV readout stays live.
            window.GV_NAV_BACKGROUND_SUSPENDED=true; // Preserve the verified zero-stutter rule: app polling stays paused through arrival.
            if(!hipsThrottleRestored&&elapsedMs>=duration-6000){hipsThrottleRestored=true;try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}}
            if(!tMinusEightStarted&&t>=tMinusEightThreshold){tMinusEightStarted=true;try{console.info('GV T-MINUS-EIGHT WORK WINDOW OPEN',{remainingSeconds:8,firstHomeTrip:false});onTMinusEight?.()}catch(error){console.error('GV T-MINUS-EIGHT CALLBACK FAILED',error)}}

            if(t>=zoomOutCompleteThreshold&&!zoomOutCompleted){
                zoomOutCompleted=true;
                try{onZoomOutComplete?.()}catch(error){console.error('GV 130H ZOOM-OUT COMPLETE CALLBACK FAILED',error)}
            }
            if(switchToSphericalAtApex&&!projectionSwitchedAtApex&&t>=zoomInThreshold){projectionSwitchedAtApex=true;try{setTravelFov(40,true);hamburger?.selectProjection?.('SPHERICAL');console.info('GV PROJECTION AUTO-SWITCH MOL→SIN AT 40° APEX')}catch(error){console.error('GV SPHERICAL APEX SWITCH FAILED',error)}}
            if(!zoomInStarted&&t>=zoomInThreshold){
                zoomInStarted=true;
                try{
                    console.info('GV HD HANDOFF REQUESTED — ZOOM-IN START');
                    onZoomInStart?.();
                }catch(error){console.error('GV 130H ZOOM-IN CALLBACK FAILED',error)}
            }
            if(t<1&&sample!==lastSample){
                const state=gvFlightStateAt(t*durationSeconds,{firstHomeTrip:false,startFov,finalFov,maxFov:40,startRotation,targetRotation});
                if(t<.284){
                    // BUILD 0175: Phase 1 (0–28.4%): FOV only; extend overlap with translation by 1s.
                    setTravelFov(state.fov);
                    lastSample=sample;
                }else if(t>=.716){
                    // BLD 0391: pointer calculations are allowed for the bird's-eye rotation settle only.
                    if(!birdseyeSettled){
                        gvReticleComputationAllowed=true;
                        gvSetEarthPointerPosition(ra1,dec1,true);
                        aladin.gotoRaDec(ra1,dec1);
                        updateTravelCoordinate(ra1,dec1,now,true);
                        aladin.setRotation(targetRotation);
                        destinationCenterApplied=true;
                        birdseyeSettled=true;
                        gvReticleComputationAllowed=false;
                    }
                    setTravelFov(state.fov);
                    lastSample=sample;
                }else{
                    // BLD 0391: pointer calculations run only during translation/rotation.
                    gvReticleComputationAllowed=true;
                    // BUILD 0175: Phase 2 (28.4–71.6%): translation/rotation with 1s more overlap against both zoom stages.
                    if(t<=zoomInThreshold&&state.fov>=GV_HD_RETIRE_FOV&&!gvHdTravelRetired){gvHdTravelRetired=true;applyDirectHdOpacity();console.info('GV HD RETIRED — 50° FOV THRESHOLD',{fov:Number(state.fov.toFixed(2))});}
                    setTravelFov(state.fov);
                    if(state.translation>0&&state.translation<1){const pos=gvFlightGreatCirclePosition(ra0,dec0,ra1,dec1,state.translation);gvSetEarthPointerPosition(pos[0],pos[1],true);aladin.gotoRaDec(pos[0],pos[1]);updateTravelCoordinate(pos[0],pos[1],now);/* BLD 0220: destination constellation remains fixed during travel. */}
                    else if(state.translation>=1&&!destinationCenterApplied){gvSetEarthPointerPosition(ra1,dec1,true);aladin.gotoRaDec(ra1,dec1);updateTravelCoordinate(ra1,dec1,now,true);/* BLD 0220: no in-flight constellation re-identification. */;destinationCenterApplied=true}
                    if(Math.abs(state.rotation-startRotation)>0.0001)aladin.setRotation(state.rotation);
                    lastSample=sample;
                }
            }
            if(t<1){requestAnimationFrame(frame);return}
            if(!destinationCenterApplied){gvSetEarthPointerPosition(ra1,dec1,true);aladin.gotoRaDec(ra1,dec1);updateTravelCoordinate(ra1,dec1,now,true)}
            setTravelFov(finalFov,true);if(!birdseyeSettled)aladin.setRotation(targetRotation);gvHdTravelRetired=false;applyDirectHdOpacity();gvNavigationTravelActive=false;gvConstellationPollingSuspended=false;gvSyncConstellationCenterLabel(true);window.GV_NAV_BACKGROUND_SUSPENDED=false;gvReticleComputationAllowed=true;gvResyncEarthPointerFromAladin();updateDirectionalReticle();gvUpdateEarthBearingPointer();try{onArrival?.()}catch(error){console.error('GV 130H ARRIVAL CALLBACK FAILED',error)}console.info('GV HD CROSSFADE RESTORED AT ARRIVAL');try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}window.GV_NAV_BACKGROUND_SUSPENDED=false;resolve(prepared);
        }catch(error){gvReticleComputationAllowed=true;gvNavigationTravelActive=false;gvConstellationPollingSuspended=false;gvSetTravelConstellationGlow(ra1,dec1,false);try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}window.GV_NAV_BACKGROUND_SUSPENDED=false;reject(error)}};requestAnimationFrame(frame);
    });
    return prepared;
}


// ============================================================================
// SECTION 034 — AUTHORITATIVE ACTIVE ROUTE ACCESS
// ECO: GV200-001
// ============================================================================
const activeRoute=navigationRuntime.active?.route;
if(!Array.isArray(activeRoute))throw new Error('NAVIGATION ACTIVE ROUTE MISSING');
if(activeRoute.length!==100)throw new Error(`NAVIGATION ACTIVE ROUTE LENGTH INVALID: ${activeRoute.length}`);


// ============================================================================
// SECTION 035 — DESTINATION VALIDATION
// ECO: GV200-001
// ============================================================================
const GV_PRESENTATION_PROVIDER_BY_CATALOG=Object.freeze({hubble:'HUBBLE',jwst:'JWST',eso:'ESO',chandra:'CHANDRA',spitzer:'SPITZER',noirlab:'NOIRLAB'});
const GV_PRESENTATION_ROOT='https://raw.githubusercontent.com/gear66me-ui/Galaxy_Viewer/release/';
let gvPresentationMasterPromise=null;
const gvPresentationCatalogPromises=new Map();
const gvPresentationCatalogs=new Map();
async function gvLoadPresentationCatalog(key){
    const catalogKey=String(key||'').trim().toLowerCase();
    if(!catalogKey)return null;
    if(gvPresentationCatalogs.has(catalogKey))return gvPresentationCatalogs.get(catalogKey);
    if(gvPresentationCatalogPromises.has(catalogKey))return gvPresentationCatalogPromises.get(catalogKey);
    const promise=(async()=>{
        if(!gvPresentationMasterPromise){
            gvPresentationMasterPromise=fetch(fresh(GV_MASTER_CATALOG_URL),{cache:'force-cache'})
                .then(response=>{if(!response.ok)throw new Error('GV PRESENTATION MASTER CATALOG HTTP '+response.status);return response.json()});
        }
        const master=await gvPresentationMasterPromise;
        const relative=String(master?.catalogs?.[catalogKey]||'').trim();
        if(!relative)throw new Error('GV PRESENTATION SOURCE CATALOG MISSING: '+catalogKey);
        const response=await fetch(fresh(GV_PRESENTATION_ROOT+relative),{cache:'force-cache'});
        if(!response.ok)throw new Error('GV PRESENTATION SOURCE CATALOG HTTP '+response.status+': '+catalogKey);
        const payload=await response.json();
        const entries=Array.isArray(payload)?payload:(Array.isArray(payload?.entries)?payload.entries:[]);
        if(!entries.length)throw new Error('GV PRESENTATION SOURCE CATALOG EMPTY: '+catalogKey);
        const byId=new Map(),byUrl=new Map(),byDesignation=new Map();
        entries.forEach((entry,index)=>{
            const id=String(entry?.archiveId||entry?.id||'').trim().toLowerCase();
            const urls=[entry?.selectedImageUrl,entry?.imageUrl,entry?.hdUrl,entry?.sourceUrl].map(v=>String(v||'').trim().toLowerCase()).filter(Boolean);
            const names=[entry?.designation,entry?.name,entry?.displayName,entry?.title].map(v=>String(v||'').trim().toLowerCase()).filter(Boolean);
            if(id)byId.set(id,{entry,index});
            for(const url of urls)byUrl.set(url,{entry,index});
            for(const name of names){if(!byDesignation.has(name))byDesignation.set(name,{entry,index});else byDesignation.set(name,null)}
        });
        const catalog=Object.freeze({entries,byId,byUrl,byDesignation});
        gvPresentationCatalogs.set(catalogKey,catalog);
        return catalog;
    })().catch(error=>{
        gvPresentationCatalogPromises.delete(catalogKey);
        throw error;
    });
    gvPresentationCatalogPromises.set(catalogKey,promise);
    return promise;
}
async function gvPresentationDestination(destination){
    const rawCatalogKey=String(destination?.catalogKey||'').trim().toLowerCase();
    const providerKey=String(destination?.providerKey||destination?.provider||'').trim().toLowerCase();
    const key=GV_PRESENTATION_PROVIDER_BY_CATALOG[rawCatalogKey]?rawCatalogKey:(GV_PRESENTATION_PROVIDER_BY_CATALOG[providerKey]?providerKey:'');
    const provider=GV_PRESENTATION_PROVIDER_BY_CATALOG[key];
    const enriched=provider&&String(destination?.provider||'').trim().toUpperCase()!==provider
        ? Object.freeze({...destination,provider})
        : destination;
    const validNumber=value=>value!==null&&value!==undefined&&value!==''&&Number.isFinite(Number(value));
    const formatDistanceMly=value=>{const v=Number(value);if(!Number.isFinite(v)||v<=0)return '';if(v>=1000)return (v/1000).toFixed(2)+' billion light-years';if(v>=1)return v.toFixed(2)+' million light-years';return (v*1000).toFixed(2)+' thousand light-years'};
    let runtimeDistanceMly=null,runtimeRedshift=null;
    // Provider catalogs may supply descriptive metadata only. Runtime catalog 0004 owns distanceMly and its derived redshift.
    // If runtime identity/distance/redshift is missing, leave those fields blank; never fall back to provider/route values.
    const blankCatalogMetadata=()=>Object.freeze({
        ...enriched,
        designation:String(enriched?.designation||enriched?.name||enriched?.displayName||enriched?.title||'').trim(),
        displayName:String(enriched?.displayName||enriched?.commonName||enriched?.pseudonym||enriched?.name||enriched?.designation||'').trim(),
        name:String(enriched?.name||enriched?.commonName||enriched?.pseudonym||enriched?.designation||enriched?.displayName||'').trim(),
        commonName:String(enriched?.commonName||enriched?.pseudonym||enriched?.name||enriched?.designation||'').trim(),
        pseudonym:String(enriched?.pseudonym||enriched?.commonName||enriched?.name||enriched?.designation||'').trim(),
        constellation:String(enriched?.constellation||'').trim(),
        distanceMly:runtimeDistanceMly,
        redshift:runtimeRedshift,
        distance:runtimeDistanceMly===null?'':formatDistanceMly(runtimeDistanceMly),
        sizeKly:Array.isArray(enriched?.sizeKly)?enriched.sizeKly:Object.freeze([]),
        physicalSizeLy:enriched?.physicalSizeLy??null,
        ageYears:enriched?.ageYears??null,
        age:enriched?.age??'',
        imageType:String(enriched?.imageType||'').trim(),
        title:String(enriched?.title||enriched?.designation||enriched?.name||'').trim(),
        description:String(enriched?.description||'').trim()
    });
    try{
        const runtimeDistanceRecord=await gvRuntimeAvmRecord(destination);
        if(!validNumber(runtimeDistanceRecord?.distanceMly)||Number(runtimeDistanceRecord.distanceMly)<=0)throw new Error('GV AVM RUNTIME DISTANCE MISSING: '+String(destination?.archiveId||destination?.id||destination?.name||''));
        if(!validNumber(runtimeDistanceRecord?.redshift))throw new Error('GV AVM RUNTIME REDSHIFT MISSING: '+String(destination?.archiveId||destination?.id||destination?.name||''));
        runtimeDistanceMly=Number(runtimeDistanceRecord.distanceMly);
        runtimeRedshift=Number(runtimeDistanceRecord.redshift);
        if(!key)throw new Error('PROVIDER CATALOG KEY MISSING');
        const catalog=await gvLoadPresentationCatalog(key);
        const id=String(destination?.archiveId||destination?.id||destination?.providerId||'').trim().toLowerCase();
        const url=String(destination?.imageUrl||destination?.selectedImageUrl||destination?.hdUrl||'').trim().toLowerCase();
        const designation=String(destination?.designation||destination?.name||destination?.displayName||destination?.title||'').trim().toLowerCase();
        const match=(id&&catalog?.byId.get(id))||(url&&catalog?.byUrl.get(url))||(designation&&catalog?.byDesignation.get(designation));
        const source=match?.entry;
        if(!source){
            console.warn('GV PRESENTATION CATALOG IDENTITY MATCH MISSING; SCIENCE METADATA CLEARED',{
                catalogKey:key,archiveId:id,imageUrl:url,catalogIndex:destination?.catalogIndex
            });
            return blankCatalogMetadata();
        }
        const science=source?.science||{};
        // Distance always comes from the single top-level distanceMly field in runtime catalog 0004.
        // Canonical emission age for every galaxy: cosmic age of the Universe at the observed redshift.
        // One equation for all records; distance and provider-specific age fields are not inputs.        // Flat Lambda-CDM parameters: H0=67.6 km/s/Mpc, Omega_m=0.315, Omega_Lambda=0.685.
        // Catalog redshifts may be model-derived from distance; the resulting age is then an estimate.
        const emissionAgeGyrFromRedshift=z=>{
            const redshift=Number(z);
            if(!Number.isFinite(redshift)||redshift<0)return null;
            const H0=67.6;
            const omegaM=0.315;
            const omegaLambda=0.685;
            const mpcKm=3.0856775814913673e19;
            const secondsPerGyr=365.25*24*60*60*1e9;
            const hubblePerSecond=H0/mpcKm;
            const argument=Math.sqrt(omegaLambda/omegaM)/Math.pow(1+redshift,1.5);
            const asinh=Math.log(argument+Math.sqrt(argument*argument+1));
            const ageSeconds=(2/(3*hubblePerSecond*Math.sqrt(omegaLambda)))*asinh;
            const ageGyr=ageSeconds/secondsPerGyr;
            return Number.isFinite(ageGyr)&&ageGyr>0?ageGyr:null;
        };
        const canonicalCosmicAgeGyr=emissionAgeGyrFromRedshift(runtimeRedshift);
        const canonicalCosmicAgeYears=canonicalCosmicAgeGyr===null?null:canonicalCosmicAgeGyr*1e9;
        const formatCosmicAgeGyr=value=>value===null?'UNAVAILABLE':('EST. '+value.toFixed(2)+' GYR');
        const sizeKly=Array.isArray(science?.sizeKly)
            ?science.sizeKly.filter(validNumber).map(Number)
            :(Array.isArray(source?.sizeKly)?source.sizeKly.filter(validNumber).map(Number):[]);
        const physicalSizeLy=validNumber(source?.physicalSizeLy)
            ?Number(source.physicalSizeLy)
            :(sizeKly.length?Math.max(...sizeKly)*1000:null);
        return Object.freeze({
            ...enriched,
            sourceUrl:source?.sourceUrl||'',
            archiveId:source?.archiveId||source?.id||'',
            designation:source?.designation||source?.name||'',
            displayName:source?.displayName||source?.commonName||source?.name||'',
            name:source?.name||source?.displayName||'',
            commonName:source?.displayName||source?.commonName||source?.name||'',
            pseudonym:source?.pseudonym||source?.commonName||source?.displayName||source?.name||'',
            // A matched provider row can omit constellation metadata even when the selected route record has it.
            // Keep the selected destination's value in that case; all three cards share this hydrated object.
            constellation:String(source?.constellation||enriched?.constellation||'').trim(),
            distanceMly:runtimeDistanceMly,
            redshift:runtimeRedshift,
            distance:formatDistanceMly(runtimeDistanceMly),
            sizeKly:Object.freeze(sizeKly),
            physicalSizeLy,
            ageYears:canonicalCosmicAgeYears,
            age:formatCosmicAgeGyr(canonicalCosmicAgeGyr),
            imageType:source?.imageType||'',
            title:source?.title||'',
            description:source?.description||''
        });
    }catch(error){
        console.warn('GV PRESENTATION METADATA HYDRATION FAILED; SCIENCE METADATA CLEARED',key,error);
        return blankCatalogMetadata();
    }
}

function validateDestination(destination){
    if(!destination)throw new Error('DESTINATION MISSING');
    const ra=Number(destination.ra);
    const dec=Number(destination.dec);
    const fov=Number(destination.fovDegrees);
    const rotation=destination.aladinRotation;
    if(!Number.isFinite(ra))throw new Error('DESTINATION RA INVALID');
    if(!Number.isFinite(dec))throw new Error('DESTINATION DEC INVALID');
    if(!Number.isFinite(fov)||fov<=0)throw new Error('DESTINATION FOV INVALID');
    if(!Number.isFinite(rotation))throw new Error('DESTINATION ROTATION INVALID');
    return Object.freeze({destination,ra,dec,fov,rotation});
}


function gvCancelProviderAll(){
    try{
        if(window.GVNative&&typeof window.GVNative.cancelProviderAll==='function'){
            window.GVNative.cancelProviderAll();
            console.info('GV PROVIDER WORK FULLY CANCELLED BEFORE SKY NAVIGATION');
        }else if(window.GVNative&&typeof window.GVNative.cancelProvider==='function'){
            window.GVNative.cancelProvider();
            console.info('GV PROVIDER WORK CANCELLED THROUGH LEGACY BRIDGE BEFORE SKY NAVIGATION');
        }
    }catch(error){console.warn('GV PROVIDER FULL CANCEL SKIPPED',error)}
}
const GV_PROVIDER_PORTAL_WINDOW=2;
const gvProviderPortalOrigins=[];
function gvReleaseProviderPortalOrigin(origin){
    const value=String(origin||'').trim();
    if(!value)return;
    for(const rel of ['dns-prefetch','preconnect']){
        document.querySelectorAll('link[data-gv-provider-warm="'+rel+'"]').forEach(link=>{
            try{if(String(link.href||'').replace(/\/$/,'')===value)link.remove()}catch(_){}
        });
    }
}
function gvTrackProviderPortal(origin){
    const value=String(origin||'').trim().replace(/\/$/,'');
    if(!value)return;
    const existing=gvProviderPortalOrigins.indexOf(value);
    if(existing>=0)gvProviderPortalOrigins.splice(existing,1);
    gvProviderPortalOrigins.push(value);
    while(gvProviderPortalOrigins.length>GV_PROVIDER_PORTAL_WINDOW){
        const stale=gvProviderPortalOrigins.shift();
        gvReleaseProviderPortalOrigin(stale);
        try{
            if(window.GVNative&&typeof window.GVNative.releaseProviderPortal==='function'){
                window.GVNative.releaseProviderPortal(stale);
            }
        }catch(_){}
    }
}
function gvPrewarmProviderWebsite(destination){
    const url=String(destination?.sourceUrl||'').trim();
    if(!url.startsWith('https://'))return;
    try{
        const origin=new URL(url).origin;
        gvTrackProviderPortal(origin);
        // RESTORED in Build 0094: preserve the existing APK's provider prewarming.
        // This is essential to fast provider handoff; no native cache-clearing is claimed.
        if(window.GVNative&&typeof window.GVNative.prewarm==='function'){
            window.GVNative.prewarm(url);
            console.info('GV PROVIDER NATIVE PRERENDER REQUESTED',url);
        }
        for(const rel of ['dns-prefetch','preconnect']){
            const selector='link[data-gv-provider-warm="'+rel+'"][href="'+CSS.escape(origin)+'"]';
            if(!document.querySelector(selector)){
                const link=document.createElement('link');
                link.rel=rel;link.href=origin;link.dataset.gvProviderWarm=rel;
                if(rel==='preconnect')link.crossOrigin='anonymous';
                document.head.appendChild(link);
            }
        }
    }catch(error){console.warn('GV PROVIDER PREWARM SKIPPED',error)}
}

let gvFirstDestinationPreload=null;
let gvNextTripPrewarm=null;
let gvNextTripPrewarmGeneration=0;
/* Memory diagnostics start after resource registries are initialized below. */
function gvDisposeNextTripPrewarm(warm,reason='invalidated'){
    if(!warm)return;
    console.info('GV NEXT DESTINATION PREWARM INVALIDATED',{reason,name:warm.destination?.name||warm.destination?.designation||''});
    const prepared=warm.preparedValue;
    if(prepared?.imageObjectUrl&&prepared.imageObjectUrl!==directHdObjectUrl)gvReleaseHdObjectUrl(prepared.imageObjectUrl);
    if(prepared?.cleanImageObjectUrl&&prepared.cleanImageObjectUrl!==directHdPresentationObjectUrl){gvReleaseCleanImageObjectUrl(prepared.cleanImageObjectUrl)}
}
function gvInvalidateNextTripPrewarm(reason='navigation mode changed'){
    const old=gvNextTripPrewarm;gvNextTripPrewarm=null;gvNextTripPrewarmGeneration++;
    try{old?.controller?.abort()}catch(_){}
    gvDisposeNextTripPrewarm(old,reason);
}
function gvStartNextTripPrewarm(){
    if(gvSurveyMode||navigationInFlight||gvNavigationTravelActive||gvNextTripPrewarm)return;
    const generation=++gvNextTripPrewarmGeneration;
    const controller=new AbortController();
    let resolveDestinationReady,rejectDestinationReady;const warm={destination:null,destinationReady:new Promise((resolve,reject)=>{resolveDestinationReady=resolve;rejectDestinationReady=reject}),presentationPromise:null,presentationReady:false,recordPromise:null,prepared:null,preparedValue:null,generation,controller};gvNextTripPrewarm=warm;
    console.info('GV NEXT DESTINATION PREWARM START');
    warm.prepared=(async()=>{
        try{
            const selected=await navigationRuntime.nextDestination();
            if(generation!==gvNextTripPrewarmGeneration||gvNextTripPrewarm!==warm)throw new Error('PREWARM INVALIDATED AFTER DESTINATION SELECTION');
            warm.destination=selected;resolveDestinationReady(selected);
            warm.presentationPromise=gvPresentationDestination(selected);
            const presentation=await warm.presentationPromise;
            if(generation!==gvNextTripPrewarmGeneration||gvNextTripPrewarm!==warm)throw new Error('PREWARM INVALIDATED BEFORE METADATA READY');
            warm.destination=presentation;warm.presentationReady=true;
            gvPreloadConstellationArtwork(presentation?.constellation);
            console.info('GV NEXT DESTINATION METADATA READY',{name:presentation?.name||presentation?.designation||'',constellation:presentation?.constellation||''});
            warm.recordPromise=gvRuntimeAvmRecord(presentation);
            const record=await warm.recordPromise;
            if(generation!==gvNextTripPrewarmGeneration||gvNextTripPrewarm!==warm)throw new Error('PREWARM INVALIDATED BEFORE IMAGE PREPARATION');
            const prepared=await gvPrepareDirectHd(presentation,Promise.resolve(record),controller.signal);
            if(generation!==gvNextTripPrewarmGeneration||gvNextTripPrewarm!==warm){
                if(prepared.imageObjectUrl)gvReleaseHdObjectUrl(prepared.imageObjectUrl);
                if(prepared.cleanImageObjectUrl)gvReleaseCleanImageObjectUrl(prepared.cleanImageObjectUrl)
                throw new Error('PREWARM INVALIDATED AFTER IMAGE PREPARATION');
            }
            warm.preparedValue=prepared;
            console.info('GV NEXT DESTINATION IMAGE READY',{name:presentation?.name||presentation?.designation||'',resources:gvHdResourceSnapshot()});
            return prepared;
        }catch(error){
            if(!warm.destination)rejectDestinationReady(error);
            if(gvNextTripPrewarm===warm)console.warn('GV NEXT DESTINATION PREWARM FAILED; SAFE FALLBACK ENABLED',String(error?.message||error));
            throw error;
        }
    })();
    warm.prepared.catch(()=>{});
}
function gvStartFirstDestinationPreload(){
    if(gvFirstDestinationPreload)return gvFirstDestinationPreload;
    const destination=activeRoute[0];
    if(!destination)return Promise.reject(new Error('GV FIRST DESTINATION MISSING'));
    const started=performance.now();
    gvPreloadConstellationArtwork(destination?.constellation);
    // BUILD 0030: prepare the first HD image without warming its provider website.
    // Provider prewarming is strictly post-arrival.
    gvFirstDestinationPreload=gvPrepareDirectHd(destination).then(prepared=>{
        console.info('GV FIRST DESTINATION PREPARED',{ms:Math.round(performance.now()-started),name:destination?.name||destination?.objectName||'',resources:gvHdResourceSnapshot()});
        return {destination,prepared};
    }).catch(error=>{gvFirstDestinationPreload=null;throw error});
    return gvFirstDestinationPreload;
}
// IMPORTANT: start only after the AVM/HD preparation functions and their let/const dependencies are initialized.

// ============================================================================
// SECTION 036 — DESTINATION → ALADIN HANDOFF
// ECO: GV200-001
// ============================================================================
// Keep image objects alive while their constellation artwork warms in parallel.
const gvConstellationArtworkPrewarm=new Map();
gvStartMemoryDiagnostics();
const GV_CONSTELLATION_ARTWORK_CACHE_LIMIT=12;
function gvReleaseConstellationArtwork(url){
    const image=gvConstellationArtworkPrewarm.get(url);if(!image)return;
    try{image.onload=null;image.onerror=null;image.removeAttribute?.('src')}catch(_){}
    gvConstellationArtworkPrewarm.delete(url);
}
function gvTrimConstellationArtworkCache(){
    while(gvConstellationArtworkPrewarm.size>GV_CONSTELLATION_ARTWORK_CACHE_LIMIT){
        const stale=gvConstellationArtworkPrewarm.keys().next().value;
        if(stale===undefined)break;
        gvReleaseConstellationArtwork(stale);
    }
}
function gvPreloadConstellationArtwork(name){
    const constellationName=String(name||'').trim();
    const urls=window.GVProviderArtwork?.constellationSources?.(constellationName)||[];
    if(!urls.length){console.warn('GV CONSTELLATION ARTWORK NAME MISSING',{name:constellationName});return null}
    // Reuse any already-loaded source, including a fallback that previously won.
    for(const url of urls){
        const cached=gvConstellationArtworkPrewarm.get(url);
        if(cached?.complete&&cached.naturalWidth>0){
            console.info('GV CONSTELLATION ART CACHE HIT',{name:constellationName,url});
            return cached;
        }
    }
    const attempt=index=>{
        if(index>=urls.length){
            console.error('GV CONSTELLATION ART ALL SOURCES FAILED',{name:constellationName,sources:urls});
            return null;
        }
        const url=urls[index];
        const existing=gvConstellationArtworkPrewarm.get(url);
        if(existing){
            if(existing.complete&&existing.naturalWidth>0)return existing;
            // An in-flight request is already being warmed; do not duplicate it.
            if(!existing.complete)return existing;
        }
        const image=new Image();image.decoding='async';
        gvConstellationArtworkPrewarm.set(url,image);gvTrimConstellationArtworkCache();
        image.onload=()=>{
            if(gvConstellationArtworkPrewarm.get(url)!==image)return;
            console.info('GV CONSTELLATION ART PRELOADED',{name:constellationName,url});
        };
        image.onerror=()=>{
            if(gvConstellationArtworkPrewarm.get(url)!==image)return;
            console.warn('GV CONSTELLATION ART SOURCE FAILED; TRYING FALLBACK',{name:constellationName,url,next:index+1,total:urls.length});
            gvReleaseConstellationArtwork(url);
            attempt(index+1);
        };
        image.src=url;
        if(image.complete&&image.naturalWidth>0)image.onload?.();
        return image;
    };
    return attempt(0);
}
const gvFirstDestinationPreloadKick=gvStartFirstDestinationPreload().catch(error=>{console.error('GV FIRST DESTINATION PRELOAD FAILED',error);throw error});

// ROLL 0025 — release transient renderer resources when Android backgrounds the viewer.
// This does not pretend to clear Android's private HTTP cache. It releases live resources
// owned by this page, including the HD GPU layer, staged/prewarmed blobs and provider prewarm.
let gvBackgroundReleaseInProgress=false;
function gvReleaseTransientResourcesForBackground(reason='page-hidden'){
    if(gvBackgroundReleaseInProgress)return;
    gvBackgroundReleaseInProgress=true;
    const before={hdLayer:!!directHdOverlay,staged:!!directHdStaged,hdObjectUrls:gvHdObjectUrls.length,cleanObjectUrls:gvCleanImageObjectUrls.length,artwork:gvConstellationArtworkPrewarm.size,providerOrigins:gvProviderPortalOrigins.length,prewarm:!!gvNextTripPrewarm};
    try{
        try{gvInvalidateNextTripPrewarm('viewer backgrounded: '+reason)}catch(error){console.warn('GV ROLL 0025 PREWARM RELEASE FAILED',error)}
        if(directHdStaged){
            const staged=directHdStaged;directHdStaged=null;
            try{if(staged.layerName)aladin.removeImageLayer?.(staged.layerName)}catch(_){}
            if(staged.objectUrl&&staged.objectUrl!==directHdObjectUrl)try{gvReleaseHdObjectUrl(staged.objectUrl)}catch(_){}
        }
        // Detach the current HD layer from Aladin's GPU texture pool while preserving its
        // Blob URL/WCS so the existing gvRestoreDirectHd() path can reattach it on return.
        if(directHdOverlay){
            try{aladin.removeImageLayer?.(directHdLayerName)}catch(error){console.warn('GV ROLL 0025 HD GPU LAYER RELEASE FAILED',error)}
            directHdOverlay=null;
        }
        for(const url of [...gvHdObjectUrls])if(url!==directHdObjectUrl)try{gvReleaseHdObjectUrl(url)}catch(_){}
        for(const url of [...gvCleanImageObjectUrls])if(url!==directHdPresentationObjectUrl)try{gvReleaseCleanImageObjectUrl(url)}catch(_){}
        for(const url of [...gvConstellationArtworkPrewarm.keys()])try{gvReleaseConstellationArtwork(url)}catch(_){}
        for(const origin of [...gvProviderPortalOrigins]){
            try{gvReleaseProviderPortalOrigin(origin)}catch(_){}
            try{if(window.GVNative&&typeof window.GVNative.releaseProviderPortal==='function')window.GVNative.releaseProviderPortal(origin)}catch(_){}
        }
        gvProviderPortalOrigins.splice(0,gvProviderPortalOrigins.length);
    }finally{
        const after={hdLayer:!!directHdOverlay,staged:!!directHdStaged,hdObjectUrls:gvHdObjectUrls.length,cleanObjectUrls:gvCleanImageObjectUrls.length,artwork:gvConstellationArtworkPrewarm.size,providerOrigins:gvProviderPortalOrigins.length,prewarm:!!gvNextTripPrewarm};
        console.info('GV ROLL 0025 BACKGROUND RESOURCE RELEASE',{reason,before,after});
        try{gvMemoryDiagnosticSnapshot('roll-0025-'+reason)}catch(_){}
        gvBackgroundReleaseInProgress=false;
    }
}
function gvRefreshTravelConstellationArtwork(){
    const hud=document.getElementById('gv-travel-hud');
    if(!hud?.classList.contains('gv-visible'))return;
    const artwork=window.GVProviderArtwork;
    const name=String(activeDestination?.constellation||'').trim();
    const constellationHolder=hud.querySelector('#gv-travel-constellation');
    const constellationImage=constellationHolder?.querySelector('img');
    if(name&&constellationHolder&&constellationImage&&artwork?.constellationSources&&artwork?.loadImage){
        constellationHolder.style.display='none';
        constellationImage.removeAttribute('src');
        constellationImage.dataset.gvArtworkRetryActive='1';artwork.loadImage(constellationImage,artwork.constellationSources(name),()=>{constellationImage.dataset.gvArtworkRetryActive='0';constellationHolder.style.display='flex'},()=>{constellationImage.dataset.gvArtworkRetryActive='0';constellationHolder.style.display='none'});
        try{gvPreloadConstellationArtwork(name)}catch(_){}
        console.info('GV FOREGROUND CONSTELLATION ART REFRESH REQUESTED',{name});
    }
    const providerHolder=hud.querySelector('#gv-travel-provider-icon');
    const providerImage=providerHolder?.querySelector('img');
    const provider=String(activeDestination?.provider||'').trim();
    if(provider&&providerHolder&&providerImage&&artwork?.iconSources&&artwork?.loadImage){
        providerHolder.style.display='none';
        providerImage.removeAttribute('src');
        artwork.loadImage(providerImage,artwork.iconSources(provider),()=>{providerHolder.style.display='flex'},()=>{providerHolder.style.display='none'});
    }
}
// Persistent one-second watchdog: recover the travel constellation icon after transient
// network failures, Android WebView resource eviction, or a failed foreground refresh.
function gvRetryMissingTravelConstellationArtwork(){
    if(!gvConstellationsActive||document.visibilityState!=='visible')return;
    const hud=document.getElementById('gv-travel-hud');
    if(!hud?.classList.contains('gv-visible'))return;
    const holder=hud.querySelector('#gv-travel-constellation');
    const image=holder?.querySelector('img');
    const name=String(activeDestination?.constellation||'').trim();
    const artwork=window.GVProviderArtwork;
    if(!name||!holder||!image||!artwork?.constellationSources||!artwork?.loadImage)return;
    if(image.complete&&image.naturalWidth>0){
        image.dataset.gvArtworkRetryActive='0';
        holder.style.display='flex';
        return;
    }
    if(image.dataset.gvArtworkRetryActive==='1')return;
    const src=image.getAttribute('src');
    if(src&&!image.complete)return;
    image.dataset.gvArtworkRetryActive='1';
    console.warn('GV CONSTELLATION ICON WATCHDOG RETRY',{name,src:src||null});
    artwork.loadImage(image,artwork.constellationSources(name),()=>{
        image.dataset.gvArtworkRetryActive='0';
        holder.style.display='flex';
        console.info('GV CONSTELLATION ICON WATCHDOG RECOVERED',{name});
    },()=>{
        image.dataset.gvArtworkRetryActive='0';
        holder.style.display='none';
        console.warn('GV CONSTELLATION ICON WATCHDOG RETRY EXHAUSTED',{name});
    });
}
// Watchdog is started/stopped with the Constellations toggle; no idle polling.
document.addEventListener('visibilitychange',()=>{
    if(document.visibilityState==='hidden'){
        gvReleaseTransientResourcesForBackground('hidden');
    }else{
        setTimeout(()=>{
            try{gvMemoryDiagnosticSnapshot('roll-0025-visible-return')}catch(_){}
            try{gvRefreshTravelConstellationArtwork()}catch(error){console.warn('GV FOREGROUND CONSTELLATION ART REFRESH FAILED',error)}
            try{window.GV_RETRY_MID_TRIP_AVM?.()}catch(error){console.warn('GV MID-TRIP AVM RESUME RETRY FAILED',error)}
        },250);
    }
});
window.addEventListener('pageshow',()=>{if(document.visibilityState==='visible')setTimeout(()=>{try{gvRefreshTravelConstellationArtwork()}catch(_){};try{window.GV_RETRY_MID_TRIP_AVM?.()}catch(_){}},300)});

async function showDestination(destination,{firstTrip=false,preloadedPrepared=null,preloadedPreparedPromise=null,preloadedAvmRecordPromise=null,switchToSphericalAtApex=false,prewarmedPresentationDestination=null,prewarmedPresentationPromise=null,isCurrent=()=>true}={}){
    gvHdTravelRetired=false;
    const v=validateDestination(destination),sourceDestination=activeDestination;
    if(directHdStaged){const stale=directHdStaged;directHdStaged=null;try{aladin.removeImageLayer?.(stale.layerName)}catch(_){}if(stale.objectUrl!==directHdObjectUrl)gvReleaseHdObjectUrl(stale.objectUrl)}
    let recordPromise=preloadedAvmRecordPromise||null,recordRegistrationAttached=false,preparedPromise=null,presentationStarted=false,travelCardStarted=false,resolveRegisteredTravel,rejectRegisteredTravel;
    const registeredTravelPromise=new Promise((resolve,reject)=>{resolveRegisteredTravel=resolve;rejectRegisteredTravel=reject});
    const startRecordLookup=()=>{
        if(!recordPromise)recordPromise=gvRuntimeAvmRecord(v.destination);
        if(!recordRegistrationAttached){
            recordRegistrationAttached=true;
            recordPromise.then(gvRegisteredTravelStateFromRecord).then(resolveRegisteredTravel,rejectRegisteredTravel);
        }
        return recordPromise;
    };
    const ensurePrepared=()=>{
        const record=startRecordLookup();
        if(preparedPromise){
            return preparedPromise.then(prepared=>{
                if(prepared?.imageObjectUrl&&gvHdObjectUrls.includes(prepared.imageObjectUrl))return prepared;
                console.warn('GV PREPARED AVM IMAGE WAS RELEASED; REBUILDING FOR RESUME');
                preparedPromise=null;
                preloadedPrepared=null;
                preloadedPreparedPromise=null;
                if(firstTrip&&gvFirstDestinationPreload)gvFirstDestinationPreload=null;
                return ensurePrepared();
            });
        }
        if(preloadedPrepared)preparedPromise=Promise.resolve(preloadedPrepared);
        else if(preloadedPreparedPromise)preparedPromise=Promise.resolve(preloadedPreparedPromise).catch(error=>{console.warn('GV ROLL 0085 PREWARM IMAGE FALLBACK',String(error?.message||error));return gvPrepareDirectHd(v.destination,record)});
        else preparedPromise=(firstTrip&&gvFirstDestinationPreload)?gvFirstDestinationPreload.then(warm=>warm?.destination===v.destination?warm.prepared:gvPrepareDirectHd(v.destination,record)):gvPrepareDirectHd(v.destination,record);
        return preparedPromise;
    };
    const startTravelCard=()=>{
        if(travelCardStarted)return;
        travelCardStarted=true;
        if(!firstTrip){
            gvHideEarthDistance();
            destinationPresentation.depart();
        }
        travelPresentation.begin(presentationDestination,{source:sourceDestination,firstHomeTrip:firstTrip,durationSeconds:18});
    };
    const startTravelWork=()=>{
        if(presentationStarted)return;
        presentationStarted=true;
        gvStartupMollweideScreen=false;gvHideEarthDistance();gvEarthPointerActive=true;gvUpdateEarthBearingPointer();
        if(firstTrip)destinationPresentation.depart();
        if(directHdPresentationObjectUrl)gvReleaseCleanImageObjectUrl(directHdPresentationObjectUrl)
        destinationPresentation.preview(presentationDestination,{imageUrl:String(directHdUrl(v.destination)).trim()});
        if(firstTrip)startTravelCard();
        // BUILD 0100: catalog-record lookup drives navigation registration; HD preparation stays deferred.
        // Preserve the catalog-record/navigation handshake without preparing HD during translation.
        startRecordLookup();
        // HD image preparation starts at zoom-in, not during the translation phase.
        // Provider prewarming is deferred until after 100% arrival.
    };
    activeDestination=v.destination;
    const presentationBase=prewarmedPresentationDestination||(prewarmedPresentationPromise?await prewarmedPresentationPromise:await gvPresentationDestination(v.destination));
    if(!isCurrent())return v.destination;
    // Warm the selected constellation art while the AVM record and HD image are
    // being prepared, so the travel banner can reveal it from cache at takeoff.
    try{gvPreloadConstellationArtwork(presentationBase?.constellation)}catch(error){console.error('GV CONSTELLATION ART PRELOAD FAILED',error)}
    // ROLL 0021: propagate the image-matched AVM FOV axes to every presentation surface.
    // The exact same AVM runtime record drives HD WCS construction; never collapse Y to X when Y exists.
    const presentationAvmRecord=await startRecordLookup();
    if(!isCurrent())return v.destination;
    const presentationFovX=Number(presentationAvmRecord?.fovXDegrees??presentationAvmRecord?.fovDegrees);
    const presentationFovY=Number(presentationAvmRecord?.fovYDegrees??presentationAvmRecord?.fovDegrees);
    if(!(presentationFovX>0&&presentationFovX<360&&presentationFovY>0&&presentationFovY<360))throw new Error('GV ROLL 0021 AVM FOVX/FOVY INVALID');
    const presentationDistanceMly=Number(presentationAvmRecord?.distanceMly),presentationRedshift=Number(presentationAvmRecord?.redshift);
    if(!(presentationDistanceMly>0)||!Number.isFinite(presentationDistanceMly)||!Number.isFinite(presentationRedshift)||presentationRedshift<0)throw new Error('GV ARRIVAL DISTANCE/REDSHIFT INVALID');
    const presentationDestination=Object.freeze({...presentationBase,ra:Number(presentationAvmRecord.ra),dec:Number(presentationAvmRecord.dec),aladinRotation:Number(presentationAvmRecord.aladinRotation??presentationAvmRecord.spatialRotationDeg),fovDegrees:presentationFovX,distanceMly:presentationDistanceMly,redshift:presentationRedshift,distance:presentationAvmRecord.distance,fovXDegrees:presentationFovX,fovYDegrees:presentationFovY,avmHorizontalFovDegrees:presentationFovX,avmVerticalFovDegrees:presentationFovY});
    // The destination card, HD banner, HD viewport and live distance display share the AVM-authoritative FOV record.
    activeDestination=presentationDestination;
    headsUpDisplay.render();
    // ROLL 0085: camera motion must not wait for the HD image download/decode pipeline.
    // AVM metadata above remains authoritative and is required before takeoff; HD work runs
    // concurrently with travel and is staged at T-minus-eight using the existing safe hook.
    let installed=false,stagedInstallPromise=null;
    const installWhenReady=(prepared,{stage=true}={})=>{
        if(!prepared?.imageObjectUrl)return Promise.reject(new Error('GV PREPARED HD OBJECT URL MISSING'));
        if(activeDestination!==presentationDestination)return Promise.resolve(false);
        if(installed)return Promise.resolve(true);
        if(stagedInstallPromise)return stagedInstallPromise;
        try{
            headsUpDisplay.markWorking?.(presentationDestination);
            const pendingInstall=gvInstallPreparedHd({...prepared,destination:presentationDestination},{stage});
            stagedInstallPromise=pendingInstall.then(ready=>{
                if(ready){
                    installed=true;
                    if(activeDestination===presentationDestination)headsUpDisplay.markReady?.(presentationDestination);
                }else stagedInstallPromise=null;
                return ready;
            },error=>{
                stagedInstallPromise=null;
                if(activeDestination===presentationDestination)headsUpDisplay.markFailed?.(presentationDestination);
                throw error;
            });
            return stagedInstallPromise;
        }catch(error){
            stagedInstallPromise=null;
            gvReleaseHdObjectUrl(prepared.imageObjectUrl);
            console.error('GV DIRECT HD STAGE START FAILED',error);
            return Promise.reject(error);
        }
    };
    // BUILD 0173: retain AVM handoff; restore Build 0171 staggered choreography with zoom-out/in each shortened by 1.5 seconds.
    let arrivalHdPreparationStarted=false,arrivalHdPreparationPromise=null,arrivalHdActivationRequested=false;
    const startArrivalHdPreparation=()=>{
        if(!isCurrent()||activeDestination!==presentationDestination)return Promise.resolve(false);
        if(arrivalHdPreparationPromise)return arrivalHdPreparationPromise;
        if(arrivalHdPreparationStarted&&(directHdStaged?.destination===presentationDestination||directHdDestination===presentationDestination))return Promise.resolve(true);
        // Android may release a not-yet-active staged layer while backgrounding the app.
        arrivalHdPreparationStarted=true;
        console.info('GV AVM PRE-TAKEOFF PREPARATION STARTED',{name:presentationDestination?.name||presentationDestination?.objectName||''});
        arrivalHdPreparationPromise=ensurePrepared()
            .then(prepared=>installWhenReady(prepared,{stage:true}))
            .then(ready=>{
                if(!ready||!isCurrent()||activeDestination!==presentationDestination)return false;
                console.info('GV AVM IMAGE FULLY STAGED BEFORE ZOOM-IN',{name:presentationDestination?.name||presentationDestination?.objectName||'',layer:directHdStaged?.layerName||''});
                if(arrivalHdActivationRequested){const activated=gvActivateStagedHd(presentationDestination);console.info('GV ARRIVAL AVM ACTIVATED AT ZOOM-IN STAGE START',{activated,name:presentationDestination?.name||presentationDestination?.objectName||''});}
                return true;
            })
            .catch(error=>{
                arrivalHdPreparationStarted=false;
                arrivalHdPreparationPromise=null;
                console.error('GV AVM PRE-TAKEOFF PREPARATION FAILED',error);
                return false;
            });
        return arrivalHdPreparationPromise;
    };
    window.GV_RETRY_MID_TRIP_AVM=()=>{if(gvNavigationTravelActive)startArrivalHdPreparation()};
    // ROLL 0085: any existing next-trip HD prewarm continues in the background.
    // For a cold destination, the existing T-minus-eight hook starts preparation;
    // arrival retains its awaited safety net. Neither path delays camera takeoff.
    // AVM image must be decoded and installed as a staged Aladin layer BEFORE
    // camera zoom-in begins. Prepare it before takeoff so every trip (including
    // the first trip) has the complete destination image ready at the zoom-in handoff.
    if(!isCurrent())return v.destination;
    // Start HD staging in the background. Camera takeoff must never wait for image download/decode.
    startArrivalHdPreparation();
    if(!isCurrent()||activeDestination!==presentationDestination)return v.destination;
    // Register presentation artwork before camera motion.
    startTravelCard();
    startTravelWork();    // BUILD 0011: the current galaxy HD remains visible through zoom-out,
    // translation and rotation. At zoom-in start the current HD is retired,
    // then the next galaxy HD is installed and activated.
    if(firstTrip){
        const provisional={imageCenter:[v.ra,v.dec],finalFov:v.fov,rotation:v.rotation};
        console.info('GV ROLL 0085 CAMERA TAKEOFF',{name:presentationDestination?.name||presentationDestination?.objectName||''});
        const travelPromise=gvFly130H(provisional,{firstHomeTrip:true,switchToSphericalAtApex:true,constellationName:presentationDestination?.constellation||presentationBase?.constellation||'',registeredPromise:registeredTravelPromise,isCurrent,onZoomInStart:()=>{arrivalHdActivationRequested=true;const activated=gvActivateStagedHd(presentationDestination);console.info('GV FIRST-TRIP AVM ACTIVATED AT ZOOM-IN START',{activated,name:presentationDestination?.name||''})},onTMinusEight:startArrivalHdPreparation,onArrival:()=>{gvActivateStagedHd(presentationDestination);gvSetDestinationRouteIndicator(presentationDestination,false)}});
        try{await travelPromise}catch(error){
            console.error('GV BUILD 0164 FIRST-TRIP CHOREOGRAPHY FAILED — FORCING ARRIVAL/AVM RECOVERY',error);
            if(isCurrent()&&activeDestination===presentationDestination){
                try{aladin.gotoRaDec(presentationDestination.ra,presentationDestination.dec);coordinate?.update(presentationDestination.ra,presentationDestination.dec);gvSetEarthPointerPosition(presentationDestination.ra,presentationDestination.dec,true);aladin.setRotation(Number(presentationDestination.rotation)||0);if(gvZoomControllerOwner!=='manual')aladin.setFov(Number(presentationDestination.fov)||v.fov)}catch(recoveryError){console.error('GV BUILD 0164 FIRST-TRIP CAMERA RECOVERY FAILED',recoveryError)}
                gvNavigationTravelActive=false;try{window.GVNative?.setHiPSThrottle(false)}catch(error){console.error('GV NATIVE HIPS THROTTLE RESTORE FAILED',error)}window.GV_NAV_BACKGROUND_SUSPENDED=false;
                gvSetTravelConstellationGlow(presentationDestination?.constellation,Number(presentationDestination?.ra),Number(presentationDestination?.dec),false);
                gvSetDestinationRouteIndicator(presentationDestination,false);
                try{gvActivateStagedHd(presentationDestination)}catch(_){}
            }
        }
        if(!isCurrent()||activeDestination!==presentationDestination)return v.destination;
        gvStopRandomNavigationWatchdog();
        // BUILD 0163 recovery: never let a slow AVM/Aladin layer-load promise keep the travel presentation stuck.
        if(stagedInstallPromise){
            await Promise.race([stagedInstallPromise.catch(error=>console.error('GV FIRST-TRIP STAGED LAYER SETTLE FAILED',error)),new Promise(resolve=>setTimeout(()=>{console.warn('GV BUILD 0164 FIRST-TRIP STAGED AVM LOAD STILL PENDING — CONTINUING ARRIVAL');resolve(false)},5000))]);
        }
        if(installed)gvActivateStagedHd(presentationDestination);
        travelPresentation.end();
        window.GV_RETRY_MID_TRIP_AVM=null;
        const arrivedPrepared=await Promise.race([ensurePrepared().catch(error=>{console.error('GV BUILD 0163 ARRIVAL HD PREP FAILED',error);return null}),new Promise(resolve=>setTimeout(()=>{console.warn('GV BUILD 0164 ARRIVAL HD PREP TIMEOUT — USING DIRECT IMAGE URL');resolve(null)},5000))]);
        if(arrivedPrepared){
            directHdPresentationObjectUrl=arrivedPrepared.cleanImageObjectUrl;
            if(!installed)installWhenReady(arrivedPrepared,{stage:true}).then(ready=>{if(ready&&isCurrent())gvActivateStagedHd(presentationDestination)}).catch(error=>console.error('GV BUILD 0163 LATE AVM INSTALL FAILED',error));
        }
        destinationPresentation.arrive(presentationDestination,{imageUrl:String(directHdUrl(v.destination)).trim(),preparedImageUrl:arrivedPrepared?.cleanImageObjectUrl||undefined});
        // Capture the exact live Aladin camera state after the arrival settles. The
        // triple-tap replays this state, ensuring it matches the first-arrival framing.
        requestAnimationFrame(()=>requestAnimationFrame(()=>{
            if(activeDestination!==presentationDestination)return;
            try{
                const center=aladin.getRaDec?.(),fovNow=aladin.getFov?.(),rotationNow=Number(aladin.getRotation?.());
                if(Array.isArray(center)&&Number.isFinite(Number(center[0]))&&Number.isFinite(Number(center[1]))&&Array.isArray(fovNow)&&Number(fovNow[0])>0&&Number.isFinite(rotationNow)){
                    gvActiveArrivalRegistration=Object.freeze({destination:presentationDestination,ra:Number(center[0]),dec:Number(center[1]),fovX:Number(fovNow[0]),fovY:Number(fovNow[1]),rotation:rotationNow,avmRa:Number(presentationAvmRecord.ra),avmDec:Number(presentationAvmRecord.dec),avmRotation:Number(presentationAvmRecord.aladinRotation??presentationAvmRecord.spatialRotationDeg)});
                    console.info('GV EXACT FIRST-ARRIVAL CAMERA REGISTRATION CAPTURED',gvActiveArrivalRegistration);
                }else console.warn('GV FIRST-ARRIVAL CAMERA REGISTRATION CAPTURE INVALID',{center,fovNow,rotationNow});
            }catch(error){console.warn('GV FIRST-ARRIVAL CAMERA REGISTRATION CAPTURE FAILED',error)}
        }));
        // BUILD 0030: let the arrival presentation paint before noncritical work.
        // The identity guard prevents stale post-arrival work if another trip starts.
        requestAnimationFrame(()=>requestAnimationFrame(()=>{
            if(activeDestination!==presentationDestination)return;
            gvEarthDistanceArrivalDestination=presentationDestination;
            gvEarthDistanceRulerReferenceMly=null;
            gvEarthDistanceUserAdjustedView=false;
            gvEarthDistanceLastObservedCenter=null;
            gvEarthDistanceSyncGeneration++;
            gvEarthDistanceSyncPending=false;
            headsUpDisplay.render();
            gvEarthPointerArrivalPresentationReady=true;
            gvShowEarthDistance(presentationDestination,true);
            gvPrewarmProviderWebsite(v.destination);
            gvStartNextTripPrewarm();
        }));
        return v.destination;
    }
    const provisional={imageCenter:[v.ra,v.dec],finalFov:v.fov,rotation:v.rotation};
    console.info('GV ROLL 0085 CAMERA TAKEOFF',{name:presentationDestination?.name||presentationDestination?.objectName||''});
    const retireCurrentHdAtZoomOutComplete=()=>{if(directHdOverlay){try{if(typeof directHdOverlay.setOpacity==='function')directHdOverlay.setOpacity(0);else if(typeof directHdOverlay.setAlpha==='function')directHdOverlay.setAlpha(0);console.info('GV CURRENT AVM IMAGE RETIRED AT ZOOM-OUT COMPLETE',{layer:directHdLayerName})}catch(error){console.warn('GV CURRENT AVM RETIRE FAILED',error)}}startArrivalHdPreparation()};
    const activateArrivalHdAtZoomInStart=()=>{if(!isCurrent()||activeDestination!==presentationDestination)return;arrivalHdActivationRequested=true;if(directHdStaged?.destination===presentationDestination){const activated=gvActivateStagedHd(presentationDestination);console.info('GV ARRIVAL AVM ACTIVATED AT ZOOM-IN STAGE START',{activated,name:presentationDestination?.name||presentationDestination?.objectName||''})}else startArrivalHdPreparation();};
    const travelPromise=gvFly130H(provisional,{firstHomeTrip:false,constellationName:presentationDestination?.constellation||presentationBase?.constellation||'',registeredPromise:registeredTravelPromise,switchToSphericalAtApex,isCurrent,onZoomOutComplete:retireCurrentHdAtZoomOutComplete,onZoomInStart:activateArrivalHdAtZoomInStart,onTMinusEight:startArrivalHdPreparation,onArrival:()=>{gvActivateStagedHd(presentationDestination);gvSetDestinationRouteIndicator(presentationDestination,false)}});
    await travelPromise;
    if(!isCurrent()||activeDestination!==presentationDestination)return v.destination;
    gvStopRandomNavigationWatchdog();
    if(stagedInstallPromise)await stagedInstallPromise.catch(error=>console.error('GV STAGED LAYER SETTLE FAILED',error));
    if(!installed){
        const retryPrepared=await ensurePrepared();
        await installWhenReady(retryPrepared,{stage:true});
    }
    gvActivateStagedHd(presentationDestination);
    travelPresentation.end();
    window.GV_RETRY_MID_TRIP_AVM=null;
    const arrivedPrepared=await ensurePrepared();
        directHdPresentationObjectUrl=arrivedPrepared.cleanImageObjectUrl;
        destinationPresentation.arrive(presentationDestination,{imageUrl:String(directHdUrl(v.destination)).trim(),preparedImageUrl:arrivedPrepared.cleanImageObjectUrl});
    // BUILD 0030: let the arrival presentation paint before noncritical work.
    // The identity guard prevents stale post-arrival work if another trip starts.
    requestAnimationFrame(()=>requestAnimationFrame(()=>{
        if(activeDestination!==presentationDestination)return;
        gvEarthDistanceArrivalDestination=presentationDestination;
        gvEarthDistanceRulerReferenceMly=null;
        gvEarthDistanceUserAdjustedView=false;
        gvEarthDistanceLastObservedCenter=null;
        gvEarthDistanceSyncGeneration++;
        gvEarthDistanceSyncPending=false;
        headsUpDisplay.render();
        gvEarthPointerArrivalPresentationReady=true;
        gvShowEarthDistance(presentationDestination,true);
        gvPrewarmProviderWebsite(v.destination);
        gvStartNextTripPrewarm();
    }));
    return v.destination;
}
// ============================================================================
// SECTION 036A — PROVIDER SURVEY MODE
// ECO: GV200-001 BUILD 0076
// ============================================================================
function gvSurveyThumbnailCandidates(record,provider=''){
    const out=[];
    const add=value=>{const v=String(value||'').trim();if(v&&!out.includes(v))out.push(v)};
    const providerKey=String(provider||record?.provider||'').toUpperCase();
    const rawCatalogKey=String(record?.catalogKey||'').trim();
    // The thumbnail index uses canonical short catalog names (for example ESO|eso|0),
    // while runtime sourceCatalog may contain the full JSON path. Normalize only the
    // lookup key; preserve the original catalogKey on the destination record.
    const catalogKey=rawCatalogKey.includes('/')?({
        HUBBLE:'hubble',JWST:'jwst',CHANDRA:'chandra',ESO:'eso',NOIRLAB:'noirlab',SPITZER:'spitzer'
    }[providerKey]||rawCatalogKey):rawCatalogKey;
    const catalogIndex=Number.isFinite(Number(record?.catalogIndex))?Number(record.catalogIndex):0;
    const packKey=providerKey+'|'+catalogKey+'|'+catalogIndex;
    const packed=gvSurveyThumbnailPack?.records?.[packKey];
    if(window.GVNative){
        // The immutable pack URL is the request key for shouldInterceptRequest().
        // If the lookup bridge is unavailable, fall through to the ordinary image
        // candidates rather than producing an empty selector.
        if(packed?.path){
            const packedPath=String(packed.path); const localPrefix='viewer/artwork/runtime/survey-thumbnails/'; const localPath=packedPath.startsWith(localPrefix)?'survey-thumbnails/'+packedPath.slice(localPrefix.length):packedPath;
            add(gvSurveyThumbnailPack.nativeBaseUrl+localPath);
            return Object.freeze(out);
        }
        console.error('GV SURVEY THUMBNAIL LOOKUP MISS',packKey);
    }
    if(packed?.path)add(gvSurveyThumbnailPack.baseUrl+packed.path);
    const base=String(record?.imageUrl||record?.githubImageUrl||record?.hdUrl||'').trim();
    if(base){
        try{
            const u=new URL(base,location.href),host=u.hostname.toLowerCase(),path=u.pathname;
            if((host==='cdn.esawebb.org'||host==='cdn.esahubble.org')&&path.includes('/archives/images/screen/'))add(base.replace('/archives/images/screen/','/archives/images/thumb300y/'));
            if((host==='www.eso.org'||host==='cdn.eso.org')&&path.includes('/public/archives/images/screen/'))add(base.replace('/public/archives/images/screen/','/public/archives/images/thumb300y/'));
            if(host==='storage.noirlab.edu'&&path.includes('/media/archives/images/screen/'))add(base.replace('/media/archives/images/screen/','/media/archives/images/thumb300y/'));
        }catch(_){}
    }
    add(base);add(record?.githubImageUrl);add(record?.hdUrl);
    return Object.freeze(out);
}
async function gvSelectSurveyProvider(provider){
    if(navigationInFlight)return false;
    gvInvalidateNextTripPrewarm('survey provider selected');
    const key=String(provider||'').toUpperCase();
    // Thumbnail bridge resolution is optional presentation work. Build the
    // survey immediately with available image URLs; never block tile selection.
    void gvSurveyThumbnailPackReady;
    const records=gvSurveyCatalog.get(key);
    if(!records?.length)return false;
    const remembered=gvSurveyCursors.get(key);
    const resumeIndex=Number.isInteger(remembered)&&remembered>=0&&remembered<records.length?remembered:0;
    const items=Object.freeze(records.map(record=>Object.freeze({
        name:String(record?.commonName||record?.name||record?.designation||'').trim(),
        designation:String(record?.designation||record?.name||'').trim(),
        constellation:String(record?.constellation||'').trim(),
        imageType:String(record?.imageType||'').trim(),
        thumbnails:gvSurveyThumbnailCandidates(record,key)
    })));
    gvSurveyMode={provider:key,providerIcon:GV_SURVEY_PROVIDER_META[key]?.icon||'',records,items,index:-1,pendingIndex:resumeIndex};
    target.close?.();
    gvSyncSurveySelectButton();
    history.length=0;historyIndex=-1;
    target.setActiveProvider(key,{index:resumeIndex+1,total:records.length});
    galaxyNavigator.setSurvey?.({provider:key,providerIcon:gvSurveyMode.providerIcon,current:resumeIndex+1,total:records.length,items,displaying:false});
    updateNavigationAvailability();
    requestAnimationFrame(()=>{gvSyncSurveySelectButton();galaxyNavigator.openSurveySelector?.(gvSurveySelectGroup)});
    return true;
}
function gvExitSurveyMode(){
    if(navigationInFlight)return false;
    gvInvalidateNextTripPrewarm('survey mode exited');
    gvSurveyMode=null;
    history.length=0;historyIndex=-1;
    target.setActiveProvider('',{index:0,total:0});
    galaxyNavigator.clearSurvey?.();
    headsUpDisplay?.render?.();
    gvSyncSurveySelectButton();
    updateNavigationAvailability();
    return true;
}

async function gvNavigateSearchResult(destination){
    if(navigationInFlight||!destination)return false;
    gvInvalidateNextTripPrewarm('search result selected');
    gvCancelProviderAll();
    document.getElementById('gv-universe-context')?.remove();
    document.getElementById('gv-we-are-here')?.remove();
    navigationInFlight=true;
    gvSetTripCycle(true);
    galaxyNavigator.setBusy(true);
    galaxyNavigator.setTraveling?.(true);
    updateNavigationAvailability();
    try{
        const prepared={...destination,providerKey:gvSurveyProviderKey(destination),provider:gvSurveyProviderKey(destination),fovDegrees:Number(destination?.fovXDegrees??destination?.fovDegrees),aladinRotation:Number(destination?.aladinRotation??destination?.spatialRotationDeg)};
        if(target?.open)target.close?.();
        galaxyNavigator.closeSurveySelector?.();
        gvSearchInput.value='';gvSearchRender('');
        gvExitSurveyMode();
        if(historyIndex<history.length-1)history.splice(historyIndex+1);
        history.push(prepared);if(history.length>130)history.shift();historyIndex=history.length-1;
        const firstTrip=routeIndex===0;
        // A first galaxy selected from Search must reveal both constellation
        // systems exactly like the first Random Galaxy trip: IAU zones and wire sticks.
        if(firstTrip){
            gvFirstRandomOverlayRevealPending=false;
            hamburger.root.__gvConstellationsEnabled=true;
            hamburger.root.querySelector('[data-gv-menu-action="CONSTELLATIONS"] .gv-reticle-mini')?.classList.add('gv-on');
            hamburger.root.querySelector('[data-gv-menu-action="CONSTELLATIONS"] .gv-viewer-menu-label')?.setAttribute('aria-pressed','true');
            gvSetSkyOverlaysEnabled(true);
        }
        const switchToSphericalAtApex=firstTrip;
        routeIndex++;
        await showDestination(prepared,{firstTrip,switchToSphericalAtApex});
        requestAnimationFrame(gvSyncSurveySelectButton);
        return true;
    }finally{
        navigationInFlight=false;
        gvSetTripCycle(false);
        gvSetDestinationRouteIndicator(null,false);
        galaxyNavigator.setTraveling?.(false);
        galaxyNavigator.setBusy(false);
        updateNavigationAvailability();
        requestAnimationFrame(gvSyncSurveySelectButton);
    }
}

async function gvNavigateSurveyIndex(nextIndex){
    if(navigationInFlight||!gvSurveyMode)return false;
    const index=Number(nextIndex);
    if(!Number.isInteger(index)||index<0||index>=gvSurveyMode.records.length)return false;
    if(index===gvSurveyMode.index)return true;
    gvResetCrossFadeToFullOpacity('survey galaxy navigation');
    const previousIndex=gvSurveyMode.index;
    const previousPendingIndex=Number.isInteger(gvSurveyMode.pendingIndex)?gvSurveyMode.pendingIndex:Math.max(0,previousIndex);
    const destination=gvSurveyMode.records[index];
    const firstTrip=routeIndex===0;
    // A manually selected first destination must reveal both constellation
    // systems just like the first Random Galaxy trip: IAU zones and wire sticks.
    if(firstTrip){
        gvFirstRandomOverlayRevealPending=false;
        hamburger.root.__gvConstellationsEnabled=true;
        hamburger.root.querySelector('[data-gv-menu-action="CONSTELLATIONS"] .gv-reticle-mini')?.classList.add('gv-on');
        hamburger.root.querySelector('[data-gv-menu-action="CONSTELLATIONS"] .gv-viewer-menu-label')?.setAttribute('aria-pressed','true');
        gvSetSkyOverlaysEnabled(true);
    }
    // Initialize the destination banner and animated trident before any
    // asynchronous travel work begins.
    gvSetDestinationRouteIndicator(destination,true);
    gvSetTravelConstellationGlow(destination?.constellation,Number(destination?.ra),Number(destination?.dec),true);
    gvCancelProviderAll();
    document.getElementById('gv-universe-context')?.remove();
    document.getElementById('gv-we-are-here')?.remove();
    navigationInFlight=true;
    gvSurveyMode.pendingIndex=index;
    gvSyncSurveySelectButton();
    gvSetTripCycle(true);
    galaxyNavigator.setBusy(true);
    target.setActiveProvider(gvSurveyMode.provider,{index:index+1,total:gvSurveyMode.records.length});
    galaxyNavigator.setSurvey?.({provider:gvSurveyMode.provider,providerIcon:gvSurveyMode.providerIcon,current:index+1,total:gvSurveyMode.records.length,items:gvSurveyMode.items,displaying:false});
    galaxyNavigator.setTraveling?.(true);
    updateNavigationAvailability();
    try{
        const firstTrip=routeIndex===0;
        const switchToSphericalAtApex=routeIndex===0;
        routeIndex++;
        await showDestination(destination,{firstTrip,switchToSphericalAtApex});
        gvSurveyMode.index=index;
        gvSurveyMode.pendingIndex=index;
        gvSurveyCursors.set(gvSurveyMode.provider,index);
        target.setActiveProvider(gvSurveyMode.provider,{index:index+1,total:gvSurveyMode.records.length});
        galaxyNavigator.setSurvey?.({provider:gvSurveyMode.provider,providerIcon:gvSurveyMode.providerIcon,current:index+1,total:gvSurveyMode.records.length,items:gvSurveyMode.items,displaying:true});
        requestAnimationFrame(()=>{gvSyncSurveySelectButton();setTimeout(gvSyncSurveySelectButton,180)});
        return true;
    }catch(error){
        gvSurveyMode.index=previousIndex;
        gvSurveyMode.pendingIndex=previousPendingIndex;
        const restoreIndex=previousIndex>=0?previousIndex:previousPendingIndex;
        target.setActiveProvider(gvSurveyMode.provider,{index:restoreIndex+1,total:gvSurveyMode.records.length});
        galaxyNavigator.setSurvey?.({provider:gvSurveyMode.provider,providerIcon:gvSurveyMode.providerIcon,current:restoreIndex+1,total:gvSurveyMode.records.length,items:gvSurveyMode.items,displaying:previousIndex>=0});
        throw error;
    }finally{
        navigationInFlight=false;
        gvSyncSurveySelectButton();
        gvSetTripCycle(false);
        gvSetDestinationRouteIndicator(null,false);
        galaxyNavigator.setTraveling?.(false);
        galaxyNavigator.setBusy(false);
        updateNavigationAvailability();
    }
}


// ============================================================================
// SECTION 037 — RANDOM GALAXY ACTION
// ECO: GV200-001
// ============================================================================
async function navigateRandom(){
    gvConstellationCenterLabel.style.visibility='hidden';
    gvConstellationCenterLabel.setAttribute('aria-hidden','true');
    // Reveal both sky-overlay systems on the first Random Galaxy trip only.
    // A manual toggle before that trip takes precedence over this automatic reveal.
    if(gvFirstRandomOverlayRevealPending){
        gvFirstRandomOverlayRevealPending=false;
        if(!gvOverlayManualOverride){
            hamburger.root.__gvConstellationsEnabled=true;
            hamburger.root.querySelector('[data-gv-menu-action="CONSTELLATIONS"] .gv-reticle-mini')?.classList.add('gv-on');
            hamburger.root.querySelector('[data-gv-menu-action="CONSTELLATIONS"] .gv-viewer-menu-label')?.setAttribute('aria-pressed','true');
            gvSetSkyOverlaysEnabled(true);
        }
    }
    if(gvSurveyMode){
        if(navigationInFlight)return;
        if(gvSurveyMode.index<0)return gvNavigateSurveyIndex(Number.isInteger(gvSurveyMode.pendingIndex)?gvSurveyMode.pendingIndex:0);
        if(gvSurveyMode.index>=gvSurveyMode.records.length-1)return;
        return gvNavigateSurveyIndex(gvSurveyMode.index+1);
    }
    if(navigationInFlight)return;
    gvResetCrossFadeToFullOpacity('random galaxy navigation');
    const randomAttempt=++gvRandomNavigationGeneration;
    gvStartRandomNavigationWatchdog(randomAttempt);
    gvCancelProviderAll();
    document.getElementById('gv-universe-context')?.remove();
    document.getElementById('gv-we-are-here')?.remove();
    navigationInFlight=true;
    gvSetTripCycle(true);
    galaxyNavigator.setBusy(true);
    galaxyNavigator.setTraveling?.(true);
    updateNavigationAvailability();
    try{
        let nextWarm=gvNextTripPrewarm;gvNextTripPrewarm=null;
        let destination,preloadedPrepared=null,preloadedPreparedPromise=null,preloadedAvmRecordPromise=null,prewarmedPresentationDestination=null,prewarmedPresentationPromise=null;
        if(nextWarm){
            // ROLL 0085: consume the selected destination immediately. Never await HD prep here.
            preloadedPrepared=nextWarm.preparedValue||null;
            preloadedPreparedPromise=nextWarm.prepared||null;
            preloadedAvmRecordPromise=nextWarm.recordPromise||null;
            let destinationFromWarm=true;
            try{destination=nextWarm.destination||await nextWarm.destinationReady}catch(error){
                destinationFromWarm=false;
                console.warn('GV ROLL 0085 DESTINATION PREWARM FAILED; SELECTING FRESH',String(error?.message||error));
                destination=await navigationRuntime.nextDestination();
                preloadedPrepared=null;preloadedPreparedPromise=null;preloadedAvmRecordPromise=null;
            }
            prewarmedPresentationDestination=destinationFromWarm&&nextWarm.presentationReady?destination:null;
            prewarmedPresentationPromise=destinationFromWarm?nextWarm.presentationPromise:null;
            console.info(preloadedPrepared?'GV NEXT DESTINATION PREWARM CACHE HIT':'GV NEXT DESTINATION PREWARM CACHE MISS',{name:destination?.name||destination?.designation||''});
        }else destination=await navigationRuntime.nextDestination();
        if(routeIndex===0&&gvFirstDestinationPreload){
            gvFirstDestinationPreload.then(warm=>{if(warm?.destination===destination)console.info('GV FIRST DESTINATION PRELOAD READY FOR ACTIVE TRIP')}).catch(error=>console.error('GV FIRST DESTINATION PRELOAD UNAVAILABLE',error));
        }
        if(randomAttempt!==gvRandomNavigationGeneration)return;
        gvSetDestinationRouteIndicator(destination,true);
        gvSetTravelConstellationGlow(destination?.constellation,Number(destination?.ra),Number(destination?.dec),true);
        if(historyIndex<history.length-1)history.splice(historyIndex+1);
        history.push(destination);if(history.length>130)history.shift();
        historyIndex=history.length-1;
        const firstTrip=routeIndex===0;
        const switchToSphericalAtApex=routeIndex===0;
        routeIndex++;
        await showDestination(destination,{firstTrip,preloadedPrepared,preloadedPreparedPromise,preloadedAvmRecordPromise,switchToSphericalAtApex,prewarmedPresentationDestination,prewarmedPresentationPromise,isCurrent:()=>randomAttempt===gvRandomNavigationGeneration});
    }finally{
        if(randomAttempt===gvRandomNavigationGeneration){
            gvStopRandomNavigationWatchdog();
            navigationInFlight=false;
            gvSetTripCycle(false);
            gvSetDestinationRouteIndicator(null,false);
            galaxyNavigator.setTraveling?.(false);
            galaxyNavigator.setBusy(false);
            updateNavigationAvailability();
        }
    }
}


// ============================================================================
// SECTION 038 — BACK ACTION
// ECO: GV200-001
// ============================================================================
async function navigateBack(){
    if(gvSurveyMode){
        if(navigationInFlight||gvSurveyMode.index<=0)return;
        return gvNavigateSurveyIndex(gvSurveyMode.index-1);
    }
    if(navigationInFlight||historyIndex<=0)return;
    gvInvalidateNextTripPrewarm('back navigation');
    gvCancelProviderAll();
    navigationInFlight=true;gvSetTripCycle(true);galaxyNavigator.setBusy(true);galaxyNavigator.setTraveling?.(true);historyIndex--;updateNavigationAvailability();
    try{await showDestination(history[historyIndex])}finally{navigationInFlight=false;gvSetTripCycle(false);galaxyNavigator.setTraveling?.(false);galaxyNavigator.setBusy(false);updateNavigationAvailability()}
}


// ============================================================================
// SECTION 039 — FORWARD ACTION
// ECO: GV200-001
// ============================================================================
async function navigateForward(){
    if(gvSurveyMode){
        if(navigationInFlight||gvSurveyMode.index>=gvSurveyMode.records.length-1)return;
        return gvNavigateSurveyIndex(gvSurveyMode.index+1);
    }
    if(navigationInFlight||historyIndex>=history.length-1)return;
    gvInvalidateNextTripPrewarm('forward navigation');
    gvCancelProviderAll();
    navigationInFlight=true;gvSetTripCycle(true);galaxyNavigator.setBusy(true);galaxyNavigator.setTraveling?.(true);historyIndex++;updateNavigationAvailability();
    try{await showDestination(history[historyIndex])}finally{navigationInFlight=false;gvSetTripCycle(false);galaxyNavigator.setTraveling?.(false);galaxyNavigator.setBusy(false);updateNavigationAvailability()}
}

function updateNavigationAvailability(){
    if(gvSurveyMode){
        if(gvSurveyMode.index<0){
            galaxyNavigator.setEnabled({back:false,random:true,forward:false});
            return;
        }
        const hasNext=gvSurveyMode.index<gvSurveyMode.records.length-1;
        galaxyNavigator.setEnabled({
            back:gvSurveyMode.index>0,
            random:hasNext,
            forward:hasNext
        });
        return;
    }
    galaxyNavigator.setEnabled({
        back:historyIndex>0,
        random:true,
        forward:historyIndex>=0&&historyIndex<history.length-1
    });
}
updateNavigationAvailability();


// ============================================================================
// SECTION 040 — TRIAL READY GATE / PUBLIC TEST STATE
// ECO: GV200-001
// ============================================================================
window.GalaxyViewerCore=Object.freeze({
    version:VERSION,
    displayVersion:VERSION,
    aladin,
    home:HOME,
    hamburger,
    coordinate,
    target,
    diagnostics,
    headsUpDisplay,
    travelPresentation,
    navigationRuntime,
    get routeIndex(){return routeIndex},
    get historyIndex(){return historyIndex},
    get historyLength(){return history.length},
    get surveyProvider(){return gvSurveyMode?.provider||''},
    get surveyIndex(){return Number.isInteger(gvSurveyMode?.index)?gvSurveyMode.index:-1},
    get surveyPendingIndex(){return Number.isInteger(gvSurveyMode?.pendingIndex)?gvSurveyMode.pendingIndex:-1},
    get surveyLength(){return gvSurveyMode?.records?.length||0},
    get surveyCursors(){return Object.freeze(Object.fromEntries([...gvSurveyCursors].map(([provider,index])=>[provider,index+1])))},
    get navigationState(){return navigationRuntime.snapshot()}
});

window.GalaxyViewerPrepareCosmicReveal=gvCosmicReveal.prepare;
window.GalaxyViewerStartCosmicReveal=gvCosmicReveal.start;
window.GalaxyViewerStartupReady=(async()=>{
 const required=[
  gvSpaceAgeReady,gvNavigatorSpaceAgeReady,gvTravelSpaceAgeReady,
  gvCoordinateSpaceAgeReady,gvDestinationSpaceAgeReady,coordinate?.ready,
  gvSurveyThumbnailPackReady,gvFirstDestinationPreloadKick,
  window.GV_CONSTELLATION_PRELOAD_READY,
  Promise.resolve().then(()=>gvCosmicReveal.prepare())
 ].filter(Boolean);
 const results=await Promise.allSettled(required);
 const failures=results.filter(result=>result.status==='rejected');
 if(failures.length)throw new Error('STARTUP RESOURCE BARRIER FAILED: '+failures.map(result=>String(result.reason?.message||result.reason)).join(' | '));
 await document.fonts.ready;
 return Object.freeze({ready:true,resources:results.length,navigation:navigationRuntime.snapshot(),firstDestination:true});
})();
console.info(`${VERSION} — TRIAL READY`,{
    routeLength:activeRoute.length,
    navigation:navigationRuntime.snapshot()
});
})().catch(error=>{
    console.error('GV200-001 BOOT FAILURE',error);
});
"""))