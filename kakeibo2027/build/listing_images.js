// 商品画像 (1200x1200) を生成: node listing_images.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const shot = n => 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, 'shots', `c-${n}.png`)).toString('base64');
const css = `
*{box-sizing:border-box;margin:0}
body{width:1200px;height:1200px;font-family:"WenQuanYi Zen Hei",sans-serif;background:#F3F8F5;color:#24352C;overflow:hidden}
.top{background:#2E7D5B;color:#fff;padding:56px 64px 48px}
.top small{font-size:30px;opacity:.85;letter-spacing:2px}
.top h1{font-size:76px;margin-top:10px;letter-spacing:2px}
.top p{font-size:32px;margin-top:14px;opacity:.95}
.img{margin:44px auto 0;width:1072px;background:#fff;border-radius:18px;box-shadow:0 12px 40px rgba(0,0,0,.15);padding:18px;display:flex;justify-content:center}
.img img{max-width:100%;max-height:660px}
.badges{display:flex;gap:16px;justify-content:center;margin-top:36px;flex-wrap:wrap}
.b{background:#fff;border:3px solid #2E7D5B;color:#2E7D5B;border-radius:999px;padding:12px 26px;font-size:30px;font-weight:bold}
`;
const pages = [
  {n:3, small:'2027年1月〜12月', h:'家計簿 2027', p:'入力するだけで自動集計｜Excel・Googleスプレッドシート対応',
   badges:['予算管理','貯蓄率','グラフ自動','スマホ入力OK']},
  {n:3, small:'毎日やるのはこれだけ', h:'日付・費目・金額を入力', p:'費目と支払方法はプルダウンで選ぶだけ。予算オーバーは赤字で表示',
   badges:['1か月300行','収入/支出 自動判定']},
  {n:4, small:'年間集計', h:'1年のお金がひと目でわかる', p:'費目×12か月の一覧、月平均、年間予算との差、累計の収支まで自動',
   badges:['ボーナス月も把握','年末のふり返りに']},
  {n:5, small:'グラフ', h:'グラフも自動で作成', p:'月ごとの収入・支出と累計収支、支出の内訳をグラフで確認',
   badges:['グラフ作成の手間ゼロ']},
  {n:2, small:'カスタマイズ', h:'費目も予算も自由に', p:'収入5個・支出25個まで変更OK。あなたの家計に合わせて使えます',
   badges:['支払方法も設定可','使い方シート付き']},
];
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1200 }, deviceScaleFactor: 1 });
  const out = path.join(__dirname, '..', 'listing');
  for (const [i, d] of pages.entries()) {
    await page.setContent(`<html><head><style>${css}</style></head><body>
      <div class="top"><small>${d.small}</small><h1>${d.h}</h1><p>${d.p}</p></div>
      <div class="img"><img src="${shot(d.n)}"></div>
      <div class="badges">${d.badges.map(b => `<span class="b">${b}</span>`).join('')}</div></body></html>`);
    await page.screenshot({ path: path.join(out, `0${i + 1}.png`) });
  }
  await browser.close();
})();
