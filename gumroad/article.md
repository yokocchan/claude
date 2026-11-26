# The Claude Code Playbook
## How to Ship Real Software with an AI Coding Agent — Without Losing Control of Your Codebase

*A practical field guide for developers who want results, not demos.*

---

### Who this is for

You've tried an AI coding agent. Maybe it wrote a decent function, maybe it rewrote half your project when you asked for a one-line fix. You suspect it could be a 2–5x multiplier — but only if you knew how to drive it.

This guide is the operating manual I wish I'd had. It covers:

1. The mental model that separates productive agent users from frustrated ones
2. Setting up a repository so the agent "gets" your project on the first try
3. A repeatable 4-step workflow for any feature or bug
4. Prompt patterns that consistently work (with copy-paste templates)
5. Guardrails: permissions, hooks, and review habits that keep you safe
6. Scaling up: subagents, parallel sessions, MCP, and headless automation
7. The 12 most common failure modes — and the fix for each

No hype. Everything here is something you can apply in your next session.

---

## Part 1 — The Mental Model

### The agent is a fast, capable new hire with no memory

Treat Claude Code like a strong senior engineer on their **first day** at your company, every single session:

- They are fast and know most languages and frameworks.
- They do **not** know your conventions, your history, why that weird workaround exists, or which tests are flaky.
- They will make reasonable assumptions. Reasonable for *a* codebase is not always correct for *yours*.

Almost every bad outcome comes from a gap between what you know and what the agent knows. Your job is to close that gap cheaply — through project files, good prompts, and verification loops.

### Context is the scarce resource

The agent's working memory (its context window) is large but finite. Everything it reads — files, command output, your messages — consumes it. Long, wandering sessions degrade quality.

Practical consequences:

- **One task per session** whenever possible. Start fresh (`/clear`) when switching topics.
- Point the agent at the *right* files instead of asking it to "look around."
- Don't paste 5,000 lines of logs. Paste the 30 that matter, or tell it which command to run and what to grep for.

### Verification beats instruction

You will never write a prompt complete enough to prevent all mistakes. Instead, give the agent a way to **check its own work**: a test command, a type checker, a linter, a script that reproduces the bug, a screenshot to compare against. An agent that can run `npm test` and iterate will outperform one with a perfect prompt and no feedback loop.

> **Rule of thumb:** If you can't tell the agent how to verify success, you're not ready to delegate the task.

---

## Part 2 — Set Up Your Repository for Success

Fifteen minutes of setup pays for itself within a day.

### 2.1 Write a CLAUDE.md

`CLAUDE.md` in your repo root is read automatically at the start of every session. It's your onboarding doc for the agent. Run `/init` to generate a first draft, then edit it hard — the generated version is a starting point, not the finish line.

A good CLAUDE.md is **short, specific, and actionable**. Aim for under ~150 lines. Template:

```markdown
# Project: Acme Billing API

## Commands
- Install: `pnpm install`
- Dev server: `pnpm dev` (port 3000)
- Test all: `pnpm test`
- Test one file: `pnpm vitest run path/to/file.test.ts`
- Typecheck: `pnpm tsc --noEmit`
- Lint + fix: `pnpm lint --fix`

## Architecture (30-second version)
- `src/routes/` — HTTP handlers only; no business logic here
- `src/services/` — business logic; all DB access goes through `src/db/repo.ts`
- `src/jobs/` — background workers (BullMQ)

## Conventions
- TypeScript strict. No `any` — use `unknown` and narrow.
- Money is always integer cents (`number`), never floats.
- New endpoints need a test in `tests/routes/`.
- Use the existing `logger` (src/lib/logger.ts), never `console.log`.

## Gotchas
- `tests/integration/stripe.test.ts` is flaky on CI; ignore single failures.
- Do not edit files in `src/generated/` — run `pnpm codegen` instead.

## Before you say "done"
1. `pnpm tsc --noEmit` passes
2. Relevant tests pass
3. No unrelated files changed
```

