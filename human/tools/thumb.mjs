// node tools/thumb.mjs <out.png>   Normalton thumbnail, 3840x2160. Film characters, bigger faces, painted light.
import {createCanvas, img, Path2D} from '../src/engine.mjs'; import {GlobalFonts} from '@napi-rs/canvas'; import {act, mask} from '../src/kit.mjs'; import {ell, fill, curve, line} from '../src/rig.mjs'; import fs from 'fs';
GlobalFonts.registerFromPath('/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf', 'IBI');
const W = 3840, H = 2160, INK = '#160a1e', S = createCanvas(W, H), s = S.getContext('2d'), D = Math.PI / 180; s.scale(2, 2);
const layer = f => { const c = createCanvas(W, H), x = c.getContext('2d'); x.scale(2, 2); f(x); return c; };
const raw = (x, f) => { x.save(); x.setTransform(1, 0, 0, 1, 0, 0); f(x); x.restore(); };
// painted light: a soft shadow on the lower left, a warm rim on the upper right, all kept inside the figure
const light = (c, {sh = 'rgba(60,10,110,.42)', rim = 'rgba(255,246,190,.85)', d = 46, r = 17, blur = 16} = {}) => {
  const inner = (dx, dy, col, bl) => { const m = createCanvas(W, H), x = m.getContext('2d'); x.fillStyle = col; x.fillRect(0, 0, W, H); x.globalCompositeOperation = 'destination-out'; x.filter = bl ? `blur(${bl}px)` : 'none'; x.drawImage(c, dx, dy); x.filter = 'none'; x.globalCompositeOperation = 'destination-in'; x.drawImage(c, 0, 0); return m; };
  const a = inner(d, -d, sh, blur), b = inner(-r * 2, r * 1.6, rim, 3), x = c.getContext('2d'); raw(x, x => { x.drawImage(a, 0, 0); x.globalCompositeOperation = 'overlay'; x.drawImage(b, 0, 0); x.drawImage(b, 0, 0); }); return c; };
// thick dark contour plus a glow, so the figure lifts off the background
const put = (c, {o = 9, glow} = {}) => raw(s, x => { const m = createCanvas(W, H), y = m.getContext('2d'); y.drawImage(c, 0, 0); y.globalCompositeOperation = 'source-in'; y.fillStyle = INK; y.fillRect(0, 0, W, H); if (glow) { x.save(); x.shadowColor = glow; x.shadowBlur = 90; x.drawImage(c, 0, 0); x.restore(); } for (let i = 0; i < 28; i++) x.drawImage(m, Math.cos(i / 28 * 6.2832) * o, Math.sin(i / 28 * 6.2832) * o); x.drawImage(c, 0, 0); });
const word = (x, t, px, py, size, col, {st = INK, w = 26, sk = 0, r = 0, al = 'center'} = {}) => { x.save(); x.translate(px, py); x.rotate(r * D); x.transform(1, 0, sk, 1, 0, 0); x.font = `${size}px IBI`; x.textAlign = al; x.textBaseline = 'middle'; x.lineJoin = 'round'; if (w) { x.strokeStyle = st; x.lineWidth = w; x.strokeText(t, 0, 0); } x.fillStyle = col; x.fillText(t, 0, 0); x.restore(); };
const drop = (x, px, py, k, r, col = '#5cc8ff') => { x.save(); x.translate(px, py); x.rotate(r * D); x.scale(k, k); fill(x, 'M0 -40 Q26 4 22 22 Q16 42 0 42 Q-16 42 -22 22 Q-26 4 0 -40Z', col, 7); fill(x, 'M-10 12 Q-12 26 -2 32 Q-16 32 -14 16Z', '#fff', 0); x.restore(); };

/* ---- background: the sunny street, more colour, light rays from behind Mom */
const bg = await img('house'); s.filter = 'saturate(1.45) contrast(1.08) brightness(1.04)'; { const k = 1.32; s.drawImage(bg, -560, -60, 1920 * k, 1080 * k); } s.filter = 'none';
{ const g = s.createRadialGradient(1260, 470, 60, 1260, 470, 1000); g.addColorStop(0, 'rgba(255,244,150,.92)'); g.addColorStop(.35, 'rgba(255,214,70,.5)'); g.addColorStop(1, 'rgba(255,190,40,0)'); s.fillStyle = g; s.fillRect(0, 0, 1920, 1080); }
for (let i = 0; i < 18; i++) { const a = i / 18 * 6.2832, g = s.createRadialGradient(1260, 470, 150, 1260, 470, 1150); g.addColorStop(0, 'rgba(255,255,220,.5)'); g.addColorStop(1, 'rgba(255,255,220,0)'); s.fillStyle = g; s.beginPath(); s.moveTo(1260, 470); s.lineTo(1260 + Math.cos(a) * 1400, 470 + Math.sin(a) * 1400); s.lineTo(1260 + Math.cos(a + .15) * 1400, 470 + Math.sin(a + .15) * 1400); s.fill(); }

