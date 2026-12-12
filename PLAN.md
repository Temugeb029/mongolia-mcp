# Plan

Goal: become a leading AI engineer in Mongolia by building open-source tools that let AI agents use Mongolian services.
Budget: ~30–60 min/day, every day (≈ 3.5–7 h/week, ≈ 180–365 h/year). Cost: 0 USD beyond the existing Claude subscription.
Started: 12/12/2026.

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
| 1 (to 11/01/2027) | QPay MCP server: `create_invoice` first, on QPay's public Merchant V2 sandbox (never production credentials). Add `check_invoice` once the demo works. Personal sandbox requested from QPay support. | Anthropic Academy: Introduction to Model Context Protocol (finish by ~16/12/2026; quizzes after lessons 4, 7 and 10) | A demo GIF of Claude creating a sandbox invoice |
| 2–3 (to 11/03/2027) | e-Barimt receipts, tests, README, publish to npm or PyPI | Prompt engineering tutorial; Claude Code in Action; Building with the Claude API | Installable package, first public post |
| 4–6 (to 11/06/2027) | Agent for the full flow: order → QPay invoice → e-Barimt receipt. Plus an escrow-style prototype (held → released or refunded), sandbox only. See IDEAS.md. | MCP: Advanced Topics; Hugging Face Agents course | 1 outside user or contributor |
| 7–12 (to 11/12/2027) | More services (banks, SMS, addresses), a workshop for Mongolian developers | Hugging Face LLM course | 3 talks or workshops, people contacting you for help |

Free sources only: anthropic.skilljar.com, Anthropic GitHub courses (do exercises in Claude Code; the API costs money), Hugging Face Agents and LLM courses, Google AI Studio free tier.

## Monthly scorecard

Fill in on the last Sunday of each month, then ask Claude to push back on it.

| Month | Days logged | Tools shipped | Stars / installs | Posts | People who contacted me |
|---|---|---|---|---|---|
| 12/2026 | | 0 | 0 | 0 | 0 |

## Rules

- Don't start a new course until this month's is done.
- After two failed fixes, write the problem down in LOG.md before trying again.
- Review this plan every month. Change it if the scorecard says it isn't working.
