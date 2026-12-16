// Build the clean PowerPoint from layout.json (no source tags, no footer; sources go to the speaker notes).
// Run: python3 build_slides.py --clean && node extract_layout.js && node build_pptx.js [apply_theme.js path]
// Text, tables, cards, chips, chevrons, lines and simple diagram shapes are native; icons and freeform curves are
// PNG pictures (img/); <svg data-chart="NAME"> placeholders become native charts defined in deck.config.json.
// Ported from the Taurus pipeline (taurusgentari repo). Everything deck-specific lives in deck.config.json.
const pptxgen = require('pptxgenjs');
const path = require('path');
const fs = require('fs');
const L = JSON.parse(fs.readFileSync(path.join(__dirname, 'layout.json')));
const NOTES = JSON.parse(fs.readFileSync(path.join(__dirname, 'notes.json')));
const CFG = JSON.parse(fs.readFileSync(path.join(__dirname, 'deck.config.json')));

const IN = px => px / 144;            // 1920 px = 13.333 in
const PT = px => px / 2;              // 1 pt = 2 px
const FONT = 'Calibri';
const THEME = { name: CFG.themeName || 'Gentari MYSGH2', headFontFace: FONT, bodyFontFace: FONT,
  colors: { dk1: '0F1729', lt1: 'FFFFFF', dk2: '441D62', lt2: 'F1EAF6', accent1: '60269E', accent2: '00C8E8',
            accent3: '8B5CC4', accent4: '0096B4', accent5: '16803C', accent6: 'B42318', hlink: '60269E', folHlink: '441D62' } };
const SECTIONS = CFG.sections;   // [[firstSlideNo, 'Section name'], ...]
const sectionOf = n => SECTIONS.filter(([s]) => n >= s).pop()[1];

const lineSp = lh => Math.max(0.8, Math.min(1.3, lh / 1.21));
function runsOpts(runs, extra = {}) {
  const outR = [];
  let afterBr = false;
  for (const r of runs) {
    if (r.br) { if (outR.length) outR[outR.length - 1].options.breakLine = true; afterBr = true; continue; }
    const t = afterBr ? r.text.replace(/^ +/, '') : r.text; afterBr = false;
    outR.push({ text: t, options: { bold: r.bold, italic: r.italic, color: r.color, fontSize: PT(r.size), fontFace: FONT, ...extra } });
  }
  return outR;
}
const fillOf = f => f ? { color: f.hex, transparency: Math.round((1 - f.a) * 100) } : undefined;
const dashOf = d => d === 'dashed' ? 'dash' : (d === 'dotted' ? 'sysDot' : 'solid');

