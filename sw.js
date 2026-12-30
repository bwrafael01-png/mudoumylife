const scope=self.registration.scope
const cacheName='meus-jogos:'+scope
const assets=['index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'].map(p=>new URL(p,scope).href)
self.addEventListener('install',event=>event.waitUntil(
 caches.open(cacheName).then(c=>c.addAll(assets)).then(()=>self.skipWaiting())
))
self.addEventListener('activate',event=>event.waitUntil(self.clients.claim()))
self.addEventListener('fetch',event=>{
 const url=new URL(event.request.url)
 url.search=''
 if(event.request.method!=='GET'||(url.href!==scope&&!assets.includes(url.href)))return
 const key=url.href===scope?assets[0]:url.href
 const task=caches.open(cacheName).then(async cache=>{
  try{
   const response=await fetch(key,{cache:'no-cache',signal:AbortSignal.timeout(4500)})
   if(response.ok){
    await cache.put(key,response.clone()).catch(()=>{})
    return response
   }
   return await cache.match(key)||response
  }catch{
   return await cache.match(key)||Response.error()
  }
 })
 event.respondWith(task)
})
