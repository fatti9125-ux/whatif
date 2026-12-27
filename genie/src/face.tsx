import React from 'react';
import {P, lerp, cl, blink, vtube} from './kit';
import {useId} from './person';
/** Acting faces. The sheet's head has its eyes, brows and mouth painted out; this draws them back in the sheet's own style (purple half-lidded eyes, thick brows) so they can move. */
const IK = '#170530';
export type Ex = {
  li: number; lo: number; // how far the upper lid is down at the inner / outer corner (0 open, 1 shut)
  low: number;            // lower lid pushed up (1 = smiling shut)
  bi: number; bo: number; // brow height at the inner / outer end, in brow half-lengths, up is positive
  ba: number;             // brow arch
  ir: number; op: number; // iris size, eye size
  c: number; mw: number; sk: number; // mouth at rest: curve (+ smile, - frown), width, tilt to one side
  mo: number;             // mouth hanging open when nobody is talking
  gr: number;             // gritted teeth
  tr: number; fl: number; // tears, anger flush
  tb: number;             // trembling
};
const N: Ex = {li: .3, lo: .34, low: 0, bi: .02, bo: 0, ba: .28, ir: 1, op: 1, c: .3, mw: 1, sk: 0, mo: 0, gr: 0, tr: 0, fl: 0, tb: 0};
export const EX = {
  neutral: N,
  flat: {...N, c: 0, mw: .85},
  kind: {...N, li: .22, lo: .26, low: .16, bi: .14, bo: .02, c: .5},
  smile: {...N, li: .2, lo: .24, low: .24, bi: .16, bo: .12, ba: .36, c: .75, mw: 1.1},
  smug: {...N, li: .42, lo: .42, low: .08, bi: -.04, bo: .16, ba: .2, c: .45, sk: .5},
  laugh: {...N, li: .5, lo: .5, low: 1, bi: .3, bo: .16, ba: .42, c: .9, mw: 1.15, mo: .6},
  joy: {...N, li: .02, lo: .04, low: .2, bi: .42, bo: .34, ba: .5, ir: 1.08, op: 1.06, c: .9, mw: 1.15, mo: .55},
  angry: {...N, li: .56, lo: .14, low: .16, bi: -.62, bo: .42, ba: .02, ir: .86, c: -.55, mw: .95, fl: .5},
  rage: {...N, li: .5, lo: .02, low: .1, bi: -.78, bo: .62, ba: .0, ir: .62, op: 1.08, c: -.7, mw: 1.1, gr: 1, fl: 1, tb: 1},
  stern: {...N, li: .5, lo: .3, low: .06, bi: -.4, bo: .22, ba: .06, c: -.25, mw: .85},
  sus: {...N, li: .5, lo: .42, low: .14, bi: -.2, bo: .1, ba: .12, c: -.1, mw: .75, sk: .25},
  sad: {...N, li: .22, lo: .52, low: .02, bi: .5, bo: -.22, ba: .12, c: -.5, mw: .8},
  hurt: {...N, li: .3, lo: .62, low: .14, bi: .62, bo: -.26, ba: .06, ir: 1.04, c: -.6, mw: .85, tr: .5, tb: .35},
  cry: {...N, li: .3, lo: .6, low: .34, bi: .72, bo: -.3, ba: .04, c: -.8, mw: 1, mo: .3, tr: 1, tb: .8},
  sob: {...N, li: .7, lo: .86, low: .5, bi: .7, bo: -.36, ba: 0, c: -.9, mw: 1.1, mo: .5, tr: 1, tb: 1},
  worried: {...N, li: 0, lo: .1, low: 0, bi: .56, bo: -.1, ba: .16, ir: .74, op: 1.08, c: -.4, mw: .8},
  scared: {...N, li: 0, lo: 0, low: 0, bi: .7, bo: .02, ba: .16, ir: .5, op: 1.2, c: -.7, mw: .95, mo: .34, tb: 1},
  shock: {...N, li: 0, lo: 0, low: 0, bi: .62, bo: .5, ba: .4, ir: .5, op: 1.22, c: -.3, mw: .72, mo: .78},
  wow: {...N, li: 0, lo: 0, low: 0, bi: .5, bo: .4, ba: .42, ir: 1.12, op: 1.12, c: .1, mw: .6, mo: .22},
  tired: {...N, li: .56, lo: .62, low: .02, bi: .1, bo: -.14, ba: .2, c: -.1, mw: .75},
  asleep: {...N, li: 1, lo: 1, low: 0, bi: .1, bo: 0, ba: .26, c: .15, mw: .6},
  tender: {...N, li: .3, lo: .46, low: .16, bi: .42, bo: -.1, ba: .2, c: .4, mw: .9},
  teary: {...N, li: .24, lo: .44, low: .22, bi: .56, bo: -.14, ba: .18, ir: 1.08, c: .5, mw: .95, tr: .7, tb: .25},
} satisfies Record<string, Ex>;
type E5 = [number, number, number, number, number]; type B3 = [number, number, number];
type Spec = {e: [E5, E5]; b: [B3, B3]; bw: number; bc?: string; m?: E5; ir?: number; lw?: number; lash?: number; sk?: string};
/** e: eye centre, half width, half height, tilt. b: brow centre, half length. m: mouth centre, half width, height, tilt */
export const FC: Record<string, Spec> = {
  barq: {e: [[664, 338, 60, 46, -14], [777, 299, 38, 43, -14]], b: [[652, 287, 68], [770, 243, 42]], bw: 15, m: [766, 428, 72, 96, -8], lw: 13, sk: '#f7deff'},
  f0: {e: [[727, 552, 104, 72, -3], [1003, 535, 100, 70, -5]], b: [[738, 428, 104], [968, 372, 92]], bw: 11, m: [913, 655, 70, 92, -4], lw: 15, lash: 1},
  f1: {e: [[636, 545, 112, 74, -7], [891, 484, 76, 74, -10]], b: [[640, 420, 110], [842, 345, 66]], bw: 11, m: [828, 640, 72, 92, -7], lw: 15, lash: 1},
  noor: {e: [[845, 508, 72, 52, -8], [1037, 450, 45, 50, -8]], b: [[812, 366, 62], [996, 332, 46]], bw: 14, bc: '#4a3f5e', m: [975, 622, 78, 92, -9], lw: 12, lash: 1},
  ala: {e: [[783, 350, 62, 58, -8], [917, 312, 41, 52, -8]], b: [[752, 258, 60], [906, 232, 36]], bw: 15, m: [868, 458, 66, 78, -8], lw: 13, ir: 1.08},
  student: {e: [[755, 385, 72, 55, -4], [905, 360, 48, 52, -12]], b: [[748, 296, 76], [898, 262, 48]], bw: 14, m: [865, 484, 58, 68, -6], lw: 13},
  woman: {e: [[858, 395, 70, 54, -4], [1010, 375, 48, 52, -8]], b: [[846, 298, 60], [1000, 272, 40]], bw: 11, m: [962, 510, 56, 66, -6], lw: 12, lash: 1},
  bro: {e: [[712, 335, 74, 52, -10], [883, 300, 56, 50, -12]], b: [[694, 232, 84], [860, 192, 56]], bw: 18, m: [812, 436, 62, 70, -8], lw: 13},
  girl: {e: [[668, 428, 66, 68, -6], [832, 378, 48, 66, -6]], b: [[668, 334, 44], [800, 268, 42]], bw: 10, m: [785, 536, 56, 64, -8], lw: 12, ir: 1.1, lash: 1},
  police: {e: [[622, 350, 70, 48, -3], [768, 334, 46, 45, -8]], b: [[602, 284, 78], [766, 270, 50]], bw: 15, lw: 13},
  host: {e: [[775, 400, 66, 54, 0], [955, 392, 46, 54, -6]], b: [[770, 296, 60], [950, 274, 42]], bw: 13, m: [885, 520, 58, 66, -3], lw: 12, lash: 1},
  crane: {e: [[733, 214, 42, 29, -6], [822, 188, 20, 26, -6]], b: [[722, 164, 54], [820, 146, 22]], bw: 11, m: [786, 288, 58, 54, 3], lw: 10},
  khat: {e: [[597, 636, 82, 58, -6], [808, 560, 56, 62, -14]], b: [[572, 530, 84], [764, 460, 50]], bw: 15, m: [722, 738, 76, 74, -10], lw: 14, lash: 1},
  king: {e: [[742, 292, 58, 40, -14], [885, 262, 40, 38, -14]], b: [[735, 232, 64], [868, 194, 42]], bw: 18, bc: '#3a1738', lw: 13},
  general: {e: [[805, 286, 50, 40, -6], [922, 262, 34, 38, -10]], b: [[782, 236, 62], [918, 212, 38]], bw: 17, lw: 13},
  soldier: {e: [[588, 358, 42, 46, 4], [718, 366, 46, 48, 0]], b: [[584, 312, 42], [722, 320, 44]], bw: 12, m: [645, 484, 52, 62, 2], lw: 12},
  melon: {e: [[805, 416, 62, 44, -4], [952, 385, 42, 46, -12]], b: [[795, 326, 68], [945, 292, 44]], bw: 18, lw: 13},
  old: {e: [[620, 298, 56, 38, -16], [742, 246, 36, 26, -14]], b: [[588, 234, 60], [716, 200, 42]], bw: 15, lw: 11},
};
const f = (n: number) => n.toFixed(1); const poly = (p: P[]) => 'M' + p.map(q => f(q[0]) + ' ' + f(q[1])).join('L');
const Eye1: React.FC<{q: E5; s: 1 | -1; ex: Ex; b: number; look: [number, number]; lw: number; ir: number; lash: number; t: number}> = ({q, s, ex, b, look, lw, ir, lash, t}) => { const id = useId(); const [x, y, w, h, r] = q, H = h * ex.op, W = w * (1 + (ex.op - 1) * .5), li = lerp(ex.li, 1, b), lo = lerp(ex.lo, 1, b), low = ex.low, K = 26; const T: P[] = [], B: P[] = [], C: P[] = []; let gap = 0;
  for (let i = 0; i <= K; i++) { const u = -1 + 2 * i / K, g = 1 - u * u, el = H * Math.pow(g, .5), a = (li + lo) / 2, lid = lerp(-H, H * .82, lerp(lo, li, (u + 1) / 2)) + g * H * lerp(-.3, .34, a), lw_ = H - low * (1.45 + .5 * g) * H, tp = Math.max(-el, lid), bt = Math.min(el, lw_), X = s * u * W; if (tp >= bt) { const m = lerp(tp, bt, low); T.push([X, m]); B.push([X, m]); } else { T.push([X, tp]); B.push([X, bt]); gap = Math.max(gap, bt - tp); } C.push([X, lerp(T[i][1], B[i][1], low)]); }
  const shut = gap < h * .16; const R = Math.min(W * .62, H * .74) * ir * ex.ir, ix = cl(look[0], -1, 1) * W * .34 + Math.sin(t * 31) * ex.tb * .6, iy = cl(look[1], -1, 1) * H * .3 + H * .1 * (1 - low);
  const o = T[0], tip = `M${f(o[0])} ${f(o[1])}q${f(-s * W * .1)} ${f(H * .02)} ${f(-s * W * .24)} ${f(-H * .16)}`;
  return <g transform={`translate(${x} ${y}) rotate(${r})`}>{shut ? <><path d={poly(C)} fill="none" stroke={IK} strokeWidth={lw * 1.25} strokeLinecap="round" strokeLinejoin="round" />{lash > 0 && <path d={`M${f(C[0][0])} ${f(C[0][1])}l${f(-s * W * .18)} ${f(low > .5 ? H * .12 : -H * .1)}`} stroke={IK} strokeWidth={lw} strokeLinecap="round" />}</> : <>
    <clipPath id={id}><path d={poly([...T, ...[...B].reverse()]) + 'Z'} /></clipPath><path d={poly([...T, ...[...B].reverse()]) + 'Z'} fill="#fff" stroke={IK} strokeWidth={lw * .8} strokeLinejoin="round" />
    <g clipPath={`url(#${id})`}><path d={poly(T)} fill="none" stroke="#d9c8ee" strokeWidth={lw * 3.4} transform={`translate(0 ${f(lw * .4)})`} /><g transform={`translate(${f(ix)} ${f(iy)})`}><ellipse rx={R} ry={R * 1.14} fill="#2b0a4e" stroke={IK} strokeWidth={lw * .6} /><path d={`M${f(-R * .84)} ${f(R * .1)}A${f(R * .86)} ${f(R)} 0 0 0 ${f(R * .84)} ${f(R * .1)}Q${f(R * .5)} ${f(R * .62)} 0 ${f(R * .62)}T${f(-R * .84)} ${f(R * .1)}Z`} fill="#8a2be0" /><ellipse cy={R * .02} rx={R * .42} ry={R * .5} fill={IK} /><circle cx={-R * .42} cy={-R * .44} r={R * .27} fill="#fff" /><circle cx={R * .4} cy={R * .42} r={R * .12} fill="#d9a8ff" /></g></g>
    <path d={poly(T)} fill="none" stroke={IK} strokeWidth={lw * 1.5} strokeLinecap="round" strokeLinejoin="round" />{lash > 0 && <path d={tip} fill="none" stroke={IK} strokeWidth={lw * 1.15} strokeLinecap="round" />}</>}</g>; };
