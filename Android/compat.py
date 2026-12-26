import subprocess as sp,time,re,pathlib,xml.etree.ElementTree as ET,traceback
pkg='xyz.godzillax.mobile'
def adb(*a):return sp.check_output(['adb',*map(str,a)],timeout=45)
def sh(*a):return adb('shell',*a).decode()
def report(*a):
 print('GX',*a,flush=True)
 with open('evidence/results.txt','a') as f:print(*a,file=f)
def shot(n):pathlib.Path('evidence/'+n+'.png').write_bytes(adb('exec-out','screencap','-p'))
def nodes():
 for _ in range(3):
  if 'ERROR' not in sh('uiautomator','dump','/sdcard/s.xml'):
   return list(ET.fromstring(adb('exec-out','cat','/sdcard/s.xml')).iter('node'))
 raise RuntimeError('dump')
def texts():return ' '.join(x.get('text','') for x in nodes())
def tap(t):
 for x in nodes():
  if t in [x.get('text'),x.get('class')]:
   l,y,r,b=map(int,re.findall(r'\d+',x.get('bounds')))
   sh('input','tap',(l+r)//2,(y+b)//2);return
 raise RuntimeError(t)
def go(url):
 tap('android.widget.EditText')
 sh('input','keyevent','123')
 sh('input','keycombination','113','29') if api>=33 else sh('input','keyevent',*(['67']*65))
 sh('input','text',url)
 sh('input','keyevent','66')
 time.sleep(3)
def start():
 sh('input','keyevent','3');sh('am','force-stop',pkg);time.sleep(1)
 report(sh('am','start','-W','-n',pkg+'/.Main').strip())
 time.sleep(1)
def menu(t):tap('Menu');tap(t)
def mem(tag):
 s=sh('dumpsys','meminfo',pkg)
 report(tag,[l.strip() for l in s.splitlines() if 'TOTAL' in l][:3])
def check(label,ok):report('PASS' if ok else 'CHECK',label)
def basic():
 check('credit','Faizan Siddiqui' in texts());shot('home')
 go('http://example.org')
 check('HTTP refused',not any('WebView' in x.get('class','') for x in nodes()))
 start();go('example.org');check('HTTPS','Example Domain' in texts());shot('live');mem('live')
 sh('settings','put','system','accelerometer_rotation','0')
 sh('settings','put','system','user_rotation','1');time.sleep(2);shot('landscape');check('rotation','Example Domain' in texts())
 sh('settings','put','system','user_rotation','0');time.sleep(2)
 menu('Save data · block network images');tap('Menu');check('images setting','Show images' in texts());tap('Show images')
 menu('Reload');time.sleep(2);check('reload','Example Domain' in texts())
def network():
 menu('Android VPN settings');time.sleep(2);shot('vpn')
 report('VPN', [l.strip() for l in sh('dumpsys','activity','activities').splitlines() if 'ResumedActivity' in l][:2])
 start();menu('Open separate Tor Browser');shot('tor');check('Tor absent warning','Install Tor Browser separately' in texts())
def cookies():
 go('https://httpbingo.org/cookies/set?gx=TestGX42')
 t=texts();report('cookie baseline',t[:220]);shot('cookie')
 if 'TestGX42' not in t.split('Personal')[0] or 'set?gx' in t:
  tap('Home');go('https://httpbingo.org/cookies')
 t=texts();report('baseline',t[:200])
 valid='TestGX42' in t and 'set?gx' not in t
 for space in ['Work','Research','Private']:
  tap('Personal');tap(space);time.sleep(1);go('https://httpbingo.org/cookies')
  t=texts();report(space,t[:180]);check(space+' cookie separation',valid and 'TestGX42' not in t and '{' in t)
  if space=='Private':
   report('private capture',adb('exec-out','screencap','-p')[:12])
   tap('Home');go('https://httpbingo.org/cookies/set?gx=PrivateGX')
   report('private set',texts()[:200])
  tap(space);tap('Personal');time.sleep(1)
  check('restore '+space,valid and 'TestGX42' in texts())
 menu('Clear site data')
 for x in nodes():
  if x.get('text','').lower()=='clear':
   a,b,c,d=map(int,re.findall(r'\d+',x.get('bounds')));sh('input','tap',(a+c)//2,(b+d)//2);break
 time.sleep(1);go('https://httpbingo.org/cookies')
 t=texts();report('after clear',t[:180]);check('cookies cleared',valid and 'TestGX42' not in t and '{' in t)
def stress():
 go('example.org');check('start stress','Example Domain' in texts())
 pid=sh('pidof',pkg).strip();mem('before')
 for i in range(12):
  sh('input','keyevent','3');time.sleep(1)
  sh('am','start','-n',pkg+'/.Main');time.sleep(1)
 check('12 background cycles',pid==sh('pidof',pkg).strip() and 'Example Domain' in texts())
 mem('cycles');time.sleep(60);mem('idle')
 check('60s idle',pid==sh('pidof',pkg).strip() and 'Example Domain' in texts())
report(adb('install','-r','website/GodzillaX.apk'))
api=int(sh('getprop','ro.build.version.sdk'));report('API',api,sh('head','-1','/proc/meminfo'))
sh('input','keyevent','82')
def launch():
 shot('home');check('credit','Faizan Siddiqui' in texts())
 tap('Personal');time.sleep(1);report('space chooser',texts()[:220])
def web():
 go('example.org');report('live',texts()[:120]);shot('live');mem('loaded')
 tap('Home');go('https://www.google-analytics.com/robots.txt')
 report('filtered',texts()[:200]);shot('filtered')
def search():
 tap('Search DuckDuckGo   →')
 sh('input','text','weather');sh('input','keyevent','66');time.sleep(4)
 report('search',texts()[:160]);shot('search')
def offline():
 sh('svc','wifi','disable');sh('svc','data','disable');time.sleep(3)
 try:
  go('example.com');report('offline',texts()[:180]);shot('offline')
 finally:
  sh('svc','data','enable');sh('svc','wifi','enable')
 time.sleep(8);menu('Reload');time.sleep(5);report('online',texts()[:180]);shot('online')
def small():
 sh('wm','size','640x960');sh('wm','density','320');time.sleep(3)
 t=texts();report('compact',t[:300]);shot('compact');check('compact controls',all(k in t for k in ['Go','Back','Home','Menu']))
 tap('Menu');shot('compactmenu')
def history():
 go('example.org');tap('android.widget.EditText')
 sh('input','text','example.com');sh('input','keyevent','66');time.sleep(4)
 report('second page',texts()[:120]);tap('Back');time.sleep(2);report('back',texts()[:120])
 menu('Forward');time.sleep(2);report('forward',texts()[:120])
for fn in (launch,web,search,offline,history,small):
 try:start();fn()
 except Exception as e:report('CHECK',fn.__name__,str(e));shot(fn.__name__)
log=sh('logcat','-b','crash','-d')
report('crashes',pkg in log,'ANR','ANR in '+pkg in sh('logcat','-d','-s','ActivityManager'))
assert pkg not in log
