// Read each clean slide (html_clean/) in Chromium and dump a layout model in slide pixels (1920 x 1080):
// native shapes, lines, text, lists, tables, chevrons; SVG primitives (rect/line/circle/ellipse/text) of
// SVGs marked data-native are converted to shapes too; icons and curves are snapped as PNG pictures.
// Ported from the Taurus pipeline (taurusgentari repo).  Usage: node extract_layout.js  -> layout.json, img/
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const DIR = path.join(__dirname, 'html_clean');
const IMG = path.join(__dirname, 'img');
fs.mkdirSync(IMG, { recursive: true });
const SLIDES = fs.readdirSync(DIR).filter(f => f.endsWith('.html')).sort();

function pageExtract(slideNo) {
  const out = [];
  let snap = 0;
  const T = s => s.replace(/\s+/g, ' ');
  const vis = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.display !== 'none' && cs.visibility !== 'hidden'; };
  const rgb = c => { if (!c) return null; const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(s => parseFloat(s)); const a = p.length > 3 ? p[3] : 1;
    if (a === 0) return null;
    return { hex: p.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('').toUpperCase(), a }; };
  const bgOf = el => rgb(getComputedStyle(el).backgroundColor);
  const R = el => { const r = el.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
  const isSvg = el => el.tagName.toLowerCase() === 'svg';
  const isBlock = el => !/^inline$/.test(getComputedStyle(el).display);
  const runStyle = el => { const cs = getComputedStyle(el);
    return { color: rgb(cs.color)?.hex || '0F1729', bold: parseInt(cs.fontWeight) >= 600, italic: cs.fontStyle === 'italic',
             size: parseFloat(cs.fontSize), upper: cs.textTransform === 'uppercase', sup: cs.verticalAlign === 'super' }; };
  function runsOf(owner, skip) {
    const runs = [], nodes = [];
    (function rec(n) {
      for (const c of n.childNodes) {
        if (c.nodeType === 3) { let t = T(c.textContent); if (!t) continue;
          const st = runStyle(c.parentElement); if (st.upper) t = t.toUpperCase();
          runs.push({ text: t, ...st }); nodes.push(c); }
        else if (c.nodeType === 1 && c.tagName === 'BR') runs.push({ br: true });
        else if (c.nodeType === 1 && !isSvg(c) && !skip(c) && vis(c)) rec(c);
      }
    })(owner);
    const tx = runs.filter(r => !r.br);
    if (tx.length) { tx[0].text = tx[0].text.replace(/^ /, ''); tx[tx.length - 1].text = tx[tx.length - 1].text.replace(/ $/, ''); }
    return { runs: runs.filter(r => r.br || r.text), nodes };
  }
  function textRect(nodes) {
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    for (const n of nodes) { const rg = document.createRange(); rg.selectNodeContents(n);
      for (const r of rg.getClientRects()) { if (!r.width) continue; x0 = Math.min(x0, r.left); y0 = Math.min(y0, r.top); x1 = Math.max(x1, r.right); y1 = Math.max(y1, r.bottom); } }
    return { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
  }
  function borders(el) { const cs = getComputedStyle(el); const side = s => ({ w: parseFloat(cs[`border${s}Width`]),
    c: rgb(cs[`border${s}Color`]), style: cs[`border${s}Style`] });
    return { t: side('Top'), r: side('Right'), b: side('Bottom'), l: side('Left') }; }
  const on = s => s.w > 0 && s.c && s.style !== 'none';
  const hasDirectText = el => [...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
  const emitsSelf = el => isSvg(el) || !!bgOf(el) || (isBlock(el) && el.tagName !== 'BR');
  const pic = (el) => { if (el.hasAttribute('data-snap')) return; const id = `s${slideNo}_${++snap}`; el.setAttribute('data-snap', id); out.push({ kind: 'image', id, ...R(el) }); };

  function shapeFor(el, withText) {
    const cs = getComputedStyle(el), b = borders(el), bg = bgOf(el), r = R(el);
    const rad = parseFloat(cs.borderTopRightRadius) || 0;
    const all = ['t', 'r', 'b', 'l'].every(k => on(b[k]) && b[k].c.hex === b.t.c?.hex);
    const s = { kind: 'shape', ...r, fill: bg, radius: rad, circle: rad >= Math.min(r.w, r.h) / 2 - 0.5 && rad > 3,
                chevron: cs.clipPath && cs.clipPath !== 'none', line: all ? { color: b.t.c.hex, w: b.t.w } : null };
    if (withText) {
      const { runs } = runsOf(el, c => emitsSelf(c));
      s.runs = runs; s.align = cs.textAlign === 'center' || (cs.display.includes('flex') && cs.justifyContent === 'center') ? 'center' : 'left';
      s.valign = /inline|flex/.test(cs.display) ? 'middle' : 'top';
      s.pad = ['paddingLeft', 'paddingRight', 'paddingBottom', 'paddingTop'].map(k => parseFloat(cs[k]));
      s.lh = parseFloat(cs.lineHeight) / parseFloat(cs.fontSize) || 1.2;
    }
    out.push(s);
    if (!all) for (const k of ['t', 'r', 'b', 'l']) if (on(b[k])) {
      const L = { kind: 'line', color: b[k].c.hex, w: b[k].w, dash: b[k].style };
      if (k === 'l') Object.assign(L, { x1: r.x + b[k].w / 2, y1: r.y, x2: r.x + b[k].w / 2, y2: r.y + r.h });
      if (k === 'r') Object.assign(L, { x1: r.x + r.w - b[k].w / 2, y1: r.y, x2: r.x + r.w - b[k].w / 2, y2: r.y + r.h });
      if (k === 't') Object.assign(L, { x1: r.x, y1: r.y + b[k].w / 2, x2: r.x + r.w, y2: r.y + b[k].w / 2 });
      if (k === 'b') Object.assign(L, { x1: r.x, y1: r.y + r.h - b[k].w / 2, x2: r.x + r.w, y2: r.y + r.h - b[k].w / 2 });
      out.push(L);
    }
  }

  function table(tb) {
    const rows = [...tb.rows].filter(vis);
    const first = rows.find(r => [...r.cells].every(c => c.colSpan === 1));
    const t = { kind: 'table', ...R(tb), colW: [...first.cells].map(c => R(c).w), rows: [] };
    const overlays = [];
    for (const tr of rows) {
      const row = { h: R(tr).h, cells: [] };
      for (const td of tr.cells) {
        const cs = getComputedStyle(td), b = borders(td);
        const lead = [];
        const skip = c => { if (bgOf(c)) { overlays.push(c); lead.push(c); return true; } return false; };
        const { runs, nodes } = runsOf(td, skip);
        const svgs = [...td.querySelectorAll('svg')].filter(s => !s.parentElement.closest('svg') && ![...td.querySelectorAll('*')].some(a => a.contains(s) && a !== s && bgOf(a)));
        svgs.forEach(s => overlays.push(s));
        const pad = ['paddingTop', 'paddingRight', 'paddingBottom', 'paddingLeft'].map(k => parseFloat(cs[k]));
        const cr = R(td);
        const firstLead = [...svgs, ...lead].map(R).sort((a, b) => a.x - b.x)[0];
        if (firstLead && nodes.length) { const tr0 = textRect(nodes);
          if (firstLead.x < tr0.x) pad[3] = Math.max(pad[3], tr0.x - cr.x); }
        row.cells.push({ runs, colspan: td.colSpan, fill: rgb(cs.backgroundColor),
          align: cs.textAlign === 'center' ? 'center' : (cs.textAlign === 'right' ? 'right' : 'left'),
          valign: cs.verticalAlign === 'middle' ? 'middle' : 'top', pad,
          border: ['t', 'r', 'b', 'l'].map(k => on(b[k]) ? { color: b[k].c.hex, w: b[k].w } : null),
          lh: parseFloat(cs.lineHeight) / parseFloat(cs.fontSize) || 1.2 });
      }
      t.rows.push(row);
    }
    out.push(t);
    const seen = new Set();
    for (const o of overlays) { if (seen.has(o)) continue; seen.add(o); walk(o); }
  }

  // SVG primitives -> native items; everything else in the SVG stays for a picture layer underneath
  function nativeSvg(svg) {
    const layerAt = out.length; const converted = []; let rest = false;
    const ctmPt = (el, x, y) => { const m = el.getScreenCTM(); return { x: m.a * x + m.c * y + m.e, y: m.b * x + m.d * y + m.f }; };
    const scale = svg.getScreenCTM().a;
    for (const el of svg.querySelectorAll('*')) {
      const tag = el.tagName.toLowerCase();
      if (el.closest('defs')) continue;
      const nest = el.parentElement.closest('svg');
      if (nest !== svg) continue;                       // inside a nested icon svg
      if (tag === 'svg') { pic(el); converted.push(el); continue; }
      if (tag === 'g') continue;
      const cs = getComputedStyle(el);
      if (cs.visibility === 'hidden' || cs.display === 'none') continue;
      const fill = cs.fill && cs.fill !== 'none' ? rgb(cs.fill) : null;
      const stroke = cs.stroke && cs.stroke !== 'none' ? rgb(cs.stroke) : null;
      const sw = (parseFloat(cs.strokeWidth) || 1) * scale;
      const dash = cs.strokeDasharray && cs.strokeDasharray !== 'none' ? 'dashed' : 'solid';
      if (tag === 'rect' || tag === 'circle' || tag === 'ellipse') {
        const r = R(el); const rx = tag === 'rect' ? (parseFloat(el.getAttribute('rx')) || 0) * scale : 0;
        out.push({ kind: 'shape', ...r, fill, radius: rx, circle: tag !== 'rect',
                   line: stroke ? { color: stroke.hex, w: sw, dash } : null });
        converted.push(el);
      } else if (tag === 'line') {
        const a = ctmPt(el, +el.getAttribute('x1'), +el.getAttribute('y1')), b = ctmPt(el, +el.getAttribute('x2'), +el.getAttribute('y2'));
        out.push({ kind: 'line', x1: a.x, y1: a.y, x2: b.x, y2: b.y, color: stroke?.hex || '0F1729', w: sw, dash,
                   arrow: !!el.getAttribute('marker-end') });
        converted.push(el);
      } else if (tag === 'text') {
        if (el.getAttribute('transform')) { rest = true; continue; }
        const r = R(el); const anc = el.getAttribute('text-anchor') || cs.textAnchor;
        out.push({ kind: 'text', ...r, svg: true, align: anc === 'middle' ? 'center' : (anc === 'end' ? 'right' : 'left'), lh: 1.0,
                   runs: [{ text: T(el.textContent).trim(), color: fill?.hex || '0F1729', bold: parseInt(cs.fontWeight) >= 600,
                            italic: false, size: parseFloat(cs.fontSize) * scale }] });
        converted.push(el);
      } else rest = true;
    }
    if (rest) {   // picture of the SVG minus converted parts, placed under the native items
      const id = `s${slideNo}_${++snap}L`; svg.setAttribute('data-snap', id);
      out.splice(layerAt, 0, { kind: 'image', id, layer: true, ...R(svg) });
      converted.forEach(e => e.setAttribute('data-hide', id));
    }
  }

  function walk(el) {
    if (!vis(el)) return;
    if (isSvg(el)) {
      if (el.dataset.chart) { out.push({ kind: 'chart', chart: el.dataset.chart, ...R(el) }); return; }
      if (el.dataset.native) return nativeSvg(el);
      return pic(el);
    }
    if (el.tagName === 'TABLE') return table(el);
    if (el.tagName === 'IMG') { out.push({ kind: 'image', file: decodeURIComponent(new URL(el.src).pathname), alt: el.alt || 'Image', ...R(el) }); return; }
    if (el.tagName === 'UL') {
      const lis = [...el.children].filter(vis);
      const cs0 = getComputedStyle(lis[0]);
      out.push({ kind: 'list', ...R(el), indent: parseFloat(cs0.paddingLeft), gap: parseFloat(cs0.marginBottom),
                 lh: parseFloat(cs0.lineHeight) / parseFloat(cs0.fontSize) || 1.2,
                 dot: rgb(getComputedStyle(lis[0], '::before').backgroundColor)?.hex,
                 items: lis.map(li => runsOf(li, c => emitsSelf(c)).runs) });
      return;
    }
    const bg = bgOf(el), b = borders(el), cs = getComputedStyle(el);
    const owner = hasDirectText(el);
    if (el.classList.contains('title')) { out.push({ kind: 'title', ...R(el), runs: runsOf(el, () => false).runs }); return; }
    const chev = cs.clipPath && cs.clipPath !== 'none';
    if (bg || ['t', 'r', 'b', 'l'].some(k => on(b[k]))) {
      const mixed = [...el.children].some(c => !isSvg(c) && isBlock(c) && vis(c));
      const small = owner && bg && !chev && !mixed;
      shapeFor(el, small);
      if (small) { for (const c of el.children) if (emitsSelf(c)) walk(c); return; }
    }
    if (owner) {
      const { runs, nodes } = runsOf(el, c => emitsSelf(c));
      if (runs.length) out.push({ kind: 'text', ...textRect(nodes), runs,
        align: cs.textAlign === 'center' ? 'center' : (cs.textAlign === 'right' ? 'right' : 'left'),
        lh: parseFloat(cs.lineHeight) / parseFloat(cs.fontSize) || 1.2 });
      for (const c of el.children) if (emitsSelf(c)) walk(c);
      return;
    }
    for (const c of el.children) walk(c);
  }
  walk(document.querySelector('.slide'));
  return { items: out };
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
  const res = [];
  for (const [i, s] of SLIDES.entries()) {
    await page.goto('file://' + path.join(DIR, s));
    await page.waitForTimeout(250);
    const m = await page.evaluate(pageExtract, i + 1);
    await page.addStyleTag({ content: 'html,body{background:transparent !important}' });   // transparent pictures
    // 1) icon / picture snaps with everything visible
    for (const it of m.items.filter(it => it.kind === 'image' && !it.layer && !it.file)) {
      await page.locator(`[data-snap="${it.id}"]`).screenshot({ path: path.join(IMG, it.id + '.png'), omitBackground: true });
    }
    // 2) layer snaps: hide the parts that became native shapes, and nested icons
    const layers = m.items.filter(it => it.layer);
    if (layers.length) {
      await page.evaluate(() => document.querySelectorAll('[data-hide]').forEach(e => e.style.visibility = 'hidden'));
      for (const it of layers) await page.locator(`[data-snap="${it.id}"]`).screenshot({ path: path.join(IMG, it.id + '.png'), omitBackground: true });
    }
    res.push({ src: s, ...m });
    console.log(s, m.items.length, 'items,', m.items.filter(x => x.kind === 'image').length, 'pictures');
  }
  fs.writeFileSync(path.join(__dirname, 'layout.json'), JSON.stringify(res));
  await browser.close();
})();
