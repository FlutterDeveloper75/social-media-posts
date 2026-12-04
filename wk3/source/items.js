const ITEMS = {};

/* ---------- static image (1080 x 1350): audience chip, problem headline with marker, one picture, question ---------- */
function staticItem(chipText, headline, sub, question, art, artH, url) {
  return {
    w: 1080, h: 1350, dur: 0, logo: { x: 90, y: 1222, w: 300, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(0);
      s += `<rect x="0" y="0" width="${W}" height="10" fill="${C.red}"/>`;
      s += chip(90, 70, chipText);
      const hd = HL(90, 236, headline, 900, { size: 66, lh: 1.17 });
      s += hd.svg;
      const sy = 236 + (hd.n - 1) * 66 * 1.17 + 66;
      const sb = TL(90, sy, sub, 900, { size: 32, weight: 500, fill: th.mute, lh: 1.35 });
      s += sb.svg;
      const ay0 = sy + (sb.n - 1) * 32 * 1.35 + 50, ay1 = 1000;
      const sc = Math.min(1, (ay1 - ay0) / artH);
      const tx = 90 + 900 * (1 - sc) / 2, ty = ay0 + ((ay1 - ay0) - artH * sc) / 2;
      s += `<g transform="translate(${tx} ${ty}) scale(${sc})">${art(th)}</g>`;
      const q = TL(0, 0, question, 780, { size: 38, weight: 600, lh: 1.28 });
      const qh = q.n * 38 * 1.28 + 52, qy = 1030;
      s += `<rect x="90" y="${qy}" width="900" height="${qh}" rx="16" fill="#fff" stroke="${th.line}" stroke-width="2"/><rect x="90" y="${qy}" width="10" height="${qh}" fill="${C.red}"/>`;
      s += TL(138, qy + 26 + 34, question, 780, { size: 38, weight: 600, fill: th.fg, lh: 1.28 }).svg;
      s += T(990, 1272, url, { size: 28, weight: 500, fill: th.mute, anchor: 'end' });
      return s;
    }
  };
}

/* ---------- static art (design box 900 wide) ---------- */
const artF1 = th => {
  let s = `<rect x="40" y="0" width="250" height="420" rx="46" fill="#fff" stroke="${C.ink}" stroke-width="8"/>`;
  s += `<rect x="62" y="34" width="206" height="170" rx="24" fill="${C.red}" opacity=".14"/>`;
  s += ic('phone', 135, 56, 60, C.redText, 2.2);
  s += T(165, 150, 'Missed call', { size: 28, weight: 700, fill: C.redText, anchor: 'middle' });
  s += T(165, 184, 'Just now', { size: 22, weight: 500, fill: th.mute, anchor: 'middle' });
  s += `<rect x="62" y="230" width="206" height="22" rx="11" fill="${C.lLine}"/><rect x="62" y="270" width="150" height="22" rx="11" fill="${C.lLine}"/><rect x="62" y="330" width="206" height="56" rx="28" fill="${C.ink}"/>`;
  s += T(165, 366, 'Call back', { size: 24, weight: 700, fill: '#fff', anchor: 'middle' });
  s += `<path d="M330 210 L548 210" stroke="${C.ink}" stroke-width="5" stroke-dasharray="3 15" stroke-linecap="round"/><polygon points="548,192 582,210 548,228" fill="${C.ink}"/>`;
  s += T(446, 176, 'within a minute', { size: 26, weight: 600, fill: th.mute, anchor: 'middle' });
  s += `<rect x="600" y="86" width="300" height="220" rx="40" fill="${C.ink}"/><polygon points="640,306 620,350 690,306" fill="${C.ink}"/>`;
  s += TL(630, 150, 'Sorry we missed you. How can we help?', 244, { size: 28, weight: 600, fill: '#fff', lh: 1.32 }).svg;
  s += T(780, 400, 'Automatic text reply', { size: 24, weight: 500, fill: th.mute, anchor: 'middle' });
  return s;
};
const artF3 = th => {
  let s = `<rect x="0" y="0" width="900" height="430" rx="34" fill="#fff" stroke="${C.lLine}" stroke-width="3"/>`;
  s += `<circle cx="70" cy="66" r="34" fill="${C.lLine}"/><rect x="124" y="40" width="200" height="20" rx="10" fill="${C.lLine}"/>`;
  for (let i = 0; i < 5; i++) s += star(138 + i * 36, 96, 15, i < 1 ? C.amber : C.lLine);
  s += T(860, 62, 'Example review', { size: 22, weight: 600, fill: th.mute, anchor: 'end' });
  s += TL(124, 156, 'Waited 40 minutes for our food and nobody checked on us.', 730, { size: 32, weight: 500, fill: th.fg, lh: 1.3 }).svg;
  s += `<rect x="124" y="240" width="740" height="150" rx="26" fill="none" stroke="${C.red}" stroke-width="3" stroke-dasharray="10 10"/>`;
  s += T(160, 306, 'Your reply goes here', { size: 30, weight: 600, fill: th.mute });
  s += T(160, 358, 'No reply yet', { size: 26, weight: 700, fill: C.redText });
  return s;
};
const artF4 = th => {
  let s = T(88, 28, 'Four weeks of posts', { size: 28, weight: 700, fill: th.fg });
  const filled = [3, 11, 19];
  for (let r = 0; r < 4; r++) for (let c = 0; c < 7; c++) {
    const i = r * 7 + c, x = 88 + c * 106, y = 56 + r * 106, f = filled.includes(i);
    s += f ? `<rect x="${x}" y="${y}" width="88" height="88" rx="18" fill="${C.amber}"/>${ic('check', x + 24, y + 24, 40, '#000', 3)}`
      : `<rect x="${x}" y="${y}" width="88" height="88" rx="18" fill="none" stroke="${C.lLine}" stroke-width="3" stroke-dasharray="8 8"/>`;
  }
  s += `<rect x="88" y="496" width="30" height="30" rx="8" fill="${C.amber}"/>` + T(130, 522, 'Posted', { size: 26, weight: 600, fill: th.mute });
  s += `<rect x="260" y="496" width="30" height="30" rx="8" fill="none" stroke="${C.lLine}" stroke-width="3" stroke-dasharray="6 6"/>` + T(302, 522, 'Nothing posted', { size: 26, weight: 600, fill: th.mute });
  return s;
};
const artL1 = th => {
  let s = ln(0, 60, 300, 140, 'ERP', { size: 46 }) + ln(600, 60, 300, 140, 'WMS', { size: 46 });
  s += `<path d="M322 130 L560 130" stroke="${C.ink}" stroke-width="5" stroke-dasharray="3 15" stroke-linecap="round"/><polygon points="560,112 594,130 560,148" fill="${C.ink}"/>`;
  s += pill(450, 250, 'retyped by hand', { size: 28, fill: '#fff', tc: C.redText, stroke: C.red });
  s += T(450, 346, 'No automatic handoff', { size: 28, weight: 600, fill: th.mute, anchor: 'middle' });
  return s;
};
const artL3 = th => {
  let s = ln(0, 60, 230, 130, 'Field app', { size: 32 }) + ln(670, 60, 230, 130, 'Billing', { size: 32 });
  s += `<rect x="330" y="20" width="240" height="210" rx="22" fill="#fff" stroke="${C.lLine}" stroke-width="3"/>`;
  s += `<rect x="330" y="20" width="240" height="50" rx="22" fill="${C.amber}"/><rect x="330" y="50" width="240" height="20" fill="${C.amber}"/>`;
  for (let i = 1; i < 3; i++) s += `<line x1="${330 + i * 80}" y1="20" x2="${330 + i * 80}" y2="230" stroke="${C.lLine}" stroke-width="3"/>`;
  for (let j = 0; j < 3; j++) s += `<line x1="330" y1="${110 + j * 40}" x2="570" y2="${110 + j * 40}" stroke="${C.lLine}" stroke-width="3"/>`;
  s += `<path d="M236 125 L314 125" stroke="${C.ink}" stroke-width="5" stroke-dasharray="3 13" stroke-linecap="round"/><polygon points="312,109 340,125 312,141" fill="${C.ink}"/>`;
  s += `<path d="M576 125 L654 125" stroke="${C.ink}" stroke-width="5" stroke-dasharray="3 13" stroke-linecap="round"/><polygon points="652,109 680,125 652,141" fill="${C.ink}"/>`;
  s += T(274, 96, 'copy', { size: 24, weight: 600, fill: th.mute, anchor: 'middle' }) + T(614, 96, 'paste', { size: 24, weight: 600, fill: th.mute, anchor: 'middle' });
  s += pill(450, 310, 'retyped by hand', { size: 28, fill: '#fff', tc: C.redText, stroke: C.red });
  return s;
};
const artL4 = th => {
  let s = `<rect x="0" y="0" width="900" height="420" rx="30" fill="#fff" stroke="${C.lLine}" stroke-width="3"/>`;
  s += `<circle cx="40" cy="38" r="9" fill="${C.lLine}"/><circle cx="72" cy="38" r="9" fill="${C.lLine}"/><circle cx="104" cy="38" r="9" fill="${C.lLine}"/>`;
  s += T(860, 46, 'Illustrative', { size: 22, weight: 600, fill: th.mute, anchor: 'end' });
  s += `<line x1="0" y1="76" x2="900" y2="76" stroke="${C.lLine}" stroke-width="3"/>`;
  s += T(44, 140, 'Franchisee portal', { size: 36, weight: 700, fill: th.fg });
  [['Royalty statement', 190], ['Sales report', 290]].forEach(([n, y]) => {
    s += `<rect x="44" y="${y}" width="812" height="80" rx="18" fill="${C.lBg}"/>`;
    s += T(76, y + 51, n, { size: 30, weight: 600, fill: th.fg });
    s += pill(600, y + 40, 'Ready', { size: 24, fill: C.amber, h: 48, padX: 24 });
    s += `<rect x="708" y="${y + 14}" width="130" height="52" rx="26" fill="${C.ink}"/>` + T(773, y + 49, 'Open', { size: 24, weight: 700, fill: '#fff', anchor: 'middle' });
  });
  return s;
};

