// node tools/zoom.mjs out.jpg h name:L:R[:ex[:v]] ...   big single figures
import {createCanvas} from '../src/engine.mjs'; import {who, label} from '../src/rig.mjs'; import fs from 'fs';
const [, , out, h, ...a] = process.argv, n = a.length, W = 1960, k = Math.ceil(n / 2) > 3 ? 5 : n, R = Math.ceil(n / k), c = createCanvas(W, R * (+h + 60)), x = c.getContext('2d'); x.fillStyle = '#cfe3ea'; x.fillRect(0, 0, W, 9999);
a.forEach((s, i) => { const [m, L, r, ex, v] = s.split(':'), X = W / k * (i % k + .5), Y = (i / k | 0) * (+h + 60) + +h + 25; x.save(); who(x, m, X, Y, +h, 1.3, {L: L || undefined, R: r || undefined, ex: ex || 'ok', v, walk: v === 'w' ? 1 : 0, ...(v === 'w' && m === 'fattiS' ? {v: undefined} : {})}); x.restore(); label(x, s, X, Y + 15, 18); });
fs.writeFileSync(out, c.toBuffer('image/jpeg', 90));
