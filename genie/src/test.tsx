import React from 'react'; import {AbsoluteFill} from 'remotion'; import {Person} from './person'; import {Noor} from './noor'; import {Barq} from './barq';
export const T1: React.FC = () => <AbsoluteFill style={{background: '#b9dcc0'}}><svg viewBox="0 0 1920 1080">
  {[180, 135].map((V, i) => <Person key={i} x={100 + i * 180} y={330} s={.42} t={1} V={V} face={{yaw: V, blink: 0}} />)}
  {[0, .125, .25, .375, .5].map((w, i) => <Person key={i} x={450 + i * 170} y={330} s={.42} t={1} V={90} walk={w} face={{yaw: 60, blink: 0}} />)}
  {[0, .125, .25].map((w, i) => <Person key={i} x={1320 + i * 210} y={330} s={.42} t={1} V={90} walk={w} run face={{yaw: 60, blink: 0}} lean={1} />)}
  {['woman', 'girl', 'plum'].map((k, i) => <Person key={k} skin={k} x={90 + i * 150} y={600} s={.36} t={1} V={i * 8 - 20} face={{yaw: i * 20 - 30, blink: 0}} />)}
  <Noor x={300} y={1060} s={.72} t={1} /><Noor x={640} y={1060} s={.72} t={1.4} dir={-1} mood="still" lip={[.8, .2]} Rt={{x: 1130, y: 900, rot: -60, hand: 'two', bend: 1}} />
  <Barq x={1060} y={800} s={.62} t={1} /><Barq x={1600} y={820} s={.62} t={2} mood="yell" lip={[1, .2]} open={.95} L={{x: 80, y: 250, rot: -110, hand: 'spread', bend: -1}} Rt={{x: 980, y: 250, rot: -70, hand: 'spread', bend: 1, flip: true}} bl={[.3, 12]} br={[.3, -12]} />
</svg></AbsoluteFill>;
