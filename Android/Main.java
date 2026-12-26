package xyz.godzillax.mobile;
import android.app.*;
import android.content.*;
import android.graphics.drawable.GradientDrawable;
import android.os.*;
import android.net.Uri;
import android.view.*;
import android.view.inputmethod.*;
import android.widget.*;
import android.webkit.*;
public class Main extends Activity {
 public static class App extends Application {
  public void onCreate(){
   super.onCreate();
   if(Build.VERSION.SDK_INT>=28){
    String process=Application.getProcessName();
    if(process.contains(":"))WebView.setDataDirectorySuffix(process.substring(process.indexOf(':')+1));
   }
  }
 }
 public static class Work extends Main{}
 public static class Research extends Main{}
 public static class Private extends Main{}
 boolean priv=this instanceof Private, lite=false;
 LinearLayout root,home;
 ScrollView scroll;
 ProgressBar progress;
 String space=this instanceof Work?"Work":this instanceof Research?"Research":priv?"Private":"Personal";
 GradientDrawable pill(int color){
  GradientDrawable d=new GradientDrawable();d.setColor(color);d.setCornerRadius(dp(18));return d;
 }
 TextView button(String text,View.OnClickListener click){
  TextView t=label(text,15);t.setMinHeight(dp(48));t.setMinWidth(dp(48));t.setOnClickListener(click);t.setFocusable(true);return t;
 }
 void browse(String url){address.setText(url);go();}
 void message(String text){Toast.makeText(this,text,Toast.LENGTH_LONG).show();}
 void search(){address.requestFocus();address.selectAll();((InputMethodManager)getSystemService(INPUT_METHOD_SERVICE)).showSoftInput(address,0);}
 
