// any expression on a canvas: node tools/one.mjs out.png 'code using c, T' [T]
import {createCanvas} from '../src/engine.mjs'; import fs from 'fs'; import {ALLK, kneel, put, arm, TIK, TESK, OLD, PU, PL} from '../src/h2.mjs'; import * as H2 from '../src/h2.mjs';
const c = createCanvas(1920, 1080), x = c.getContext('2d'), T = +(process.argv[4] || 1); const k = {...ALLK, ...H2}; new Function('c', 'T', ...Object.keys(k), process.argv[3])(x, T, ...Object.values(k)); fs.writeFileSync(process.argv[2], c.toBuffer('image/png'));
