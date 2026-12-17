package com.gear66me.galaxyviewer.webbrowser;

import android.app.Activity;
import android.graphics.Color;
import android.graphics.drawable.GradientDrawable;
import android.graphics.Outline;
import android.view.ViewOutlineProvider;
import android.os.Bundle;
import android.os.PowerManager;
import android.os.Message;
import android.os.CancellationSignal;
import android.content.Intent;
import android.net.Uri;
import android.view.View;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.view.ViewGroup;
import android.view.Gravity;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import androidx.webkit.WebViewAssetLoader;
import androidx.webkit.WebViewCompat;
import androidx.webkit.WebViewFeature;
import androidx.webkit.PrerenderOperationCallback;
import androidx.webkit.PrerenderException;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.TextView;
import org.json.JSONObject;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.InputStream;
import java.io.IOException;
import java.util.Map;
import java.util.List;
import java.util.HashMap;
import java.util.Locale;
import android.webkit.CookieManager;
import java.net.HttpURLConnection;
import java.net.URL;

public final class MainActivity extends Activity {
  private static final String POINTER="https://gear66me-ui.github.io/Galaxy_Viewer/viewer/Web-Browser/web-browser-current.json";
  private WebView top, web, bottom, viewerWeb;
  private WebView providerPopup;
  private FrameLayout rootFrame;
  private LinearLayout browserLayer;
  private FrameLayout providerFrame;
  private View navigationCover=null;
  private Runnable pendingProviderLaunch=null;
  private WebViewAssetLoader assetLoader;
  private boolean browserMode=false, clearProviderEntryHistory=false, providerHandoffElapsed=false;
  private View fullscreenView=null; private WebChromeClient.CustomViewCallback fullscreenCallback=null;
  private String providerIcon="", sourceUrl="", providerHomeUrl="", prewarmedUrl="", prewarmReadyUrl="", pageReadyUrl="", loadingProviderUrl="";
  private CancellationSignal prerenderSignal=null;
  private int originalUiThreadPriority=android.os.Process.THREAD_PRIORITY_DEFAULT;
  private PowerManager thermalPowerManager;
  private PowerManager.OnThermalStatusChangedListener thermalStatusListener;
  // Shared native HiPS response-byte limiter. Baseline is measured from real, unthrottled
  // tile streams; all concurrent HiPS responses share one 1%-of-baseline budget.
  private volatile boolean hipsThrottleEnabled=false;
  private static final Object HIPS_RATE_LOCK=new Object();
  private static long hipsBaselineWindowBytes=0L, hipsBaselineWindowStartNs=0L;
  private static double hipsBaselineBytesPerSecond=0.0;
  private static long hipsNextByteNs=0L;

  @Override public void onCreate(Bundle b){
    super.onCreate(b); originalUiThreadPriority=android.os.Process.getThreadPriority(android.os.Process.myTid()); immersive();
    assetLoader=new WebViewAssetLoader.Builder().addPathHandler("/assets/",new WebViewAssetLoader.AssetsPathHandler(this)).build();

    FrameLayout root=new FrameLayout(this); rootFrame=root; root.setBackgroundColor(Color.BLACK);
    viewerWeb=viewer();
    // Keep the WebView renderer at IMPORTANT priority even when temporarily not visible.
     viewerWeb.setRendererPriorityPolicy(WebView.RENDERER_PRIORITY_IMPORTANT,false);
    viewerWeb.addJavascriptInterface(new ViewerBridge(),"GVNative");
    root.addView(viewerWeb,new FrameLayout.LayoutParams(-1,-1));

    browserLayer=new LinearLayout(this); browserLayer.setOrientation(LinearLayout.VERTICAL); browserLayer.setBackgroundColor(Color.BLACK); browserLayer.setPadding(0,dp(12),0,dp(12));
    top=shell(); bottom=shell();
    LinearLayout.LayoutParams tp=new LinearLayout.LayoutParams(-1,dp(70)); browserLayer.addView(top,tp); top.setTag(tp);
    FrameLayout frame=new FrameLayout(this); frame.setPadding(0,0,0,0); providerFrame=frame;
    GradientDrawable fg=new GradientDrawable(); fg.setColor(Color.rgb(2,7,15)); fg.setStroke(dp(2),Color.rgb(8,45,96)); fg.setCornerRadius(dp(10)); frame.setBackground(fg);
    frame.setOutlineProvider(ViewOutlineProvider.BACKGROUND); frame.setClipToOutline(true);
    web=createProviderWebView();
    TextView test57=new TextView(this); test57.setText("◉ 57 TEST"); test57.setTextColor(Color.WHITE); test57.setTextSize(11); test57.setGravity(Gravity.CENTER); test57.setPadding(dp(7),dp(3),dp(7),dp(3));
    GradientDrawable test57Bg=new GradientDrawable(); test57Bg.setColor(Color.rgb(150,0,0)); test57Bg.setStroke(dp(1),Color.WHITE); test57Bg.setCornerRadius(dp(10)); test57.setBackground(test57Bg);
    FrameLayout.LayoutParams test57p=new FrameLayout.LayoutParams(-2,-2,Gravity.TOP|Gravity.RIGHT); test57p.setMargins(0,dp(8),dp(8),0); frame.addView(test57,test57p);
    LinearLayout.LayoutParams fp=new LinearLayout.LayoutParams(-1,0,1); fp.setMargins(dp(2),0,dp(2),0); browserLayer.addView(frame,fp);
    browserLayer.addView(bottom,new LinearLayout.LayoutParams(-1,dp(36)));
    browserLayer.setVisibility(View.GONE);
    root.addView(browserLayer,new FrameLayout.LayoutParams(-1,-1));
    navigationCover=new View(this); navigationCover.setBackgroundColor(Color.BLACK); navigationCover.setVisibility(View.GONE);
    root.addView(navigationCover,new FrameLayout.LayoutParams(-1,-1));
    setContentView(root);
    registerThermalMonitoring();

    String launchUrl=launchSourceUrl(getIntent());
    if(launchUrl!=null&&launchPrewarm(getIntent())){ prewarmProvider(launchUrl); moveTaskToBack(true); }
    else { launchGalaxyViewer(); if(launchUrl!=null){ openProvider(launchUrl,launchProviderIcon(getIntent())); } }
  }