(async () => {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_WIDE';
  pres.author = CFG.author || 'Gentari';
  pres.title = CFG.title;
  pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
  pres.defineSlideMaster({ title: 'TITLE_ONLY', background: { color: 'FFFFFF' },
    objects: [{ placeholder: { options: { name: 'title', type: 'title', x: IN(86), y: IN(40), w: IN(1760), h: IN(150),
      fontFace: FONT, fontSize: 28, bold: true, color: '60269E', valign: 'top', align: 'left', margin: 0 }, text: '' } }] });
  let curSec = null;
  const dots = [], chevAdj = [];

  L.forEach((sl, si) => {
    const n = si + 1, sec = sectionOf(n);
    if (sec !== curSec) { pres.addSection({ title: sec }); curSec = sec; }
    const s = pres.addSlide({ masterName: 'TITLE_ONLY', sectionTitle: sec });
    let k = 0;
    for (const it of sl.items) {
      k++;
      if (it.kind === 'title') {
        s.addText(it.runs.filter(r => !r.br).map(r => r.text).join(''), { placeholder: 'title', fontSize: PT(it.runs[0].size), lineSpacingMultiple: 0.9 });
      } else if (it.kind === 'image') {
        s.addImage({ path: it.file || path.join(__dirname, 'img', it.id + '.png'), x: IN(it.x), y: IN(it.y), w: IN(it.w), h: IN(it.h),
                     objectName: it.file ? it.alt : (it.layer ? `diagram ${k}` : `icon ${k}`), altText: it.file ? it.alt : (it.layer ? 'Diagram' : 'Icon') });
      } else if (it.kind === 'chart') {
        const base = { x: IN(it.x), y: IN(it.y), w: IN(it.w), h: IN(it.h), objectName: `${it.chart} chart`, showTitle: false,
          showValue: true, dataLabelFontSize: 11, dataLabelFontFace: '+mn-lt', dataLabelColor: '0F1729', dataLabelFontBold: true,
          catAxisLabelColor: '0F1729', catAxisLabelFontSize: 11, catAxisLabelFontFace: '+mn-lt',
          valAxisLabelColor: '65758B', valAxisLabelFontSize: 9, valAxisLabelFontFace: '+mn-lt',
          valGridLine: { color: 'E1E7EF', size: 0.5 }, catGridLine: { style: 'none' }, legendFontFace: '+mn-lt', legendFontSize: 11, legendColor: '0F1729' };
        const c = CFG.charts && CFG.charts[it.chart];
        if (!c) throw new Error(`slide ${n}: no chart '${it.chart}' in deck.config.json`);
        const series = c.series.map(x => ({ name: x.name, labels: c.labels, values: x.values }));
        s.addChart(c.type === 'line' ? pres.ChartType.line : pres.ChartType.bar, series, { ...base,
          barDir: c.dir || 'col', barGrouping: 'clustered', chartColors: c.colors, barGapWidthPct: c.gap || 60,
          dataLabelPosition: 'outEnd', dataLabelFormatCode: c.format || '0.##', showLegend: series.length > 1, legendPos: 't',
          valAxisMinVal: c.min, valAxisMaxVal: c.max });
      } else if (it.kind === 'shape') {
        const hasText = it.runs && it.runs.filter(r => !r.br).length;
        if (!it.fill && !it.line && !hasText) continue;
        const shape = it.chevron ? pres.ShapeType.chevron : (it.circle ? pres.ShapeType.ellipse : (it.radius > 2 ? pres.ShapeType.roundRect : pres.ShapeType.rect));
        const o = { x: IN(it.x), y: IN(it.y), w: IN(it.w), h: IN(it.h), shape, objectName: `shape ${k}`,
          fill: fillOf(it.fill), line: it.line ? { color: it.line.color, width: PT(it.line.w), dashType: dashOf(it.line.dash) } : { type: 'none' } };
        if (shape === pres.ShapeType.roundRect) o.rectRadius = IN(Math.min(it.radius, Math.min(it.w, it.h) / 2));
        if (shape === pres.ShapeType.chevron) { (chevAdj[si] = chevAdj[si] || []).push(Math.round(0.12 * it.w / Math.min(it.w, it.h) * 100000)); }
        if (hasText) {
          const fz = it.runs.find(r => !r.br).size, chip = it.valign === 'middle' || (it.h - it.pad[2] - it.pad[3]) < fz * it.lh * 1.6;
          Object.assign(o, { margin: chip ? 0 : it.pad.map(PT), align: chip ? 'center' : it.align, valign: chip ? 'middle' : it.valign,
                             fontFace: FONT, lineSpacingMultiple: chip ? 1 : lineSp(it.lh), fit: 'none', wrap: !chip });
          s.addText(runsOpts(it.runs), o);
        } else s.addShape(shape, o);
      } else if (it.kind === 'line') {
        const flipH = it.x2 < it.x1, flipV = it.y2 < it.y1;
        s.addShape(pres.ShapeType.line, { x: IN(Math.min(it.x1, it.x2)), y: IN(Math.min(it.y1, it.y2)),
          w: IN(Math.abs(it.x2 - it.x1)), h: IN(Math.abs(it.y2 - it.y1)), flipH, flipV,
          line: { color: it.color, width: PT(it.w), dashType: dashOf(it.dash), endArrowType: it.arrow ? 'triangle' : undefined },
          objectName: `line ${k}` });
      } else if (it.kind === 'text') {
        const fs0 = it.runs.find(r => !r.br).size, oneLine = it.h < fs0 * Math.max(it.lh, 1.15) * 1.5;
        const slack = oneLine ? 16 : 6;
        let x = it.x; if (it.align === 'center') x -= slack / 2; if (it.align === 'right') x -= slack;
        s.addText(runsOpts(it.runs), { x: IN(x), y: IN(it.y - (it.svg ? 1 : 0)), w: IN(it.w + slack), h: IN(it.h + (it.svg ? 2 : 0)), margin: 0,
          align: it.align, valign: it.svg ? 'middle' : 'top', isTextBox: true, fit: 'none', wrap: !oneLine, fontFace: FONT,
          lineSpacingMultiple: it.svg ? 1 : lineSp(it.lh), objectName: `text ${k}` });
      } else if (it.kind === 'list') {
        const paras = [];
        dots[si] = dots[si] || [];
        it.items.forEach((runs, i) => {
          const rr = runsOpts(runs);
          rr.forEach((r, j) => {
            if (j === 0) { dots[si].push(it.dot || '60269E');
              Object.assign(r.options, { bullet: { indent: PT(it.indent) }, paraSpaceAfter: PT(it.gap), lineSpacingMultiple: lineSp(it.lh) }); }
            if (j === rr.length - 1 && i < it.items.length - 1) r.options.breakLine = true;
            paras.push(r);
          });
        });
        s.addText(paras, { x: IN(it.x), y: IN(it.y), w: IN(it.w + 6), h: IN(it.h), margin: 0, valign: 'top',
          isTextBox: true, fit: 'none', fontFace: FONT, objectName: `list ${k}` });
      } else if (it.kind === 'table') {
        const rows = it.rows.map(r => r.cells.map(c => ({
          text: c.runs.filter(x => !x.br).length ? runsOpts(c.runs) : '',
          options: { colspan: c.colspan > 1 ? c.colspan : undefined, fill: c.fill ? { color: c.fill.hex } : undefined,
            align: c.align, valign: c.valign, margin: c.pad.map(IN), fontFace: FONT,
            fontSize: c.runs.find(x => !x.br) ? PT(c.runs.find(x => !x.br).size) : 8,
            border: c.border.map(b => b ? { type: 'solid', pt: PT(b.w), color: b.color } : { type: 'none' }) } })));
        s.addTable(rows, { x: IN(it.x), y: IN(it.y), w: IN(it.w), colW: it.colW.map(IN), rowH: it.rows.map(r => IN(r.h)),
          autoPage: false, objectName: `table ${k}` });
      }
    }
    s.addNotes((NOTES[String(n)] || '').trim());
  });

  const out = path.join(__dirname, CFG.output);
  await pres.writeFile({ fileName: out });
  if (process.argv[2]) { const { applyTheme } = require(process.argv[2]); await applyTheme(out, THEME); }
  // Post-process: keep multi-run bullet paragraphs whole and colour each bullet like its HTML dot
  const JSZip = require('jszip');
  const zip = await JSZip.loadAsync(fs.readFileSync(out));
  for (let i = 0; i < L.length; i++) {
    const f = `ppt/slides/slide${i + 1}.xml`;
    let x = await zip.file(f).async('string');
    x = x.split('</a:r><a:pPr indent="0" marL="0"><a:buNone/></a:pPr>').join('</a:r>');
    let j = 0, c = 0;
    x = x.replace(/<a:prstGeom prst="chevron"><a:avLst(?:\/>|><\/a:avLst>)<\/a:prstGeom>/g, () => `<a:prstGeom prst="chevron"><a:avLst><a:gd name="adj" fmla="val ${(chevAdj[i] || [])[c++] || 50000}"/></a:avLst></a:prstGeom>`);
    x = x.replace(/<a:buSzPct val="100000"\/><a:buChar/g, m => `<a:buClr><a:srgbClr val="${(dots[i] || [])[j++] || '60269E'}"/></a:buClr>` + m);
    zip.file(f, x);
  }
  fs.writeFileSync(out, await zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }));
  try { require('child_process').execSync(`zip -dq "${out}" '*/'`); } catch (e) { /* no folder entries */ }   // folder entries upset cloud co-editing
  console.log('wrote', out);
})();
