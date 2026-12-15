"""Tiny QPay Merchant V2 client. Standard library only."""

import base64
import json
import os
import time
import urllib.error
import urllib.request

SANDBOX_URL = "https://merchant-sandbox.qpay.mn/v2"


class QPayError(Exception):
    pass


class QPay:
    def __init__(self, username, password, invoice_code, base_url=SANDBOX_URL):
        self.username = username
        self.password = password
        self.invoice_code = invoice_code
        self.base_url = base_url.rstrip("/")
        self._token = None
        self._token_expires_at = 0  # unix seconds

    @classmethod
    def from_env(cls):
        missing = [k for k in ("QPAY_USERNAME", "QPAY_PASSWORD", "QPAY_INVOICE_CODE") if not os.environ.get(k)]
        if missing:
            raise QPayError(f"Missing env vars: {', '.join(missing)}. See servers/qpay/.env.example")
        return cls(
            os.environ["QPAY_USERNAME"],
            os.environ["QPAY_PASSWORD"],
            os.environ["QPAY_INVOICE_CODE"],
            os.environ.get("QPAY_BASE_URL", SANDBOX_URL),
        )

    def _request(self, method, path, body=None, auth_header=None):
        req = urllib.request.Request(
            self.base_url + path,
            data=json.dumps(body).encode() if body is not None else None,
            method=method,
            headers={"Content-Type": "application/json", "Authorization": auth_header or f"Bearer {self.token()}"},
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            raise QPayError(f"QPay {method} {path} failed: HTTP {e.code} {e.read().decode(errors='replace')}") from e

    def token(self):
        # QPay's expires_in is an absolute unix timestamp, not "seconds from now".
        if self._token and time.time() < self._token_expires_at - 60:
            return self._token
        basic = base64.b64encode(f"{self.username}:{self.password}".encode()).decode()
        data = self._request("POST", "/auth/token", auth_header=f"Basic {basic}")
        self._token = data["access_token"]
        self._token_expires_at = data["expires_in"]
        return self._token

    def create_invoice(self, amount, description, sender_invoice_no, callback_url=None):
        body = {
            "invoice_code": self.invoice_code,
            "sender_invoice_no": sender_invoice_no,
            "invoice_receiver_code": "terminal",
            "invoice_description": description,
            "amount": amount,
        }
        if callback_url:
            body["callback_url"] = callback_url
        return self._request("POST", "/invoice", body)

    def check_payment(self, invoice_id):
        return self._request(
            "POST",
            "/payment/check",
            {"object_type": "INVOICE", "object_id": invoice_id, "offset": {"page_number": 1, "page_limit": 100}},
        )