  private boolean isHiPSTile(Uri uri){
    if(uri==null)return false;
    String path=uri.getPath();
    return path!=null&&path.matches("(?i).*/Norder[0-9]+/Dir[0-9]+/Npix[0-9]+(?:\\.[a-z0-9]+)?");
  }
  private WebResourceResponse interceptHiPSTile(WebResourceRequest request){
    if(request==null||!isHiPSTile(request.getUrl()))return null;
    HttpURLConnection connection=null;
    try{
      URL url=new URL(request.getUrl().toString());
      connection=(HttpURLConnection)url.openConnection();
      connection.setConnectTimeout(15000); connection.setReadTimeout(30000);
      connection.setInstanceFollowRedirects(true);
      String method=request.getMethod();
      if(method!=null&&!method.isEmpty())connection.setRequestMethod(method);
      for(Map.Entry<String,String> header:request.getRequestHeaders().entrySet()){
        String key=header.getKey();
        if(key==null||key.equalsIgnoreCase("host")||key.equalsIgnoreCase("connection")||key.equalsIgnoreCase("content-length"))continue;
        connection.setRequestProperty(key,header.getValue());
      }
      String cookie=CookieManager.getInstance().getCookie(url.toString());
      if(cookie!=null&&!cookie.isEmpty())connection.setRequestProperty("Cookie",cookie);
      int status=connection.getResponseCode();
      InputStream raw=status>=400?connection.getErrorStream():connection.getInputStream();
      if(raw==null)raw=new java.io.ByteArrayInputStream(new byte[0]);
      String mime=connection.getContentType(),encoding=null;
      if(mime!=null){int semi=mime.indexOf(';');if(semi>=0){String[] parts=mime.substring(semi+1).split(";");for(String part:parts){String p=part.trim();if(p.toLowerCase(Locale.ROOT).startsWith("charset="))encoding=p.substring(8).replace("\"","");}mime=mime.substring(0,semi).trim();}}
      Map<String,String> responseHeaders=new HashMap<>();
      for(Map.Entry<String,List<String>> entry:connection.getHeaderFields().entrySet()){
        if(entry.getKey()==null||entry.getValue()==null)continue;
        responseHeaders.put(entry.getKey(),String.join(", ",entry.getValue()));
      }
      if(mime==null)mime="application/octet-stream";
      InputStream limited=new HiPSRateInputStream(raw,this,connection);
      return new WebResourceResponse(mime,encoding, status,connection.getResponseMessage()==null?"OK":connection.getResponseMessage(),responseHeaders,limited);
    }catch(Exception error){
      if(connection!=null)connection.disconnect();
      android.util.Log.w("GalaxyViewerHiPS","Native tile proxy failed; allowing WebView fallback: "+request.getUrl(),error);
      return null;
    }
  }
  private void recordNormalHiPSBytes(int count){
    if(count<=0||hipsThrottleEnabled)return;
    synchronized(HIPS_RATE_LOCK){
      long now=System.nanoTime();
      if(hipsBaselineWindowStartNs==0L)hipsBaselineWindowStartNs=now;
      hipsBaselineWindowBytes+=count;
      double elapsed=(now-hipsBaselineWindowStartNs)/1_000_000_000.0;
      if(elapsed>=0.5){
        double sample=hipsBaselineWindowBytes/elapsed;
        if(sample>0.0)hipsBaselineBytesPerSecond=sample;
        hipsBaselineWindowBytes=0L;
        hipsBaselineWindowStartNs=now;
      }
    }
  }
  private void throttleHiPSBytes(int count)throws IOException{
    if(count<=0||!hipsThrottleEnabled)return;
    long waitNs;
    synchronized(HIPS_RATE_LOCK){
      double baseline=hipsBaselineBytesPerSecond;
      // If travel begins before a full baseline window exists, use measured cumulative
      // throughput so far; never substitute a made-up fixed cap.
      if(baseline<=0.0&&hipsBaselineWindowStartNs>0L){
        double elapsed=Math.max(0.05,(System.nanoTime()-hipsBaselineWindowStartNs)/1_000_000_000.0);
        baseline=hipsBaselineWindowBytes/elapsed;
      }
      if(baseline<=0.0)return; // no measured normal traffic exists yet
      double budget=Math.max(1.0,baseline*0.01);
      long now=System.nanoTime();
      long slot=Math.max(now,hipsNextByteNs);
      waitNs=slot-now;
      long duration=(long)Math.ceil((count/budget)*1_000_000_000.0);
      hipsNextByteNs=slot+duration;
      waitNs+=duration;
    }
    while(waitNs>0L){
      try{long ms=waitNs/1_000_000L;int ns=(int)(waitNs%1_000_000L);Thread.sleep(ms,ns);break;}
      catch(InterruptedException interrupted){Thread.currentThread().interrupt();throw new IOException("HiPS throttled stream interrupted",interrupted);}
    }
  }
  private static final class HiPSRateInputStream extends java.io.FilterInputStream{
    private final MainActivity owner;
    private final HttpURLConnection connection;
    HiPSRateInputStream(InputStream input,MainActivity activity,HttpURLConnection conn){super(input);owner=activity;connection=conn;}
    @Override public int read()throws IOException{
      int value=super.read();if(value>=0){if(owner.hipsThrottleEnabled)owner.throttleHiPSBytes(1);else owner.recordNormalHiPSBytes(1);}return value;
    }
    @Override public int read(byte[] buffer,int offset,int length)throws IOException{
      int count=super.read(buffer,offset,length);if(count>0){if(owner.hipsThrottleEnabled)owner.throttleHiPSBytes(count);else owner.recordNormalHiPSBytes(count);}return count;
    }
    @Override public void close()throws IOException{try{super.close();}finally{connection.disconnect();}}
  }

