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
report(adb('install','-r','website/GodzillaX.apk'))
api=34
sh('input','keyevent','82')
start()
def read(name):
 for i in range(4):
  time.sleep(2)
  t=texts()
  if '{' in t:break
 shot(name);report(name,t[:200])
 return t
base='https://httpbingo.org/cookies'
go(base+'/set?gx=TestGX42')
t=read('initial')
for name in ['Work','Research','Private']:
 tap('Personal');time.sleep(1);tap(name);time.sleep(2)
 go(base);read(name)
 if name=='Private':
  tap('Home');go(base+'/set?gx=PrivateGX');read('privateAttempt')
 tap(name);time.sleep(2);tap('Personal');time.sleep(2)
 read('after'+name)
menu('Clear site data')
for x in nodes():
 if x.get('text','').lower()=='clear':
  a,b,c,d=map(int,re.findall(r'\d+',x.get('bounds')));sh('input','tap',(a+c)//2,(b+d)//2);break
time.sleep(2);go(base);read('cleared')
report('crashes',pkg in sh('logcat','-b','crash','-d'))
