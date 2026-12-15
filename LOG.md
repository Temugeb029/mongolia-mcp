# Build log

One line per working day: date — what I did. One thing I learned.

- 12/12/2026 — Chose the project and set up the repo. Learned: build where my judgment counts (code), not where it doesn't (Mongolian grading).
- 12/12/2026 — Started Anthropic MCP course (lesson 2/10, MCP clients). Requested a personal QPay sandbox. Learned: use the sandbox, not production keys from another business.
- 15/12/2026 — QPay sandbox arrived. Built `servers/qpay/` MCP server: `create_invoice` and `check_payment`, tested against the live sandbox and with mocks. Learned: (to fill in after the PR review questions, in my words).
- 15/12/2026 — Intro to MCP course at lesson 5/10. Concepts clicked; code-heavy lessons feel hard to follow.

## Concepts to quiz

From builds. Each one gets quizzed until I can explain it.

- Token caching: why cache a bearer token, and when to refresh it (`servers/qpay/qpay.py`).
- Why the token stays inside the server and is not a tool (what a tool's output exposes).
- Mocked tests vs a live sandbox test: what each one proves.
- MCP tool return types: text plus an image in one result.