  // Resolve static observatory artwork from APK assets instead of the network.
  private WebResourceResponse interceptLocalArtwork(Uri uri){
    if(uri==null)return null;
    String path=uri.getPath();
    if(path!=null){
      int marker=path.lastIndexOf("/viewer/artwork/");
      if(marker>=0){
        String local="https://appassets.androidplatform.net/assets/"+path.substring(marker+8);
        WebResourceResponse bundled=assetLoader==null?null:assetLoader.shouldInterceptRequest(Uri.parse(local));
        if(bundled!=null)return bundled;
      }
      int splashMarker=path.lastIndexOf("/viewer/releases/splash/");
      if(splashMarker>=0){
        String prefix="/viewer/releases/splash/";
        String local="https://appassets.androidplatform.net/assets/releases/splash/"+path.substring(splashMarker+prefix.length());
        WebResourceResponse bundled=assetLoader==null?null:assetLoader.shouldInterceptRequest(Uri.parse(local));
        if(bundled!=null)return bundled;
      }
    }
    return assetLoader==null?null:assetLoader.shouldInterceptRequest(uri);
  }

  private WebView viewer(){
    WebView v=new WebView(this); WebSettings s=v.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true);
    s.setDatabaseEnabled(true); s.setUseWideViewPort(true); s.setLoadWithOverviewMode(false); s.setSupportZoom(true);
    s.setBuiltInZoomControls(false); s.setDisplayZoomControls(false); s.setCacheMode(WebSettings.LOAD_NO_CACHE);
    s.setAllowFileAccess(false); s.setAllowContentAccess(false);
    s.setUserAgentString(s.getUserAgentString()+" GalaxyViewerWebBrowser/0059");
    v.setBackgroundColor(Color.BLACK); v.setWebChromeClient(new WebChromeClient());
    v.setWebViewClient(new WebViewClient(){
      @Override public WebResourceResponse shouldInterceptRequest(WebView view,WebResourceRequest request){
        WebResourceResponse tile=interceptHiPSTile(request); if(tile!=null)return tile;
        return interceptLocalArtwork(request.getUrl());
      }
      @Override public WebResourceResponse shouldInterceptRequest(WebView view,String url){
        Uri uri=Uri.parse(url); if(isHiPSTile(uri)){
          WebResourceRequest synthetic=new WebResourceRequest(){
            public Uri getUrl(){return uri;} public boolean isForMainFrame(){return false;}
            public boolean hasGesture(){return false;} public boolean isRedirect(){return false;}
            public String getMethod(){return "GET";} public Map<String,String> getRequestHeaders(){return java.util.Collections.emptyMap();}
          };
          WebResourceResponse tile=interceptHiPSTile(synthetic); if(tile!=null)return tile;
        }
        return interceptLocalArtwork(uri);
      }
      @Override public boolean shouldOverrideUrlLoading(WebView view,WebResourceRequest request){
        Uri u=request.getUrl();
        if(u!=null&&"galaxyviewerbrowser".equalsIgnoreCase(u.getScheme())){
          String target=u.getQueryParameter("url");
          if(target!=null&&target.startsWith("https://")){ openProvider(target,u.getQueryParameter("icon")); return true; }
        }
        return false;
      }
    });
    return v;
  }

  private WebView shell(){
    WebView v=new WebView(this); WebSettings s=v.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true);
    s.setCacheMode(WebSettings.LOAD_NO_CACHE); v.clearCache(true); v.setBackgroundColor(Color.BLACK);
    v.addJavascriptInterface(new Bridge(),"GV"); v.setWebViewClient(new WebViewClient(){
      @Override public WebResourceResponse shouldInterceptRequest(WebView view,WebResourceRequest request){ return interceptLocalArtwork(request.getUrl()); }
      @Override public WebResourceResponse shouldInterceptRequest(WebView view,String url){ return interceptLocalArtwork(Uri.parse(url)); }
      @Override public void onPageFinished(WebView view,String url){
        if(view==top){
          view.evaluateJavascript("(function(){var s=document.createElement('style');s.textContent=\"@font-face{font-family:'GVLOCAL';src:url('https://appassets.androidplatform.net/assets/artwork/Fonts/Space%20Age%20Regular%20GV-9/Space%20Age%20GV-9A.otf') format('opentype');font-display:block}.title{font-family:'GVLOCAL','GV',sans-serif!important;color:#EAFBFF!important;text-shadow:0 0 3px rgba(180,240,255,.98),0 0 9px rgba(67,207,255,.92),0 0 16px rgba(41,132,255,.58)!important}\";document.head.appendChild(s)})()",null);
          fitTopShell();
        }
      }
    }); return v;
  }
  private void fitTopShell(){
    top.evaluateJavascript("(function(){return Math.ceil(document.documentElement.getBoundingClientRect().height)})()", value->{ try{ int css=(int)Math.ceil(Double.parseDouble(value.replace("\\\"",""))); LinearLayout.LayoutParams lp=(LinearLayout.LayoutParams)top.getLayoutParams(); lp.height=dp(css); top.setLayoutParams(lp); }catch(Exception ignored){} });
  }
  private WebView createProviderWebView(){
    WebView v=provider();
    v.setBackgroundColor(Color.TRANSPARENT);
    GradientDrawable webClip=new GradientDrawable(); webClip.setColor(Color.TRANSPARENT); webClip.setCornerRadius(dp(8));
    v.setBackground(webClip); v.setOutlineProvider(ViewOutlineProvider.BACKGROUND); v.setClipToOutline(true);
    FrameLayout.LayoutParams wp=new FrameLayout.LayoutParams(-1,-1); wp.setMargins(dp(2),dp(2),dp(2),dp(2));
    if(providerFrame!=null)providerFrame.addView(v,wp);
    return v;
  }
  // Retire the previous provider page before warming a different galaxy.
  // Destroy the old WebView to release its page/renderer references; do not purge the
  // app-wide HTTP cache here, because that creates avoidable repeat downloads and is not
  // a reliable way to release renderer/GPU memory. Cookies and DOM storage are preserved.
  private void disposePopupWebView(){
    WebView old=providerPopup; providerPopup=null;
    if(old!=null){try{old.stopLoading();}catch(Exception ignored){} try{ViewGroup parent=(ViewGroup)old.getParent();if(parent!=null)parent.removeView(old);}catch(Exception ignored){} try{old.removeAllViews();}catch(Exception ignored){} try{old.destroy();}catch(Exception ignored){}}
  }
  private void disposeProviderWebView(){
    if(pendingProviderLaunch!=null&&web!=null)web.removeCallbacks(pendingProviderLaunch);
    pendingProviderLaunch=null;
    if(prerenderSignal!=null){try{prerenderSignal.cancel();}catch(Exception ignored){}prerenderSignal=null;}
    disposePopupWebView();
    WebView old=web; web=null;
    if(old!=null){try{old.stopLoading();}catch(Exception ignored){} try{old.clearHistory();}catch(Exception ignored){} try{ViewGroup parent=(ViewGroup)old.getParent();if(parent!=null)parent.removeView(old);}catch(Exception ignored){} try{old.removeAllViews();}catch(Exception ignored){} try{old.destroy();}catch(Exception ignored){}}
    pageReadyUrl=""; loadingProviderUrl=""; prewarmReadyUrl=""; providerHandoffElapsed=false;
  }
  private void ensureProviderWebView(){if(web==null)web=createProviderWebView();}
  private void retireProviderWebView(){disposeProviderWebView();ensureProviderWebView();}
  private WebView provider(){
    WebView v=new WebView(this); WebSettings s=v.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true);
    s.setDatabaseEnabled(true); s.setUseWideViewPort(true); s.setLoadWithOverviewMode(false); s.setSupportZoom(true);
    s.setBuiltInZoomControls(true); s.setDisplayZoomControls(false); s.setCacheMode(WebSettings.LOAD_NO_CACHE);
    s.setSupportMultipleWindows(true); s.setJavaScriptCanOpenWindowsAutomatically(true);
    s.setUserAgentString(s.getUserAgentString()+" GalaxyViewerWebBrowser/0060");
    v.setWebChromeClient(new WebChromeClient(){
      @Override public void onProgressChanged(WebView view,int newProgress){
        super.onProgressChanged(view,newProgress);
        if(view==web&&!browserMode&&prewarmedUrl!=null&&!prewarmedUrl.isEmpty())publishProviderProgress(newProgress,newProgress>=100,prewarmedUrl);
      }
      @Override public boolean onCreateWindow(WebView view,boolean isDialog,boolean isUserGesture,Message resultMsg){
        disposePopupWebView();
        WebView popup=new WebView(MainActivity.this); providerPopup=popup; WebSettings ps=popup.getSettings(); ps.setJavaScriptEnabled(true); ps.setDomStorageEnabled(true); ps.setSupportZoom(true); ps.setBuiltInZoomControls(true); ps.setDisplayZoomControls(false); ps.setCacheMode(WebSettings.LOAD_NO_CACHE);
        popup.setWebViewClient(new WebViewClient(){
          private boolean handedOff=false;
          private boolean handoff(String url){ if(handedOff||url==null||url.isEmpty()||"about:blank".equals(url))return false; handedOff=true; if(web!=null)web.loadUrl(url); return true; }
          @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){ return handoff(r.getUrl()==null?null:r.getUrl().toString()); }
          @Override public boolean shouldOverrideUrlLoading(WebView v,String url){ return handoff(url); }
        });
        WebView.WebViewTransport transport=(WebView.WebViewTransport)resultMsg.obj; transport.setWebView(popup); resultMsg.sendToTarget(); return true;
      }
      @Override public void onCloseWindow(WebView window){ if(window==providerPopup)disposePopupWebView(); }
      @Override public void onShowCustomView(View view,CustomViewCallback callback){
        if(fullscreenView!=null){callback.onCustomViewHidden();return;}
        fullscreenView=view; fullscreenCallback=callback;
        FrameLayout decor=(FrameLayout)getWindow().getDecorView();
        decor.addView(view,new FrameLayout.LayoutParams(-1,-1));
        if(browserLayer!=null)browserLayer.setVisibility(View.INVISIBLE); immersive();
      }
      @Override public void onHideCustomView(){
        if(fullscreenView==null)return;
        ViewGroup parent=(ViewGroup)fullscreenView.getParent(); if(parent!=null)parent.removeView(fullscreenView);
        fullscreenView=null; if(fullscreenCallback!=null){fullscreenCallback.onCustomViewHidden();fullscreenCallback=null;}
        if(browserMode&&browserLayer!=null)browserLayer.setVisibility(View.VISIBLE); immersive();
      }
    }); v.setWebViewClient(new WebViewClient(){
      @Override public WebResourceResponse shouldInterceptRequest(WebView view,WebResourceRequest request){ return interceptLocalArtwork(request.getUrl()); }
      @Override public WebResourceResponse shouldInterceptRequest(WebView view,String url){ return interceptLocalArtwork(Uri.parse(url)); }
      @Override public boolean shouldOverrideUrlLoading(WebView view,WebResourceRequest request){ Uri u=request.getUrl(); if(u!=null&&"galaxyviewerbrowser".equalsIgnoreCase(u.getScheme())){ String target=u.getQueryParameter("url"); if(target!=null&&target.startsWith("https://")){ openProvider(target,u.getQueryParameter("icon")); return true; } } return false; }
      @Override public void onPageStarted(WebView view,String url,android.graphics.Bitmap favicon){
        if(!browserMode&&url!=null&&url.equals(prewarmedUrl))publishProviderProgress(0,false,url);
        if(browserMode&&url!=null&&!"about:blank".equals(url)){
          loadingProviderUrl=url;
          android.util.Log.i("GalaxyViewerProvider","ROLL 0061 pageStarted requested="+sourceUrl+" actual="+url);
        }
      }
      @Override public boolean onRenderProcessGone(WebView view,android.webkit.RenderProcessGoneDetail detail){
        if(view==web){ disposeProviderWebView(); if(browserMode&&sourceUrl!=null&&(sourceUrl.startsWith("https://")||sourceUrl.startsWith("http://"))){ensureProviderWebView();web.loadUrl(sourceUrl);} }
        return true;
      }
      @Override public void onPageFinished(WebView view,String url){
        if(url!=null){
          pageReadyUrl=url;
          if(providerPopup!=null)disposePopupWebView();
          if(!browserMode&&url.equals(prewarmedUrl)){prewarmReadyUrl=url;publishProviderProgress(100,true,url);}
        }
        if(browserMode){
          if(clearProviderEntryHistory){ web.clearHistory(); clearProviderEntryHistory=false; }
          sourceUrl=url;
          syncShell();
          if(url!=null&&url.equals(loadingProviderUrl)&&providerHandoffElapsed){
            if(browserLayer!=null)browserLayer.setVisibility(View.VISIBLE);
            if(navigationCover!=null)navigationCover.setVisibility(View.GONE);
            loadingProviderUrl="";
            pendingProviderLaunch=null;
          }
        }
      }
    }); return v;
  }
  private void fetchPointer(){
    new Thread(()->{try{
      long t=System.currentTimeMillis();
      JSONObject p=getJson(POINTER+"?gv="+t);
      String config=p.getString("config");
      JSONObject c=getJson(config+(config.contains("?")?"&":"?")+"gv="+t);
      // ROLL 0061: provider identity belongs to openProvider(requestedUrl, icon).
      // Never overwrite it from this asynchronous shell-config fetch: getIntent() may
      // still contain the URL from the Activity's original launch, i.e. a stale galaxy.
      String th=c.getString("topShell"), bh=c.getString("bottomShell");
      runOnUiThread(()->{
        top.loadUrl(th+(th.contains("?")?"&":"?")+"gv="+System.currentTimeMillis());
        bottom.loadUrl(bh+(bh.contains("?")?"&":"?")+"gv="+System.currentTimeMillis());
        // Do not load the last configured provider into the hidden WebView during app startup.
        // The provider display stays blank until an explicit openProvider() action; this prevents
        // a previous-session galaxy/page from flashing on first browser entry. Do not clear cache,
        // cookies, DOM storage, or pre-warmed content here.
        // Provider navigation and prewarming still load their requested URLs through their own paths.
      });
    }catch(Exception e){ runOnUiThread(()->web.loadData("<h3>Galaxy Viewer Browser config error</h3><pre>"+esc(e.toString())+"</pre>","text/html","UTF-8")); }}).start();
  }
  private boolean launchPrewarm(Intent intent){ try{ Uri d=intent==null?null:intent.getData(); return d!=null&&"galaxyviewerbrowser".equalsIgnoreCase(d.getScheme())&&"prewarm".equalsIgnoreCase(d.getQueryParameter("mode")); }catch(Exception ignored){} return false; }
  // Publish the hidden provider WebView's real load progress to the viewer DOM.
  // The destination card polls this element, so no synthetic percentage is used.
  private void publishProviderProgress(int percent,boolean ready,String url){
    if(browserMode||viewerWeb==null)return;
    if(url!=null&&!url.isEmpty()&&!url.equals(prewarmedUrl))return;
    int p=Math.max(0,Math.min(100,percent));
    String requested=JSONObject.quote(url==null?prewarmedUrl:url);
    String js="(function(){var s={requestedUrl:"+requested+",progress:"+p+",ready:"+(ready?"true":"false")+"};window.__GV_PROVIDER_NATIVE_STATUS=s;window.dispatchEvent(new CustomEvent('gv-provider-native-status',{detail:s}));var e=document.getElementById('gv-provider-native-progress');if(!e)return;var f=e.querySelector('i'),b=e.querySelector('b');if(f)f.style.width=s.progress+'%';if(b){b.style.boxShadow=s.ready?'0 0 4px #55FF99':'none';b.style.background=s.ready?'#55FF99':'#173126';}})()";
    viewerWeb.evaluateJavascript(js,null);
  }
  private void prewarmProvider(String u){
    if(u==null||!u.startsWith("https://"))return;
    ensureProviderWebView();
    if(u.equals(prewarmedUrl)&&web!=null&&(u.equals(web.getUrl())||u.equals(prewarmReadyUrl)))return;
    if(prerenderSignal!=null){ try{prerenderSignal.cancel();}catch(Exception ignored){} prerenderSignal=null; }
    // A newer galaxy supersedes the previous page. Recreate the hidden provider WebView,
    // clear the shared HTTP resource cache, and release the old page/renderer resources before warming.
    if(web!=null&&!browserMode)retireProviderWebView();
    prewarmedUrl=u;
    prewarmReadyUrl="";
    publishProviderProgress(0,false,u);
    if(browserLayer!=null)browserLayer.setVisibility(View.GONE);
    try{
      if(WebViewFeature.isFeatureSupported(WebViewFeature.PRERENDER_WITH_URL)){
        final CancellationSignal signal=new CancellationSignal();
        prerenderSignal=signal;
        WebViewCompat.prerenderUrlAsync(web,u,signal,getMainExecutor(),new PrerenderOperationCallback(){
          @Override public void onPrerenderActivated(){
            if(u.equals(prewarmedUrl)){ prewarmReadyUrl=u; prerenderSignal=null; publishProviderProgress(100,true,u); }
          }
          @Override public void onError(PrerenderException e){
            if(u.equals(prewarmedUrl)){ prerenderSignal=null; publishProviderProgress(0,false,u); web.loadUrl(u); }
          }
        });
      }else web.loadUrl(u);
    }catch(Exception e){
      if(u.equals(prewarmedUrl)){ prerenderSignal=null; web.loadUrl(u); }
    }
  }
  private String launchProviderIcon(Intent intent){ try{ Uri d=intent==null?null:intent.getData(); if(d!=null&&"galaxyviewerbrowser".equalsIgnoreCase(d.getScheme())){ String icon=d.getQueryParameter("icon"); if(icon!=null&&icon.startsWith("https://"))return icon; } }catch(Exception ignored){} return ""; }
  private void launchGalaxyViewer(){ browserMode=false; if(browserLayer!=null)browserLayer.setVisibility(View.GONE); if(viewerWeb!=null)viewerWeb.loadUrl("https://gear66me-ui.github.io/Galaxy_Viewer/viewer/releases/launch/Galaxy-Viewer-Launch/index.html?gv="+System.currentTimeMillis()); }
  // Cover the outgoing page immediately and load the requested destination behind the cover.
  // Reveal no earlier than 2,000 ms after the button action, and only after the destination finishes.
  // Preserve WebView cache, cookies, and storage.
  private void openProvider(String u,String icon){
    // ROLL 0061: the explicit URL passed by the current galaxy always wins. The Activity
    // launch Intent is immutable across in-page provider taps and may refer to an older galaxy.
    android.util.Log.i("GalaxyViewerProvider","ROLL 0061 openProvider requestedUrl="+u);
    // Each explicit provider launch must discard the previous page and renderer.
    // Otherwise stale pageReadyUrl state can make an old galaxy appear current.
    if(web!=null){
      try{web.stopLoading();}catch(Exception ignored){}
      try{web.clearHistory();}catch(Exception ignored){}
      try{web.clearCache(true);}catch(Exception ignored){}
    }
    retireProviderWebView();
    ensureProviderWebView();
    pageReadyUrl="";
    loadingProviderUrl="";
    prewarmReadyUrl="";
    browserMode=true;
    clearProviderEntryHistory=true;
    providerIcon=icon==null?"":icon;
    sourceUrl=u;
    providerHomeUrl=u;
    if(pendingProviderLaunch!=null&&web!=null)web.removeCallbacks(pendingProviderLaunch);
    pendingProviderLaunch=null;
    providerHandoffElapsed=false;
    loadingProviderUrl=u;
    if(browserLayer!=null)browserLayer.setVisibility(View.INVISIBLE);
    if(navigationCover!=null)navigationCover.setVisibility(View.VISIBLE);
    fetchPointer();
    pendingProviderLaunch=()->{
      providerHandoffElapsed=true;
      if(browserMode&&web!=null&&!loadingProviderUrl.isEmpty()&&pageReadyUrl.equals(loadingProviderUrl)){
        if(browserLayer!=null)browserLayer.setVisibility(View.VISIBLE);
        if(navigationCover!=null)navigationCover.setVisibility(View.GONE);
        loadingProviderUrl="";
        pendingProviderLaunch=null;
        immersive();
      }
    };
    if(web!=null){
      web.postDelayed(pendingProviderLaunch,2000);
      // Always load the explicitly requested URL; never trust a prior page-ready signal.
      web.loadUrl(u);
    }
  }
  private void notifyViewerResumed(){
    if(viewerWeb!=null)viewerWeb.evaluateJavascript("window.dispatchEvent(new CustomEvent('gv-native-viewer-resumed'))",null);
  }
  private void returnToViewer(){ browserMode=false; if(browserLayer!=null)browserLayer.setVisibility(View.GONE); disposeProviderWebView(); notifyViewerResumed(); }
  private void escapeToFreshViewer(){
    if(fullscreenView!=null){
      try{ ViewGroup parent=(ViewGroup)fullscreenView.getParent(); if(parent!=null)parent.removeView(fullscreenView); }catch(Exception ignored){}
      fullscreenView=null;
      if(fullscreenCallback!=null){ try{fullscreenCallback.onCustomViewHidden();}catch(Exception ignored){} fullscreenCallback=null; }
    }
    browserMode=false;
    clearProviderEntryHistory=false;
    sourceUrl="";
    disposeProviderWebView();
    if(browserLayer!=null)browserLayer.setVisibility(View.GONE);
    launchGalaxyViewer();
  }
  private String launchSourceUrl(Intent intent){ try{ Uri d=intent==null?null:intent.getData(); if(d!=null&&"galaxyviewerbrowser".equalsIgnoreCase(d.getScheme())){ String u=d.getQueryParameter("url"); if(u!=null&&(u.startsWith("https://")||u.startsWith("http://")))return u; } }catch(Exception ignored){} return null; }
  @Override protected void onNewIntent(Intent intent){ super.onNewIntent(intent); setIntent(intent); String u=launchSourceUrl(intent); if(u!=null){ if(launchPrewarm(intent)){prewarmProvider(u);moveTaskToBack(true);}else openProvider(u,launchProviderIcon(intent)); } }
  private JSONObject getJson(String u)throws Exception{
    HttpURLConnection c=(HttpURLConnection)new URL(u).openConnection(); c.setUseCaches(false);
    c.setRequestProperty("Cache-Control","no-cache, no-store, max-age=0"); c.setRequestProperty("Pragma","no-cache");
    c.setConnectTimeout(12000); c.setReadTimeout(12000);
    BufferedReader r=new BufferedReader(new InputStreamReader(c.getInputStream())); StringBuilder b=new StringBuilder(); String x;
    while((x=r.readLine())!=null)b.append(x); r.close(); return new JSONObject(b.toString());
  }
  private void syncShell(){
    if(top==null)return; String js="javascript:if(window.setBrowserState)window.setBrowserState("+JSONObject.quote(sourceUrl)+","+JSONObject.quote(providerIcon)+","+(web!=null&&web.canGoBack()?"true":"false")+","+(web!=null&&web.canGoForward()?"true":"false")+")";
    top.loadUrl(js);
  }
  public final class ViewerBridge{
    @JavascriptInterface public void setPerformanceMode(boolean enabled){runOnUiThread(()->{try{android.os.Process.setThreadPriority(android.os.Process.myTid(),enabled?android.os.Process.THREAD_PRIORITY_URGENT_DISPLAY:originalUiThreadPriority);android.util.Log.i("GalaxyViewerPerformance","MAX mode="+enabled+" uiThread="+(enabled?"URGENT_DISPLAY":"RESTORED")+" renderer=IMPORTANT_NOT_WAIVED largeHeap=requested hardwareAccelerated=true");}catch(Exception e){android.util.Log.w("GalaxyViewerPerformance","Priority adjustment unavailable",e);}});}
    @JavascriptInterface public void prewarm(String url){runOnUiThread(()->prewarmProvider(url));}
    @JavascriptInterface public void setHiPSThrottle(boolean enabled){
      hipsThrottleEnabled=enabled;
      if(!enabled)synchronized(HIPS_RATE_LOCK){hipsNextByteNs=0L;}
      android.util.Log.i("GalaxyViewerHiPS","TRAVEL BYTE THROTTLE="+enabled+" target=1% measuredBaselineBps="+hipsBaselineBytesPerSecond);
    }
    @JavascriptInterface public void releaseProviderPortal(String origin){
      runOnUiThread(()->releaseProviderPortalOnMainThread(origin));
    }
  }
  private void releaseProviderPortalOnMainThread(String origin){
    if(origin==null||origin.isEmpty())return;
    String prewarmOrigin="";
    try{if(prewarmedUrl!=null&&!prewarmedUrl.isEmpty())prewarmOrigin=Uri.parse(prewarmedUrl).getScheme()+"://"+Uri.parse(prewarmedUrl).getAuthority();}catch(Exception ignored){}
    if(!origin.equals(prewarmOrigin))return;
    if(prerenderSignal!=null){try{prerenderSignal.cancel();}catch(Exception ignored){}prerenderSignal=null;}
    prewarmedUrl="";
    prewarmReadyUrl="";
    if(!browserMode&&web!=null)disposeProviderWebView();
  }
  public final class Bridge{
    @JavascriptInterface public void back(){runOnUiThread(()->{restoreProviderHome();});}
    @JavascriptInterface public void forward(){runOnUiThread(()->{if(web.canGoForward())web.goForward(); else syncShell();});}
    @JavascriptInterface public void exit(){runOnUiThread(()->returnToViewer());}
  }
  private void restoreProviderHome(){
    if(fullscreenView!=null){
      try{ ViewGroup parent=(ViewGroup)fullscreenView.getParent(); if(parent!=null)parent.removeView(fullscreenView); }catch(Exception ignored){}
      fullscreenView=null;
      if(fullscreenCallback!=null){ try{fullscreenCallback.onCustomViewHidden();}catch(Exception ignored){} fullscreenCallback=null; }
      if(browserMode&&browserLayer!=null)browserLayer.setVisibility(View.VISIBLE);
    }
    if(providerHomeUrl==null||providerHomeUrl.isEmpty()){syncShell();return;}
    ensureProviderWebView();
    web.stopLoading();
    web.loadUrl(providerHomeUrl);
  }
  private void immersive(){getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_FULLSCREEN|View.SYSTEM_UI_FLAG_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY|View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN|View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_LAYOUT_STABLE);}
  @Override protected void onDestroy(){
    if(thermalPowerManager!=null&&thermalStatusListener!=null){try{thermalPowerManager.removeThermalStatusListener(thermalStatusListener);}catch(Exception ignored){}thermalStatusListener=null;}
    browserMode=false; disposeProviderWebView();
    WebView[] others={top,bottom,viewerWeb};
    for(WebView v:others)if(v!=null){try{v.stopLoading();}catch(Exception ignored){} try{ViewGroup parent=(ViewGroup)v.getParent();if(parent!=null)parent.removeView(v);}catch(Exception ignored){} try{v.removeAllViews();}catch(Exception ignored){} try{v.destroy();}catch(Exception ignored){}}
    top=null;bottom=null;viewerWeb=null;super.onDestroy();
  }
  // Request the fastest refresh rate exposed by the active display. Android retains final control.
  private void requestMaximumRefreshRate(){
    try{
      android.view.Display display=getWindowManager().getDefaultDisplay();
      if(display==null)return;
      float maxRefresh=0f;
      for(android.view.Display.Mode mode:display.getSupportedModes())maxRefresh=Math.max(maxRefresh,mode.getRefreshRate());
      if(maxRefresh>0f){
        android.view.WindowManager.LayoutParams attrs=getWindow().getAttributes();
        attrs.preferredRefreshRate=maxRefresh;
        getWindow().setAttributes(attrs);
        android.util.Log.i("GalaxyViewerPerformance","Display refresh preference="+maxRefresh+"Hz actual="+display.getRefreshRate()+"Hz");
      }
    }catch(Exception e){android.util.Log.w("GalaxyViewerPerformance","Maximum refresh preference unavailable",e);}
  }
  // Event-driven thermal telemetry; no polling and no changes to navigation behavior.
  private void registerThermalMonitoring(){
    if(android.os.Build.VERSION.SDK_INT<29)return;
    try{
      thermalPowerManager=(PowerManager)getSystemService(POWER_SERVICE);
      if(thermalPowerManager==null)return;
      thermalStatusListener=status->android.util.Log.w("GalaxyViewerPerformance","THERMAL STATUS="+thermalStatusName(status));
      thermalPowerManager.addThermalStatusListener(getMainExecutor(),thermalStatusListener);
      android.util.Log.i("GalaxyViewerPerformance","Thermal monitoring active; initial="+thermalStatusName(thermalPowerManager.getCurrentThermalStatus()));
    }catch(Exception e){android.util.Log.w("GalaxyViewerPerformance","Thermal monitoring unavailable",e);}
  }
  private String thermalStatusName(int status){
    switch(status){
      case PowerManager.THERMAL_STATUS_NONE:return "NONE";
      case PowerManager.THERMAL_STATUS_LIGHT:return "LIGHT";
      case PowerManager.THERMAL_STATUS_MODERATE:return "MODERATE";
      case PowerManager.THERMAL_STATUS_SEVERE:return "SEVERE";
      case PowerManager.THERMAL_STATUS_CRITICAL:return "CRITICAL";
      case PowerManager.THERMAL_STATUS_EMERGENCY:return "EMERGENCY";
      case PowerManager.THERMAL_STATUS_SHUTDOWN:return "SHUTDOWN";
      default:return "UNKNOWN("+status+")";
    }
  }
  private void logGameMode(){
    if(android.os.Build.VERSION.SDK_INT>=31){
      try{
        android.app.GameManager gm=(android.app.GameManager)getSystemService(android.content.Context.GAME_SERVICE);
        if(gm==null){android.util.Log.i("GalaxyViewerPerformance","GameManager unavailable on this device");return;}
        int mode=gm.getGameMode();
        String label=mode==android.app.GameManager.GAME_MODE_PERFORMANCE?"PERFORMANCE":mode==android.app.GameManager.GAME_MODE_BATTERY?"BATTERY":mode==android.app.GameManager.GAME_MODE_STANDARD?"STANDARD":mode==android.app.GameManager.GAME_MODE_UNSUPPORTED?"UNSUPPORTED":"CUSTOM";
        android.util.Log.i("GalaxyViewerPerformance","Android Game Mode="+label+" (queried on resume)");
      }catch(Exception e){android.util.Log.w("GalaxyViewerPerformance","Game Mode query unavailable",e);}
    }
  }
  @Override protected void onResume(){
    super.onResume();
    requestMaximumRefreshRate();
    logGameMode();
    if(android.os.Build.VERSION.SDK_INT>=24)getWindow().setSustainedPerformanceMode(true);
  }
  @Override protected void onPause(){
    if(android.os.Build.VERSION.SDK_INT>=24)getWindow().setSustainedPerformanceMode(false);
    super.onPause();
  }
  @Override public void onWindowFocusChanged(boolean h){super.onWindowFocusChanged(h);if(h)immersive();}
  @Override public void onBackPressed(){if(browserMode){escapeToFreshViewer();}else{launchGalaxyViewer();}}
  private int dp(int n){return Math.round(n*getResources().getDisplayMetrics().density);}
  private static String esc(String s){return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;");}
}
