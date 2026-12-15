# Plan

Goal: become a leading AI engineer in Mongolia by building open-source tools that let AI agents use Mongolian services.
Budget: ~30–60 min/day, every day (≈ 3.5–7 h/week, ≈ 180–365 h/year). Cost: 0 USD beyond the existing Claude subscription.
Started: 12/12/2026.
Principle: the goal is to read, direct and review code, not hand-type it.

## Weekly rhythm

Work every day, 30–60 min.

- Waiting for QPay sandbox credentials: learning first.
- Once the sandbox arrives: building first, ~1 learning day a week.
- Learn from this month's course only. Ask Claude for a quiz after every 2–3 lessons.
- End of each work block: ship (run `/code-review`, commit, add a line to LOG.md).
- Weekly: post one finding.

## Roadmap

| Months | Build | Learn | Done when |
|---|---|---|---|
| 1 (to 11/01/2027) | QPay MCP server: `create_invoice` first, on QPay's public Merchant V2 sandbox (never production credentials). Add `check_invoice` once the demo works. Sandbox received 15/12/2026. `create_invoice` and `check_payment` work against the live sandbox (`servers/qpay/`). | Anthropic Academy: Introduction to Model Context Protocol (finish by ~16/12/2026; quizzes after lessons 4, 7 and 10) | A demo GIF of Claude creating a sandbox invoice |
| 2–3 (to 11/03/2027) | e-Barimt receipts, tests, README, publish to npm or PyPI | Prompt engineering tutorial (Jan); Claude Code in Action (Feb) | Installable package, first public post |
| 4–6 (to 11/06/2027) | Agent for the full flow: order → QPay invoice → e-Barimt receipt. Plus an escrow-style prototype (held → released or refunded), sandbox only. See IDEAS.md. | Building with the Claude API (Mar); MCP: Advanced Topics (Apr); Hugging Face Agents course (May–Jun) | 1 outside user or contributor |
| 7–12 (to 11/12/2027) | More services (banks, SMS, addresses), a workshop for Mongolian developers | Microsoft AI Agents for Beginners (Jul–Aug); Hugging Face LLM course (Sep–Oct); Google ML Crash Course, selected units (Nov) | 3 talks or workshops, people contacting you for help |

Free sources only: anthropic.skilljar.com, Anthropic GitHub courses (do exercises in Claude Code; the API costs money), Hugging Face Agents and LLM courses, Microsoft AI Agents for Beginners (GitHub), Google ML Crash Course, Google AI Studio free tier.

## Learning timeline

| When | Course | Why |
|---|---|---|
| Dec | Anthropic: Intro to MCP | Core of what you build |
| Jan | Anthropic: prompt engineering tutorial | Tool descriptions and prompts drive quality |
| Feb | Anthropic: Claude Code in Action | Code is written in Claude Code; learn to steer and review it |
| Mar | Anthropic: Building with the Claude API | Tool use under MCP, for debugging |
| Apr | Anthropic: MCP Advanced Topics | Auth, transports, production |
| May–Jun | Hugging Face Agents course | For the month 4–6 agent: planning, memory, evaluation |
| Jul–Aug | Microsoft AI Agents for Beginners | Second view of agent patterns; workshop material |
| Sep–Oct | Hugging Face LLM course | How models work; credibility for talks |
| Nov | Google ML Crash Course, selected units | Core ML vocabulary |
| Ongoing | Anthropic and OpenAI cookbooks and engineering blogs | One post a week |

## Monthly scorecard

Fill in on the last Sunday of each month, then ask Claude to push back on it.

| Month | Days logged | Tools shipped | Stars / installs | Posts | People who contacted me |
|---|---|---|---|---|---|
| 12/2026 | | 0 | 0 | 0 | 0 |

## Rules

- Don't start a new course until this month's is done.
- No outside user by month 6: swap the Sep–Oct course for user interviews with Mongolian developers.
- After two failed fixes, write the problem down in LOG.md before trying again.
- Review this plan every month. Change it if the scorecard says it isn't working.
