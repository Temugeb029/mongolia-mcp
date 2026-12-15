# CLAUDE.md

This repo is a set of open-source MCP servers for Mongolian services (QPay first, then e-Barimt). It is also my learning sandbox. PLAN.md has the roadmap. LOG.md is the daily log.

## How to work with me

- I have about 35 minutes a session. Start by reading the last 5 lines of LOG.md and the current month in PLAN.md, then say what we're on.
- Teach, don't just fix. When you change code, explain the one non-obvious idea in two sentences.
- Write a test with each feature. Use the QPay sandbox or mocked responses, never production credentials.
- Never commit secrets. Credentials go in `.env`, which is gitignored.
- At the end of a session, ask me what I learned and write my answer in LOG.md. Never write the "Learned" part for me.

## Teaching loop (every build task)

Building without me in the loop teaches me nothing. Every build follows these 4 steps, one short message each:

1. **Predict.** Before any code, ask me 1–2 design questions the task hinges on (for example "how would you know when a token expires?"). Wait for my answer. Then say where I was right or wrong, in two sentences.
2. **Build small.** Build only up to the first thing I can run myself. Give me the exact command and what output to expect.
3. **Review.** Show the 1–3 key code blocks (not the whole diff) and ask 3 questions about them: one "what does this do", one "what breaks if…", one "why this, not the obvious alternative". The PR waits until I answer.
4. **Log.** Ask "what did you learn?" and write my words in LOG.md. Add every new concept to the "Concepts to quiz" list in LOG.md, so quizzes cover what I built, not only the course.

If I'm away, stop after step 1 or step 3 and wait. A slower thread I understand beats a finished one I don't.

## Conventions

- One folder per service under `servers/` (for example `servers/qpay/`).
- Keep each server small and dependency-light. Match the official MCP SDK examples.
