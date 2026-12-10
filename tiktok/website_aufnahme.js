// Nimmt eine Website am Handy auf (9:16) und scrollt langsam durch – als Clip für schnitt.py.
//   node website_aufnahme.js <url> <ausgabe.mp4> [sekunden=14]
// Danach in einem Plan als {"datei": "ausgabe.mp4", ...} verwenden.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

(async () => {
  const [url, aus, sek = '14'] = process.argv.slice(2);
  if (!url || !aus) { console.log('node website_aufnahme.js <url> <ausgabe.mp4> [sekunden]'); process.exit(1); }
  const dauer = Number(sek) * 1000;
  const tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'aufnahme-'));
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: 432, height: 768 }, deviceScaleFactor: 2.5, isMobile: true, hasTouch: true,
  });
  const page = await ctx.newPage();
  await page.goto(url, { waitUntil: 'networkidle' }).catch(() => {});
  // Bildschirm-Mitschnitt in voller Handy-Auflösung (1080x1920)
  const cdp = await ctx.newCDPSession(page);
  const bilder = [];
  cdp.on('Page.screencastFrame', f => {
    bilder.push({ t: f.metadata.timestamp, data: f.data });
    cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {});
  });
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: 1080, maxHeight: 1920 });
  await page.waitForTimeout(1500);                       // Startbild stehen lassen
  const hoehe = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
  const scrollZeit = dauer - 3000;
  const t0 = Date.now();
  while (Date.now() - t0 < scrollZeit) {
    const p = (Date.now() - t0) / scrollZeit;
    const e = p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;   // weich beschleunigen/bremsen
    await page.evaluate(y => window.scrollTo(0, y), Math.round(e * hoehe));
    await page.waitForTimeout(16);
  }
  await page.waitForTimeout(1500);
  await cdp.send('Page.stopScreencast');
  await browser.close();
  // Einzelbilder mit echten Zeitabständen zu einem 30-fps-Video zusammensetzen
  let liste = '';
  bilder.forEach((b, i) => {
    const f = path.join(tmp, `f${String(i).padStart(5, '0')}.jpg`);
    fs.writeFileSync(f, Buffer.from(b.data, 'base64'));
    const d = i + 1 < bilder.length ? bilder[i + 1].t - b.t : 0.5;
    liste += `file '${f}'\nduration ${d.toFixed(4)}\n`;
  });
  liste += `file '${path.join(tmp, `f${String(bilder.length - 1).padStart(5, '0')}.jpg`)}'\n`;
  fs.writeFileSync(path.join(tmp, 'liste.txt'), liste);
  require('child_process').execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'liste.txt'),
    '-vf', 'scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p',
    '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', aus]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('Aufnahme:', aus);
})();
