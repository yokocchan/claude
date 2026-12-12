# Gumroad 有料記事 ＋ 海外SNS告知キット

## 中身
| ファイル | 用途 |
|---|---|
| `gumroad/article.md` | 有料記事の本文（英語・約2,900語） |
| `gumroad/The-Claude-Code-Playbook.pdf` | 購入者に渡すPDF（10ページ） |
| `gumroad/listing.md` | Gumroad 商品ページの文面・価格・タグ・カバー画像の案 |
| `sns/x-thread.md` | X の告知スレッド（8投稿） |
| `sns/reddit.md` | Reddit 投稿（宣伝ルールの注意つき） |
| `sns/linkedin.md` | LinkedIn 投稿 |
| `sns/bluesky-threads.md` | Bluesky / Threads 向け5日分の短文 |

## 出品の手順
1. gumroad.com にログイン → **New product** → **Digital product**
2. `listing.md` から名前・説明・価格（$12、Pay what you want、最低 $9）をコピペ
3. Content に `The-Claude-Code-Playbook.pdf` と `article.md` をアップロード
4. カバー画像を作る（`listing.md` の案を Canva などで。1280×720）
5. Checkout → Discount codes で `LAUNCH30`（30%オフ・72時間）を作る
6. **Publish** → 商品URLをコピー

## 告知の手順
1. `sns/` 内の各ファイルの `[LINK]` を商品URLに差し替える
2. おすすめの順番:
   - 1日目: X スレッド ＋ LinkedIn（リンクは最初のコメントに）
   - 2日目: Reddit（各サブレディットのルールを確認してから）
   - 1〜5日目: Bluesky / Threads を1日1本
3. 投稿についたコメントには丁寧に返信する（リーチが大きく変わります）

## 注意
- 本記事は Anthropic 非公式のガイドです。公式ロゴは使わず、免責文は残してください。
- 投稿するときは、あなた自身の体験を1〜2行足すと信頼度が上がります。

---

# 金脈探し：発注ガード（フリーランス法・取適法の発注書チェック）

| ファイル | 用途 |
|---|---|
| `kinmyaku/report.md` | 困りごとの調査、候補の比較、収益化と90日の検証計画 |
| `kinmyaku/app/index.html` | MVP「発注ガード」。ブラウザで開くだけで動く単一ファイル |