/* ---- Mom without her face */
const T0 = 258.6, MX = 1215;
const mom = layer(c => { act(c, ['momT', MX, 1610, 1380, {still: 1, noauto: 1, noblink: 1, mute: 1, ex: {by: .5, ba: 18, ew: 1.16, ps: .72, mc: .9, mo: .66, tt: 1, mw: 1.55, up: 0}, look: [-.55, .1], L: 'stop', R: 'holdup', toL: [935, 520], toR: [1610, 570], six6: {L1: 'open', R1: 'open', L2: 'open', R2: 'open'}, to6: {L1: [800, 640], L2: [872, 822], R1: [1690, 740], R2: [1600, 905]}}], T0);
  drop(c, 1040, 330, .9, 30); });
// her face, hanging in her hand by its strap (behind the fingers)
const face = layer(c => { for (const [w, k] of [[26, INK], [12, '#d99a34']]) curve(c, 'M1588 330 Q1590 450 1652 506 Q1740 480 1800 380', w, k); c.translate(1700, 268); mask(c, 'mom', 2.5, {r: 8}); });
put(light(face, {d: 30}), {o: 8, glow: 'rgba(255,255,235,.95)'});
put(light(mom), {o: 8, glow: 'rgba(255,255,235,.95)'});

/* ---- you */
const fat = layer(c => { act(c, ['fatti', 430, 2330, 2080, {still: 1, noauto: 1, noblink: 1, mute: 1, ex: {by: .68, ba: 24, ew: 1.2, ps: .34, mo: .5, mw: .8, mc: -.4, up: 0}, look: [.8, .05], L: 'stop', R: 'stop', toL: [100, 925], toR: [690, 985]}], T0);
  const m = new Path2D('M345 812 C340 742 400 716 470 716 C548 714 602 742 596 806 C592 858 540 862 470 852 C400 866 350 868 345 812Z'); fill(c, m, '#6d0c1e', 0); c.save(); c.clip(m); fill(c, 'M330 700 L610 700 L600 752 Q470 768 342 756Z', '#fff', 7); for (const x of [398, 446, 496, 546]) line(c, [[x, 700], [x, 758]], 5); fill(c, 'M376 880 Q392 798 470 812 Q556 796 572 880Z', '#ff6b78', 6); c.restore(); fill(c, m, null, 13);
  curve(c, 'M300 720 Q330 742 352 730', 7, '#c79ac0'); curve(c, 'M606 690 Q624 690 640 672', 7, '#c79ac0');
  drop(c, 236, 520, 1.25, 12); drop(c, 262, 770, .9, 8); drop(c, 640, 480, .9, -14); });
const fly = layer(c => { drop(c, 120, 500, 1.15, -50); drop(c, 95, 610, .85, -70); drop(c, 660, 372, .95, 40); });
put(fly, {o: 5});
put(light(fat, {d: 54}), {o: 9, glow: 'rgba(255,255,255,.9)'});

/* ---- words */
const bub = layer(c => { fill(c, 'M420 138 C420 40 560 18 760 18 C980 18 1090 46 1090 142 C1090 176 1076 200 1050 218 L1120 296 L962 250 C900 262 830 264 760 264 C560 264 420 240 420 138Z', '#fff', 0); }); put(bub, {o: 18}); word(s, 'I CAN', 748, 92, 112, '#ec1c24', {w: 0}); word(s, 'EXPLAIN!!', 752, 196, 112, '#14101a', {w: 0});
word(s, 'MY MOM', 1190, 990, 142, '#ffe600', {w: 44});
s.drawImage(layer(c => { c.translate(1330, 858); c.rotate(-18 * D); fill(c, 'M0 -76 L66 2 L28 2 L28 74 L-28 74 L-28 2 L-66 2Z', '#ffe600', 15); }), 0, 0, 1920, 1080);
fs.writeFileSync(process.argv[2], S.toBuffer('image/png'));
