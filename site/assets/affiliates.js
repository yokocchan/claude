/*
 * アフィリエイトリンク一元管理ファイル
 * ASPで提携承認されたら、各URLをASP発行のリンクURLに書き換えるだけで
 * サイト内の全ボタン・リンクが差し替わります。
 * 未設定（空文字）のリンクは公式サイトURL(fallback)に飛びます。
 */
window.AFFILIATES = {
  xserver:   { url: "", fallback: "https://www.xserver.ne.jp/" },          // A8.net / もしも 等
  conoha:    { url: "", fallback: "https://www.conoha.jp/wing/" },          // A8.net 等
  techacademy:{ url: "", fallback: "https://techacademy.jp/" },             // A8.net / afb 等
  dmmwebcamp:{ url: "", fallback: "https://web-camp.io/" },                 // A8.net 等
  a8:        { url: "", fallback: "https://www.a8.net/" }                   // ASPセルフバック紹介用
};
document.querySelectorAll("a[data-aff]").forEach(function (a) {
  var conf = window.AFFILIATES[a.dataset.aff];
  if (!conf) return;
  a.href = conf.url || conf.fallback;
  a.rel = "sponsored nofollow noopener";
  a.target = "_blank";
});
