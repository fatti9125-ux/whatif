// node tools/edges.mjs   shots where the camera looks past the edge of a background
import {createCanvas, img} from '../src/engine.mjs'; import {IM} from '../src/fx.mjs'; import {SHOTS, shotAt, frame} from '../src/film.mjs';
const c = createCanvas(320, 180), x = c.getContext('2d'), M = {}; let k = 0; globalThis.EDGE = (n, l, t, r, b) => { const m = M[k] ??= {n, l: 0, t: 0, r: 0, b: 0}; m.l = Math.max(m.l, -l); m.t = Math.max(m.t, -t); m.r = Math.max(m.r, r - 1920); m.b = Math.max(m.b, b - 1080); };
for (let T = 0; T < 182; T += .2) { k = shotAt(T); const q = SHOTS[k]; for (const b of ['02B', ...q.bg, ...(SHOTS[k - 1]?.bg ?? [])]) IM[b] ??= await img(b); x.save(); frame(x, T, 1 / 6); x.restore(); }
for (const i in M) { const m = M[i], v = [m.l, m.t, m.r, m.b].map(Math.round); if (Math.max(...v) > 6) console.log(SHOTS[i].t ?? SHOTS[i].t0 ?? i, m.n, 'past left/top/right/bottom', v.join(' ')); } process.exit(0);
