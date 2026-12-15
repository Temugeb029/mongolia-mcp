# Build log

One line per working day: date — what I did. One thing I learned.

- 12/12/2026 — Chose the project and set up the repo. Learned: build where my judgment counts (code), not where it doesn't (Mongolian grading).
- 12/12/2026 — Started Anthropic MCP course (lesson 2/10, MCP clients). Requested a personal QPay sandbox. Learned: use the sandbox, not production keys from another business.
- 15/12/2026 — QPay sandbox arrived. Built `servers/qpay/` MCP server: `create_invoice` and `check_payment`, tested against the live sandbox and with mocks. Learned: I learnt that MCP or Model context protocol is basically a set of tools that can help users & LLMs reach data & tools from external clients. Ex. Github MCP for all of Githubs tools and data. I learnt that there are listtoolsrequest, listtoolsresult, calltoolsrequest, and calltoolsresult. I learnt that Python SDK helps with this alot. I learnt that the client session is the connection to the server. I learnt that a token can be timed - especially for log ins in 2 forms by date and by seconds but either way it is just 1 big number. I learnt that sandboxes are sandboxes and production is the real part. Also MCP clients are transport agnostic which means it has various means of communicating whether that be Standard I/O, Websocket, or HTTP.
- 15/12/2026 — MCP course: finished lessons 3–4, now on lesson 5/10 (Implementing a client). QPay sandbox arrived.

## Concepts to quiz

From builds. Each one gets quizzed until I can explain it.

- Token caching: why cache a bearer token, and when to refresh it (`servers/qpay/qpay.py`).
- Why the token stays inside the server and is not a tool (what a tool's output exposes).
- Mocked tests vs a live sandbox test: what each one proves.
- MCP tool return types: text plus an image in one result.
