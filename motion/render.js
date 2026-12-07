// Render motion.html frame-by-frame (deterministic) and encode to MP4 with ffmpeg.
// Usage: node motion/render.js [--seconds N (default: body data-duration)] [--fps 30] [--stills 1,10,20] [--scale 2 (supersample, full render default)]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, arr) => (v.startsWith('--') && a.push([v.slice(2), arr[i + 1]]), a), []));
const FPS = +(args.fps || 30);
const HERE = __dirname;
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: +(args.scale || (args.stills ? 1 : 2)) });
  await page.goto('file://' + path.join(HERE, 'motion.html'), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const SECONDS = +(args.seconds || await page.evaluate(() => document.body.dataset.duration));
  // Seek every CSS animation, then show the matching frame of each video clip (image sequence).
  const seek = ms => page.evaluate(async t => {
    document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; });
    await Promise.all([...document.querySelectorAll('img.clipseq')].map(im => {
      const n = +im.dataset.n, fps = +im.dataset.fps;
      const i = Math.min(n, Math.max(1, Math.floor((t / 1000 - +im.dataset.t0) * fps) + 1));
      const src = `${im.dataset.dir}/${String(i).padStart(4, '0')}.jpg`;
      if (im.getAttribute('src') === src) return null;
      im.setAttribute('src', src);
      return im.decode().catch(() => {});
    }));
  }, ms);
  if (args.stills) {
    for (const s of args.stills.split(',')) {
      await seek(+s * 1000);
      await page.screenshot({ path: path.join(args.out || HERE, `still-${s}.jpg`), type: 'jpeg', quality: 85 });
    }
    await browser.close(); return;
  }
  const out = path.join(HERE, 'Jess-Boyd-AI-Journey-in-Motion.mp4');
  const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-c:v', 'png', '-framerate', String(FPS), '-i', '-', '-vf', 'scale=1920:1080:flags=lanczos:out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', out], { stdio: ['pipe', 'ignore', 'inherit'] });
  const N = Math.round(SECONDS * FPS);
  for (let f = 0; f < N; f++) {
    await seek(f * 1000 / FPS);
    const buf = await page.screenshot({ type: 'png' });  // lossless, keeps the exact site background color
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 150 === 0) console.log(`frame ${f}/${N}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
  console.log(out);
})();