const FB = 'platsera.com/growth', LI = 'platsera.com';
ITEMS['f1-missed-call'] = staticItem('FOR HVAC AND SERVICE BUSINESSES', 'Miss the call and they dial the [[next HVAC company.]]', 'A text reply within a minute keeps the job open.', 'If a customer called right now, who would answer?', artF1, 430, FB);
ITEMS['f3-reply-reviews'] = staticItem('FOR RESTAURANT OWNERS', 'New guests read [[how you answer]] a bad review.', 'Reply to every review. Keep it short and calm.', 'When did you last reply to a review?', artF3, 430, FB);
ITEMS['f4-no-time-to-post'] = staticItem('FOR RESTAURANT OWNERS', 'Busy kitchen. [[Quiet Facebook page.]]', 'Founding rate for the first 20 restaurants: Starter at $299 a month.', 'What did your restaurant post last week?', artF4, 540, FB);
ITEMS['l1-handoff'] = staticItem('FOR FOOD DISTRIBUTORS AND MANUFACTURERS', 'Someone [[retypes every order]] from the ERP into the WMS.', 'That handoff is where errors and delays start.', 'Where does someone retype data between two of your systems?', artL1, 380, LI);
ITEMS['l3-spreadsheet'] = staticItem('FOR HVAC AND SERVICE BUSINESSES', 'A job closes in the field app. Someone [[retypes it for billing.]]', 'In my view, a spreadsheet between two systems is an integration nobody built.', 'Which spreadsheet at your company sits between two systems?', artL3, 340, LI);
ITEMS['l4-portal'] = staticItem('FOR RESTAURANT GROUPS AND FRANCHISORS', 'Franchisees should not have to [[ask for their royalty report.]]', 'We built franchisee portals and royalty automation for Port of Peri Peri.', 'What do your customers or franchisees still have to email you for?', artL4, 420, LI);

/* ---------- shared video bits ---------- */
const vtop = (t, D, chipText, col) => `<rect x="0" y="0" width="${W * t / D}" height="8" fill="${col}"/>` + chip(90, 70, chipText, eo(seg(t, 0, .5)));

