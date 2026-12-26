const $=s=>document.querySelector(s),input=$('input'),tabs=[...document.querySelectorAll('header button')].slice(0,5)
tabs.forEach((t,i)=>t.onclick=()=>browser.send('switch',i))
document.querySelectorAll('[data-key]').forEach(t=>t.onclick=()=>browser.send(t.dataset.key))
$('form').onsubmit=e=>{e.preventDefault();const value=input.value;input.blur();browser.send('go',value)}
let last=-1,currentURL=''
 $('form button:last-child').onmousedown=e=>e.preventDefault()
input.onblur=()=>{input.value=currentURL}
browser.listen(s=>{
 currentURL=s.url
 $('[data-key=lean]').textContent='Text mode · '+(s.lean?'On':'Off')
 if(last!==s.id||document.activeElement!==input)input.value=s.url
 if(last!==s.id)$("#search").value=""
 document.body.classList.toggle('private',s.id>=3)
 $('[data-key=panel]').disabled=s.id>=3
 $('h1').textContent=s.id===4?'Tor proxy':s.id>=3?'Private browsing':'Explore the web'
 $('[data-key=close]').title=s.id>=3?'End private session and clear data':'Close page and go home'
 $('[data-key=close]').textContent=s.id>=3?'End private':'⌂'
 $('#torinfo').hidden=s.id!==4
 last=s.id
 tabs.forEach((t,i)=>t.classList.toggle('active',i===s.id))
 $('small').textContent=['PERSONAL','WORK','RESEARCH','INCOGNITO','TOR PROXY'][s.id]+' SPACE'
 tabs.forEach((t,i)=>t.textContent=['Personal','Work','Research','Incognito','Tor'][i]+(s.sleep[i]?' ☾':''))
 $('#resume').hidden=!s.sleep[s.id]
 $('#lite').classList.toggle('on',s.lite)
 $('#lite').textContent='◒ Lite · '+(s.lite?'On':'Off')
 $('aside').hidden=!s.panel
 $('main').style.marginRight=s.panel?'320px':'0'
 $('#answer').textContent=s.answer
 $('label').textContent=s.count+' blocked'
 $('footer span').textContent=s.note
})
function search(){
 browser.send('go',$('#search').value)
 $('#search').value=''
}
$('#find').onclick=search
$('#search').onkeydown=e=>{if(e.key==='Enter')search()}
document.querySelectorAll('section button').forEach((t,i)=>t.onclick=()=>browser.send('go',['google.com','youtube.com','github.com','wikipedia.org'][i]))

$('#creator').onclick=()=>browser.send('go','https://www.instagram.com/king.faiziii/')
