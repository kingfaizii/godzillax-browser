const core=document.querySelector('#core'),sound=document.querySelector('#sound'),fx=document.querySelector('audio')
let timer
function updateSound(){
 sound.textContent=fx.muted?'SFX OFF':'SFX ON'
 sound.setAttribute('aria-pressed',String(fx.muted))
 core.setAttribute('aria-label','Play atomic pulse'+(fx.muted?'':' with sound'))
}
sound.onclick=()=>{fx.muted=!fx.muted;updateSound()}
core.onclick=()=>{
 clearTimeout(timer)
 core.classList.remove('live')
 void core.offsetWidth
 core.classList.add('live')
 fx.pause()
 if(!fx.muted){
  fx.currentTime=0
  fx.play().catch(e=>{if(e.name!=='AbortError'){fx.muted=true;updateSound()}})
 }
 timer=setTimeout(()=>core.classList.remove('live'),2050)
}