/* ---------- L2: where a chargeback starts (29s, light) ---------- */
ITEMS['l2-chargeback'] = (() => {
  const D = 29, NX = 100, NW = 420, NH = 96, cx = NX + NW / 2;
  const ys = [620, 790, 960, 1130, 1300], names = ['ERP', 'EDI feed', 'WMS', 'Shipment', 'Retailer'];
  const top = ys[0] + NH / 2, bot = ys[4] + NH / 2, trav = 5.0;
  const gapA = ys[1] + NH, gapB = ys[2], gapY = (gapA + gapB) / 2;
  const tBreak = 8.6, tFix = 16.2, redEnd = tFix - 1.9;
  const spawns = []; for (let ts = 3.4; ts < 21; ts += 1.15) spawns.push(ts);
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + vtop(t, D, 'FOR FOOD AND CPG SUPPLIERS', C.red);
      const tin = eo(seg(t, .2, 1)), tout = 1 - seg(t, 2.9, 3.6);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${HL(90, 650, 'Where does a [[chargeback start?]]', 900, { size: 96, lh: 1.15, sweep: eo(seg(t, .9, 1.7)) }).svg}</g>`;
      const da = eo(seg(t, 2.8, 3.8)) * (1 - seg(t, 20.3, 21.0));
      if (da > .01) {
        let d = '';
        for (let i = 0; i < 4; i++) {
          const y1 = ys[i] + NH, y2 = ys[i + 1];
          const lit = t >= tFix + 1.4 ? C.amber : C.lLine;
          d += `<line x1="${cx}" y1="${y1}" x2="${cx}" y2="${y2}" stroke="${lit}" stroke-width="5" stroke-linecap="round"/>`;
        }
        if (t >= tBreak && t < tFix + .6) {
          const bk = eo(seg(t, tBreak, tBreak + .4)), fade = 1 - seg(t, tFix, tFix + .5);
          d += `<rect x="${cx - 12}" y="${gapA + 12}" width="24" height="${gapB - gapA - 24}" fill="${C.lBg}" opacity="${bk * fade}"/>`;
          d += `<line x1="${cx}" y1="${gapA}" x2="${cx}" y2="${gapA + 14}" stroke="${C.red}" stroke-width="5" opacity="${fade}"/><line x1="${cx}" y1="${gapB - 14}" x2="${cx}" y2="${gapB}" stroke="${C.red}" stroke-width="5" opacity="${fade}"/>`;
          d += `<g opacity="${bk * fade}"><circle cx="${cx}" cy="${gapY}" r="${22 + Math.sin(t * 8) * 3}" fill="#fff" stroke="${C.red}" stroke-width="5"/>${ic('x', cx - 12, gapY - 12, 24, C.red, 3.4)}</g>`;
        }
        if (t >= tFix) {
          const br = eo(seg(t, tFix, tFix + 1.2));
          d += `<line x1="${cx}" y1="${gapA}" x2="${cx}" y2="${lerp(gapA, gapB, br)}" stroke="${C.amber}" stroke-width="12" stroke-linecap="round"/>`;
        }
        const pkts = [];
        for (const ts of spawns) {
          const u = (t - ts) / trav; if (u < 0 || u > 1) continue;
          const y = lerp(top, bot, u), blocked = ts >= tBreak && ts < redEnd;
          const tr = ts + trav * (gapY - top) / (bot - top);
          if (blocked) {
            if (y < gapY - 26) pkts.push([cx, y, C.red]);
            else if (t - tr < .5) { const k = (t - tr) / .5; d += `<circle cx="${cx}" cy="${gapY}" r="${30 + k * 50}" fill="none" stroke="${C.red}" stroke-width="5" opacity="${1 - k}"/>`; }
            continue;
          }
          pkts.push([cx, y, C.amber]);
        }
        const litc = ys.map(y0 => { for (const p of pkts) if (p[1] > y0 - 18 && p[1] < y0 + NH + 18) return p[2]; return null; });
        for (const p of pkts) d += pk(p[0], p[1], p[2]);
        for (let i = 0; i < 5; i++) {
          let o = { stroke: litc[i] || C.lLine, glow: litc[i] ? .7 : 0, sw: litc[i] ? 5 : 3, gc: litc[i] };
          if (i === 2) o.op = 1 - .5 * eo(seg(t, 11, 11.5)) * (1 - seg(t, tFix, tFix + .6));
          if (i === 3 && t > 12.6) { const k = eo(seg(t, 12.6, 13)) * (1 - seg(t, tFix + .1, tFix + .7)); if (k > 0) { o.stroke = C.red; o.glow = k; o.sw = 5; o.gc = C.red; } }
          d += ln(NX, ys[i], NW, NH, names[i], o);
        }
        const tg = (a, i, txt, o) => {
          const op = eo(seg(t, a, a + .3)) * (1 - seg(t, tFix + .1, tFix + .7));
          return op > 0 ? pill(770, ys[i] + NH / 2, txt, Object.assign({ op, sc: back(seg(t, a, a + .45)) }, o)) : '';
        };
        d += tg(tBreak, 0, 'Order changed', { fill: C.red });
        d += tg(11.0, 2, 'Never told', { fill: '#fff', tc: C.redText, stroke: C.red });
        d += tg(14.2, 4, 'Chargeback', { fill: C.red });
        const fx = eo(seg(t, tFix + .4, tFix + .8)) * (1 - seg(t, 19.6, 20.2));
        if (fx > 0) d += pill(770, gapY, 'The handoff, built', { fill: C.amber, op: fx, sc: back(seg(t, tFix + .4, tFix + .9)) });
        s += `<g opacity="${da}">${d}</g>`;
        s += `<g opacity="${da}">${bar(90, 190)}${HL(90, 296, 'Where does a [[chargeback start?]]', 900, { size: 60, lh: 1.15 }).svg}${T(90, 424, 'Illustrative example', { size: 28, weight: 500, fill: th.mute })}</g>`;
      }
      s += caption(t, [[3.9, 8.4, 'Orders move through your systems.'], [8.7, 10.9, 'An order changes in the ERP.'], [10.9, 12.7, 'The warehouse never hears about it.'], [12.7, 14.3, 'The shipment goes out wrong.'], [14.3, 16.1, 'A chargeback follows.'], [16.5, 20.2, 'Close the gap and the change travels.']], 1510, { fill: th.fg });
      const so = eo(seg(t, 20.6, 21.2)) * (1 - seg(t, 24.0, 24.5));
      if (so > 0) s += `<g opacity="${so}" transform="translate(0 ${(1 - so) * 30})">${bar(90, 560)}${HL(90, 690, 'In my view, [[many chargebacks start in the gap between systems.]]', 900, { size: 80, lh: 1.17, sweep: eo(seg(t, 21.0, 22.0)) }).svg}</g>`;
      s += endBlock(t, 24.6, th, 'Where does a change in one system fail to reach the next?', 'Book a free technology review', 'platsera.com/contact', 620);
      return s;
    }
  };
})();

/* ---------- L5: start with one handoff (29s, light) ---------- */
ITEMS['l5-one-handoff'] = (() => {
  const D = 29, NX = 290, NW = 500, NH = 100, yA = 560, yB = 1150, cx = NX + NW / 2;
  const net = { nodes: [['Orders', 130, 640], ['Warehouse', 650, 640], ['EDI feed', 130, 900], ['Portal', 650, 900], ['Reports', 390, 1160]], w: 300, h: 96 };
  const links = [
    { pts: [[430, 688], [650, 688]], at: 19.2 },
    { pts: [[280, 736], [280, 900]], at: 20.0 },
    { pts: [[800, 736], [800, 900]], at: 20.8 },
    { pts: [[280, 996], [280, 1208], [390, 1208]], at: 21.6 },
    { pts: [[800, 996], [800, 1208], [690, 1208]], at: 22.4 }
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + `<rect x="0" y="0" width="${W * t / D}" height="8" fill="${C.red}"/>` + chip(90, 70, 'AUTOMATION FOR OPERATIONS TEAMS', 1);
      const tin = 1, tout = 1 - seg(t, 2.9, 3.6);
      if (tout > 0) {
        const r = HL(90, 650, 'Start with [[one handoff.]]', 900, { size: 100, lh: 1.15, sweep: 1 });
        s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${r.svg}${T(90, 650 + r.h + 30, 'Fix it. Then fix the next.', { size: 48, weight: 500, fill: C.redText })}</g>`;
      }
      const da = eo(seg(t, 2.8, 3.6)) * (1 - seg(t, 18.4, 19.1));
      if (da > .01) {
        let d = '';
        const built = eo(seg(t, 9.4, 10.8));
        const ya = yA + NH, yb = yB;
        if (t < 9.6) {
          d += `<line x1="${cx}" y1="${ya}" x2="${cx}" y2="${yb}" stroke="${C.lLine}" stroke-width="5" stroke-dasharray="3 16" stroke-linecap="round"/>`;
          for (let k = 0; k < 3; k++) {
            const ph = (t * .45 + k / 3) % 1, st = Math.floor(ph * 6) / 5;
            const y = lerp(ya + 30, yb - 30, clamp(st));
            d += `<rect x="${cx - 55}" y="${y - 14}" width="110" height="28" rx="8" fill="#b9b3aa"/><rect x="${cx - 40}" y="${y - 4}" width="60" height="8" rx="4" fill="#fff" opacity=".8"/>`;
          }
        }
        if (t >= 9.4) d += `<line x1="${cx}" y1="${ya}" x2="${cx}" y2="${lerp(ya, yb, built)}" stroke="${C.amber}" stroke-width="12" stroke-linecap="round"/>`;
        const pc = [];
        if (t >= 10.8) for (let k = 0; ; k++) { const ts = 10.8 + k * .9; if (ts > t) break; const u = (t - ts) / 2.2; if (u <= 1) pc.push(lerp(ya, yb, u)); }
        pc.forEach(y => { d += pk(cx, y, C.amber); });
        const la = t >= 10.8, lit = la ? C.amber : C.lLine;
        d += ln(NX, yA, NW, NH, 'Orders', { stroke: lit, glow: la ? .7 : 0, sw: la ? 5 : 3, size: 42 });
        d += ln(NX, yB, NW, NH, 'Warehouse', { stroke: lit, glow: la ? .7 : 0, sw: la ? 5 : 3, size: 42 });
        const mid = (ya + yb) / 2;
        const p1 = (1 - seg(t, 9.2, 9.7)) * eo(seg(t, 3.8, 4.3));
        if (p1 > 0) d += pill(cx + 230, mid, 'Retyped by hand', { size: 28, fill: '#fff', tc: C.redText, stroke: C.red, op: p1 });
        const p2 = eo(seg(t, 10.4, 10.8)) * (1 - seg(t, 14.0, 14.4));
        if (p2 > 0) d += pill(cx + 230, mid, 'Built once', { size: 28, fill: C.amber, op: p2, sc: back(seg(t, 10.4, 10.9)) });
        const p3 = eo(seg(t, 14.4, 14.8));
        if (p3 > 0) d += pill(cx + 230, mid, 'Running', { size: 28, fill: C.amber, op: p3 * (1 - seg(t, 18.4, 19)), sc: back(seg(t, 14.4, 14.9)) });
        s += `<g opacity="${da}">${d}</g>`;
        s += `<g opacity="${da}">${bar(90, 190)}${HL(90, 296, 'Start with [[one handoff.]]', 900, { size: 60, lh: 1.15 }).svg}</g>`;
      }
      const na = eo(seg(t, 18.9, 19.6)) * (1 - seg(t, 23.6, 24.4));
      if (na > .01) {
        let d = '';
        const shown = [0, 1, 2, 3, 4].map(i => i < 2 ? 1 : eo(seg(t, 19.6 + (i - 2) * .8, 20.1 + (i - 2) * .8)));
        links.forEach(L => {
          const u = eo(seg(t, L.at, L.at + .9));
          if (u <= 0) return;
          const n = L.pts.length;
          let path = 'M' + L.pts[0].join(' ');
          const end = pathPos(L.pts, u);
          for (let i = 1; i < n; i++) { const a = L.pts[i - 1], b = L.pts[i]; const inside = (end[0] - a[0]) * (end[0] - b[0]) <= 0 && (end[1] - a[1]) * (end[1] - b[1]) <= 0; if (inside && (Math.abs(end[0] - b[0]) + Math.abs(end[1] - b[1])) > 0.5) { path += ' L' + end.join(' '); break; } path += ' L' + b.join(' '); }
          d += `<path d="${path}" fill="none" stroke="${C.amber}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>`;
          if (u >= 1) { const q = ((t - L.at) * .5) % 1; const p = pathPos(L.pts, q); d += pk(p[0], p[1], C.amber); }
        });
        net.nodes.forEach(([n, x, y], i) => { d += ln(x, y, net.w, net.h, n, { stroke: i < 2 ? C.amber : (shown[i] > .5 ? C.amber : C.lLine), glow: i < 2 ? .5 : shown[i] * .5, sw: 4, size: 34, op: shown[i], sc: .9 + .1 * shown[i] }); });
        s += `<g opacity="${na}">${d}</g>`;
      }
      s += caption(t, [[3.4, 8.9, '1. Pick the handoff your team retypes.'], [9.3, 13.9, '2. Build it around the systems you already have.'], [14.3, 18.4, '3. Let it run.'], [19.5, 23.5, '4. Then pick the next one.']], 1510, { fill: th.fg });
      s += endBlock(t, 23.9, th, 'Which single handoff costs your team the most time each week?', 'Book a free technology review', 'platsera.com/contact', 560, '');
      return s;
    }
  };
})();

