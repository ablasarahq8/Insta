// node render.cjs png [n...]      -> out/slideN.png (2x)
// node render.cjs mp4 N seconds   -> out/slideN.mp4 (1080x1350, 30fps)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const D = __dirname, OUT = path.join(D, 'out');
fs.mkdirSync(OUT, { recursive: true });

async function open(b, n, scale) {
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: scale });
  await p.goto('file://' + path.join(D, `slide${n}.html`), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.addStyleTag({ content: 'body{display:block!important;min-height:0!important;padding:0!important}' });
  await p.evaluate(() => document.getAnimations().forEach(a => { a.pause(); a.currentTime = 0; }));
  await p.waitForTimeout(400);
  return p;
}

(async () => {
  const [mode, ...rest] = process.argv.slice(2);
  const b = await chromium.launch();
  if (mode === 'png') {
    const list = rest.length ? rest : ['1', '2', '3', '4', '5', '6', '7', '8'];
    for (const n of list) {
      const p = await open(b, n, 2);
      await (await p.$('.slide')).screenshot({ path: path.join(OUT, `slide${n}.png`) });
      await p.close(); console.log('png', n);
    }
  } else {
    const n = rest[0], secs = +(rest[1] || 6), fps = 30;
    const dir = path.join(OUT, `frames${n}`); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
    const p = await open(b, n, 1); const el = await p.$('.slide');
    for (let i = 0; i < secs * fps; i++) {
      await p.evaluate(t => document.getAnimations().forEach(a => a.currentTime = t), i * 1000 / fps);
      await el.screenshot({ path: path.join(dir, `f${String(i).padStart(4, '0')}.png`) });
    }
    execSync(`ffmpeg -y -loglevel error -framerate ${fps} -i ${dir}/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${OUT}/slide${n}.mp4`);
    fs.rmSync(dir, { recursive: true, force: true });
    console.log('mp4', n);
  }
  await b.close();
})();
