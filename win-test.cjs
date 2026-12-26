const { _electron }=require('playwright-core'),fs=require('fs'),path=require('path'),assert=require('node:assert/strict')
const log=(...a)=>{console.log(...a);fs.appendFileSync('evidence/result.txt',a.join(' ')+'\n')}
const wait=ms=>new Promise(r=>setTimeout(r,ms))
async function run(){
 const app=await _electron.launch({executablePath:path.resolve('GodzillaX/GodzillaX.exe'),args:[],timeout:40000})
 const proc=app.process()
 try{
 const ui=await app.firstWindow({timeout:15000})
 ui.setDefaultTimeout(6000)
 const state=()=>app.evaluate(({BrowserWindow})=>BrowserWindow.getAllWindows()[0].contentView.children.map(v=>({visible:v.getVisible(),url:v.webContents.getURL(),id:v.webContents.id})))
 const active=async()=> (await state()).find(x=>x.visible)
 const js=code=>app.evaluate(({BrowserWindow},code)=>BrowserWindow.getAllWindows()[0].contentView.children.find(v=>v.getVisible()).webContents.executeJavaScript(code),code)
 const click=async s=>{await ui.click(s);await wait(400)}
 const tab=i=>click('header button:nth-of-type('+i+')')
 const go=async url=>{await ui.fill('form input',url);await ui.press('form input','Enter');await wait(1500)}
 const shot=async n=>fs.writeFileSync('evidence/'+n+'.png',await app.evaluate(async({BrowserWindow})=>(await BrowserWindow.getAllWindows()[0].capturePage()).toPNG()))
 const mem=async()=>log('MiB summed working sets',await app.evaluate(({app})=>Math.round(app.getAppMetrics().reduce((n,x)=>n+x.memory.workingSetSize,0)/1024)))
 const loaded=async()=>{
 log('View',JSON.stringify(await state()),await ui.innerText('#note'))
 if(await active())log('page',await js("document.title+' '+document.body?.innerText.slice(0,140)"))
 for(let i=0;i<25;i++){if((await active())?.url==='https://example.org/'&&await js('document.title==="Example Domain" && document.body?.innerText.includes("documentation")'))return;await wait(500)}await shot('error');log('Error screen',JSON.stringify(await state()),await ui.innerText('#note'));throw Error('HTTPS load failed')}
 await ui.waitForSelector('#search');log('Launch',await ui.title());await shot('home')
 await go('http://example.org');assert.equal((await state()).length,0);log('PASS HTTP rejected')
 await go('example.org');await loaded();log('PASS live HTTPS');await mem()
 fs.writeFileSync('evidence/live.png',await app.evaluate(async({BrowserWindow})=>(await BrowserWindow.getAllWindows()[0].contentView.children[0].webContents.capturePage()).toPNG()))
 const first=await active();await js("localStorage.gx='personal';window.marker=123")
 for(let i of [2,3,4]){
  await tab(i);await go('example.org');await loaded();assert.equal(await js('localStorage.gx || null'),null);log('PASS isolated space',i)
 }
 await mem();await js("localStorage.gx='private';document.cookie='gx=private'")
 await click('[data-key=close]');await wait(1200);await go('example.org');await loaded()
 assert.equal(await js("localStorage.gx || document.cookie || null"),null);log('PASS private clear')
 await click('[data-key=close]');await tab(1)
 assert.equal((await active()).id,first.id);assert.equal(await js('window.marker'),123);log('PASS original page retained')
 await click('[data-key=panel]');assert(await ui.isVisible('aside'));await click('[data-key=panel]');log('PASS AI panel')
 await click('[data-key=lean]');log(await ui.innerText('[data-key=lean]'))
 await tab(5);await go('example.org');await wait(1500);log('Tor',await ui.innerText('#note'));assert(!await active())
 await tab(1);await wait(10000);assert.equal(await js('window.marker'),123);log('PASS idle')
 }finally{await app.close();log('Exit',proc.exitCode)}
}
run().catch(e=>{log(e.stack);process.exitCode=1})