/* ---------- F2: google your restaurant (27s, light) ---------- */
ITEMS['f2-search-yourself'] = (() => {
  const D = 27;
  const hl = (x, y, w, h, a, b, t) => { const k = eo(seg(t, a, a + .3)) * (1 - seg(t, b - .3, b)); return k > 0 ? `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="20" fill="none" stroke="${C.red}" stroke-width="${5 + Math.sin(t * 6) * 1.2}" opacity="${k}"/>` : ''; };
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + vtop(t, D, 'FOR RESTAURANT OWNERS', C.red);
      const tin = eo(seg(t, .2, 1)), tout = 1 - seg(t, 2.1, 2.8);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 560)}${HL(90, 690, 'Google [[your restaurant]] right now.', 900, { size: 92, lh: 1.15, sweep: eo(seg(t, .8, 1.6)) }).svg}</g>`;
      const pe = back(seg(t, 2.2, 3.4)), pa = 1 - .9 * seg(t, 22.6, 23.4);
      if (t > 2.2 && pa > .05) {
        let d = '';
        d += `<rect x="270" y="330" width="540" height="1010" rx="74" fill="#fff" stroke="${C.ink}" stroke-width="10"/><rect x="288" y="348" width="504" height="974" rx="58" fill="#fff"/>`;
        d += `<rect x="312" y="388" width="456" height="76" rx="38" fill="${C.lBg}" stroke="${C.lLine}" stroke-width="3"/>`;
        const str = 'Your Restaurant Name', n = Math.floor(seg(t, 3.6, 5.2) * str.length);
        d += T(344, 438, str.slice(0, n) + ((t * 2) % 1 < .5 && t < 5.6 ? '|' : ''), { size: 28, weight: 500, fill: th.fg });
        const ra = eo(seg(t, 5.4, 6.2));
        if (ra > 0) {
          d += `<g opacity="${ra}" transform="translate(0 ${(1 - ra) * 20})">`;
          d += T(320, 556, 'Your Restaurant', { size: 38, weight: 700, fill: th.fg });
          for (let i = 0; i < 5; i++) d += star(334 + i * 38, 592, 15, C.amber);
          d += `<rect x="312" y="650" width="456" height="78" rx="16" fill="${C.lBg}"/>` + T(336, 700, 'Open now · Closes 9 PM', { size: 28, weight: 600, fill: th.fg });
          for (let i = 0; i < 3; i++) { const x = 312 + i * 156; d += `<rect x="${x}" y="770" width="144" height="150" rx="20" fill="${C.lLine}"/><circle cx="${x + 40}" cy="816" r="14" fill="${C.lBg}"/><polygon points="${x + 14},900 ${x + 62},838 ${x + 96},884 ${x + 116},860 ${x + 132},900" fill="${C.lBg}"/>`; }
          d += `<rect x="312" y="944" width="456" height="296" rx="20" fill="#fff" stroke="${C.lLine}" stroke-width="3"/>`;
          d += T(336, 990, 'Latest review', { size: 26, weight: 600, fill: th.mute });
          for (let i = 0; i < 5; i++) d += star(350 + i * 34, 1032, 13, C.amber);
          d += `<rect x="336" y="1066" width="400" height="16" rx="8" fill="${C.lLine}"/><rect x="336" y="1096" width="310" height="16" rx="8" fill="${C.lLine}"/>`;
          d += pill(470, 1190, 'No reply yet', { size: 26, fill: '#fff', tc: C.redText, stroke: C.red, h: 56 });
          d += '</g>';
        }
        d += hl(300, 640, 480, 98, 6.4, 10.8, t) + hl(300, 760, 480, 170, 11.0, 15.4, t) + hl(300, 934, 480, 316, 15.6, 19.8, t);
        s += `<g opacity="${pa}" transform="translate(0 ${(1 - pe) * 1500})">${d}</g>`;
      }
      s += caption(t, [[6.4, 10.8, 'Are your hours right?'], [11.0, 15.4, 'Do the photos look current?'], [15.6, 19.8, 'Did you reply to your last review?'], [19.9, 22.8, 'That is what a new guest sees before they come in.']], 1470, { fill: th.fg });
      s += endBlock(t, 23.2, th, 'Which of the three needs attention first?', 'Book a 30 minute marketing review', 'platsera.com/contact', 640);
      return s;
    }
  };
})();

/* ---------- F5: three questions (27s, light) ---------- */
ITEMS['f5-three-questions'] = (() => {
  const D = 27;
  const cards = [
    { a: 3.0, y: 330, n: '1', icon: 'phone', q: 'Which calls this month came from your marketing?' },
    { a: 8.0, y: 680, n: '2', icon: 'pin', q: 'Are your hours and service area the same on Google, Apple Maps and Yelp?' },
    { a: 13.0, y: 1030, n: '3', icon: 'chat', q: 'Who replies to your reviews?' }
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + vtop(t, D, 'FOR HVAC AND SERVICE BUSINESSES', C.red);
      const tin = eo(seg(t, .2, 1)), tout = 1 - seg(t, 2.3, 3.0);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${HL(90, 650, 'Three questions to ask [[whoever runs your marketing.]]', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, .9, 1.7)) }).svg}</g>`;
      const cardsOp = 1 - seg(t, 18.1, 18.9);
      let d = '';
      cards.forEach(c => {
        const p = back(seg(t, c.a, c.a + .7)), vis = eo(seg(t, c.a, c.a + .4));
        if (vis <= 0) return;
        const active = t >= c.a && t < c.a + 5;
        const sc = active ? 1.02 : 1;
        const cxm = 540, cym = c.y + 150;
        d += `<g opacity="${vis}" transform="translate(${(1 - p) * 420} 0)"><g transform="translate(${cxm} ${cym}) scale(${sc}) translate(${-cxm} ${-cym})">`;
        d += `<rect x="90" y="${c.y}" width="900" height="300" rx="34" fill="#fff" stroke="${active ? C.red : C.lLine}" stroke-width="${active ? 6 : 3}"/>`;
        d += T(140, c.y + 215, c.n, { size: 170, weight: 800, fill: C.redText, op: .95 });
        d += TL(300, c.y + 108, c.q, 520, { size: 38, weight: 700, fill: th.fg, lh: 1.25 }).svg;
        d += ic(c.icon, 868, c.y + 36, 72, C.ink, 1.8);
        d += '</g></g>';
      });
      s += `<g opacity="${cardsOp}">${d}</g>`;
      const so = eo(seg(t, 18.5, 19.1)) * (1 - seg(t, 22.1, 22.6));
      if (so > 0) s += `<g opacity="${so}" transform="translate(0 ${(1 - so) * 30})">${bar(90, 600)}${HL(90, 730, 'If you cannot answer one, [[start there.]]', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, 18.9, 19.7)) }).svg}</g>`;
      s += endBlock(t, 22.8, th, 'Which one could you not answer today?', 'Book a 30 minute marketing review', 'platsera.com/growth/home-services', 640);
      return s;
    }
  };
})();

