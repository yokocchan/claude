# r/ClaudeCoding 投稿文（正直版）

`[LINK]` を Gumroad の商品URLに差し替えてから投稿してください。

---

## Title
I had Claude write a practical playbook for Claude Code — here are the core tips

## Body

Full disclosure up front: Claude wrote most of this. I asked it to turn Claude Code best practices into a clear, step-by-step guide, and I'm sharing the result because the core ideas seemed genuinely useful.

**The main ideas:**

**1. Treat it like a skilled engineer on their first day — every session.**
It doesn't know your conventions, history, or which tests are flaky. Most bad results come from that gap.

**2. Keep a short, specific CLAUDE.md.**
Exact test/typecheck commands, a quick architecture overview, conventions, and gotchas. When it repeats a mistake, add one line.

**3. Explore → Plan → Build → Verify.**
Ask it to explain the relevant code before writing anything. Get a plan (plan mode) and review it. Implement one small step at a time. Then ask: "Show the diff and justify every changed file."

**4. Give it a way to check its own work.**
A one-command test run, a typecheck, or a script that reproduces the bug. A feedback loop beats a perfect prompt.

**5. Explicitly ban shortcuts.**
"Find the root cause. Don't modify tests to make them pass."

**6. Use hooks for rules that must always hold.**
A line in CLAUDE.md is a request; a hook is enforced (e.g. auto-format after every edit).

**7. /clear between unrelated tasks.**
Long, wandering sessions lower the quality.

**How Claude helped:** it wrote the guide's text, the CLAUDE.md template, the prompt templates, and a table of 12 common failure modes with fixes. It also made the cover image.

The full version is a 10-page PDF ($12) on Gumroad, if anyone wants the templates in one place: [LINK]

Everything above is the core of it, so no need to buy anything. Feedback and corrections are very welcome.

---

## 日本語訳（確認用・投稿しない）

**タイトル**：Claude に Claude Code の実践ガイドを書いてもらいました。要点を紹介します

**本文**：
最初に正直に言うと、これはほとんど Claude が書いたものです。Claude Code のコツを分かりやすいガイドにまとめてほしいと頼み、内容が役に立ちそうだったので共有します。

1. 毎回「初出勤の優秀なエンジニア」だと思って接する
2. 短くて具体的な CLAUDE.md を用意する
3. 調べる → 計画する → 作る → 確認する、の順で進める
4. AI が自分で結果を確かめられる手段（テストなど）を用意する
5. ズルい直し方をはっきり禁止する
6. 必ず守らせたいルールは「フック」で強制する
7. 関係ない作業の間には /clear でリセットする

**Claude がどう役立ったか**：本文、テンプレート、よくある失敗12個の表、カバー画像を作りました。

完全版は10ページのPDF（$12）で Gumroad にあります：[LINK]
上に書いたのが要点なので、買わなくても大丈夫です。感想や間違いの指摘を歓迎します。