const Drop: React.FC<{x: number; y: number; s: number; o?: number}> = ({x, y, s, o = 1}) => <path transform={`translate(${x} ${y}) scale(${s})`} opacity={o} d="M0 -34Q28 14 0 28Q-28 14 0 -34Z" fill="#8fd4ff" stroke={IK} strokeWidth={9} />;
/** open talking / shouting mouth, shaped by the feeling behind it */
const Mouth: React.FC<{m: E5; ex: Ex; lip?: [number, number]; lw: number; t: number; gap?: boolean}> = ({m, ex, lip, lw, t, gap}) => { const id = useId(); const [x, y, w, h, tilt] = m; let o = lip ? lip[0] : 0, wd = lip ? lip[1] : 0; const talk = o > .07; if (!talk && ex.mo > .05) { o = ex.mo * (1 + .06 * Math.sin(t * 13) * (ex.tb + .3)); wd = ex.mw < .7 ? -.9 : .2; }
  const jit = ex.tb * Math.sin(t * 27) * 1.6, W0 = w * ex.mw; let g: any;
  if (o < .07 && ex.gr > .5) { const W = W0 * .92, H = h * .3; const d = `M${-W} ${-H * .1}Q${-W * .5} ${-H * 1.15} 0 ${-H * .95}Q${W * .5} ${-H * 1.15} ${W} ${-H * .1}Q${W * .9} ${H * 1.1} ${W * .5} ${H}Q0 ${H * .55} ${-W * .5} ${H}Q${-W * .9} ${H * 1.1} ${-W} ${-H * .1}Z`; g = <><clipPath id={id}><path d={d} /></clipPath><path d={d} fill="#fff" /><g clipPath={`url(#${id})`} stroke={IK} strokeWidth={lw * .42}>{[-.6, -.3, 0, .3, .6].map(u => <path key={u} d={`M${u * W} ${-h}V${h}`} />)}<path d={`M${-W} ${H * .1}Q0 ${-H * .4} ${W} ${H * .1}`} fill="none" /></g><path d={d} fill="none" stroke={IK} strokeWidth={lw} strokeLinejoin="round" /></>; }
  else if (o < .07) { const c = ex.c * h * .3, k = ex.sk * h * .3; g = <path d={`M${f(-W0 * .82)} ${f(-c * .7 + k * .5 + jit)}Q${f(jit * 2)} ${f(c * 1.25 + jit)} ${f(W0 * .86)} ${f(-c * .7 - k - jit)}`} fill="none" stroke={IK} strokeWidth={lw} strokeLinecap="round" />; }
  else { const W = W0 * (wd < 0 ? 1 + wd * .42 : 1 + wd * .14), H = h * (.24 + 1.02 * o), cu = (ex.c > 0 ? Math.min(1, ex.c * 1.3) : Math.max(-1, ex.c * 1.3)) * w * .17 * (1 + Math.min(0, wd) * .8), top = wd < -.3 ? -H * .22 : 0, sq = ex.fl > .3 ? 1.25 : 1; let d = `M${f(-W)} ${f(-cu)}Q0 ${f(cu * .9 + top * 2)} ${f(W)} ${f(-cu)}C${f(W * 1.0)} ${f(H * .62 * sq)} ${f(W * .56 * sq)} ${f(H)} 0 ${f(H)}C${f(-W * .56 * sq)} ${f(H)} ${f(-W * 1.0)} ${f(H * .62 * sq)} ${f(-W)} ${f(-cu)}Z`;
    if (ex.c < -.3) { const H2 = H * .92, q = H2 * .5; d = `M${f(-W * .96)} ${f(q)}C${f(-W * .8)} ${f(-q * .5)} ${f(-W * .45)} ${f(-q * .7)} 0 ${f(-q * .7)}C${f(W * .45)} ${f(-q * .7)} ${f(W * .8)} ${f(-q * .5)} ${f(W * .96)} ${f(q)}C${f(W * .7)} ${f(H2 * 1.02)} ${f(W * .3)} ${f(H2 * (.62 + .4 * o))} 0 ${f(H2 * (.62 + .4 * o))}C${f(-W * .3)} ${f(H2 * (.62 + .4 * o))} ${f(-W * .7)} ${f(H2 * 1.02)} ${f(-W * .96)} ${f(q)}Z`; }
    g = <><clipPath id={id}><path d={d} /></clipPath><path d={d} fill="#2b0a33" /><g clipPath={`url(#${id})`}><ellipse cy={H * 1.02} rx={W * .66} ry={H * .42} fill="#ee5f86" /><path d={`M0 ${H * .72}V${H}`} stroke="#c43a67" strokeWidth={5} />{o > .22 && wd > -.5 && <path d={`M${-W * 1.1} ${-Math.abs(cu) - 60}V${ex.c < -.3 ? H * .3 : -cu + H * .1}Q0 ${ex.c < -.3 ? -H * .36 : cu * .9 + top * 2 + H * .3} ${W * 1.1} ${ex.c < -.3 ? H * .3 : -cu + H * .1}V${-Math.abs(cu) - 40}Z`} fill="#fff" stroke={IK} strokeWidth={5} />}{gap && o > .22 && wd > -.5 && <path d={`M-9 ${-H - 60}V${H * .3}H11V${-H - 60}Z`} fill="#2b0a33" />}{ex.fl > .3 && o > .3 && <path d={`M${-W} ${H * 1.3}V${H * .84}Q0 ${H * .66} ${W} ${H * .84}V${H * 1.3}Z`} fill="#fff" stroke={IK} strokeWidth={5} />}</g><path d={d} fill="none" stroke={IK} strokeWidth={lw} strokeLinejoin="round" /></>; }
  return <g transform={`translate(${x + jit} ${y}) rotate(${tilt})`}>{g}</g>; };