/* ---------- F5 Instagram: three questions, link in bio ---------- */
ITEMS['f5-three-questions-ig'] = (() => {
  const D = 27;
  const cards = [
    { a: 3.0, y: 330, n: '1', icon: 'phone', q: 'Which calls this month came from your marketing?' },
    { a: 8.0, y: 680, n: '2', icon: 'pin', q: 'Are your hours and service area the same on Google, Apple Maps and Yelp?' },
    { a: 13.0, y: 1030, n: '3', icon: 'chat', q: 'Who replies to your reviews?' }
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + vtop(t, D, 'FOR HVAC AND SERVICE BUSINESSES', C.red);
      const tin = eo(seg(t, .2, 1)), tout = 1 - seg(t, 2.3, 3.0);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${HL(90, 650, 'Three questions to ask [[whoever runs your marketing.]]', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, .9, 1.7)) }).svg}</g>`;
      const cardsOp = 1 - seg(t, 18.1, 18.9);
      let d = '';
      cards.forEach(c => {
        const p = back(seg(t, c.a, c.a + .7)), vis = eo(seg(t, c.a, c.a + .4));
        if (vis <= 0) return;
        const active = t >= c.a && t < c.a + 5;
        const sc = active ? 1.02 : 1;
        const cxm = 540, cym = c.y + 150;
        d += `<g opacity="${vis}" transform="translate(${(1 - p) * 420} 0)"><g transform="translate(${cxm} ${cym}) scale(${sc}) translate(${-cxm} ${-cym})">`;
        d += `<rect x="90" y="${c.y}" width="900" height="300" rx="34" fill="#fff" stroke="${active ? C.red : C.lLine}" stroke-width="${active ? 6 : 3}"/>`;
        d += T(140, c.y + 215, c.n, { size: 170, weight: 800, fill: C.redText, op: .95 });
        d += TL(300, c.y + 108, c.q, 520, { size: 38, weight: 700, fill: th.fg, lh: 1.25 }).svg;
        d += ic(c.icon, 868, c.y + 36, 72, C.ink, 1.8);
        d += '</g></g>';
      });
      s += `<g opacity="${cardsOp}">${d}</g>`;
      const so = eo(seg(t, 18.5, 19.1)) * (1 - seg(t, 22.1, 22.6));
      if (so > 0) s += `<g opacity="${so}" transform="translate(0 ${(1 - so) * 30})">${bar(90, 600)}${HL(90, 730, 'If you cannot answer one, [[start there.]]', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, 18.9, 19.7)) }).svg}</g>`;
      s += endBlock(t, 22.8, th, 'Which one could you not answer today?', 'Book a 30 minute marketing review', 'platsera.com/growth', 640, 'Link in bio');
      return s;
    }
  };
})();

/* ---------- F5 Facebook: three questions, growth URL ---------- */
ITEMS['f5-three-questions-fb'] = (() => {
  const D = 27;
  const cards = [
    { a: 3.0, y: 330, n: '1', icon: 'phone', q: 'Which calls this month came from your marketing?' },
    { a: 8.0, y: 680, n: '2', icon: 'pin', q: 'Are your hours and service area the same on Google, Apple Maps and Yelp?' },
    { a: 13.0, y: 1030, n: '3', icon: 'chat', q: 'Who replies to your reviews?' }
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + vtop(t, D, 'FOR HVAC AND SERVICE BUSINESSES', C.red);
      const tin = eo(seg(t, .2, 1)), tout = 1 - seg(t, 2.3, 3.0);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${HL(90, 650, 'Three questions to ask [[whoever runs your marketing.]]', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, .9, 1.7)) }).svg}</g>`;
      const cardsOp = 1 - seg(t, 18.1, 18.9);
      let d = '';
      cards.forEach(c => {
        const p = back(seg(t, c.a, c.a + .7)), vis = eo(seg(t, c.a, c.a + .4));
        if (vis <= 0) return;
        const active = t >= c.a && t < c.a + 5;
        const sc = active ? 1.02 : 1;
        const cxm = 540, cym = c.y + 150;
        d += `<g opacity="${vis}" transform="translate(${(1 - p) * 420} 0)"><g transform="translate(${cxm} ${cym}) scale(${sc}) translate(${-cxm} ${-cym})">`;
        d += `<rect x="90" y="${c.y}" width="900" height="300" rx="34" fill="#fff" stroke="${active ? C.red : C.lLine}" stroke-width="${active ? 6 : 3}"/>`;
        d += T(140, c.y + 215, c.n, { size: 170, weight: 800, fill: C.redText, op: .95 });
        d += TL(300, c.y + 108, c.q, 520, { size: 38, weight: 700, fill: th.fg, lh: 1.25 }).svg;
        d += ic(c.icon, 868, c.y + 36, 72, C.ink, 1.8);
        d += '</g></g>';
      });
      s += `<g opacity="${cardsOp}">${d}</g>`;
      const so = eo(seg(t, 18.5, 19.1)) * (1 - seg(t, 22.1, 22.6));
      if (so > 0) s += `<g opacity="${so}" transform="translate(0 ${(1 - so) * 30})">${bar(90, 600)}${HL(90, 730, 'If you cannot answer one, [[start there.]]', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, 18.9, 19.7)) }).svg}</g>`;
      s += endBlock(t, 22.8, th, 'Which one could you not answer today?', 'Book a 30 minute marketing review', 'platsera.com/growth', 640);
      return s;
    }
  };
})();


ITEMS['f5-hook-fb'] = (() => {
  const caps = [[0.05, 2.9, "Is your marketing actually bringing in calls? Ask three questions."], [3.0, 7.9, "First, which calls this month came from it?"], [8.0, 12.9, "Second, are your hours the same on Google, Apple Maps, and Yelp?"], [13.0, 18.4, "Third, who's replying to your reviews?"], [18.5, 22.7, "Can't answer one? Start there."], [22.8, 26.5, "The link's in the caption."]];
  const D = 27;
  const cards = [
    { a: 3.0, y: 330, n: '1', icon: 'phone', q: 'Which calls this month came from your marketing?' },
    { a: 8.0, y: 680, n: '2', icon: 'pin', q: 'Are your hours and service area the same on Google, Apple Maps and Yelp?' },
    { a: 13.0, y: 1030, n: '3', icon: 'chat', q: 'Who replies to your reviews?' }
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + `<rect x="0" y="0" width="${W * t / D}" height="8" fill="${C.red}"/>` + chip(90, 70, 'FOR HVAC AND SERVICE BUSINESSES', 1);
      const tin = 1, tout = 1 - seg(t, 2.4, 3.0);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${HL(90, 650, 'Is your marketing [[bringing in calls?]]', 900, { size: 104, lh: 1.12, sweep: 1 }).svg}</g>`;
      const cardsOp = 1 - seg(t, 18.1, 18.9);
      let d = '';
      cards.forEach(c => {
        const p = back(seg(t, c.a, c.a + .7)), vis = eo(seg(t, c.a, c.a + .4));
        if (vis <= 0) return;
        const active = t >= c.a && t < c.a + 5;
        const sc = active ? 1.02 : 1;
        const cxm = 540, cym = c.y + 150;
        d += `<g opacity="${vis}" transform="translate(${(1 - p) * 420} 0)"><g transform="translate(${cxm} ${cym}) scale(${sc}) translate(${-cxm} ${-cym})">`;
        d += `<rect x="90" y="${c.y}" width="900" height="300" rx="34" fill="#fff" stroke="${active ? C.red : C.lLine}" stroke-width="${active ? 6 : 3}"/>`;
        d += T(140, c.y + 215, c.n, { size: 170, weight: 800, fill: C.redText, op: .95 });
        d += TL(300, c.y + 108, c.q, 520, { size: 38, weight: 700, fill: th.fg, lh: 1.25 }).svg;
        d += ic(c.icon, 868, c.y + 36, 72, C.ink, 1.8);
        d += '</g></g>';
      });
      s += `<g opacity="${cardsOp}">${d}</g>`;
      const so = eo(seg(t, 18.5, 19.1)) * (1 - seg(t, 22.1, 22.6));
      if (so > 0) s += `<g opacity="${so}" transform="translate(0 ${(1 - so) * 30})">${bar(90, 600)}${HL(90, 730, "Can't answer one? [[Start there.]]", 900, { size: 88, lh: 1.15, sweep: eo(seg(t, 18.9, 19.7)) }).svg}</g>`;
      s += endBlock(t, 22.8, th, 'Which one could you not answer today?', 'Book a 30 minute marketing review', 'platsera.com/growth', 640, 'Link in the caption');
      s += caption(t, caps, 1480, { size: 46, fill: th.fg });
      return s;
    }
  };
})();


ITEMS['f5-hook-ig'] = (() => {
  const caps = [[0.05, 2.9, "Is your marketing actually bringing in calls? Ask three questions."], [3.0, 7.9, "First, which calls this month came from it?"], [8.0, 12.9, "Second, are your hours the same on Google, Apple Maps, and Yelp?"], [13.0, 18.4, "Third, who's replying to your reviews?"], [18.5, 22.7, "Can't answer one? Start there."], [22.8, 26.5, "The link's in our bio."]];
  const D = 27;
  const cards = [
    { a: 3.0, y: 330, n: '1', icon: 'phone', q: 'Which calls this month came from your marketing?' },
    { a: 8.0, y: 680, n: '2', icon: 'pin', q: 'Are your hours and service area the same on Google, Apple Maps and Yelp?' },
    { a: 13.0, y: 1030, n: '3', icon: 'chat', q: 'Who replies to your reviews?' }
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + `<rect x="0" y="0" width="${W * t / D}" height="8" fill="${C.red}"/>` + chip(90, 70, 'FOR HVAC AND SERVICE BUSINESSES', 1);
      const tin = 1, tout = 1 - seg(t, 2.4, 3.0);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${HL(90, 650, 'Is your marketing [[bringing in calls?]]', 900, { size: 104, lh: 1.12, sweep: 1 }).svg}</g>`;
      const cardsOp = 1 - seg(t, 18.1, 18.9);
      let d = '';
      cards.forEach(c => {
        const p = back(seg(t, c.a, c.a + .7)), vis = eo(seg(t, c.a, c.a + .4));
        if (vis <= 0) return;
        const active = t >= c.a && t < c.a + 5;
        const sc = active ? 1.02 : 1;
        const cxm = 540, cym = c.y + 150;
        d += `<g opacity="${vis}" transform="translate(${(1 - p) * 420} 0)"><g transform="translate(${cxm} ${cym}) scale(${sc}) translate(${-cxm} ${-cym})">`;
        d += `<rect x="90" y="${c.y}" width="900" height="300" rx="34" fill="#fff" stroke="${active ? C.red : C.lLine}" stroke-width="${active ? 6 : 3}"/>`;
        d += T(140, c.y + 215, c.n, { size: 170, weight: 800, fill: C.redText, op: .95 });
        d += TL(300, c.y + 108, c.q, 520, { size: 38, weight: 700, fill: th.fg, lh: 1.25 }).svg;
        d += ic(c.icon, 868, c.y + 36, 72, C.ink, 1.8);
        d += '</g></g>';
      });
      s += `<g opacity="${cardsOp}">${d}</g>`;
      const so = eo(seg(t, 18.5, 19.1)) * (1 - seg(t, 22.1, 22.6));
      if (so > 0) s += `<g opacity="${so}" transform="translate(0 ${(1 - so) * 30})">${bar(90, 600)}${HL(90, 730, "Can't answer one? [[Start there.]]", 900, { size: 88, lh: 1.15, sweep: eo(seg(t, 18.9, 19.7)) }).svg}</g>`;
      s += endBlock(t, 22.8, th, 'Which one could you not answer today?', 'Book a 30 minute marketing review', 'platsera.com/growth', 640, 'Link in bio');
      s += caption(t, caps, 1480, { size: 46, fill: th.fg });
      return s;
    }
  };
})();



