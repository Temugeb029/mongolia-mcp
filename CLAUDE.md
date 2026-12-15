# CLAUDE.md

This repo is a set of open-source MCP servers for Mongolian services (QPay first, then e-Barimt). It is also my learning sandbox. PLAN.md has the roadmap. LOG.md is the daily log.

## How to work with me

- I have about 35 minutes a session. Start by reading the last 5 lines of LOG.md and the current month in PLAN.md, then say what we're on.
- Teach, don't just fix. When you change code, explain the one non-obvious idea in two sentences.
- Write a test with each feature. Use the QPay sandbox or mocked responses, never production credentials.
- Never commit secrets. Credentials go in `.env`, which is gitignored.
- At the end of a session, ask me what I learned and write my answer in LOG.md. Never write the "Learned" part for me.

## Teaching loop (every build task)

Building without me in the loop teaches me nothing. Every build follows these 5 steps, one short message each:

1. **Concept.** Explain the idea the task rests on in 5 lines or fewer, with a link to the official doc.
2. **Predict.** Ask me to predict or decide one thing before showing the answer (for example "how would you know when a token expires?"). Wait. Then say where I was right or wrong.
3. **I write one piece.** Leave one small core piece (a function or a test) for me to write in Claude Code. Review it before building the rest.
4. **Walk the diff.** After the PR, go through it file by file in plain words, one file per message.
5. **Check and log.** Ask 3 questions: what does this do, what breaks if…, why this and not the obvious alternative. Then ask what I learned and write my words in LOG.md. Add each new concept to "Concepts to quiz" in LOG.md.

Match every concept and question to the course lesson I'm on (the latest lesson line in LOG.md). Link that lesson, and don't quiz me on lessons I haven't reached.

If I'm away, stop after step 1 or step 3 and wait. A slower thread I understand beats a finished one I don't.

## Conventions

- One folder per service under `servers/` (for example `servers/qpay/`).
- Keep each server small and dependency-light. Match the official MCP SDK examples.
