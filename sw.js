// Uso sem internet. A página vem da rede quando há conexão (para receber atualizações) e do aparelho quando não há.
// Os outros arquivos abrem do aparelho e se atualizam por trás.
const CACHE='rosario-10';
const BASE=['./','manifest.webmanifest','icones/icone-192.png','fontes/marcellus.woff2','fontes/literata.woff2','fontes/literata-italico.woff2','arte/ini.webp',
  ...['elo','cruz','cruz-sombra','medalha','medalha-sombra','pai','maria'].map(n=>`terco/${n}.webp`)];
const RESTO=['g','d','l'].flatMap(s=>[`terco/${s}-a.webp`,...[0,1,2,3,4].map(i=>`arte/${s}${i}.webp`)]).concat(['d0b','d1b','d2b','d2c','d3b','d3c','d4b','d4c','g0b','g1b','g2b','g2c','g3b','g4b','inib','l0b','l1b','l2b','l3b','l4b'].map(n=>`arte/${n}.webp`));
addEventListener('install',e=>{skipWaiting();e.waitUntil(caches.open(CACHE).then(c=>c.addAll(BASE)))});
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('rosario-')&&n!==CACHE).map(n=>caches.delete(n)))).then(()=>clients.claim())));
// As gravuras dos outros mistérios são guardadas depois que a página já abriu
addEventListener('message',e=>{if(e.data==='tudo')e.waitUntil(caches.open(CACHE).then(c=>Promise.all(RESTO.map(async u=>{if(!await c.match(u))await c.add(u).catch(()=>{})}))))});
addEventListener('fetch',e=>{const r=e.request;
  if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  const net=()=>fetch(r).then(async a=>{if(a.ok)await(await caches.open(CACHE)).put(r.mode==='navigate'?'./':r,a.clone());return a});
  if(r.mode==='navigate')e.respondWith(net().catch(()=>caches.match('./')));
  else e.respondWith(caches.match(r).then(h=>{const n=net();if(h){e.waitUntil(n.catch(()=>{}));return h}return n}))});