/* ---------- Restaurants: regulars email v2 (hook visible from frame 0, tighter pace) ---------- */
function regularsHook(link, endLine) {
  const D = 20;
  const caps = [
    [0.05, 4.0, "January's almost here. Will your regulars come back?"],
    [4.2, 9.0, "Give them a reason. One friendly email a month keeps you in their inbox."],
    [9.2, 13.5, "On our Local plan, we write it for you. You run the kitchen."],
    [13.7, 19.5, endLine]
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + `<rect x="0" y="0" width="${W * t / D}" height="8" fill="${C.red}"/>` + chip(90, 70, 'FOR RESTAURANT OWNERS', 1);
      const sc = (a, b) => (a <= 0.05 ? 1 : eo(seg(t, a, a + .5))) * (1 - seg(t, b - .4, b));
      let o = sc(0, 4.1);
      if (o > 0) {
        const r = HL(90, 560, 'January is almost here. [[Will your regulars come back?]]', 900, { size: 100, lh: 1.12, sweep: 1 });
        s += `<g opacity="${o}">${bar(90, 430)}${r.svg}${ic('calendar', 90, 560 + r.h + 60, 200, C.ink, 1.4)}${T(190, 560 + r.h + 225, 'JAN', { size: 50, weight: 800, fill: C.redText, anchor: 'middle' })}</g>`;
      }
      o = sc(4.2, 9.1);
      if (o > 0) {
        const r = HL(90, 600, 'One friendly email a month [[keeps you in their inbox.]]', 900, { size: 84, lh: 1.15, sweep: eo(seg(t, 4.7, 5.6)) });
        const mi = back(seg(t, 5.2, 6.0));
        s += `<g opacity="${o}">${bar(90, 470)}${r.svg}<g opacity="${clamp(mi)}" transform="translate(0 ${(1 - mi) * 40})">${ic('mail', 90, 600 + r.h + 70, 200, C.ink, 1.4)}</g></g>`;
      }
      o = sc(9.2, 13.6);
      if (o > 0) {
        const r = HL(90, 640, 'We write it. [[You run the kitchen.]]', 900, { size: 92, lh: 1.15, sweep: eo(seg(t, 9.7, 10.6)) });
        s += `<g opacity="${o}">${bar(90, 510)}${r.svg}${T(90, 640 + r.h + 40, 'Included in our Local plan.', { size: 44, weight: 500, fill: C.redText })}</g>`;
      }
      s += endBlock(t, 13.7, th, 'When did your regulars last hear from you?', 'Book a 30 minute marketing review', 'platsera.com/growth', 640, link);
      s += caption(t, caps, 1480, { size: 46, fill: th.fg });
      return s;
    }
  };
}
ITEMS['reg2-fb'] = regularsHook('Link in the caption', "When did your regulars last hear from you? The link's in the caption.");
ITEMS['reg2-ig'] = regularsHook('Link in bio', "When did your regulars last hear from you? The link's in our bio.");

