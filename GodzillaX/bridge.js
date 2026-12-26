const {contextBridge,ipcRenderer}=require('electron')
contextBridge.exposeInMainWorld('browser',{send:(k,v)=>ipcRenderer.send('action',k,v),listen:f=>ipcRenderer.on('state',(_,s)=>f(s))})
