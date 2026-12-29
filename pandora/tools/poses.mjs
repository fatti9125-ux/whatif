// node tools/poses.mjs out.jpg cols cell name...   look at whole-pose drawings
import {createCanvas} from '../src/engine.mjs'; import {pose, POSE} from '../src/folk.mjs'; import '../src/cast.mjs'; import fs from 'fs';
const [, , out, cols, cell, ...L] = process.argv, n = +cols, s = +cell, c = createCanvas(n * s, Math.ceil(L.length / n) * s), x = c.getContext('2d'); x.fillStyle = '#cfe3ef'; x.fillRect(0, 0, 9999, 9999); L.forEach((q, i) => pose(x, q, (i % n + .5) * s, (Math.floor(i / n) + .95) * s, s * .86, 1, {blink: i % 2})); fs.writeFileSync(out, await c.encode('jpeg', 88));
