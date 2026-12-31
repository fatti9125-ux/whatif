// node tools/line.mjs <out.jpg> [name]  line-up of the cast, or one character in every expression
import {createCanvas} from '../src/engine.mjs'; import {who, CAST, EX, ARM, label} from '../src/rig.mjs'; import fs from 'fs';
const [, , out, n] = process.argv, c = createCanvas(1920, n ? 1500 : 1300), x = c.getContext('2d'); x.fillStyle = '#cfe3ea'; x.fillRect(0, 0, 1920, 1500);
if (!n) { Object.keys(CAST).forEach((k, i) => { const X = 150 + (i % 7) * 270, Y = 620 + (i / 7 | 0) * 640; who(x, k, X, Y, 540, 1.3, {ex: 'happy', L: i % 2 ? 'down' : 'hip', R: ['down', 'up', 'shrug'][i % 3]}); label(x, k, X, Y + 20, 22); }); }
else Object.keys(EX).forEach((k, i) => { const X = 130 + (i % 8) * 236, Y = 460 + (i / 8 | 0) * 490, A = Object.keys(ARM); x.save(); who(x, n, X, Y, 440, 1.3, {ex: k, L: A[i % A.length], R: A[(i * 7 + 3) % A.length], f: n === 'zero' && i % 3 ? (i % 2 ? 1 : -1) : 0}); label(x, k + ' ' + A[i % A.length] + '/' + A[(i * 7 + 3) % A.length], X, Y + 18, 17); x.restore(); });
fs.writeFileSync(out, c.toBuffer('image/jpeg', 90));
