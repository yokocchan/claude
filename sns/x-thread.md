# X（Twitter）告知スレッド

※ `[LINK]` を Gumroad の URL に差し替えてください。
1投稿目にリンクを入れるとリーチが落ちやすいので、リンクは最後の投稿に入れます。

---

**1/8**
Most devs use AI coding agents like a slot machine.

Pull the lever. Sometimes magic. Sometimes it rewrites half the repo.

After months of daily Claude Code use, here's what actually makes it reliable 🧵

**2/8**
Mental model: treat the agent like a strong senior engineer on their FIRST DAY. Every session.

Fast, skilled — but knows nothing about your conventions, history, or which tests are flaky.

Almost every bad result = a gap between what you know and what it knows.

**3/8**
Fix #1: CLAUDE.md

It's read at the start of every session. Put in:
• exact test/typecheck commands
• a 30-second architecture overview
• conventions that matter
• gotchas

Keep it short. When the agent repeats a mistake, add ONE line.

**4/8**
Fix #2: Explore → Plan → Build → Verify

1. "Explain how X works. No code yet."
2. "Propose a plan. Don't implement."
3. "Implement step 1 only. Run tests."
4. "Show the diff and justify every changed file."

Step 4 catches scope creep surprisingly well.

**5/8**
Fix #3: Verification beats instruction.

You'll never write a perfect prompt. Give the agent a way to check itself instead: a test command, a typecheck, a repro script, a screenshot.

If you can't say how to verify success, you're not ready to delegate.

**6/8**
Fix #4: Ban the shortcut.

"Find the root cause. Don't modify tests to make them pass. Don't add try/catch to hide the error."

Without this, a stuck agent may "fix" a failing test by weakening it.

**7/8**
Fix #5: Rules that MUST hold → hooks, not prompts.

A line in CLAUDE.md is a request.
A hook is enforced — auto-format on every edit, block writes to .env, run lint before "done."

**8/8**
I put the whole system into a guide:
• CLAUDE.md template
• 4 copy-paste prompt templates
• subagents, parallel sessions, MCP, CI
• 12 failure modes + fixes
• a 7-day plan

The Claude Code Playbook 👇
[LINK]

(Launch code LAUNCH30 → 30% off for 72h)
