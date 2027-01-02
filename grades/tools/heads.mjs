// node tools/heads.mjs outprefix cell half : every whole-pose figure's head, big (neutral, then another face), to catch missing outlines and clipped tips
import {createCanvas} from '../src/engine.mjs'; import {who, label, CAST} from '../src/rig.mjs'; import fs from 'fs';
const [, , out, cell = 480, half = 105, joint] = process.argv, C = +cell, N = Object.keys(CAST).filter(k => joint ? !CAST[k].flow : CAST[k].flow), per = 8;
for (let p = 0; p * per < N.length; p++) { const c = createCanvas(C * 4, C * 2 * 2), x = c.getContext('2d'); x.fillStyle = '#ffd9ec'; x.fillRect(0, 0, 9999, 9999);
  N.slice(p * per, p * per + per).forEach((n, i) => ['ok', joint ? 'panic' : 'shock'].forEach((ex, j) => { const d = CAST[n], X = (i % 4) * C, Y = (i / 4 | 0) * C * 2 + j * C, s = C / 2 / +half; x.save(); x.beginPath(); x.rect(X, Y, C, C); x.clip(); const q = {ex, mute: 1, still: 1, noblink: 1}; who(x, n, X + C / 2 + (d.cx - (d.tip || d.neck)[0]) * s, Y + C * .45 + (d.gy - (d.tip ? d.tip[1] * .7 + d.neck[1] * .3 : d.neck[1] - 60)) * s, d.h * s, 1.3, q); label(x, n, X + 60, Y + 20, 22); x.restore(); }));
  fs.writeFileSync(`${out}${p}.jpg`, c.toBuffer('image/jpeg', 90)); }
