// A small 2D animation engine on Skia. Characters are traced vector drawings that are BENT every frame
// (their outline points move), so there are no separate limbs that could come apart at a joint.
import {createCanvas, loadImage, GlobalFonts, Path2D} from '@napi-rs/canvas';
import fs from 'fs'; import path from 'path'; import {fileURLToPath} from 'url';
export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const F = ROOT + '/node_modules/@fontsource/';
for (const [f, n] of [['lilita-one/files/lilita-one-latin-400-normal.woff2', 'Lilita'], ['bangers/files/bangers-latin-400-normal.woff2', 'Bangers'], ['fredoka/files/fredoka-latin-700-normal.woff2', 'Fredoka'], ['special-elite/files/special-elite-latin-400-normal.woff2', 'Elite'], ['patrick-hand/files/patrick-hand-latin-400-normal.woff2', 'Patrick']]) { if (!fs.existsSync(F + f)) throw Error("font missing: " + F + f); GlobalFonts.registerFromPath(F + f, n); }
export const INK = '#12040f', PI2 = Math.PI * 2, D = Math.PI / 180;
/* ---------- maths */
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, u) => a + (b - a) * u, ss = u => { u = cl(u); return u * u * (3 - 2 * u); };
export const ease = (T, a, b) => ss((T - a) / (b - a));
export const eo = (T, a, b) => 1 - Math.pow(1 - cl((T - a) / (b - a)), 3), ei = (T, a, b) => Math.pow(cl((T - a) / (b - a)), 3);
export const back = (T, a, b, k = 1.9) => { globalThis.EV?.('back', a); const u = cl((T - a) / (b - a)); return u <= 0 ? 0 : 1 + (k + 1) * Math.pow(u - 1, 3) + k * Math.pow(u - 1, 2); };
/** damped spring 0 -> 1 starting at a; f = wobbles per second, d = damping */
export const spring = (T, a, f = 3.2, d = 7) => T <= a ? 0 : 1 - Math.exp(-d * (T - a)) * Math.cos((T - a) * f * PI2);
export const hit = (T, a, f = 5, d = 8) => T <= a ? 0 : Math.exp(-d * (T - a)) * Math.sin((T - a) * f * PI2); // a jolt that rings out
export const rnd = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const noise = (t, s = 0) => Math.sin(t * 1.7 + s * 9.1) * .5 + Math.sin(t * 2.9 + s * 3.3) * .3 + Math.sin(t * 5.3 + s * 5.7) * .2;
/** keyframes [[t, value(s), blend seconds]] : holds, then eases into each new pose with a touch of overshoot */
export const kf = (T, K, over = .12) => { let i = 0; while (i < K.length - 1 && T >= K[i + 1][0]) i++; const cur = K[i][1]; if (!i) return cur; const d = K[i][2] ?? .22, u = cl((T - K[i][0]) / d), prev = K[i - 1][1]; const e = u >= 1 ? 1 : ss(u) + Math.sin(u * Math.PI) * over * u; const m = (a, b) => typeof b === 'number' ? lerp(typeof a === 'number' ? a : 0, b, e) : Array.isArray(b) ? b.map((q, j) => m(a?.[j] ?? 0, q)) : b && typeof b === 'object' ? Object.fromEntries([...new Set([...Object.keys(a || {}), ...Object.keys(b)])].map(k => [k, m(a?.[k] ?? 0, b[k] ?? 0)])) : b; return m(prev, cur); };
/* ---------- art */
const AC = new Map(), ART = ROOT + '/art/';
export const art = n => { let a = AC.get(n); if (a) return a; const s = fs.readFileSync(ART + n + '.svg', 'utf8'); const [, w, h] = s.match(/<svg[^>]*width="([\d.]+)"[^>]*height="([\d.]+)"/); a = {n, w: +w, h: +h, p: []};
  for (const m of s.matchAll(/<path d="([^"]+)"([^>]*)>/g)) { const fill = m[2].match(/fill="([^"]+)"/)[1], tr = m[2].match(/translate\(([-\d.]+)[ ,]+([-\d.]+)\)/), tx = tr ? +tr[1] : 0, ty = tr ? +tr[2] : 0, ops = [], pts = []; let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    for (const c of m[1].matchAll(/([MLCZ])([^MLCZ]*)/g)) { ops.push(c[1]); const v = (c[2].match(/-?[\d.]+/g) || []).map(Number); if (c[1] === 'C') for (let i = 6; i < v.length; i += 6) ops.push('C'); if (c[1] === 'L') for (let i = 2; i < v.length; i += 2) ops.push('L'); for (let i = 0; i < v.length; i += 2) { const x = v[i] + tx, y = v[i + 1] + ty; pts.push(x, y); x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); } }
    a.p.push({fill, ops, pts: Float32Array.from(pts), b: [x0, y0, x1, y1]}); }
  const bx = a.p.reduce((q, p) => [Math.min(q[0], p.b[0]), Math.min(q[1], p.b[1]), Math.max(q[2], p.b[2]), Math.max(q[3], p.b[3])], [1e9, 1e9, -1e9, -1e9]); a.b = bx; AC.set(n, a); return a; };