 EditText address;
 WebView page;
 int green=0xff66ff99;
 int dp(int n){return (int)(n*getResources().getDisplayMetrics().density);}
 TextView label(String s,int size){
  TextView t=new TextView(this);t.setText(s);t.setTextSize(size);t.setTextColor(green);t.setGravity(17);t.setPadding(dp(8),dp(6),dp(8),dp(6));return t;
 }
 boolean safe(Uri u){return "https".equalsIgnoreCase(u.getScheme())&&u.getHost()!=null&&!u.getHost().isEmpty()&&u.getUserInfo()==null;}
 void go(){
  String s=address.getText().toString().trim();
  if(s.isEmpty())return;
  if(!s.contains("://")&&s.contains(".")&&!s.contains(" "))s="https://"+s;
  Uri u=Uri.parse(s);
  if(u.getScheme()==null)u=Uri.parse("https://duckduckgo.com/?q="+Uri.encode(s));
  if(!safe(u)){address.setError("HTTPS only");return;}
  ((InputMethodManager)getSystemService(INPUT_METHOD_SERVICE)).hideSoftInputFromWindow(address.getWindowToken(),0);
  address.clearFocus();
  if(page==null){
   page=new WebView(this);
   WebSettings cfg=page.getSettings();
   cfg.setAllowFileAccess(false);cfg.setAllowContentAccess(false);
   cfg.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
   cfg.setJavaScriptEnabled(!priv);cfg.setDomStorageEnabled(!priv);
   cfg.setBuiltInZoomControls(true);cfg.setDisplayZoomControls(false);cfg.setUseWideViewPort(true);cfg.setLoadWithOverviewMode(true);
   cfg.setBlockNetworkImage(lite);
   if(priv){cfg.setCacheMode(WebSettings.LOAD_NO_CACHE);CookieManager.getInstance().setAcceptCookie(false);}
   page.setWebChromeClient(new WebChromeClient(){
    public void onProgressChanged(WebView w,int n){if(page==w)progress.setProgress(n==100?0:n);}
   });
   CookieManager.getInstance().setAcceptThirdPartyCookies(page,false);
   page.setWebViewClient(new WebViewClient(){
    public boolean shouldOverrideUrlLoading(WebView w,WebResourceRequest r){return !safe(r.getUrl());}
    public void onPageStarted(WebView w,String url,android.graphics.Bitmap b){if(page==w)address.setText(url);}
    public void doUpdateVisitedHistory(WebView w,String url,boolean reload){if(w==page)address.setText(url);}
    public WebResourceResponse shouldInterceptRequest(WebView w,WebResourceRequest r){
     if("http".equalsIgnoreCase(r.getUrl().getScheme()))return new WebResourceResponse("text/plain","UTF-8",null);
     String host=r.getUrl().getHost();
     if(host!=null&&host.toLowerCase(java.util.Locale.ROOT).matches("(.+\\.)?(doubleclick\\.net|googlesyndication\\.com|google-analytics\\.com|adnxs\\.com)"))
      return new WebResourceResponse("text/plain","UTF-8",null);
     return null;
    }
   });
   scroll.setVisibility(View.GONE);root.addView(page,2,new LinearLayout.LayoutParams(-1,0,1));
  }
  page.requestFocus();page.loadUrl(u.toString());
 }
 void reset(){
  if(page!=null){root.removeView(page);page.destroy();page=null;}
  progress.setProgress(0);scroll.setVisibility(View.VISIBLE);address.setText("");
 }
 void clear(){
  if(page!=null){page.clearCache(true);page.clearHistory();}
  else{WebView temp=new WebView(this);temp.clearCache(true);temp.destroy();}
  reset();WebStorage.getInstance().deleteAllData();CookieManager.getInstance().removeAllCookies(null);
 }
 void spaces(){
  if(Build.VERSION.SDK_INT<28){message("Separate spaces need Android 9 or newer");return;}
  String[] names={"Personal","Work","Research","Private"};
  Class<?>[] types={Main.class,Work.class,Research.class,Private.class};
  new AlertDialog.Builder(this).setTitle("Switch space").setItems(names,(d,i)->{
   if(types[i]==getClass())return;
   startActivity(new Intent(this,types[i]).addFlags(Intent.FLAG_ACTIVITY_REORDER_TO_FRONT));
   if(priv){clear();finish();}
  }).show();
 }
 void tor(){
  try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse("https://check.torproject.org/")).setPackage("org.torproject.torbrowser"));}
  catch(ActivityNotFoundException e){
   new AlertDialog.Builder(this).setMessage("Install Tor Browser separately. This page stays on your regular connection.").setPositiveButton("Official download page",(d,i)->browse("https://www.torproject.org/download/")).setNegativeButton("Cancel",null).show();
  }
 }
 void menu(){
  String[] options={"Reload","Forward",lite?"Show images":"Save data · block network images","Android VPN settings","Open separate Tor Browser","Clear site data",priv?"End private session":"Close page"};
  new AlertDialog.Builder(this).setTitle(space+"  /  GodzillaX").setItems(options,(d,i)->{
   switch(i){
    case 0:if(page!=null)page.reload();break;
    case 1:if(page!=null&&page.canGoForward())page.goForward();break;
    case 2:lite=!lite;if(page!=null)page.getSettings().setBlockNetworkImage(lite);message(lite?"New network images blocked":"Images enabled");break;
    case 3:try{startActivity(new Intent("android.settings.VPN_SETTINGS"));}catch(ActivityNotFoundException e){message("Open VPN in Android settings");}break;
    case 4:tor();break;
    case 5:new AlertDialog.Builder(this).setMessage("Close this page and clear cookies, web storage and cache?").setNegativeButton("Cancel",null).setPositiveButton("Clear",(a,k)->clear()).show();break;
    case 6:if(priv){clear();finish();}else reset();break;
   }
  }).show();
 }
 public void onBackPressed(){
  if(page!=null&&page.canGoBack())page.goBack();
  else if(page!=null)reset();
  else if(priv){clear();finish();}
  else super.onBackPressed();
 }
 protected void onPause(){if(page!=null)page.onPause();super.onPause();}
 protected void onResume(){super.onResume();if(page!=null)page.onResume();}
 protected void onDestroy(){if(page!=null)reset();super.onDestroy();}
 public void onCreate(Bundle state){
  super.onCreate(state);
  if(priv)getWindow().addFlags(WindowManager.LayoutParams.FLAG_SECURE);
  root=new LinearLayout(this);root.setOrientation(1);root.setBackgroundColor(priv?0xff181424:0xff07100e);
  root.setOnApplyWindowInsetsListener((v,i)->{v.setPadding(i.getSystemWindowInsetLeft(),i.getSystemWindowInsetTop(),i.getSystemWindowInsetRight(),i.getSystemWindowInsetBottom());return i;});
  setContentView(root);
  LinearLayout top=new LinearLayout(this);top.setGravity(16);top.setPadding(dp(8),dp(6),dp(6),dp(6));root.addView(top);
  address=new EditText(this);address.setHint("Search or HTTPS address");address.setSingleLine();address.setTextSize(15);address.setTextColor(0xffedfff6);address.setHintTextColor(0xff98b8aa);
  address.setBackground(pill(0xff182d27));address.setPadding(dp(14),0,dp(12),0);
  address.setInputType(17);address.setSelectAllOnFocus(true);address.setImeOptions(EditorInfo.IME_ACTION_GO|EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING);
  address.setImportantForAutofill(View.IMPORTANT_FOR_AUTOFILL_NO);
  top.addView(address,new LinearLayout.LayoutParams(0,dp(48),1));
  address.setOnEditorActionListener((v,i,e)->{if(e==null||e.getAction()==0)go();return true;});
  top.addView(button("Go",v->go()));
  progress=new ProgressBar(this,null,android.R.attr.progressBarStyleHorizontal);root.addView(progress,-1,dp(3));
  scroll=new ScrollView(this);scroll.setFillViewport(true);root.addView(scroll,new LinearLayout.LayoutParams(-1,0,1));
  home=new LinearLayout(this);home.setOrientation(1);home.setGravity(17);home.setPadding(dp(16),dp(18),dp(16),dp(18));scroll.addView(home);
  ImageView mark=new ImageView(this);mark.setImageResource(getResources().getIdentifier("mark","drawable",getPackageName()));home.addView(mark,dp(96),dp(96));
  home.addView(label("GodzillaX",34));
  TextView caption=label(priv?"PRIVATE  /  Cookies and scripts off. End via Menu. IP is visible.":space.toUpperCase(java.util.Locale.ROOT)+"   /   HTTPS",13);
  caption.setTextColor(0xffa7c6bd);home.addView(caption);
  TextView find=button("Search DuckDuckGo   →",v->search());find.setBackground(pill(green));find.setTextColor(0xff062218);home.addView(find,-1,-2);
  LinearLayout links=new LinearLayout(this);home.addView(links,-1,-2);
  String[] names={"Google","YouTube","Wiki"};
  String[] urls={"https://google.com","https://youtube.com","https://wikipedia.org"};
  for(int i=0;i<3;i++){final int n=i;links.addView(button(names[i],v->browse(urls[n])),new LinearLayout.LayoutParams(0,-2,1));}
  home.addView(button("Switch browsing space",v->spaces()));
  TextView credit=label("Created by Faizan Siddiqui",14);credit.setTextColor(0xffadc5bc);home.addView(credit);
  home.addView(button("@king.faiziii",v->browse("https://www.instagram.com/king.faiziii/")));
  LinearLayout bar=new LinearLayout(this);bar.setBackgroundColor(0xff12221f);root.addView(bar,-1,-2);
  TextView[] controls={button("Back",v->onBackPressed()),button("Home",v->reset()),button(space,v->spaces()),button("Menu",v->menu())};
  for(TextView t:controls){t.setTextSize(13);t.setPadding(0,dp(6),0,dp(6));bar.addView(t,new LinearLayout.LayoutParams(0,-2,1));}
  root.setFocusableInTouchMode(true);root.requestFocus();
 }
}
