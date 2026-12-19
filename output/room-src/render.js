const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const root = __dirname, PAGE = process.env.PAGE || 'index.html', out = path.resolve(root, process.env.OUT || 'frames');
const FPS = 30, DURATION = +(process.env.DUR || 10), ONLY = process.argv[2]; // optional: comma list of times for preview
fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript' };
const server = http.createServer((req, res) => {
  const f = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  if (!f.startsWith(root) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
}).listen(8765, async () => {
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  page.on('console', m => console.log('page:', m.text()));
  page.on('pageerror', e => console.log('pageerror:', e.message));
  await page.goto('http://localhost:8765/' + PAGE + '');
  await page.waitForFunction(() => window.ready === true, null, { timeout: 60000 });
  const times = ONLY ? ONLY.split(',').map(Number) : [...Array(FPS * DURATION).keys()].map(i => i / FPS);
  const canvas = await page.$('canvas');
  for (let i = 0; i < times.length; i++) {
    await page.evaluate(t => window.renderAt(t), times[i]);
    const name = ONLY ? `preview_${times[i]}.png` : `f${String(i).padStart(4, '0')}.png`;
    await canvas.screenshot({ path: path.join(out, name) });
    if (i % 30 === 0) console.log('frame', i);
  }
  await browser.close(); server.close();
});
