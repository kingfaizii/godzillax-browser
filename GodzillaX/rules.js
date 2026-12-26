const ads=['doubleclick.net','googlesyndication.com','googleadservices.com','adnxs.com','amazon-adsystem.com','taboola.com','outbrain.com','criteo.com','google-analytics.com']
function allowed(s){
 try{const u=new URL(s);return u.protocol==='https:'&&!u.username&&!u.password}catch{return false}
}
function address(s){
 s=s.trim()
 if(!s)return ''
 if(!/\s/.test(s)&&s.includes('.')&&!s.includes('://'))s='https://'+s
 if(allowed(s))return new URL(s).href
 if(/^\w+:/.test(s))throw Error('Only HTTPS addresses are supported')
 return 'https://duckduckgo.com/?q='+encodeURIComponent(s)
}
function blocked(s){
 const host=new URL(s).hostname.replace(/\.$/,'')
 return ads.some(d=>host===d||host.endsWith('.'+d))
}
module.exports={allowed,address,blocked}
