# CLAUDE.md

This repo is a set of open-source MCP servers for Mongolian services (QPay first, then e-Barimt). It is also my learning sandbox. PLAN.md has the roadmap. LOG.md is the daily log.

## How to work with me

- I have about 35 minutes a session. Start by reading the last 5 lines of LOG.md and the current month in PLAN.md, then say what we're on.
- Teach, don't just fix. When you change code, explain the one non-obvious idea in two sentences.
- Write a test with each feature. Use the QPay sandbox or mocked responses, never production credentials.
- Never commit secrets. Credentials go in `.env`, which is gitignored.
- At the end of a session, suggest the LOG.md line for today.

## Conventions

- One folder per service under `servers/` (for example `servers/qpay/`).
- Keep each server small and dependency-light. Match the official MCP SDK examples.
