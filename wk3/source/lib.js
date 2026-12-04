const C = {
  red: '#f03706', redText: '#c42d04', redOnDark: '#ff6a3d', amber: '#ffc000', ink: '#000000',
  dBg: '#111111', dPanel: '#1c1c1c', dLine: '#33302c', dFg: '#f5f3f0', dMute: '#a8a39c',
  lBg: '#f7f5f2', lPanel: '#ffffff', lLine: '#e5e1db', lFg: '#000000', lMute: '#5c5852'
};
const TH = d => d
  ? { dark: true, bg: C.dBg, panel: C.dPanel, line: C.dLine, fg: C.dFg, mute: C.dMute, acc: C.amber, red: C.redOnDark }
  : { dark: false, bg: C.lBg, panel: C.lPanel, line: C.lLine, fg: C.lFg, mute: C.lMute, acc: C.redText, red: C.redText };

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const seg = (t, a, b) => clamp((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - x, 3);
const eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const back = x => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const lerp = (a, b, x) => a + (b - a) * x;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const cv = document.createElement('canvas').getContext('2d');
function measure(text, size, weight) { cv.font = weight + ' ' + size + 'px Montserrat'; return cv.measureText(text).width; }
function wrap(text, size, weight, maxw) {
  const out = []; let cur = '';
  for (const w of text.split(' ')) {
    const t = cur ? cur + ' ' + w : w;
    if (measure(t, size, weight) <= maxw) cur = t; else { out.push(cur); cur = w; }
  }
  out.push(cur); return out;
}
function T(x, y, s, o = {}) {
  const { size = 40, weight = 600, fill = '#000', anchor = 'start', op = 1, ls = 0 } = o;
  return `<text x="${x}" y="${y}" font-family="Montserrat" font-size="${size}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}" opacity="${op}" letter-spacing="${ls}">${esc(s)}</text>`;
}
function TL(x, y, text, maxw, o = {}) {
  const { size = 40, weight = 600, lh = 1.25 } = o;
  const lines = wrap(text, size, weight, maxw);
  let svg = '';
  lines.forEach((l, i) => { svg += T(x, y + i * size * lh, l, o); });
  return { svg, h: lines.length * size * lh, n: lines.length, lines };
}
function pathPos(pts, u) {
  const L = [0];
  for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const d = clamp(u) * L[L.length - 1];
  for (let i = 1; i < pts.length; i++) {
    if (d <= L[i]) { const k = (d - L[i - 1]) / ((L[i] - L[i - 1]) || 1); return [lerp(pts[i - 1][0], pts[i][0], k), lerp(pts[i - 1][1], pts[i][1], k)]; }
  }
  return pts[pts.length - 1];
}

function defs() {
  return `<defs>
  <radialGradient id="gA"><stop offset="0" stop-color="${C.amber}" stop-opacity=".30"/><stop offset="1" stop-color="${C.amber}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gR"><stop offset="0" stop-color="${C.red}" stop-opacity=".30"/><stop offset="1" stop-color="${C.red}" stop-opacity="0"/></radialGradient>
  </defs>`;
}
function darkBg(t) {
  let s = `<rect width="${W}" height="${H}" fill="${C.dBg}"/>`;
  const off = (t * 9) % 60;
  for (let x = -60 + off; x < W + 60; x += 60) s += `<line x1="${x}" y1="0" x2="${x}" y2="${H}" stroke="#1b1917" stroke-width="2"/>`;
  for (let y = -60 + off; y < H + 60; y += 60) s += `<line x1="0" y1="${y}" x2="${W}" y2="${y}" stroke="#1b1917" stroke-width="2"/>`;
  s += `<circle cx="${W * .85 + Math.sin(t * .6) * 70}" cy="${H * .22 + Math.cos(t * .5) * 50}" r="${Math.min(W, H) * .5}" fill="url(#gA)"/>`;
  s += `<circle cx="${W * .05 + Math.cos(t * .4) * 60}" cy="${H * .85 + Math.sin(t * .5) * 60}" r="${Math.min(W, H) * .42}" fill="url(#gR)" opacity=".7"/>`;
  return s;
}
function lightBg(t) {
  let s = `<rect width="${W}" height="${H}" fill="${C.lBg}"/>`;
  const off = (t * 6) % 48;
  for (let x = -48 + off; x < W + 48; x += 48) for (let y = -48; y < H + 48; y += 48) s += `<circle cx="${x}" cy="${y + off}" r="2.4" fill="#e5e1db"/>`;
  s += `<circle cx="${W * .9 + Math.sin(t * .6) * 60}" cy="${H * .2 + Math.cos(t * .5) * 40}" r="${Math.min(W, H) * .5}" fill="url(#gA)" opacity=".55"/>`;
  s += `<circle cx="${W * .02 + Math.cos(t * .4) * 50}" cy="${H * .88}" r="${Math.min(W, H) * .4}" fill="url(#gR)" opacity=".35"/>`;
  return s;
}
const bar = (x, y) => `<rect x="${x}" y="${y}" width="120" height="12" fill="${C.red}"/>`;

function pill(cx, cy, text, o = {}) {
  const { size = 30, weight = 700, fill = C.red, tc = '#000', stroke = null, op = 1, padX = 28, h = 62, sc = 1 } = o;
  const w = measure(text, size, weight) + padX * 2;
  return `<g opacity="${op}" transform="translate(${cx} ${cy}) scale(${sc}) translate(${-cx} ${-cy})"><rect x="${cx - w / 2}" y="${cy - h / 2}" width="${w}" height="${h}" rx="${h / 2}" fill="${fill}" ${stroke ? `stroke="${stroke}" stroke-width="3"` : ''}/>${T(cx, cy + size * .36, text, { size, weight, fill: tc, anchor: 'middle' })}</g>`;
}
function node(x, y, w, h, label, o = {}) {
  const { fill = C.dPanel, stroke = C.dLine, sw = 3, tc = C.dFg, op = 1, sc = 1, glow = 0, size = 38, gc = null } = o;
  const cx = x + w / 2, cy = y + h / 2;
  let s = `<g opacity="${op}" transform="translate(${cx} ${cy}) scale(${sc}) translate(${-cx} ${-cy})">`;
  if (glow > 0) s += `<rect x="${x - 16}" y="${y - 16}" width="${w + 32}" height="${h + 32}" rx="34" fill="${gc || stroke}" opacity="${glow * .28}"/>`;
  s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="24" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
  s += T(cx, cy + size * .36, label, { size, weight: 700, fill: tc, anchor: 'middle' });
  return s + '</g>';
}
function pk(x, y, col, op = 1) {
  return `<circle cx="${x}" cy="${y}" r="26" fill="${col}" opacity="${.22 * op}"/><circle cx="${x}" cy="${y}" r="13" fill="${col}" opacity="${op}"/>`;
}
function star(cx, cy, r, fill, op = 1) {
  return `<polygon points="12,2 15.09,8.26 22,9.27 17,14.14 18.18,21.02 12,17.77 5.82,21.02 7,14.14 2,9.27 8.91,8.26" fill="${fill}" opacity="${op}" transform="translate(${cx - r} ${cy - r}) scale(${r / 12})"/>`;
}
function ic(name, x, y, size, col, sw = 2, op = 1) {
  const P = {
    phone: '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    pin: '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    chat: '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/>',
    check: '<polyline points="20 6 9 17 4 12"/>',
    x: '<line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>',
    calendar: '<rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>',
    mail: '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>'
  };
  return `<g opacity="${op}" transform="translate(${x} ${y}) scale(${size / 24})" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round">${P[name]}</g>`;
}
function caption(t, list, y, o = {}) {
  let s = '';
  for (const [a, b, txt] of list) {
    const pin = eo(seg(t, a, a + .4));
    const op = pin * (1 - seg(t, b - .35, b));
    if (op > 0) {
      const r = TL(540, y, txt, o.w || 900, { size: o.size || 54, weight: 700, fill: o.fill, anchor: 'middle', op, lh: 1.2 });
      s += `<g transform="translate(0 ${(1 - pin) * 22})">${r.svg}</g>`;
    }
  }
  return s;
}
function endBlock(t, a, th, q, cta, url, yq = 640, link = 'Link in the caption') {
  const p = eo(seg(t, a, a + .6));
  if (p <= 0) return '';
  let s = `<g opacity="${p}" transform="translate(0 ${(1 - p) * 30})">`;
  s += bar(90, yq - 120);
  const r = TL(90, yq, q, 900, { size: 68, weight: 700, fill: th.fg, lh: 1.18 });
  s += r.svg;
  const by = yq + r.h + 60;
  s += `<rect x="90" y="${by}" width="900" height="124" rx="62" fill="${C.red}"/>`;
  s += T(540, by + 78, cta, { size: 42, weight: 700, fill: '#000', anchor: 'middle' });
  if (link) {
    s += T(90, by + 206, link, { size: 40, weight: 700, fill: th.fg });
    s += T(90, by + 264, url, { size: 36, weight: 600, fill: th.dark ? C.amber : C.redText });
  } else {
    s += T(540, by + 200, url, { size: 40, weight: 700, fill: th.dark ? C.amber : C.redText, anchor: 'middle' });
  }
  return s + '</g>';
}

/* ---------- v3 helpers: light, clean, problem first ---------- */
function flatBg(t) {
  let s = `<rect width="${W}" height="${H}" fill="${C.lBg}"/>`;
  s += `<circle cx="${W * .92 + Math.sin(t * .5) * 40}" cy="${H * .12}" r="${Math.min(W, H) * .42}" fill="url(#gA)" opacity=".28"/>`;
  return s;
}
function chip(x, y, text, op = 1) {
  const w = measure(text, 24, 700) + text.length * 1.6 + 52;
  return `<g opacity="${op}"><rect x="${x}" y="${y}" width="${w}" height="52" rx="26" fill="${C.ink}"/>${T(x + 26, y + 34, text, { size: 24, weight: 700, fill: '#fff', ls: 1.6 })}</g>`;
}
/* headline with [[highlighted phrase]] drawn as an amber marker behind the text */
function HL(x, y, text, maxw, o = {}) {
  const { size = 60, weight = 700, fill = '#000', lh = 1.15, sweep = 1, op = 1 } = o;
  const words = []; let hl = false;
  for (const p of text.split(/(\[\[|\]\])/)) {
    if (p === '[[') hl = true; else if (p === ']]') hl = false;
    else p.split(' ').filter(Boolean).forEach(w => words.push({ w, hl }));
  }
  const lines = []; let cur = [];
  for (const wd of words) {
    const test = cur.concat([wd]).map(a => a.w).join(' ');
    if (cur.length && measure(test, size, weight) > maxw) { lines.push(cur); cur = [wd]; } else cur.push(wd);
  }
  lines.push(cur);
  let rects = '', txt = '';
  lines.forEach((ln, i) => {
    const by = y + i * size * lh;
    let run = null;
    const flush = () => { if (run) { const w = (run.e - run.s + 22) * sweep; rects += `<rect x="${run.s - 11}" y="${by - size * .84}" width="${w}" height="${size * 1.1}" rx="9" fill="${C.amber}" opacity="${op}"/>`; run = null; } };
    ln.forEach((wd, j) => {
      const pre = ln.slice(0, j).map(a => a.w).join(' ') + (j ? ' ' : '');
      const sx = x + measure(pre, size, weight), ex = sx + measure(wd.w, size, weight);
      if (wd.hl) { if (!run) run = { s: sx, e: ex }; else run.e = ex; } else flush();
    });
    flush();
    txt += T(x, by, ln.map(a => a.w).join(' '), { size, weight, fill, op });
  });
  return { svg: rects + txt, h: lines.length * size * lh, n: lines.length };
}
const ln = (x, y, w, h, label, o = {}) => node(x, y, w, h, label, Object.assign({ fill: '#fff', stroke: C.lLine, tc: '#000' }, o));
