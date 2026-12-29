// node tools/events.mjs <out.json> <t0> <t1> : when every pop, puff, bang, step and cut happens, so the sound can follow the picture
import {createCanvas} from '../src/engine.mjs'; import {IM} from '../src/fx.mjs'; import {SHOTS, frame, shotAt} from '../src/film.mjs'; import fs from 'fs';
const [, , out, a, b] = process.argv, blank = createCanvas(192, 108), c = createCanvas(96, 54).getContext('2d'); for (let i = 1; i < 32; i++) for (const s of ['', 'B']) IM[String(i).padStart(2, '0') + s] = blank;
const L = {}, st = {}; let now = 0; globalThis.EV = (k, t, x = 960, s = '') => { if (k === 'step') { const cyc = Math.round(s / 1000) * 1000, n = s; if (st[cyc] !== n && now - (st['t' + cyc] ?? -9) > .12) { L['step' + now.toFixed(2)] = [k, now, 960, '']; st['t' + cyc] = now; } st[cyc] = n; return; } if (typeof t !== 'number' || now < t || now - t > .14) return; const id = k + t.toFixed(2) + (k === 'back' ? '' : s); L[id] ??= [k, +t.toFixed(3), Math.round(x), s]; };
for (let T = +a; T < +b; T += 1 / 15) { now = T; const u = T - SHOTS[shotAt(T)].t; if (u < .2) continue; try { frame(c, T, .05); } catch (e) { console.log('FAIL', T.toFixed(2), String(e).slice(0, 90)); } }
for (const s of SHOTS) if (s.t >= +a && s.t < +b) L['cut' + s.t] = ['cut', s.t, 960, s.tr ?? ''];
fs.writeFileSync(out, JSON.stringify(Object.values(L).sort((p, q) => p[1] - q[1]))); process.exit(0);
