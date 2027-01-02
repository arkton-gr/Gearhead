// Λειτουργία χωρίς ίντερνετ. Σελίδα και ερωτήσεις: πρώτα από το δίκτυο, ώστε να έρχονται οι αλλαγές. Εικόνες, γραμματοσειρές: από την αποθήκη.
const V="gearhead-20",FILES=["./", "privacy.html", "terms.html", "questions.js", "sound.js", "manifest.webmanifest", "fonts/greek.woff2", "fonts/latin.woff2", "fonts/latin-ext.woff2", "img/logo.webp", "img/rear.webp", "img/c-all.webp", "img/c-eng.webp", "img/c-pic.webp", "img/c-tech.webp", "img/c-race.webp", "img/c-hist.webp", "img/c-model.webp", "img/c-num.webp", "img/c-film.webp", "img/g/p-red.webp", "img/drift.mp4", "img/drift-end.webp", "img/intro.mp4", "img/intro-start.webp", "img/favicon.png", "img/icon-192.png", "img/icon-512.png", "img/I3.webp", "img/I4.webp", "img/I5.webp", "img/I6.webp", "img/V6.webp", "img/V8.webp", "img/V10.webp", "img/V12.webp", "img/B4.webp", "img/B6.webp", "img/W16.webp", "img/R.webp"];
self.addEventListener("install",e=>e.waitUntil(caches.open(V).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:"reload"})))).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("gearhead-")&&x!=V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request,u=new URL(r.url);if(r.method!="GET"||u.origin!=location.origin||!u.href.startsWith(self.registration.scope))return;
  const key=r.mode=="navigate"&&/(\/|index\.html)$/.test(u.pathname)?new URL("./",self.registration.scope).href:r,hit=()=>caches.match(key,{ignoreSearch:true});
  // βίντεο: το Safari ζητά κομμάτια (Range) και θέλει απάντηση 206
  if(/\.mp4$/.test(u.pathname)){e.respondWith(hit().then(async x=>{if(!x)return fetch(r);const m=/bytes=(\d*)-(\d*)/.exec(r.headers.get("range")||"");if(!m)return x;const b=await x.arrayBuffer(),n=b.byteLength;let a=m[1]?+m[1]:n-+m[2],z=m[1]&&m[2]?Math.min(+m[2],n-1):n-1;a=Math.max(0,a);
    if(a>z)return new Response(null,{status:416,headers:{"Content-Range":`bytes */${n}`}});return new Response(b.slice(a,z+1),{status:206,headers:{"Content-Type":"video/mp4","Accept-Ranges":"bytes","Content-Range":`bytes ${a}-${z}/${n}`,"Content-Length":String(z-a+1)}})}));return}
  if(/\/(img|fonts)\//.test(u.pathname)){e.respondWith(hit().then(x=>x||fetch(r).then(y=>{if(y.ok&&u.pathname.includes("/img/g/")){const c=y.clone();e.waitUntil(caches.open(V).then(k=>k.put(r,c)))}return y})));return}
  e.respondWith(new Promise((ok,no)=>{let done=0;const give=x=>{if(x&&!done){done=1;ok(x)}return done};
    const t=setTimeout(()=>hit().then(give),2500);
    fetch(r,{cache:"no-cache"}).then(x=>{clearTimeout(t);if(x.ok){const c=x.clone();e.waitUntil(caches.open(V).then(k=>k.put(key,c)));give(x)}else hit().then(y=>give(y||x))},er=>{clearTimeout(t);hit().then(y=>give(y)||no(er))})}))});

// ειδοποιήσεις: το κείμενο έρχεται από τον server, το πάτημα ανοίγει το παιχνίδι
self.addEventListener("push",e=>{let d={};try{d=e.data.json()}catch{}e.waitUntil(self.registration.showNotification(d.t||"Gearhead",{body:d.b||"",icon:"img/icon-192.png",tag:d.k||"gh",data:d.u||"./"}))});
self.addEventListener("notificationclick",e=>{e.notification.close();const u=new URL(e.notification.data||"./",self.registration.scope),ok=u.href.startsWith(self.registration.scope);
  e.waitUntil(clients.matchAll({type:"window",includeUncontrolled:true}).then(w=>{const c=w.find(x=>x.url.startsWith(self.registration.scope));if(c){if(u.search=="?go=day")c.postMessage("day");return c.focus()}return clients.openWindow(ok?u.href:self.registration.scope)}))});
