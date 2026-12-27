// Cangkerang app disimpan terus. Video hanya disimpan apabila pengguna memilihnya.
const V='kelas-92df35ad',VC='kelas-video',S=["./", "moodle.json", "manifest.webmanifest", "buku/", "buku/b1.json", "buku/b2.json", "buku/b3.json", "buku/b4.json", "buku/b5.json", "ikon/192.png", "ikon/512.png", "fon/caveat-latin-700-normal.woff2", "fon/jetbrains-mono-latin-400-normal.woff2", "fon/jetbrains-mono-latin-600-normal.woff2", "fon/lexend-latin-400-normal.woff2", "fon/lexend-latin-500-normal.woff2", "fon/lexend-latin-700-normal.woff2", "fon/patrick-hand-latin-400-normal.woff2"];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(S.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('kelas-')&&x!==V&&x!==VC).map(x=>caches.delete(x)))).then(()=>clients.claim())));
async function video(q){
  const r=await (await caches.open(VC)).match(q.url);if(!r)return fetch(q);
  const h=q.headers.get('range');if(!h)return r;
  const b=await r.blob(),n=b.size,m=/bytes=(\d*)-(\d*)/.exec(h);
  let a=m&&m[1]?+m[1]:Math.max(0,n-(m?+m[2]:0)),z=m&&m[1]&&m[2]?Math.min(+m[2],n-1):n-1;
  if(a>=n)return new Response(null,{status:416,headers:{'Content-Range':`bytes */${n}`}});
  return new Response(b.slice(a,z+1,'video/mp4'),{status:206,headers:{'Content-Type':'video/mp4','Accept-Ranges':'bytes','Content-Range':`bytes ${a}-${z}/${n}`,'Content-Length':String(z-a+1)}})}
addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);
  if(q.method!=='GET'||u.origin!==location.origin)return;
  if(u.pathname.endsWith('.mp4')){if(q.headers.has('range')||q.destination==='video')e.respondWith(video(q));return}
  if(q.mode==='navigate'){const k=u.pathname.includes('/buku/')?'buku/':'./';e.respondWith(fetch(q).then(async r=>{if(r.ok)(await caches.open(V)).put(k,r.clone());return r}).catch(()=>caches.match(k)));return}
  if(u.pathname.endsWith('/moodle.json')){e.respondWith(fetch(q,{cache:'no-cache'}).then(async r=>{if(r.ok)(await caches.open(V)).put('moodle.json',r.clone());return r}).catch(()=>caches.match('moodle.json')));return}
  e.respondWith(caches.match(q).then(r=>r||fetch(q)))});