export type FaceP = {k: string; t: number; ex?: Ex; lip?: [number, number]; look?: [number, number]; seed?: number; blk?: number; noM?: boolean; mid?: any};
/** look is -1..1 in both directions */
export const Face: React.FC<FaceP> = ({k, t, ex = N, lip, look = [0, 0], seed = 0, blk, noM, mid}) => { const q = FC[k], lw = q.lw || 13, b = Math.max(0, blk ?? blink(t, seed)), e = lip?.[0] || 0; const id = useId();
  return <g>{ex.fl > .05 && <><defs><radialGradient id={id}><stop offset="0" stopColor="#ff2a1c" stopOpacity={.5} /><stop offset="1" stopColor="#ff2a1c" stopOpacity={0} /></radialGradient></defs>{q.e.map((v, i) => <ellipse key={i} cx={v[0] + (i ? v[2] * .5 : -v[2] * .5)} cy={v[1] + v[3] * 1.5} rx={v[2] * 1.25} ry={v[3] * 1.2} fill={`url(#${id})`} opacity={ex.fl} />)}<ellipse cx={(q.b[0][0] + q.b[1][0]) / 2} cy={(q.b[0][1] + q.b[1][1]) / 2 - 8} rx={q.b[0][2] * 1.5} ry={q.b[0][2] * .75} fill={`url(#${id})`} opacity={ex.fl * .8} /></>}
    {!noM && q.m && <Mouth m={q.m} ex={ex} lip={lip} lw={lw} t={t} gap={k === 'ala'} />}{mid}
    {q.e.map((v, i) => <Eye1 key={i} q={v} s={i ? -1 : 1} ex={ex} b={b} look={look} lw={lw} ir={q.ir || 1} lash={q.lash || 0} t={t + i} />)}
    {ex.tr > .05 && q.e.map((v, i) => { const [x, y, w, h] = v, yy = y + h * .86; return <g key={i} opacity={Math.min(1, ex.tr * 1.6)}><path d={`M${x - w * .62} ${yy - h * .2}Q${x} ${yy + h * .22} ${x + w * .62} ${yy - h * .24}`} stroke="#8fd4ff" strokeWidth={lw * .9} strokeLinecap="round" fill="none" />{[0, 1].map(j => { const u = (t * (.5 + ex.tr * .35) + i * .37 + j * .5) % 1; return (j === 0 || ex.tr > .8) && <Drop key={j} x={x + (i ? w * .5 : -w * .4) + (i ? 1 : -1) * u * w * .2} y={yy + h * .3 + u * h * 2.1} s={w / 95 * (.55 + u * .35)} o={1 - Math.max(0, (u - .75) / .25)} />; })}</g>; })}
    {q.b.map((v, i) => { const s = i ? -1 : 1, [x, y, l] = v, r = q.e[i][4] * Math.PI / 180, up = e * .1, A: P[] = [-1, -.45, .1, .6, .95].map(u => { const hh = lerp(ex.bo, ex.bi, (u + 1) / 2) + ex.ba * (1 - u * u) + up - ex.ba * .5, X = s * u * l, Y = -hh * l * .74 + ex.tb * Math.sin(t * 33 + i) * .8; return [x + X * Math.cos(r) - Y * Math.sin(r), y + X * Math.sin(r) + Y * Math.cos(r)]; }); return <path key={i} d={vtube(A, [q.bw * .28, q.bw * .8, q.bw, q.bw * 1.04, q.bw * .8])} fill={q.bc || IK} />; })}
    {ex.fl > .75 && <g transform={`translate(${q.b[0][0] - q.b[0][2] * .75} ${q.b[0][1] - q.b[0][2] * .62}) scale(${q.b[0][2] / 95 * (1 + .12 * Math.sin(t * 16))}) rotate(12)`} fill="none" strokeLinecap="round">{[[IK, 24], ['#ff3b2e', 11]].map(([c, w]) => <path key={c as string} d="M-9 -34Q-8 -10 -34 -9M34 -9Q9 -9 9 -34M-34 9Q-9 9 -9 34M9 34Q9 9 34 9" stroke={c as string} strokeWidth={w} />)}</g>}
  </g>; };
