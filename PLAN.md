# Plan

Goal: become the person Mongolian businesses call to put AI agents to work: an AI solutions consultant who scopes the problem, directs Claude to build it, proves it works, and demos it.
Budget: ~30–60 min/day, every day (≈ 3.5–7 h/week, ≈ 180–365 h/year). Cost: 0 USD beyond the existing Claude subscription.
Started: 12/12/2026. Track changed to no-code on 15/12/2026.
Principle: I don't write or review code. I write the spec, the prompts and the evals. Claude writes the code. I judge the result by running the demo and the evals, never by reading the diff.

Words used here:
- Spec: a one-page brief of what to build, for whom, and what "working" means.
- Eval: a list of test cases (input → expected result) that I run to check the tool, and a pass rate.
- Discovery: short interviews with a business to find a problem worth automating.

## Weekly rhythm

Work every day, 30–60 min.

- Building first, ~1 learning day a week.
- Learn from this month's course only, at concept level: skip code exercises, keep the ideas. Ask Claude for a quiz after every 2–3 lessons.
- Every feature starts with my spec and eval cases, before Claude writes code.
- End of each work block: run the evals, have Claude commit, add a line to LOG.md.
- Weekly: post one finding.

## Roadmap

| Months | Build (Claude codes, I direct) | Learn (concept level) | Done when |
|---|---|---|---|
| 1 (to 11/01/2027) | QPay MCP server: `create_invoice` on QPay's sandbox, built by Claude from my one-page spec. | Anthropic: Introduction to MCP (finish by ~22/12/2026; quizzes after lessons 4, 7 and 10). Then Anthropic: AI Fluency: Framework & Foundations. | My spec, 10 eval cases that pass, and a demo GIF of Claude creating a sandbox invoice |
| 2–3 (to 11/03/2027) | `check_invoice`, e-Barimt receipts, a README written for business owners, published package. | Prompt engineering: Anthropic prompt engineering docs and interactive tutorial, read-through (Jan). Evals: Anthropic "Define success criteria" and "Create strong empirical evaluations" docs, OpenAI evals guide (Feb). | Installable package, 20-case eval set with pass rate, first public post |
| 4–6 (to 11/06/2027) | Agent demo for the full flow: order → QPay invoice → e-Barimt receipt. Escrow-style prototype, sandbox only (see IDEAS.md). 5 discovery interviews with Mongolian businesses. | Anthropic: Claude Code in Action, to steer Claude Code better (Mar). Anthropic "Building effective agents" post and Microsoft AI Agents for Beginners lesson READMEs, no code (Apr). Microsoft Learn AI Business School (May–Jun). | 5 interview write-ups and 1 unpaid pilot with a real business |
| 7–12 (to 11/12/2027) | 2–3 client pilots. More services (banks, SMS, addresses) when a client needs them. A workshop for Mongolian business teams. | OpenAI Academy (Jul–Aug). Hugging Face LLM course, chapter 1 only (Sep). Microsoft Generative AI for Beginners, concept lessons (Oct–Nov). | 1 paid engagement, 3 talks or workshops, people contacting you for help |

Free sources only, from official AI companies: anthropic.skilljar.com, Anthropic docs and GitHub tutorials (do exercises in Claude.ai or Claude Code; the API costs money), OpenAI Academy and docs, Microsoft Learn and Microsoft GitHub courses, Hugging Face courses, Google AI docs.

## Learning timeline

| When | Course | Why |
|---|---|---|
| Dec | Anthropic: Intro to MCP, then AI Fluency | Know what MCP can and can't do; a framework for working with AI |
| Jan | Anthropic: prompt engineering docs and tutorial | Prompts and tool descriptions are my main lever |
| Feb | Anthropic and OpenAI eval guides | Evals replace code review: this is how I prove it works |
| Mar | Anthropic: Claude Code in Action | Direct Claude Code with specs, not code |
| Apr | Anthropic "Building effective agents"; Microsoft AI Agents for Beginners (READMEs) | Agent patterns, to scope client work |
| May–Jun | Microsoft Learn: AI Business School | Find business value, scope pilots, talk to clients |
| Jul–Aug | OpenAI Academy | Second vendor's view; client-facing material |
| Sep | Hugging Face LLM course, chapter 1 | How models work, in plain terms, for talks |
| Oct–Nov | Microsoft Generative AI for Beginners, concept lessons | Workshop material |
| Ongoing | Anthropic and OpenAI engineering blogs | One post a week |

## Monthly scorecard

Fill in on the last Sunday of each month, then ask Claude to push back on it.

| Month | Days logged | Specs written | Demos shipped | Eval pass rate | Discovery calls | Posts | People who contacted me |
|---|---|---|---|---|---|---|---|
| 12/2026 | | 0 | 0 | – | 0 | 0 | 0 |

## Risks (read before each monthly review)

- A no-code profile will not pass AI-engineer or forward-deployed-engineer screens at Anthropic or OpenAI: they ask for strong Python. This track targets consultant and solutions roles, and my own clients.
- Without code review, my only proof is evals and demos. Weak evals mean I can't tell broken from working. Never skip them.
- "Prompting" alone is a crowded skill. What makes me hireable is results with real Mongolian businesses: specs, pilots, measured outcomes.
- If by month 6 I have 0 discovery interviews, the plan is failing. Cut a course and book interviews.

## Rules

- Don't start a new course until this month's is done.
- No pilot by month 6: swap the Jul–Aug course for discovery interviews.
- After two failed attempts at a fix, write the problem down in LOG.md before prompting again.
- Review this plan every month. Change it if the scorecard says it isn't working.
