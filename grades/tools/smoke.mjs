// draws the whole film every .4 s at tiny size and lists the moments that throw   node tools/smoke.mjs [from to]
import {createCanvas, img} from '../src/engine.mjs'; import {IM} from '../src/kit.mjs'; import {SHOTS, shotAt, frame, T0, T1} from '../src/film.mjs';
const c = createCanvas(192, 108), x = c.getContext('2d'), a = +(process.argv[2] ?? T0), b = +(process.argv[3] ?? T1); const bad = {};
for (let T = a; T < b; T += .4) { const i = shotAt(T); for (const k of SHOTS[i].bg) IM[k] ||= await img(k); x.reset?.(); x.setTransform(.1, 0, 0, .1, 0, 0); try { frame(x, T); } catch (e) { bad[i] ||= T.toFixed(1) + ' ' + e.message; } }
console.log(Object.keys(bad).length ? bad : 'ok ' + a + '-' + b); process.exit(0);
