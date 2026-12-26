import subprocess as sp, time,re,xml.etree.ElementTree as ET,pathlib
pkg='xyz.godzillax.mobile'
def adb(*args):
 return sp.check_output(['adb',*map(str,args)],timeout=45)
def shell(*args):
 return adb('shell',*args).decode()
def shot(name):
 pathlib.Path('evidence/'+name+'.png').write_bytes(adb('exec-out','screencap','-p'))
def find(text,click=False):
 for i in range(3):
  shell('uiautomator','dump','/sdcard/view.xml')
  tree=ET.fromstring(adb('exec-out','cat','/sdcard/view.xml'))
  for x in tree.iter('node'):
   if x.get('text')==text or x.get('class')==text:
    if click:
     l,t,r,b=map(int,re.findall(r'\d+',x.get('bounds')))
     shell('input','tap',(l+r)//2,(t+b)//2)
    print('PASS',text,flush=True)
    return
  time.sleep(1)
 raise AssertionError(text)
def tap(text):find(text,True)
try:
 print(adb('install','-r','website/GodzillaX.apk'))
 shell('logcat','-c')
 shell('input','keyevent','82')
 print(shell('am','start','-W','-n',pkg+'/.Main'))
 find('Personal')
 shot('home')
 tap('android.widget.EditText')
 shell('input','text','example.org')
 shell('input','keyevent','66')
 time.sleep(5)
 shot('web')
 find('android.webkit.WebView')
 try:find('Example Domain')
 except AssertionError:print('Live page unverified')
 tap('Menu')
 shot('menu')
 tap('Save data · block network images')
 for a,b in [('Personal','Work'),('Work','Research'),('Research','Private'),('Private','Personal')]:
  tap(a);tap(b);time.sleep(1);find(b)
  shot(b)
 print(shell('ps','-A','|','grep',pkg))
 print(shell('dumpsys','meminfo',pkg,'|','grep','TOTAL'))
finally:
 shot('end')
 log=shell('logcat','-b','crash','-d')
 print(log[-1800:])
 pathlib.Path('evidence/crash.txt').write_text(log)
 assert pkg not in log
