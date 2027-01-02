// What If You Were a MAFIA BOSS Pretending to Be a POOR STUDENT?  T = seconds of the voiceover.
import {SHOTS, SFX} from './kit.mjs'; import {CLK} from './rig.mjs'; import {hud} from './h2.mjs';
const more = async f => { try { await import(f); } catch (e) { if (e.code !== 'ERR_MODULE_NOT_FOUND') throw e; } }; for (const f of ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'i']) await more(`./${f}.mjs`);
export const T0 = -.15, T1 = 1068.7, FPS = 30; SHOTS.sort((a, b) => a.t - b.t); SFX.sort((a, b) => a[0] - b[0]);
export {SHOTS, SFX};
export const shotAt = T => { let lo = 0, hi = SHOTS.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (T >= SHOTS[m].t) lo = m; else hi = m - 1; } return lo; };
export const frame = (c, T) => { const i = shotAt(T), s = SHOTS[i]; CLK.t0 = s.t; CLK.t1 = SHOTS[i + 1]?.t ?? T1; c.save(); s.fn(c, T, Math.max(0, T - s.t)); c.restore(); hud(c, T); };
