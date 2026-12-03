const { chromium } = require('playwright'); const fs = require('fs');
const OUT = process.argv[2];
const L = {
  ja: { font: "'Noto Serif JP'", css: 'Noto+Serif+JP:wght@700', size: 46, lines: ['自分の本を読んで、', '外国語を学ぼう'], dir: 'ltr' },
  ko: { font: "'Noto Serif KR'", css: 'Noto+Serif+KR:wght@700', size: 46, lines: ['내 책을 읽으며', '외국어를 배우세요'], dir: 'ltr' },
  ar: { font: "'Amiri'", css: 'Amiri:wght@700', size: 50, lines: ['تعلم اللغات', 'بقراءة كتبك الخاصة'], dir: 'rtl' },
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 1 });
  for (const [l, c] of Object.entries(L)) {
    for (const [i, color] of [[0, '#E39A31'], [1, '#FAF6F0']]) {
      await p.setContent(`<html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=${c.css}&display=block"></head>
        <body style="margin:0;background:transparent"><span id="t" dir="${c.dir}" style="font-family:${c.font};font-weight:700;font-size:${c.size}px;color:${color};line-height:1.4;white-space:nowrap;display:inline-block;padding:4px 6px">${c.lines[i]}</span></body></html>`, { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      const ok = await p.evaluate((f) => document.fonts.check(`700 40px ${f}`, '책本ب'), c.font);
      const el = await p.$('#t'); await el.screenshot({ path: `${OUT}/${l}-line${i + 1}.png`, omitBackground: true });
      console.log(l, i + 1, 'font loaded:', ok);
    }
  }
  await b.close();
})();
