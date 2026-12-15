# Build log

One line per working day: date — what I did. One thing I learned.

- 12/12/2026 — Chose the project and set up the repo. Learned: build where my judgment counts (code), not where it doesn't (Mongolian grading).
- 12/12/2026 — Started Anthropic MCP course (lesson 2/10, MCP clients). Requested a personal QPay sandbox. Learned: use the sandbox, not production keys from another business.
- 15/12/2026 — QPay sandbox arrived. Built `servers/qpay/` MCP server: `create_invoice` and `check_payment`, tested against the live sandbox and with mocks. Learned: QPay's `expires_in` is an absolute timestamp, so the token cache compares it to the clock, not adds it.