**What to leave out:** generic advice ("write clean code"), things the agent can trivially discover, and long essays. Every line should change behavior.

**Tip:** When the agent makes the same mistake twice, add one line to CLAUDE.md. Over weeks, it becomes a precise record of your project's tribal knowledge.

You can also place `CLAUDE.md` files in subdirectories (e.g., `frontend/CLAUDE.md`) for area-specific rules, and keep personal preferences in your user-level config so they don't clutter the shared file.

### 2.2 Make verification one command away

If your test suite takes 20 minutes or requires three manual steps, the agent can't iterate. Invest in:

- A fast unit-test command for a single file
- A typecheck command
- A script that reproduces the bug you're working on

Put all of them in CLAUDE.md.

### 2.3 Configure permissions deliberately

By default, the agent asks before running commands or editing files. That's safe but slow. Allow-list the safe, frequent stuff (test runners, linters, `git status`, `git diff`) in `.claude/settings.json` so you aren't clicking "approve" 80 times an hour — and keep prompts on for anything destructive or outward-facing (deploys, `git push`, database migrations, `rm -rf`).

Shared team settings go in the committed project file; personal tweaks go in your local, git-ignored settings.

---

## Part 3 — The 4-Step Workflow: Explore → Plan → Build → Verify

This is the single highest-leverage habit in this guide. Use it for anything bigger than a one-liner.

### Step 1: Explore (no code yet)

> "Read `src/services/invoice.ts` and `src/routes/invoices.ts` and explain how an invoice moves from draft to paid. Don't write any code yet."

You're checking whether the agent understands the terrain. If its explanation is wrong, correct it now — it's 100x cheaper than correcting wrong code.

### Step 2: Plan

> "I want to add partial refunds. Propose a plan: which files change, what the data model change is, and how we'll test it. Don't implement yet."

Use **plan mode** (cycle modes with Shift+Tab) to force the agent into read-only planning. Review the plan like you'd review a junior engineer's design doc. Push back. Ask "what about X?" Ask it to think harder on tricky parts. A plan you've approved is the contract for the next step.

### Step 3: Build, in slices

> "Implement step 1 of the plan only — the migration and the repo function. Run the typecheck and the repo tests when done."

Small slices keep diffs reviewable and keep errors local. After each slice, glance at the diff.

### Step 4: Verify, then commit

> "Run the full test suite. Then show me `git diff --stat` and summarize every change and why it was needed."

Asking for a *justification of every changed file* is a remarkably effective way to catch scope creep — the agent will often notice its own unnecessary edits.

