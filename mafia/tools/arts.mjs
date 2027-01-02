// contact sheet of traced parts on bright green: node tools/arts.mjs out.png name...
import {createCanvas} from '@napi-rs/canvas'; import fs from 'fs'; import {art,drawArt} from '../src/engine.mjs';
const [o,...N]=process.argv.slice(2), C=Math.min(N.length,+(process.env.C||6)), S=+(process.env.S||330), c0=createCanvas(C*S,Math.ceil(N.length/C)*S), c=c0.getContext('2d'); c.fillStyle='#5f6'; c.fillRect(0,0,9999,9999);
N.forEach((n,i)=>{ const a=art(n), k=Math.min((S-10)/a.w,(S-10)/a.h); c.save(); c.translate((i%C)*S+5,Math.floor(i/C)*S+5); c.scale(k,k); drawArt(c,a); c.restore(); }); fs.writeFileSync(o,c0.toBuffer('image/png'));
