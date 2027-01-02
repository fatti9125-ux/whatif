// helpers shared by the scene files
import * as k from './kit.mjs'; import * as P from './p.mjs';
const {K, cl, lerp, ss, ease, eo, ell, fill, line, curve, rr, glow, rnd, who, puff, INK, PI2, D, label, mul, all, star5, marks, txt, spring, at0} = k;
export const sin = Math.sin, cos = Math.cos, abs = Math.abs;
/** name, x, top of the figure, height */
export const M = (n, x, top, h, o) => [n, x, top + h, h, o];
export const note = (c, x, y, z, col, r = 0) => { c.save(); c.translate(x, y); c.rotate(r); c.scale(z, z); ell(c, -12, 24, 15, 11, col, -.3, 5); line(c, [[2, 22], [2, -30], [24, -22]], 9); line(c, [[2, 22], [2, -30], [24, -22]], 4, col); c.restore(); };
export const notes = (c, T, x, y, n = 6, col = '#ffd23c') => { for (let i = 0; i < n; i++) { const u = (T * .4 + i / n) % 1; c.save(); c.globalAlpha = sin(u * Math.PI); note(c, x + sin(u * 7 + i) * 60 + (i - n / 2) * 46, y - u * 330, 1.3, col, sin(u * 5 + i) * .4); c.restore(); } };
export const hearts = (c, T, x, y, n = 7, w = 150) => { for (let i = 0; i < n; i++) { const u = (T * .55 + i / n) % 1; c.save(); c.translate(x + sin(i * 2.1 + u * 4) * w, y - u * 380); P.heart(c, 1.1 * sin(u * Math.PI) + .01); c.restore(); } };
export const smoke = (c, T, x, y, q = 1, n = 9, col = '120,116,140', a = .9) => { for (let i = 0; i < n; i++) { const u = (T * .5 + i / n) % 1, r = (70 + u * 190) * q; c.save(); c.globalAlpha = a * sin(u * Math.PI); ell(c, x + sin(i * 2.4 + u * 3) * 90 * q, y - u * 520 * q, r * .62, r * .55, `rgb(${col})`); c.restore(); } };
/** the excuse badge, top left */
export const lev = (T0, n, s, d = 2.6) => (c, T) => { const q = spring(T, T0, 2.6, 9) * (1 - ease(T, T0 + d, T0 + d + .2)); if (T < T0 || q < .01) return; c.save(); c.font = '64px Lilita'; const w = c.measureText(s).width; c.translate(70, 60); c.rotate(-.03); c.scale(q, q); rr(c, 60, 0, w + 150, 100, 20, '#1c1438', 8); label(c, s, 150, 54, 64, '#fff', 'Lilita', 'left'); star5(c, 64, 50, 92, INK); star5(c, 64, 50, 78, '#ffd23c'); label(c, String(n), 64, 58, 62, INK); c.restore(); };
export const big = (c, s, T, t0, y = 940, z = 130, col = '#ffd23c', o = {}) => k.pop(c, s, o.x ?? 960, y, z, T, t0, {f: col, ...o});
/** someone sitting behind a desk */
export const dk = (n, x, y, h, o = {}) => (c, T) => { const Y = typeof y === 'function' ? y(T) : y; k.act(c, [n, x, Y, h, {air: 1, ...o}], T); const q = h / 800; P.desk(c, x, y - h * .33, 400, q); o.on?.(c, T, x, y - h * .33 - 20 * q, q); };
export const KIDS = ['p1', 'p3', 'p5', 'p6'];
/** a class seen from the front: list of [name, x, {pose}] behind desks; row y, size h */
export const row = (L, y, h, o = {}) => L.map(([n, x, q = {}], i) => dk(n, x, y, h, {seed: i * 17 + 3, noauto: 1, ...o, ...q}));
/** grabbing helper: a target for both hands that follows fn */
export const sweat = (c, T, x, y, n = 5, r0 = 300) => { for (let i = 0; i < n; i++) { const u = (T * .9 + i / n) % 1, a = -2.6 + i * .5; c.save(); c.globalAlpha = 1 - u; c.translate(x + cos(a) * (r0 + u * 130), y + sin(a) * (r0 * .8 + u * 90) + u * u * 120); fill(c, 'M0 -26 Q18 0 0 14 Q-18 0 0 -26Z', '#8fd6ff', 5, '#1f6fb5'); c.restore(); } };
export const speed = (c, T, dir = -1, a = .7, col = '#fff') => { for (let i = 0; i < 16; i++) { const u = (T * 2.6 + rnd(i)) % 1, x = dir < 0 ? 2200 - u * 2800 : -500 + u * 2800, y = 80 + rnd(i * 3) * 900; c.save(); c.globalAlpha = a; line(c, [[x, y], [x + 180 + rnd(i) * 200, y]], 7, col); c.restore(); } };
export const spotl = (c, x, y, r, a = .6) => { const g = c.createRadialGradient(x, y, r * .6, x, y, r * 1.5); g.addColorStop(0, 'rgba(20,10,50,0)'); g.addColorStop(1, `rgba(20,10,50,${a})`); c.fillStyle = g; c.fillRect(-300, -300, 2600, 1800); };
/** curved arrow label: a word that points at something */
export const tagA = (c, s, x, y, X, Y, T, t0, z = 84) => { const q = spring(T, t0, 2.8, 9); if (T < t0) return; c.save(); c.globalAlpha = cl(q); const mx = (x + X) / 2, my = Math.min(y, Y) - 60, u = ease(T, t0 + .05, t0 + .3), ex = lerp(x, X, u), ey = lerp(y, Y, u); curve(c, `M${x} ${y} Q${mx} ${my} ${ex} ${ey}`, 20); curve(c, `M${x} ${y} Q${mx} ${my} ${ex} ${ey}`, 10, '#ffd23c'); ell(c, ex, ey, 17, 17, '#ffd23c', 0, 6); c.restore(); txt(c, s, x, y, z, {s: q, r: -3}); };

