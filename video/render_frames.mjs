// Usage: node render_frames.mjs <html> <outDir> <fps> [times,comma,separated]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [,, htmlPath, outDir, fpsArg, onlyArg] = process.argv;
const fps = parseFloat(fpsArg);
const port = 9339 + Math.floor(Math.random() * 500);
const prof = fs.mkdtempSync('/private/tmp/claude-501/s/024038009962/scratchpad/chrome-cdp-');
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ['--headless=new', `--remote-debugging-port=${port}`, '--no-first-run', '--no-default-browser-check', '--hide-scrollbars',
   `--user-data-dir=${prof}`, '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let page;
for (let i = 0; i < 150 && !page; i++) { try { const ts = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); page = ts.find(t => t.type === 'page'); } catch {} if (!page) await sleep(200); }
if (!page) { chrome.kill(); throw new Error('no page target'); }
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((r, j) => { ws.addEventListener('open', r, { once: true }); ws.addEventListener('error', j, { once: true }); });
let seq = 0; const pending = new Map();
ws.addEventListener('message', ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
const send = (method, params = {}) => new Promise(r => { const i = ++seq; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url: 'file://' + htmlPath });
for (let i = 0; i < 100; i++) { const r = await send('Runtime.evaluate', { expression: 'document.readyState === "complete" && typeof window.render === "function"', returnByValue: true }); if (r.result?.result?.value) break; await sleep(100); }
await send('Runtime.evaluate', { expression: 'document.fonts.ready.then(() => 1)', awaitPromise: true });
const dur = (await send('Runtime.evaluate', { expression: 'window.DURATION', returnByValue: true })).result.result.value;
fs.mkdirSync(outDir, { recursive: true });
const times = onlyArg ? onlyArg.split(',').map(Number) : [...Array(Math.round(dur * fps)).keys()].map(f => f / fps);
const mp4 = process.argv[6];
let ff = null;
if (mp4) {
  ff = spawn('/opt/homebrew/bin/ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', mp4], { stdio: ['pipe', 'inherit', 'inherit'] });
}
let n = 0;
for (const t of times) {
  const ev = await send('Runtime.evaluate', { expression: `render(${t})` });
  if (ev.result?.exceptionDetails) { console.error('render error at', t, JSON.stringify(ev.result.exceptionDetails).slice(0, 400)); break; }
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  const name = onlyArg ? `still_${String(t).replace('.', '_')}.png` : `f${String(n).padStart(5, '0')}.png`;
  const buf = Buffer.from(shot.result.data, 'base64');
  if (ff) { if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  else fs.writeFileSync(`${outDir}/${name}`, buf);
  n++;
}
if (ff) { ff.stdin.end(); await new Promise(r => ff.once('exit', r)); }
console.log('wrote', n, 'frames; duration', dur);
ws.close(); chrome.kill();
await new Promise(r => chrome.once('exit', r));
try { fs.rmSync(prof, { recursive: true, force: true }); } catch (e) { console.error('profile cleanup skipped:', e.code); }
