import {createCanvas,img} from '../src/engine.mjs'; import {IM} from '../src/kit.mjs'; import {SHOTS,shotAt,frame,T0} from '../src/film.mjs';
const [,,a,b]=process.argv,c=createCanvas(64,36),x=c.getContext('2d'); let on=new Map(),ps=-1,n=0,bad=0; const now=new Set();
const end=(k,q)=>{ if(q.t1-q.t0>=1.2){n++; if(q.m<.9){bad++;console.log('shot',ps,k,q.t0.toFixed(1),q.t1.toFixed(1),q.nb?'(noblink set)':'');}} };
globalThis.__B=(name,sd,T,bl,up,nb,arc)=>{ const k=name+':'+sd; now.add(k); const q=on.get(k)||{t0:T,t1:T,m:0,nb}; q.t1=T; q.m=Math.max(q.m,bl,up>.8||Math.abs(arc)>.5?1:0); on.set(k,q); };
const fin=()=>{for(const[k,q]of on)end(k,q);on=new Map();};
for(let T=+a;T<+b;T+=1/15){const k=shotAt(T);if(k!==ps){fin();ps=k;for(const m of SHOTS[k].bg)IM[m]||=await img(m);} now.clear();x.reset?.();x.setTransform(1/30,0,0,1/30,0,0);frame(x,T);for(const[z,q]of on)if(!now.has(z)){end(z,q);on.delete(z);}}
fin(); console.log('range',a,b,'appearances',n,'without a blink',bad); process.exit(0);
