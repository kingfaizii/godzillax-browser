const core=document.querySelector('#core'),fx=document.querySelector('audio')
let timer
core.onclick=()=>{
 clearTimeout(timer)
 core.classList.remove('live')
 void core.offsetWidth
 core.classList.add('live')
 fx.currentTime=0
 fx.play().catch(()=>{})
 timer=setTimeout(()=>core.classList.remove('live'),2050)
}
