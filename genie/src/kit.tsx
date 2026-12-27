import React from 'react';
/** Small animation toolkit: easing, keyframes, IK, seam-free limbs, blendable hands. */
export const INK = '#210845';
export type P = [number, number];
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const cl = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const ease = (t: number, a: number, b: number) => { const u = cl((t - a) / (b - a)); return u * u * (3 - 2 * u); };
export const back = (t: number, a: number, b: number, k = 1.7) => { const u = cl((t - a) / (b - a)); const v = u - 1; return u <= 0 ? 0 : u >= 1 ? 1 : 1 + (k + 1) * v * v * v + k * v * v; };
export const spring = (t: number, a: number, f = 3.2, d = 7) => { const u = t - a; return u <= 0 ? 0 : 1 - Math.exp(-d * u) * Math.cos(f * 2 * Math.PI * u); };
export const rnd = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const wob = (t: number, s = 0) => (Math.sin(t * 1.7 + s) + Math.sin(t * 2.9 + s * 2.1) * .5) / 1.5;
const mixv = (a: any, b: any, u: number): any => {
  if (typeof a === 'number' && typeof b === 'number') return lerp(a, b, u);
  if (Array.isArray(a) && Array.isArray(b)) return a.map((v, i) => mixv(v, b[i] ?? v, u));
  if (a && b && typeof a === 'object' && typeof b === 'object') { const o: any = {...a}; for (const k of Object.keys(b)) o[k] = k in a ? mixv(a[k], b[k], u) : b[k]; return o; }
  return u < .5 ? a : b;
};
/** keyframes: [[time, value, blendSeconds?], ...] — value is reached at `time`, blend starts `blend` earlier; slight overshoot */
export const kf = (t: number, k: any[], bk = .9): any => {
  let v = k[0][1];
  for (let i = 1; i < k.length; i++) { const [at, val, bl = .22] = k[i]; if (t <= at - bl) break; const u = typeof val === 'object' ? ease(t, at - bl, at + bl) : back(t, at - bl, at, bk); /* arm poses glide in and out over twice the time */ v = mixv(v, val, u); if (typeof val === 'object') { const was = v.hand, sw = was === 'none' ? .1 : val.hand === 'none' ? .9 : .5; /* a hand shows the moment it leaves its resting place */ if (u > sw) for (const q of Object.keys(val)) if (typeof val[q] === 'string') v = {...v, [q]: val[q]}; } }
  return v;
};
export const ik = (S: P, H: P, l1: number, l2: number, bend: number): [P, P] => {
  let dx = H[0] - S[0], dy = H[1] - S[1], D = Math.hypot(dx, dy) || .001; const M = (l1 + l2) * .995;
  if (D > M) { dx *= M / D; dy *= M / D; D = M; }
  const h: P = [S[0] + dx, S[1] + dy]; const a = (l1 * l1 - l2 * l2 + D * D) / (2 * D); const b = Math.sqrt(Math.max(0, l1 * l1 - a * a));
  return [[S[0] + dx / D * a - dy / D * b * bend, S[1] + dy / D * a + dx / D * b * bend], h];
};
const f1 = (n: number) => Math.round(n * 10) / 10;
export const limbPath = (S: P, E: P, H: P, r = .45) => { const a: P = [lerp(E[0], S[0], r), lerp(E[1], S[1], r)], b: P = [lerp(E[0], H[0], r), lerp(E[1], H[1], r)]; return `M${f1(S[0])} ${f1(S[1])}L${f1(a[0])} ${f1(a[1])}Q${f1(E[0])} ${f1(E[1])} ${f1(b[0])} ${f1(b[1])}L${f1(H[0])} ${f1(H[1])}`; };
export const St: React.FC<{d: string; c?: string; w: number; cap?: any; o?: number; tr?: string}> = ({d, c = INK, w, cap = 'round', o, tr}) => <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinecap={cap} strokeLinejoin="round" opacity={o} transform={tr} />;
export const Sh: React.FC<{d: string; f: string; lw?: number; c?: string; o?: number; tr?: string}> = ({d, f, lw = 11, c = INK, o, tr}) => <path d={d} fill={f} stroke={lw ? c : 'none'} strokeWidth={lw} strokeLinejoin="round" strokeLinecap="round" opacity={o} transform={tr} />;
/** variable width limb: smooth centreline through pts, half-widths w */
export const vtube = (pts: P[], w: number[], cap0 = true, cap1 = true) => {
  const n = pts.length, at = (i: number) => pts[cl(i, 0, n - 1)]; const C: P[] = [], W: number[] = [];
  for (let i = 0; i < n - 1; i++) for (let k = 0; k < 9; k++) { const u = k / 9, a = at(i - 1), b = at(i), c = at(i + 1), d = at(i + 2);
    const q = (j: 0 | 1) => .5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u * u * u);
    C.push([q(0), q(1)]); const e = u * u * (3 - 2 * u); W.push(lerp(w[i], w[i + 1], e)); }
  C.push(pts[n - 1]); W.push(w[n - 1]); const L: string[] = [], R: string[] = []; let t0: P = [0, 1], t1: P = [0, 1];
  C.forEach((p, i) => { const a = C[Math.max(0, i - 1)], b = C[Math.min(C.length - 1, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], D = Math.hypot(dx, dy) || 1; if (i === 0) t0 = [dx / D, dy / D]; t1 = [dx / D, dy / D]; L.push(`${f1(p[0] - dy / D * W[i])} ${f1(p[1] + dx / D * W[i])}`); R.push(`${f1(p[0] + dy / D * W[i])} ${f1(p[1] - dx / D * W[i])}`); });
  const e = w[n - 1], s = w[0]; R.reverse();
  return `M${L.join('L')}${cap1 ? `A${e} ${e} 0 0 0 ${R[0]}` : `L${R[0]}`}L${R.join('L')}${cap0 ? `A${s} ${s} 0 0 0 ${L[0]}` : ''}Z`;
};
/* ---- hands: wrist at 0,0, pointing +x, thumb on -y side. digits = [base, mid, tip, width] ; every pose blends into every other ---- */
type Dg = [P, P, P, number]; export type Hand = {palm: [number, number, number, number]; d: Dg[]; curl: number};
export const HANDS: Record<string, Hand> = {
  rest: {palm: [27, 0, 27, 25], curl: .55, d: [[[14, -14], [26, -24], [42, -22], 15], [[36, -11], [54, -10], [62, -1], 17], [[38, 0], [56, 3], [60, 12], 17], [[34, 11], [48, 16], [50, 22], 16]]},
  fist: {palm: [28, 0, 27, 27], curl: 1, d: [[[16, -16], [30, -20], [44, -10], 16], [[38, -13], [52, -13], [48, -4], 18], [[40, 0], [55, 0], [49, 6], 18], [[36, 13], [50, 13], [44, 16], 17]]},
  open: {palm: [27, 0, 26, 25], curl: 0, d: [[[12, -14], [22, -32], [30, -48], 15], [[38, -13], [58, -19], [78, -23], 15], [[42, -1], [64, -2], [86, -3], 16], [[38, 12], [58, 15], [76, 18], 15]]},
  spread: {palm: [27, 0, 26, 26], curl: 0, d: [[[10, -14], [18, -34], [20, -52], 15], [[36, -15], [54, -30], [70, -42], 15], [[42, 0], [64, -2], [86, -4], 16], [[36, 14], [56, 24], [72, 34], 15]]},
  palm: {palm: [27, 2, 28, 22], curl: 0, d: [[[12, -8], [20, -28], [24, -46], 15], [[38, -7], [60, -12], [82, -13], 14], [[42, 3], [66, 2], [90, 1], 15], [[36, 12], [58, 14], [78, 14], 14]]},
  point: {palm: [27, 0, 26, 26], curl: 1, d: [[[16, -14], [32, -18], [44, -8], 15], [[36, -14], [62, -16], [88, -17], 16], [[40, 1], [54, 2], [47, 8], 17], [[36, 13], [49, 14], [43, 17], 17]]},
  two: {palm: [27, 0, 26, 26], curl: 1, d: [[[16, 12], [32, 16], [46, 8], 15], [[36, -14], [60, -24], [82, -33], 16], [[42, -2], [66, -4], [92, -6], 16], [[36, 13], [49, 13], [44, 10], 17]]},
  grip: {palm: [26, 2, 26, 26], curl: .8, d: [[[14, -14], [32, -26], [52, -22], 16], [[38, -8], [58, -6], [58, 6], 18], [[38, 4], [58, 8], [55, 18], 18], [[34, 14], [50, 20], [46, 27], 17]]},
};
export const Hnd: React.FC<{x: number; y: number; rot: number; s?: number; hand: string | Hand; flip?: boolean; skin?: [string, string]; lw?: number; ring?: boolean}> = ({x, y, rot, s = 1, hand, flip, skin = ['#fffcff', '#d6c3f3'], lw = 10, ring}) => {
  const h = typeof hand === 'string' ? HANDS[hand] || HANDS.rest : hand; const [px, py, rx, ry] = h.palm;
  const D = h.d.map(([a, b, c]) => `M${a[0]} ${a[1]}Q${b[0]} ${b[1]} ${c[0]} ${c[1]}`); const wr = 'M-14 0L22 0';
  const pass = (c: string, e: number, dx = 0, dy = 0) => <g transform={`translate(${dx} ${dy})`}><St d={wr} c={c} w={34 + e} cap="butt" /><ellipse cx={px} cy={py} rx={rx + e / 2} ry={ry + e / 2} fill={c} />{D.map((d, i) => <St key={i} d={d} c={c} w={h.d[i][3] + e} />)}</g>;
  const crease = (i: number) => { const [a, b] = h.d[i], [a2, b2] = h.d[i + 1]; const k = h.curl > .5 ? .25 : .05; return `M${lerp((a[0] + a2[0]) / 2, (b[0] + b2[0]) / 2, k)} ${lerp((a[1] + a2[1]) / 2, (b[1] + b2[1]) / 2, k)}L${lerp((a[0] + a2[0]) / 2, (b[0] + b2[0]) / 2, .95)} ${lerp((a[1] + a2[1]) / 2, (b[1] + b2[1]) / 2, .95)}`; };
  return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s} ${flip ? -s : s})`}>{pass(INK, lw * 2)}{pass(skin[1], 0)}<g>{pass(skin[0], -5, -1.5, flip ? 2.5 : -2.5)}</g>
    <St d={crease(1)} w={3.6} />{<St d={crease(2)} w={3.6} />}<St d={`M${h.d[0][0][0] + 9} ${h.d[0][0][1] + 11}Q${h.d[0][0][0] + 16} ${h.d[0][0][1] + 8} ${h.d[0][0][0] + 19} ${h.d[0][0][1] + 1}`} w={3.2} />
    {ring && <g transform={`translate(${lerp(h.d[2][0][0], h.d[2][1][0], .6)} ${lerp(h.d[2][0][1], h.d[2][1][1], .6)})`}><ellipse rx={5} ry={11} fill="none" stroke={INK} strokeWidth={9} /><ellipse rx={5} ry={11} fill="none" stroke="#e0a02c" strokeWidth={5} /><circle r={7} cx={1} fill="#f6d36a" stroke={INK} strokeWidth={3} /></g>}</g>;
};
/* ---- lip sync ---- */
import al from './align.json';
const V: Record<string, [number, number]> = {AA: [1, .1], AE: [.9, .4], AH: [.65, 0], AO: [.85, -.5], AW: [.9, -.2], AY: [.9, .3], B: [0, 0], CH: [.3, -.4], D: [.3, .2], DH: [.25, .2], EH: [.7, .4], ER: [.45, -.3], EY: [.6, .6], F: [.12, .3], G: [.4, .1], HH: [.5, 0], IH: [.45, .5], IY: [.35, .9], JH: [.3, -.4], K: [.4, .1], L: [.4, .2], M: [0, 0], N: [.25, .2], NG: [.3, .1], OW: [.65, -.8], OY: [.7, -.6], P: [0, 0], R: [.35, -.4], S: [.18, .6], SH: [.25, -.6], T: [.25, .3], TH: [.25, .2], UH: [.4, -.5], UW: [.3, -1], V: [.12, .3], W: [.25, -1], Y: [.3, .6], Z: [.18, .6], ZH: [.25, -.5]};
const PH: Record<string, [number, number, [number, number]][]> = {}; for (const l of al as any[]) (PH[l.s] = PH[l.s] || []).push(...l.ph.map((p: any) => [p[1], p[2], V[p[0].replace(/\d/, '')] || [.3, 0]]));
export const lips = (who: string, T: number): [number, number] => { let o = 0, w = 0, n = 0; for (let k = -2; k <= 2; k++) { const t = T + .02 + k * .018; let q: [number, number] = [0, 0]; for (const p of PH[who] || []) if (t >= p[0] && t < p[1]) { q = p[2]; break; } o += q[0]; w += q[1]; n++; } return [o / n, w / n]; };
export const line = (i: number) => (al as any[])[i];
export const word = (i: number, k: number): number => (al as any[])[i].w[k][1];
export const blink = (t: number, s = 0) => { const p = 2.7 + rnd(s) * 1.3, u = (t + rnd(s + 9) * p) % p; return u < .16 ? Math.sin(u / .16 * Math.PI) : 0; };