/* ---------- deformers. Each one maps a point of the drawing. Applied in order (hand first, then arm, then body). */
export const W = {
  /** everything past pivot c in direction (tx,ty) turns by a degrees; s = softness of the bend, wd = half width of the limb (points further away do not move) */
  bend: (c, tip, a, s = 60, wd = 0, sc = 1) => { const dx = tip[0] - c[0], dy = tip[1] - c[1], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L; a *= D; return (x, y) => { const px = x - c[0], py = y - c[1], al = px * ux + py * uy, la = Math.abs(px * uy - py * ux); let w = ss((al + s) / (2 * s)); if (wd) w *= 1 - ss((la - wd) / (wd * .5)); if (w <= 0) return null; const q = a * w, co = Math.cos(q), si = Math.sin(q), k = 1 + (sc - 1) * w; return [c[0] + (px * co - py * si) * k, c[1] + (px * si + py * co) * k]; }; },
  /** move / scale a soft ellipse of the drawing: blinks, mouths, cheeks, eyes */
  blob: (c, rx, ry, sx, sy, dx = 0, dy = 0, soft = .45) => (x, y) => { const e = Math.hypot((x - c[0]) / rx, (y - c[1]) / ry); if (e > 1 + soft) return null; const w = 1 - ss((e - 1) / soft); return [x + ((x - c[0]) * (sx - 1) + dx) * w, y + ((y - c[1]) * (sy - 1) + dy) * w]; },
  /** head and everything above the neck line: turn, move, scale */
  head: (c, a, s = 70, dx = 0, dy = 0, sc = 1) => { a *= D; return (x, y) => { const w = ss((c[1] - y + s) / (2 * s)); if (w <= 0) return null; const q = a * w, co = Math.cos(q), si = Math.sin(q), px = x - c[0], py = y - c[1], k = 1 + (sc - 1) * w; return [c[0] + (px * co - py * si) * k + dx * w, c[1] + (px * si + py * co) * k + dy * w]; }; },
  /** squash and stretch from the feet; keeps the volume */
  squash: (base, k, cx = 1024) => (x, y) => [cx + (x - cx) * (1 - k * .8), base + (y - base) * (1 + k)],
  /** the whole body curves like a blade of grass */
  sway: (base, h, amt) => (x, y) => { const u = cl((base - y) / h, 0, 1.4); return [x + amt * u * u, y + Math.abs(amt) * u * .06]; },
  /** a travelling wave along a tail / neck / hair: grows from c outwards */
  wave: (c, tip, amp, ph, len = 500, r = 9999) => { const dx = tip[0] - c[0], dy = tip[1] - c[1], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L; return (x, y) => { const px = x - c[0], py = y - c[1], al = px * ux + py * uy, la = Math.abs(px * uy - py * ux); if (al <= 0 || la > r) return null; const w = ss(al / L) * (1 - ss((la - r * .7) / (r * .3))), o = Math.sin(ph - al / len * PI2) * amp * w; return [x - uy * o, y + ux * o]; }; },
  box: (x0, y0, x1, y1, f, soft = 40) => (x, y) => { const w = ss((x - x0 + soft) / soft) * ss((x1 + soft - x) / soft) * ss((y - y0 + soft) / soft) * ss((y1 + soft - y) / soft); if (w <= 0) return null; const q = f(x, y); return q ? [lerp(x, q[0], w), lerp(y, q[1], w)] : null; },
};
export const warp = (L, x, y) => { for (const f of L) { const q = f(x, y); if (q) { x = q[0]; y = q[1]; } } return [x, y]; };
/** mv: [{b:[x0,y0,x1,y1], dx, dy, sc}] whole colour shapes that lie inside a box move rigidly (pupils) */
export const drawArt = (c, a, L = [], {mv = [], hide, tint} = {}) => { if (typeof a === 'string') a = art(a); for (const p of a.p) { if (hide && hide(p)) continue; const P = p.pts, n = P.length; let ox = 0, oy = 0; for (const m of mv) if (p.b[0] >= m.b[0] && p.b[1] >= m.b[1] && p.b[2] <= m.b[2] && p.b[3] <= m.b[3]) { ox = m.dx; oy = m.dy; break; } c.beginPath(); let i = 0; const g = () => { let x = P[i++] + ox, y = P[i++] + oy; for (const f of L) { const q = f(x, y); if (q) { x = q[0]; y = q[1]; } } return [x, y]; };
    for (const o of p.ops) { if (o === 'M') { const q = g(); c.moveTo(q[0], q[1]); } else if (o === 'L') { const q = g(); c.lineTo(q[0], q[1]); } else if (o === 'C') { const q = g(), r = g(), s = g(); c.bezierCurveTo(q[0], q[1], r[0], r[1], s[0], s[1]); } else c.closePath(); }
    c.fillStyle = tint ? tint(p.fill) : p.fill; c.fill(); } };
/* ---------- pictures */
const IC = new Map(); export const img = async n => { if (IC.has(n)) return IC.get(n); if (IC.size > 5) IC.delete(IC.keys().next().value); const i = await loadImage((process.env.BGDIR || ROOT + '/bg') + '/' + n + '.jpg'); IC.set(n, i); return i; };
export {createCanvas, Path2D};
