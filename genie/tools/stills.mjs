// node tools/stills.mjs <outdir> <scale> t1 t2 ...   (narration seconds)
import {bundle} from '@remotion/bundler'; import {selectComposition, renderStill, openBrowser} from '@remotion/renderer'; import path from 'path'; import fs from 'fs';
const [out, sc, ...ts] = process.argv.slice(2); fs.mkdirSync(out, {recursive: true}); const exe = '/opt/pw-browsers/chromium_headless_shell';
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')}); const br = await openBrowser('chrome', {browserExecutable: exe});
const composition = await selectComposition({serveUrl, id: 'Genie', inputProps: {audio: false}, puppeteerInstance: br, browserExecutable: exe}); let k = 0;
await Promise.all([0, 1, 2, 3].map(async () => { while (k < ts.length) { const i = k++; try { await renderStill({serveUrl, composition, inputProps: {audio: false}, puppeteerInstance: br, frame: Math.min(composition.durationInFrames - 1, Math.round((+ts[i] + .6) * 30)), scale: +sc, imageFormat: 'jpeg', output: `${out}/${String(i).padStart(3, '0')}.jpg`, browserExecutable: exe}); } catch (e) { console.log('FAIL', ts[i], String(e.message).slice(0, 160), String(e.stack).match(/scenes\w*\.tsx:\d+/)?.[0] || ''); } } }));
await br.close({silent: true}); console.log('done', ts.length, composition.durationInFrames); process.exit(0);
