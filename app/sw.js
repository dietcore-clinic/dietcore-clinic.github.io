/* مركز دايت كور — service worker: offline shell */
var CACHE='dc-app-v4';
var FILES=['/app/','/app/index.html','/app/manifest.webmanifest','/app/icons/icon-192.png','/app/icons/icon-512.png','/app/icons/maskable-512.png','/logo-mark.png'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(FILES);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(keys){
    return Promise.all(keys.filter(function(k){return k!==CACHE;}).map(function(k){return caches.delete(k);}));
  }).then(function(){return self.clients.claim();}));
});
self.addEventListener('fetch',function(e){
  var req=e.request;
  if(req.method!=='GET')return;
  var url=new URL(req.url);
  if(url.origin!==location.origin)return;
  if(url.pathname.indexOf('/app/')!==0 && url.pathname!=='/logo-mark.png')return;
  var isDoc = req.mode==='navigate' || url.pathname==='/app/' || url.pathname==='/app/index.html';
  if(isDoc){
    /* network-first for the app page so a new version lands immediately */
    e.respondWith(
      fetch(req,{cache:'no-store'}).then(function(res){
        var copy=res.clone();
        caches.open(CACHE).then(function(c){c.put('/app/index.html',copy.clone());c.put(req,copy);});
        return res;
      }).catch(function(){return caches.match('/app/index.html');})
    );
    return;
  }
  e.respondWith(
    caches.match(req).then(function(hit){
      if(hit)return hit;
      return fetch(req).then(function(res){
        var copy=res.clone();
        caches.open(CACHE).then(function(c){c.put(req,copy);});
        return res;
      }).catch(function(){return caches.match('/app/index.html');});
    })
  );
});
