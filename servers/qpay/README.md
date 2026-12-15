# QPay MCP server

Two tools for AI agents, on QPay's Merchant V2 API (sandbox by default):

| Tool | What it does |
|---|---|
| `create_invoice(amount, description)` | Creates an invoice. Returns `invoice_id`, `qr_text`, `qPay_shortUrl` and the QR as an image. |
| `check_payment(invoice_id)` | Returns `paid` (true/false), `paid_amount` and the raw payment rows. |

## Setup

```bash
cd servers/qpay
pip install -r requirements.txt
cp .env.example .env   # fill in the sandbox values QPay sent you
```

## Run the tests

```bash
python -m pytest -q                                          # mocked, no network
set -a; . ./.env; set +a; QPAY_LIVE=1 python -m pytest -q -k live   # real sandbox
```

## Use it from Claude Desktop

Add to `claude_desktop_config.json` (use absolute paths):

```json
{
  "mcpServers": {
    "qpay": {
      "command": "python",
      "args": ["/path/to/mongolia-mcp/servers/qpay/server.py"],
      "env": {
        "QPAY_USERNAME": "...",
        "QPAY_PASSWORD": "...",
        "QPAY_INVOICE_CODE": "..."
      }
    }
  }
}
```

## Sandbox notes

- A bank app cannot pay a sandbox invoice. To mark one as paid, email QPay the invoice's `qr_text`.
- QPay's `expires_in` in the token response is an absolute unix timestamp, not a number of seconds.
