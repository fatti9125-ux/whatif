// node tools/walk.mjs <out.jpg> <name> [f]   a walk as a strip of frames; the red line marks a planted foot
import {createCanvas} from '../src/engine.mjs'; import {who, CAST} from '../src/rig.mjs'; import fs from 'fs';
const [, , out, ns, ff] = process.argv, N = ns.split(','), c = createCanvas(1920, 330 * N.length), x = c.getContext('2d'); x.fillStyle = '#cfe3ea'; x.fillRect(0, 0, 1920, 1500); const f = +(ff || 1);
N.forEach((n, j) => { for (let i = 0; i < 10; i++) { x.save(); x.translate(90 + i * 190, 305 + j * 330); x.save(); x.beginPath(); x.rect(-95, -300, 190, 325); x.clip(); const X = f * i * 13; x.translate(-X, 0); x.strokeStyle = '#e33'; x.lineWidth = 1; x.beginPath(); for (let k = -300; k < 400; k += 26) { x.moveTo(k, 0); x.lineTo(k, 12); } x.stroke(); who(x, n, X, 0, 270, i * .08, {walk: 1, f}); x.restore(); x.restore(); } });
fs.writeFileSync(out, c.toBuffer('image/jpeg', 90));