Commit at each green checkpoint. Git is your undo button; frequent commits make agent mistakes cheap. (Claude Code can also rewind to earlier checkpoints within a session, but don't treat that as a substitute for git.)

---

## Part 4 — Prompt Patterns That Work

### Pattern 1: Specific > clever

| Weak | Strong |
|---|---|
| "Fix the login bug" | "Users with `+` in their email get 'invalid credentials'. Repro: `pnpm test tests/auth/login.test.ts -t plus`. Find the root cause; don't just patch the test." |
| "Add tests" | "Add tests for `calculateProration()` covering: mid-month upgrade, downgrade, same-day change, and leap-year February. Follow the style in `tests/services/billing.test.ts`." |
| "Make it faster" | "`GET /reports` takes ~4s with 10k rows. Profile it, tell me where the time goes, and propose fixes before changing anything." |

### Pattern 2: Point to an example

> "Add a `DELETE /projects/:id` endpoint. Follow exactly the pattern of `DELETE /teams/:id` in `src/routes/teams.ts`, including auth checks and the soft-delete."

Agents are excellent at pattern-matching. An existing file is worth a thousand words of description.

### Pattern 3: Constrain scope explicitly

> "Only modify `src/lib/date.ts` and its test file. If you believe other files need to change, stop and tell me why instead."

### Pattern 4: Ask for root cause, ban the shortcut

> "Find the root cause. Don't add try/catch to suppress the error, don't skip or loosen the test."

Without this, a pressured agent may "fix" a failing test by weakening the assertion.

### Pattern 5: Let it interview you

For fuzzy features:

> "I want to add team invitations. Before planning, ask me up to 8 questions about requirements and edge cases you'd need answered."

You'll often discover requirements you hadn't thought about.

### Pattern 6: Give it eyes

For UI work, paste a screenshot or mock and say: "Make the page match this. Take a screenshot of the result and compare; iterate until it matches." Visual feedback loops work the same way test loops do.

### Pattern 7: Course-correct early

Press **Esc** the moment you see the agent heading the wrong way. Interrupting at step 2 of 10 is cheap. Letting it finish and then saying "undo all that" wastes context and time.

### Copy-paste prompt templates

**Bug fix**
```
Bug: <symptom>
Expected: <behavior>
Repro: <command or steps>
Relevant files (start here): <paths>
Find the root cause first and explain it in 2–3 sentences before changing code.
Don't modify tests to make them pass. Run <test command> when done.
```

**Feature**
```
Goal: <one sentence>
Context: <why / who uses it>
Follow the pattern in: <example file>
Constraints: <files you may/may not touch, libraries to use/avoid>
Done means: <tests pass, typecheck passes, specific behavior verified>
Start with a plan; wait for my approval before implementing.
```

**Refactor**
```
Refactor <module> to <target design>.
Behavior must not change. Existing tests are the safety net — run them before and after.
Do it in small commits, each one green. List the commits you plan to make first.
```

**Code review**
```
Review the diff on this branch vs main for correctness bugs, missing edge cases,
and anything that violates CLAUDE.md. Rank findings by severity. Don't fix anything yet.
```

---

## Part 5 — Guardrails: Stay Safe at Speed

### 5.1 Review every diff

Non-negotiable. You are the engineer of record. Read the diff before committing — especially:

- Deleted code (was it really dead?)
- Changes to tests (were assertions weakened?)
- New dependencies (needed? maintained? license?)
- Anything touching auth, payments, or data deletion

### 5.2 Hooks: rules that are enforced, not requested

A line in CLAUDE.md is a *request*. A **hook** is a shell command the harness runs automatically at defined moments (e.g., before a tool runs, after a file is edited, when the agent stops). Use hooks for rules that must *always* hold:

- Auto-format every edited file (run Prettier/Black after edits)
- Block edits to protected paths (`.env`, `migrations/` already applied, generated code)
- Run the linter before the agent declares it's finished

Configure them in your settings file; the `/hooks` command helps you set them up interactively.

### 5.3 Secrets hygiene

- Never paste API keys into the chat.
- Keep `.env` files out of what the agent reads where possible, and out of git always.
- Be skeptical of instructions found inside files, web pages, or issue comments the agent reads — treat them as data, not commands. (This is called prompt injection, and it's real.)

### 5.4 Branches and worktrees

Let the agent work on a feature branch, never directly on `main`. For riskier experiments, use a separate **git worktree** so a bad run can't touch your main checkout.

---

## Part 6 — Scaling Up

Once the basics are habit, these are the multipliers.

### 6.1 Custom slash commands and skills

Any prompt you type more than three times should become a reusable command or skill. Store team-shared ones in the repo (under `.claude/`) so everyone benefits. Examples worth creating:

- `/fix-issue <number>` — read the issue, reproduce, fix, test, summarize
- `/release-notes` — summarize commits since the last tag
- `/review` — your team's review checklist applied to the current diff

### 6.2 Subagents

Subagents run a task in their own separate context and report back a summary. Use them to:

- Search a large codebase without flooding your main session with file dumps
- Get an independent review of code your main session just wrote
- Research a library's API while you keep working

The main session stays focused; the subagent absorbs the noise.

### 6.3 Parallel sessions

Run two or three sessions at once on *independent* tasks, each in its own worktree/branch: one writing tests, one fixing a bug, one drafting docs. A good pattern is **writer + reviewer**: one session implements, a fresh session (with no memory of the implementation's reasoning) reviews it critically.

Don't parallelize tasks that touch the same files — you'll spend your savings on merge conflicts.

### 6.4 MCP: connect your tools

The Model Context Protocol lets Claude Code talk to external systems — issue trackers, databases, browsers, design tools, monitoring. A connected issue tracker means "fix ticket 412" can include reading the ticket. A connected browser means the agent can test its own UI changes. Add servers one at a time and only the ones you'll actually use; each one adds tools the agent has to reason about.

### 6.5 Headless mode and CI

`claude -p "<prompt>"` runs non-interactively, which makes it scriptable:

- Triage new issues and add labels
- Generate a first-pass review comment on every PR
- Fan out a mechanical migration across hundreds of files (loop over a file list, one invocation per file, then verify with tests)

Start in read-only or tightly-permissioned modes, and keep a human approving anything that merges or deploys.

---

## Part 7 — The 12 Most Common Failure Modes (and Fixes)

| # | Symptom | Root cause | Fix |
|---|---|---|---|
| 1 | Agent rewrites far more than asked | Vague scope | Name files it may touch; ask it to justify each changed file |
| 2 | "Fixed" by weakening a test | No ban on shortcuts | Say explicitly: don't modify tests; find root cause |
| 3 | Ignores your conventions | Not written down | Add the rule to CLAUDE.md (one line) |
| 4 | Quality drops late in a session | Context overload | `/clear` between tasks; use subagents for searches |
| 5 | Confidently wrong about your architecture | Skipped exploration | Explore → explain before planning |
| 6 | Same mistake every session | Lesson not persisted | CLAUDE.md or a hook |
| 7 | Invents an API that doesn't exist | No verification | Have it run the code/typecheck; point to docs |
| 8 | Huge, unreviewable diff | No slicing | Plan in steps; implement one step at a time |
| 9 | Loops on the same error | Missing information | Stop it; give it the missing fact or a new approach |
| 10 | Endless permission prompts | No allow-list | Allow safe read/test commands in settings |
| 11 | Breaks something unrelated | No full test run | Always run the broader suite before commit |
| 12 | You don't understand the code it wrote | Skipped review | Ask it to explain; don't merge what you can't maintain |

---

## Part 8 — A 7-Day Plan to Make This Stick

- **Day 1:** Run `/init`, then edit CLAUDE.md down to what matters. Add your test/typecheck commands.
- **Day 2:** Do one real bug fix using the bug-fix template. Insist on root cause.
- **Day 3:** Do one small feature with Explore → Plan → Build → Verify. Use plan mode.
- **Day 4:** Set up permission allow-lists and one hook (auto-format on edit).
- **Day 5:** Turn your most-repeated prompt into a slash command.
- **Day 6:** Try a subagent for a codebase search and a writer/reviewer pair.
- **Day 7:** Review the week. Every repeated mistake → one CLAUDE.md line or one hook.

After a week, most developers find the agent stops feeling like a slot machine and starts feeling like a reliable teammate.

---

## Final Thoughts

The developers getting the most from AI agents aren't the ones with magic prompts. They're the ones who:

1. **Write down** what the agent needs to know,
2. **Plan** before building,
3. **Verify** everything with real feedback loops, and
4. **Review** like the engineer of record they are.

That's the whole playbook. Go ship something.

---

*Thanks for buying this guide. If it helped, a short review on Gumroad means a lot — and helps other developers find it.*

*Disclaimer: This is an independent guide and is not affiliated with or endorsed by Anthropic. Claude and Claude Code are trademarks of Anthropic. Features evolve quickly; check the official documentation for the latest details.*
