// node tools/face.mjs out.jpg cell name[:ex] … : big heads on white, to compare with the sheet
import {createCanvas} from '../src/engine.mjs'; import {who, label, CAST} from '../src/rig.mjs'; import fs from 'fs';
const [, , out, cell, ...a] = process.argv, C = +cell, k = Math.floor(1900 / C), c = createCanvas(C * k, C * Math.ceil(a.length / k)), x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 9999, 9999);
a.forEach((s, i) => { const [n, ex, z = 1] = s.split(':'), d = CAST[n], X = (i % k) * C, Y = (i / k | 0) * C, top = d.flow ? d.gy - d.h : d.top ?? d.gy - d.h, H = (d.neck[1] - top) * 1.25, S = C * .8 / H * z; x.save(); x.beginPath(); x.rect(X, Y, C, C); x.clip(); who(x, n, X + C / 2 + (d.cx - (d.flow ? d.tip[0] : d.neck[0])) * S, Y + C * .1 + (d.gy - top) * S, d.h * S, 1.3, {ex: ex || 'ok', still: 1, noblink: 1, mute: 1, noauto: 1}); x.restore(); label(x, s, X + C / 2, Y + C - 12, 16); });
fs.writeFileSync(out, c.toBuffer('image/jpeg', 92));
