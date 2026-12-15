"""QPay MCP server: create a sandbox invoice and check whether it is paid."""

import base64
import os
import uuid

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.utilities.types import Image

from qpay import QPay

mcp = MCPServer("qpay")
_client = None


def client():
    # Built on first use so the server still starts (and lists tools) without env vars.
    global _client
    if _client is None:
        _client = QPay.from_env()
    return _client


@mcp.tool()
def create_invoice(amount: int, description: str) -> list:
    """Create a QPay invoice for `amount` MNT. Returns invoice_id, qr_text, a short payment URL and the QR image."""
    if amount <= 0:
        raise ValueError("amount must be a positive number of MNT")
    inv = client().create_invoice(
        amount=amount,
        description=description,
        sender_invoice_no=uuid.uuid4().hex[:16],
        callback_url=os.environ.get("QPAY_CALLBACK_URL"),
    )
    summary = {k: inv.get(k) for k in ("invoice_id", "qr_text", "qPay_shortUrl")}
    return [summary, Image(data=base64.b64decode(inv["qr_image"]), format="png")]


@mcp.tool()
def check_payment(invoice_id: str) -> dict:
    """Check whether a QPay invoice has been paid. Returns paid (bool), the paid amount and the raw payment rows."""
    res = client().check_payment(invoice_id)
    rows = res.get("rows", [])
    return {
        "paid": any(r.get("payment_status") == "PAID" for r in rows),
        "paid_amount": res.get("paid_amount", 0),
        "rows": rows,
    }


if __name__ == "__main__":
    mcp.run()