/* ---------- Restaurants: regulars email (voice-first, rendered on a time map) ---------- */
function regularsItem(link, endLine) {
  const D = 27;
  const caps = [
    [0.3, 3.15, "When did your regulars last hear from you?"],
    [3.3, 7.75, "January's the slow month. Your regulars need a reason to come back."],
    [7.9, 12.75, "One friendly email a month keeps your name in their inbox."],
    [12.9, 17.8, "On our Local plan, we write that email for you. You run the kitchen."],
    [18.0, 26.4, endLine]
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + vtop(t, D, 'FOR RESTAURANT OWNERS', C.red);
      const sc = (a, b) => eo(seg(t, a, a + .6)) * (1 - seg(t, b - .5, b));
      let o = sc(0.2, 3.25);
      if (o > 0) s += `<g opacity="${o}" transform="translate(0 ${(1 - o) * 30})">${bar(90, 520)}${HL(90, 650, 'When did your regulars [[last hear from you?]]', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, .9, 1.8)) }).svg}</g>`;
      o = sc(3.3, 7.85);
      if (o > 0) {
        const r = HL(90, 600, 'January is [[the slow month.]]', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, 3.9, 4.8)) });
        let g = bar(90, 470) + r.svg + T(90, 600 + r.h + 40, 'Regulars need a reason to come back.', { size: 44, weight: 500, fill: C.redText });
        const ci = back(seg(t, 4.2, 5.0));
        g += `<g transform="translate(${90 + (1 - ci) * -60} 0)" opacity="${clamp(ci)}">${ic('calendar', 90, 960, 220, C.ink, 1.4)}${T(200, 1140, 'JAN', { size: 54, weight: 800, fill: C.redText, anchor: 'middle' })}</g>`;
        s += `<g opacity="${o}">${g}</g>`;
      }
      o = sc(7.9, 12.85);
      if (o > 0) {
        const r = HL(90, 600, 'One friendly email a month [[keeps your name]] in their inbox.', 900, { size: 80, lh: 1.15, sweep: eo(seg(t, 8.6, 9.6)) });
        const mi = back(seg(t, 9.4, 10.2));
        s += `<g opacity="${o}">${bar(90, 470)}${r.svg}<g opacity="${clamp(mi)}" transform="translate(0 ${(1 - mi) * 40})">${ic('mail', 90, 600 + r.h + 70, 220, C.ink, 1.4)}</g></g>`;
      }
      o = sc(12.9, 17.9);
      if (o > 0) {
        const r = HL(90, 640, 'We write it. [[You run the kitchen.]]', 900, { size: 92, lh: 1.15, sweep: eo(seg(t, 13.6, 14.6)) });
        s += `<g opacity="${o}">${bar(90, 510)}${r.svg}${T(90, 640 + r.h + 40, 'Included in our Local plan.', { size: 44, weight: 500, fill: C.redText })}</g>`;
      }
      s += endBlock(t, 18.0, th, 'Could you email your regulars today?', 'Book a 30 minute marketing review', 'platsera.com/growth', 640, link);
      s += caption(t, caps, 1480, { size: 46, fill: th.fg });
      return s;
    }
  };
}
ITEMS['fb-restaurant-regulars'] = regularsItem('Link in the caption', "So, could you email your regulars today? The link's in the caption.");
ITEMS['ig-restaurant-regulars'] = regularsItem('Link in bio', "So, could you email your regulars today? The link's in our bio.");
ITEMS['f5-hook3'] = (() => {
  const caps = [[0.05, 2.9, "Is your marketing actually bringing in calls? Ask three questions."], [3.0, 7.9, "First, which calls this month came from it?"], [8.0, 12.9, "Second, are your hours the same on Google, Apple Maps, and Yelp?"], [13.0, 18.4, "Third, who's replying to your reviews?"], [18.5, 22.7, "Can't answer one? Start there."], [22.8, 26.5, "Want more customers finding you? Book a 30 minute review."]];
  const D = 27;
  const cards = [
    { a: 3.0, y: 330, n: '1', icon: 'phone', q: 'Which calls this month came from your marketing?' },
    { a: 8.0, y: 680, n: '2', icon: 'pin', q: 'Are your hours and service area the same on Google, Apple Maps and Yelp?' },
    { a: 13.0, y: 1030, n: '3', icon: 'chat', q: 'Who replies to your reviews?' }
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + `<rect x="0" y="0" width="${W * t / D}" height="8" fill="${C.red}"/>` + chip(90, 70, 'FOR HVAC AND SERVICE BUSINESSES', 1);
      const tin = 1, tout = 1 - seg(t, 2.4, 3.0);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${HL(90, 650, 'Is your marketing [[bringing in calls?]]', 900, { size: 104, lh: 1.12, sweep: 1 }).svg}</g>`;
      const cardsOp = 1 - seg(t, 18.1, 18.9);
      let d = '';
      cards.forEach(c => {
        const p = back(seg(t, c.a, c.a + .7)), vis = eo(seg(t, c.a, c.a + .4));
        if (vis <= 0) return;
        const active = t >= c.a && t < c.a + 5;
        const sc = active ? 1.02 : 1;
        const cxm = 540, cym = c.y + 150;
        d += `<g opacity="${vis}" transform="translate(${(1 - p) * 420} 0)"><g transform="translate(${cxm} ${cym}) scale(${sc}) translate(${-cxm} ${-cym})">`;
        d += `<rect x="90" y="${c.y}" width="900" height="300" rx="34" fill="#fff" stroke="${active ? C.red : C.lLine}" stroke-width="${active ? 6 : 3}"/>`;
        d += T(140, c.y + 215, c.n, { size: 170, weight: 800, fill: C.redText, op: .95 });
        d += TL(300, c.y + 108, c.q, 520, { size: 38, weight: 700, fill: th.fg, lh: 1.25 }).svg;
        d += ic(c.icon, 868, c.y + 36, 72, C.ink, 1.8);
        d += '</g></g>';
      });
      s += `<g opacity="${cardsOp}">${d}</g>`;
      const so = eo(seg(t, 18.5, 19.1)) * (1 - seg(t, 22.1, 22.6));
      if (so > 0) s += `<g opacity="${so}" transform="translate(0 ${(1 - so) * 30})">${bar(90, 600)}${HL(90, 730, "Can't answer one? [[Start there.]]", 900, { size: 88, lh: 1.15, sweep: eo(seg(t, 18.9, 19.7)) }).svg}</g>`;
      s += endBlock(t, 22.8, th, 'Which one could you not answer today?', 'Book your 30 minute review', 'platsera.com/growth', 640, '');
      s += caption(t, caps, 1480, { size: 46, fill: th.fg });
      return s;
    }
  };
})();



function regularsHook3() {
  const link = '', endLine = 'Want more guests coming back? Book a 30 minute review.';
  const D = 20;
  const caps = [
    [0.05, 4.0, "January's almost here. Will your regulars come back?"],
    [4.2, 9.0, "Give them a reason. One friendly email a month keeps you in their inbox."],
    [9.2, 13.5, "On our Local plan, we write it for you. You run the kitchen."],
    [13.7, 19.5, endLine]
  ];
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + `<rect x="0" y="0" width="${W * t / D}" height="8" fill="${C.red}"/>` + chip(90, 70, 'FOR RESTAURANT OWNERS', 1);
      const sc = (a, b) => (a <= 0.05 ? 1 : eo(seg(t, a, a + .5))) * (1 - seg(t, b - .4, b));
      let o = sc(0, 4.1);
      if (o > 0) {
        const r = HL(90, 560, 'January is almost here. [[Will your regulars come back?]]', 900, { size: 100, lh: 1.12, sweep: 1 });
        s += `<g opacity="${o}">${bar(90, 430)}${r.svg}${ic('calendar', 90, 560 + r.h + 60, 200, C.ink, 1.4)}${T(190, 560 + r.h + 225, 'JAN', { size: 50, weight: 800, fill: C.redText, anchor: 'middle' })}</g>`;
      }
      o = sc(4.2, 9.1);
      if (o > 0) {
        const r = HL(90, 600, 'One friendly email a month [[keeps you in their inbox.]]', 900, { size: 84, lh: 1.15, sweep: eo(seg(t, 4.7, 5.6)) });
        const mi = back(seg(t, 5.2, 6.0));
        s += `<g opacity="${o}">${bar(90, 470)}${r.svg}<g opacity="${clamp(mi)}" transform="translate(0 ${(1 - mi) * 40})">${ic('mail', 90, 600 + r.h + 70, 200, C.ink, 1.4)}</g></g>`;
      }
      o = sc(9.2, 13.6);
      if (o > 0) {
        const r = HL(90, 640, 'We write it. [[You run the kitchen.]]', 900, { size: 92, lh: 1.15, sweep: eo(seg(t, 9.7, 10.6)) });
        s += `<g opacity="${o}">${bar(90, 510)}${r.svg}${T(90, 640 + r.h + 40, 'Included in our Local plan.', { size: 44, weight: 500, fill: C.redText })}</g>`;
      }
      s += endBlock(t, 13.7, th, 'When did your regulars last hear from you?', 'Book your 30 minute review', 'platsera.com/growth', 640, link);
      s += caption(t, caps, 1480, { size: 46, fill: th.fg });
      return s;
    }
  };
}
ITEMS['reg3'] = regularsHook3();

/* ---------- LinkedIn carousel c1: five handoffs (7 slides, 1080 x 1350) ---------- */
const CHIP_C = 'AUTOMATION FOR OPERATIONS TEAMS';
function slideShell(chipText, body, idx, total) {
  return {
    w: 1080, h: 1350, dur: 0, logo: { x: 90, y: 1222, w: 300, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(0);
      s += `<rect x="0" y="0" width="${W}" height="10" fill="${C.red}"/>`;
      s += chip(90, 70, chipText);
      s += body(th);
      for (let i = 0; i < total; i++) s += `<circle cx="${990 - (total - 1 - i) * 30}" cy="1262" r="9" fill="${i === idx ? C.red : C.lLine}"/>`;
      return s;
    }
  };
}
ITEMS['c1-s1'] = slideShell(CHIP_C, th => {
  let s = HL(90, 270, 'Five handoffs where data gets [[retyped by hand.]]', 900, { size: 84, lh: 1.16 }).svg;
  s += TL(90, 640, 'Check how many of them exist in your operation.', 900, { size: 38, weight: 500, fill: th.mute }).svg;
  ['ERP to warehouse', 'EDI order to ERP', 'Shipment notice', 'Order to invoice', 'Order status'].forEach((n, i) => {
    s += `<rect x="90" y="${730 + i * 86}" width="900" height="68" rx="16" fill="#fff" stroke="${C.lLine}" stroke-width="2"/>`;
    s += T(130, 775 + i * 86, String(i + 1), { size: 34, weight: 800, fill: C.redText });
    s += T(190, 774 + i * 86, n, { size: 32, weight: 600, fill: th.fg });
  });
  s += T(990, 1180, 'Swipe', { size: 30, weight: 700, fill: C.redText, anchor: 'end' });
  return s;
}, 0, 7);
const handoffSlide = (n, title, pain, a, b, idx) => slideShell(CHIP_C, th => {
  let s = T(90, 290, String(n), { size: 190, weight: 800, fill: C.redText, op: .95 });
  s += HL(90, 430, title, 900, { size: 66, lh: 1.17 }).svg;
  s += TL(90, 612, pain, 900, { size: 38, weight: 500, fill: th.mute, lh: 1.35 }).svg;
  s += ln(90, 790, 350, 150, a, { size: 30 }) + ln(640, 790, 350, 150, b, { size: 30 });
  s += `<path d="M458 865 L590 865" stroke="${C.ink}" stroke-width="5" stroke-dasharray="3 15" stroke-linecap="round"/><polygon points="588,847 622,865 588,883" fill="${C.ink}"/>`;
  s += pill(540, 1020, 'retyped by hand', { size: 30, fill: '#fff', tc: C.redText, stroke: C.red });
  return s;
}, idx, 7);
ITEMS['c1-s2'] = handoffSlide(1, '[[Order changes]] in the ERP', 'The warehouse system still holds the old order, so the team picks from the old copy.', 'ERP', 'Warehouse system', 1);
ITEMS['c1-s3'] = handoffSlide(2, 'Orders arrive by EDI, then get [[keyed in]]', 'Someone reads each order and types it into the ERP. One slip becomes a wrong shipment.', 'EDI feed', 'ERP', 2);
ITEMS['c1-s4'] = handoffSlide(3, 'The shipment notice is [[built by hand]]', 'It goes out late or wrong, and the retailer notices before you do.', 'Warehouse system', 'Retailer', 3);
ITEMS['c1-s5'] = handoffSlide(4, 'The invoice is [[typed again]] from the order', 'Small differences between the order and the invoice become disputes.', 'ERP', 'Accounting', 4);
ITEMS['c1-s6'] = handoffSlide(5, 'Customers [[email to ask]] where their order is', 'Your team answers the same question all day. A portal can answer it without a reply.', 'ERP', 'Customer portal', 5);
ITEMS['c1-s7'] = slideShell(CHIP_C, th => {
  let s = HL(90, 300, 'Which of the five does your team [[retype today?]]', 900, { size: 84, lh: 1.16 }).svg;
  s += TL(90, 660, 'In my view, you do not need a big rebuild. Start with the one that costs the most time.', 900, { size: 38, weight: 500, fill: th.mute, lh: 1.35 }).svg;
  s += `<rect x="90" y="860" width="900" height="124" rx="62" fill="${C.red}"/>` + T(540, 938, 'Book a free technology review', { size: 42, weight: 700, fill: '#000', anchor: 'middle' });
  s += T(90, 1060, 'platsera.com/contact', { size: 38, weight: 600, fill: C.redText });
  return s;
}, 6, 7);


/* ---------- LinkedIn track v4: AI agents, custom software, automation ---------- */
const artL1b = th => {
  let s = `<rect x="0" y="0" width="900" height="420" rx="30" fill="#fff" stroke="${C.lLine}" stroke-width="3"/>`;
  s += T(44, 66, 'Off-the-shelf software', { size: 32, weight: 700, fill: th.fg });
  const rows = ['Standard order entry', 'Standard invoicing', 'Standard reports', 'Your own approval rule'];
  rows.forEach((r, i) => {
    const y = 100 + i * 76, ok = i < 3;
    s += `<circle cx="74" cy="${y + 28}" r="24" fill="${ok ? C.amber : C.red}"/>` + (ok ? ic('check', 60, y + 14, 28, '#000', 3.4) : ic('x', 62, y + 16, 24, '#000', 3.4));
    s += T(122, y + 39, r, { size: 30, weight: 600, fill: th.fg });
  });
  s += pill(700, 100 + 3 * 76 + 28, 'done in a spreadsheet', { size: 24, fill: '#fff', tc: C.redText, stroke: C.red, h: 52, padX: 24 });
  return s;
};
const artL3b = th => {
  let s = ln(0, 60, 230, 130, 'Order system', { size: 28 }) + ln(670, 60, 230, 130, 'Billing', { size: 32 });
  s += `<rect x="330" y="20" width="240" height="210" rx="22" fill="#fff" stroke="${C.lLine}" stroke-width="3"/>`;
  s += `<rect x="330" y="20" width="240" height="50" rx="22" fill="${C.amber}"/><rect x="330" y="50" width="240" height="20" fill="${C.amber}"/>`;
  for (let i = 1; i < 3; i++) s += `<line x1="${330 + i * 80}" y1="20" x2="${330 + i * 80}" y2="230" stroke="${C.lLine}" stroke-width="3"/>`;
  for (let j = 0; j < 3; j++) s += `<line x1="330" y1="${110 + j * 40}" x2="570" y2="${110 + j * 40}" stroke="${C.lLine}" stroke-width="3"/>`;
  s += `<path d="M236 125 L314 125" stroke="${C.ink}" stroke-width="5" stroke-dasharray="3 13" stroke-linecap="round"/><polygon points="312,109 340,125 312,141" fill="${C.ink}"/>`;
  s += `<path d="M576 125 L654 125" stroke="${C.ink}" stroke-width="5" stroke-dasharray="3 13" stroke-linecap="round"/><polygon points="652,109 680,125 652,141" fill="${C.ink}"/>`;
  s += T(274, 96, 'copy', { size: 24, weight: 600, fill: th.mute, anchor: 'middle' }) + T(614, 96, 'paste', { size: 24, weight: 600, fill: th.mute, anchor: 'middle' });
  s += pill(450, 310, 'retyped by hand', { size: 28, fill: '#fff', tc: C.redText, stroke: C.red });
  return s;
};
ITEMS['l1-software-gap'] = staticItem('CUSTOM SOFTWARE', 'Almost fits means your team [[does the rest by hand.]]', 'In my view, that gap is where custom software earns its place.', 'Which step in your process does your current software not cover?', artL1b, 420, LI);
ITEMS['l3-spreadsheet'] = staticItem('AUTOMATION', 'A spreadsheet between two systems is an [[integration nobody built.]]', 'In my view, someone is doing the work of software, by hand.', 'Which spreadsheet at your company sits between two systems?', artL3b, 340, LI);
ITEMS['l4-portal'] = staticItem('CUSTOM SOFTWARE AND PORTALS', 'Franchisees should not have to [[ask for their royalty report.]]', 'We built franchisee portals and royalty automation for Port of Peri Peri.', 'What do your customers or franchisees still have to email you for?', artL4, 420, LI);

/* ---------- L2: AI agent drafts, person approves (29s, light) ---------- */
ITEMS['l2-ai-agent'] = (() => {
  const D = 29, NX = 100, NW = 420, NH = 96, cx = NX + NW / 2;
  const ys = [620, 790, 960, 1130, 1300], names = ['Order email', 'AI agent', 'Draft entry', 'Person approves', 'ERP'];
  const top = ys[0] + NH / 2, bot = ys[4] + NH / 2, trav = 5.4;
  const spawns = []; for (let ts = 3.4; ts < 17.5; ts += 1.3) spawns.push(ts);
  return {
    w: 1080, h: 1920, dur: D, logo: { x: 90, y: 1650, w: 340, dark: false },
    draw(t) {
      const th = TH(false);
      let s = defs() + flatBg(t) + vtop(t, D, 'AI AGENTS FOR OPERATIONS TEAMS', C.red);
      const tin = eo(seg(t, .2, 1)), tout = 1 - seg(t, 2.9, 3.6);
      if (tout > 0) s += `<g opacity="${tin * tout}" transform="translate(0 ${(1 - tin) * 40})">${bar(90, 520)}${HL(90, 650, 'Someone reads [[every order email]] and retypes it.', 900, { size: 88, lh: 1.15, sweep: eo(seg(t, .9, 1.7)) }).svg}</g>`;
      const da = eo(seg(t, 2.8, 3.8)) * (1 - seg(t, 20.3, 21.0));
      if (da > .01) {
        let d = '';
        for (let i = 0; i < 4; i++) d += `<line x1="${cx}" y1="${ys[i] + NH}" x2="${cx}" y2="${ys[i + 1]}" stroke="${C.lLine}" stroke-width="5" stroke-linecap="round"/>`;
        const pkts = [];
        for (const ts of spawns) { const u = (t - ts) / trav; if (u >= 0 && u <= 1) pkts.push(lerp(top, bot, u)); }
        const lit = ys.map(y0 => pkts.some(y => y > y0 - 18 && y < y0 + NH + 18));
        pkts.forEach(y => { d += pk(cx, y, C.amber); });
        for (let i = 0; i < 5; i++) d += ln(NX, ys[i], NW, NH, names[i], { stroke: lit[i] ? C.amber : C.lLine, glow: lit[i] ? .7 : 0, sw: lit[i] ? 5 : 3, gc: C.amber });
        const tg = (a, b, i, txt, o) => { const op = eo(seg(t, a, a + .3)) * (1 - seg(t, b - .3, b)); return op > 0 ? pill(770, ys[i] + NH / 2, txt, Object.assign({ op, sc: back(seg(t, a, a + .45)) }, o)) : ''; };
        d += tg(8.0, 19.8, 1, 'Reads the email', { fill: C.amber });
        d += tg(10.4, 19.8, 2, 'Drafts the entry', { fill: C.amber });
        d += tg(13.4, 19.8, 3, 'You approve', { fill: '#fff', tc: '#000', stroke: C.ink });
        d += tg(16.8, 19.8, 4, 'Saved', { fill: C.amber });
        s += `<g opacity="${da}">${d}</g>`;
        s += `<g opacity="${da}">${bar(90, 190)}${HL(90, 296, 'Someone reads [[every order email.]]', 900, { size: 60, lh: 1.15 }).svg}${T(90, 424, 'Illustrative example', { size: 28, weight: 500, fill: th.mute })}</g>`;
      }
      s += caption(t, [[3.9, 8.0, 'An order arrives by email.'], [8.0, 10.4, 'The agent reads it and pulls the details.'], [10.4, 13.3, 'It drafts the entry.'], [13.4, 16.7, 'A person checks it and approves.'], [16.8, 20.2, 'Then it is saved. Nobody retyped it.']], 1510, { fill: th.fg });
      const so = eo(seg(t, 20.6, 21.2)) * (1 - seg(t, 24.0, 24.5));
      if (so > 0) s += `<g opacity="${so}" transform="translate(0 ${(1 - so) * 30})">${bar(90, 560)}${HL(90, 690, 'In my view, [[an agent should draft. A person should approve.]]', 900, { size: 80, lh: 1.17, sweep: eo(seg(t, 21.0, 22.0)) }).svg}</g>`;
      s += endBlock(t, 24.6, th, 'Which inbox does your team read all day for the same kind of message?', 'Book a free technology review', 'platsera.com/contact', 560);
      return s;
    }
  };
})();
