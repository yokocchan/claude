# Reddit 投稿

## 注意（重要）
- Reddit は宣伝に厳しいです。多くのサブレディットで自己宣伝は「投稿の1割まで」などのルールがあります。
- 投稿前に必ず各サブレディットのルール（サイドバー）を読んでください。
- 本文だけで役に立つ内容にして、リンクは最後に控えめに置くのが基本です。リンク禁止のところでは、リンクを外して投稿してください。
- 候補: r/ClaudeAI, r/ClaudeCode（あれば）, r/ChatGPTCoding, r/programming（自己宣伝はほぼ不可なので、リンクなし推奨）

---

## Title
What finally made Claude Code reliable for me (after months of daily use)

## Body

I've been using Claude Code daily on production work and went through the usual "amazing one minute, rewrote my whole repo the next" phase. These are the habits that fixed it for me:

**1. Treat it like a strong engineer on their first day — every session.**
It doesn't know your conventions or history. Most bad results come from that gap.

**2. Keep a short, specific CLAUDE.md.**
Exact test/typecheck commands, a 30-second architecture overview, conventions, gotchas. Under ~150 lines. Every time it repeats a mistake, add one line.

**3. Explore → Plan → Build → Verify.**
Ask it to explain the relevant code before writing anything. Then get a plan (plan mode). Then implement one slice at a time. Finally: "show the diff and justify every changed file" — this catches scope creep really well.

**4. Give it a feedback loop.**
A one-command test run, a typecheck, a repro script. An agent that can iterate beats a perfect prompt.

**5. Explicitly ban shortcuts.**
"Find the root cause, don't modify tests to pass, don't wrap it in try/catch."

**6. Enforce must-hold rules with hooks, not prompts.**
Auto-format after edits, block writes to protected paths.

**7. /clear between unrelated tasks.**
Quality drops noticeably in long, wandering sessions.

**8. Use subagents for codebase searches** so the main session doesn't fill up with file dumps.

Happy to answer questions in the comments.

---

*(I also wrote this up as a longer guide with templates and a failure-mode table, if anyone wants it: [LINK] — but everything above is the core of it.)*