/* ---- this film */
import * as Q from './q.mjs'; import {CAST} from './rig.mjs';
/** Tiko holds something heavy over his head. obj is drawn with its underside at 0,0 */
export const carry = (c, T, x, y, h, obj, o = {}) => { const s = h / CAST.tiko.h, b = o.b ? o.b(T) : sin(T * 2.6) * 5 * s, w = o.w || 124, Y = y - (CAST.tiko.gy - (o.at || 66)) * s + b; k.who(c, o.n || 'tiko', x, y, h, T, {L: 'lift', R: 'lift', toL: [x - w * s, Y + 10 * s], toR: o.one ? undefined : [x + w * s, Y + 10 * s], noauto: 1, ...o}); c.save(); c.translate(x + (o.dx || 0), Y); c.rotate((o.tilt ? o.tilt(T) : sin(T * 1.7) * 1.2) * D); obj(c, T, s); c.restore(); };
/** a drawing that draws itself: list of polylines, u 0..1 */
export const doodle = (c, L, u, w = 12, col = '#28324a') => { let n = L.reduce((a, l) => a + l.length - 1, 0) * cl(u); for (const l of L) { if (n <= 0) return; const q = l.slice(0, 1); for (let i = 1; i < l.length && n > 0; i++, n--) { const e = Math.min(1, n); q.push([lerp(l[i - 1][0], l[i][0], e), lerp(l[i - 1][1], l[i][1], e)]); } if (q.length > 1) line(c, q, w, col); } };
export const circ = (x, y, r, n = 14, a0 = -1.5, k = 1, ry = r) => Array.from({length: n + 1}, (_, i) => [x + cos(a0 + i / n * PI2 * k) * r, y + sin(a0 + i / n * PI2 * k) * ry]);
/** a soft cloud of thought with something in it */
export const think = (c, x, y, r, T, t0, fn, fx, fy, o = {}) => { const q = spring(T, t0, 2.6, 9) * (o.out ? 1 - ease(T, o.out, o.out + .15) : 1); if (T < t0 || q < .02) return; for (let i = 0; i < 3; i++) { const u = (i + .6) / 3.4; ell(c, lerp(fx, x, u), lerp(fy, y, u) + sin(T * 3 + i) * 4, (14 + i * 9) * q, (12 + i * 8) * q, '#fff', 0, 7); } at0(c, x, y, 0, q, () => { const S = [[-.72, .1, .42], [-.4, -.32, .46], [.1, -.44, .5], [.56, -.22, .46], [.74, .16, .4], [.36, .4, .44], [-.2, .44, .46]]; for (const [a, b, d] of S) ell(c, a * r * 1.25, b * r, d * r, d * r * .92, '#fff', 0, 15); for (const [a, b, d] of S) ell(c, a * r * 1.25, b * r, d * r, d * r * .92, '#fff'); ell(c, 0, 0, r * .9, r * .6, '#fff'); fn(c, T); }); };
/** the point `loc` of a figure put at X,Y on the screen: for close-ups of a badge, a pocket, a hand */
export const pin = (n, lx, ly, X, Y, q, o) => { const d = CAST[n]; return [n, X - (lx - d.cx) * q * (o?.f < 0 ? -1 : 1), Y + (d.gy - ly) * q, d.h * q, {air: 1, ...o}]; };
/** a television with a picture in it, 0,0 = middle of the screen, screen 620 x 400 */
export const telly = (c, x, y, q, fn) => { c.save(); c.translate(x, y); c.scale(q, q); rr(c, -350, -240, 700, 480, 30, '#2c2a44', 11); const p = new k.Path2D(); p.roundRect(-310, -200, 620, 400, 16); c.save(); c.clip(p); fn(c); c.restore(); fill(c, p, null, 8); rr(c, -120, 240, 240, 26, 8, '#1c1a34', 7); c.restore(); };
/** a picture 1920 x 1080 shrunk into a window w wide, middle at 0,0 */
export const inset = (c, w, fn) => { c.save(); c.scale(w / 1920, w / 1920); c.translate(-960, -540); fn(c); c.restore(); };
/** a phone screen, filling the frame: fn draws in a 1000-wide column round x = 960 */
export const phoneS = (c, T, a, b, fn) => { rays(c, a, b, T); rr(c, 420, -60, 1080, 1260, 90, '#1c1a34', 14); rr(c, 460, -40, 1000, 1240, 60, '#fff', 8); fn(c, T); };
const rays = k.rays;
/** an upright stick figure's worth of stolen money */
export const sack = (c, q = 1) => { c.save(); c.scale(q, q); fill(c, 'M-20 -60 Q-90 -10 -84 60 Q-76 104 0 104 Q76 104 84 60 Q90 -10 20 -60 L36 -92 L-36 -92Z', '#c8a878', 9); line(c, [[-30, -60], [30, -60]], 14); line(c, [[-28, -60], [28, -60]], 7, '#8a5c30'); label(c, '$', 0, 34, 92, INK); c.restore(); };
