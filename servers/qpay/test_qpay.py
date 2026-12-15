"""Mocked tests (no network) plus one live sandbox test, run with QPAY_LIVE=1."""

import base64
import json
import os
import time
from unittest import mock

import pytest

import server
from qpay import QPay

PNG_1PX = base64.b64encode(bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c6360000002000154a24f5d0000000049454e44ae426082"
)).decode()


class FakeResp:
    def __init__(self, data):
        self.data = json.dumps(data).encode()

    def read(self):
        return self.data

    def __enter__(self):
        return self

    def __exit__(self, *a):
        pass


def fake_urlopen(calls):
    def _open(req, timeout):
        calls.append(req)
        if req.full_url.endswith("/auth/token"):
            return FakeResp({"access_token": "tok", "expires_in": int(time.time()) + 86400})
        if req.full_url.endswith("/invoice"):
            return FakeResp({"invoice_id": "inv-1", "qr_text": "0002...", "qr_image": PNG_1PX, "qPay_shortUrl": "https://s"})
        if req.full_url.endswith("/payment/check"):
            return FakeResp({"count": 1, "paid_amount": 100, "rows": [{"payment_id": "p1", "payment_status": "PAID"}]})
        raise AssertionError(req.full_url)
    return _open


@pytest.fixture
def calls(monkeypatch):
    calls = []
    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen(calls))
    monkeypatch.setattr(server, "_client", QPay("u", "p", "TEST_INVOICE", "https://sandbox.test/v2"))
    return calls


def test_token_is_cached(calls):
    server.client().create_invoice(100, "a", "n1")
    server.client().create_invoice(100, "b", "n2")
    assert [c.full_url.rsplit("/", 1)[1] for c in calls] == ["token", "invoice", "invoice"]
    assert calls[0].get_header("Authorization") == "Basic " + base64.b64encode(b"u:p").decode()
    assert calls[1].get_header("Authorization") == "Bearer tok"


def test_create_invoice_tool(calls):
    summary, image = server.create_invoice(100, "Test order")
    assert summary["invoice_id"] == "inv-1"
    assert summary["qr_text"] == "0002..."
    assert image.to_image_content().mime_type == "image/png"
    body = json.loads(calls[1].data)
    assert body["invoice_code"] == "TEST_INVOICE" and body["amount"] == 100


def test_create_invoice_rejects_bad_amount(calls):
    with pytest.raises(ValueError):
        server.create_invoice(0, "x")


def test_check_payment_tool(calls):
    res = server.check_payment("inv-1")
    assert res["paid"] is True and res["paid_amount"] == 100


@pytest.mark.anyio
async def test_over_mcp_protocol(calls):
    from mcp import Client

    async with Client(server.mcp) as c:
        names = {t.name for t in (await c.list_tools()).tools}
        assert names == {"create_invoice", "check_payment"}
        res = await c.call_tool("create_invoice", {"amount": 100, "description": "x"})
        assert not res.is_error
        assert [part.type for part in res.content] == ["text", "image"]
        assert "inv-1" in res.content[0].text


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.skipif(os.environ.get("QPAY_LIVE") != "1", reason="set QPAY_LIVE=1 and QPAY_* env vars")
def test_live_sandbox(monkeypatch):
    monkeypatch.setattr(server, "_client", None)
    summary, _ = server.create_invoice(100, "mongolia-mcp live test")
    assert summary["invoice_id"] and summary["qr_text"]
    assert server.check_payment(summary["invoice_id"])["paid"] is False
