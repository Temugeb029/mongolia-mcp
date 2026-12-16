# QPay Merchant API v2: reference notes

What the official QPay docs say, so a session can start from facts instead of memory. Checked on 16/12/2026 against developer.qpay.mn. **VERIFIED** = read on an official QPay page. **UNVERIFIED** = not found on an official page; confirm before building on it.

These are reference notes, not a spec. Specs for `servers/qpay/` are written by me (see CLAUDE.md).

## Official sources

| What | Link |
|---|---|
| Developer portal | https://developer.qpay.mn |
| Merchant API v2 reference | https://developer.qpay.mn/mn/docs/merchant?version=2.0.0 |
| e-Barimt 3.0 through QPay | https://developer.qpay.mn/mn/docs/ebarimt-3-0?version=3.0.0 |
| Postman collection (download) | https://developer.qpay.mn/api/docs/apis/merchant/export?version=2.0.0&locale=mn |
| Release notes | https://developer.qpay.mn/mn/docs/merchant/release-notes?version=2.0.0 (not read yet) |
| Support | support@qpay.mn |

The pages are in Mongolian.

## Base URLs (VERIFIED)

- Production: `https://merchant.qpay.mn/v2`
- Sandbox: `https://merchant-sandbox.qpay.mn/v2` (what `servers/qpay/qpay.py` uses)

## Auth (VERIFIED unless marked)

1. `POST /v2/auth/token` with `Authorization: Basic base64(client_id:client_secret)`. In our `.env` these are `QPAY_USERNAME` / `QPAY_PASSWORD`.
2. Call every other endpoint with `Authorization: Bearer <access_token>`.
3. `expires_in` is an **absolute Unix timestamp in seconds**, not "seconds from now". The default lifetime is 24 hours, but it can differ per merchant, so never hardcode it.
4. `POST /v2/auth/refresh` exists. **UNVERIFIED:** what to send. The official page and the Postman collection show no body or headers. Third-party guides say "refresh token as Bearer".
5. **UNVERIFIED:** the response field names `access_token` and `refresh_token`. Not shown on the pages read, but our sandbox returns `access_token`.

Official token rules:

- Reuse a valid token. Don't fetch one per invoice.
- Keep tokens in server memory or a short-lived cache. Never in a browser's `localStorage` or `sessionStorage`.
- On 401 or 403: drop the token, get a new one, and retry **once**. If it fails again, stop and check the credentials and permissions. These codes don't only mean "expired".

## Endpoints (VERIFIED list)

| Method and path | Purpose | Body (from the Postman examples) |
|---|---|---|
| `POST /v2/auth/token` | Get a token | none (Basic auth) |
| `POST /v2/auth/refresh` | Refresh the token | not documented |
| `POST /v2/invoice` | Create an invoice | `invoice_code`, `sender_invoice_no`, `invoice_receiver_code`, `invoice_description`, `amount`, `callback_url` |
| `DELETE /v2/invoice/{invoice_id}` | Cancel an invoice | none |
| `GET /v2/payment/{payment_id}` | View a payment | none |
| `POST /v2/payment/check` | Check whether an invoice is paid | `object_type` (`INVOICE`), `object_id`, `offset { page_number, page_limit }` |
| `DELETE /v2/payment/cancel/{payment_id}` | Cancel a payment | none |
| `DELETE /v2/payment/refund/{payment_id}` | Refund a payment | none |
| `POST /v2/payment/list` | List transactions | `object_type`, `object_id`, `start_date`, `end_date`, `offset { page_number, page_limit }` |
| `POST /v2/ebarimt_v3/create` | Create an e-Barimt receipt for a payment | `payment_id`, `ebarimt_receiver_type` (`CITIZEN` or `COMPANY`) |
| `DELETE /v2/ebarimt_v3/{payment_id}` | Cancel that receipt | none |

Notes:

- There is **no** `GET /v2/invoice/{id}` in the official list. Check payment status with `POST /v2/payment/check`.
- The e-Barimt path is `/v2/ebarimt_v3/create`, not `/v2/ebarimt/create`.
- For e-Barimt, an invoice can also carry `district_code`, `tax_type` (1, 2 or 3), `classification_code` and per-line tax fields.
- QPay must switch on the e-Barimt setup for your merchant before receipts work in production.
- **UNVERIFIED:** which body fields are required. The Postman examples don't mark any.

## Callbacks and polling (VERIFIED)

- Pass `callback_url` in the invoice body. QPay calls it when the invoice is paid.
- A callback is only a hint. Call `POST /v2/payment/check` before you treat the invoice as paid.
- Don't poll payment status on a timer or from a cron job. Check after the callback, or when the user asks.
- Store tokens, deeplinks and QR strings in variable-length columns (`TEXT`). Never truncate them, and pass QPay's deeplinks on unchanged.
- **UNVERIFIED:** the callback request's format (method, body). It is not described on the pages read.

## Getting sandbox credentials (UNVERIFIED)

The official pages mention `client_id` and `client_secret`, but not how to get them. They come through QPay (support@qpay.mn) or your merchant agreement. We already have sandbox values in `servers/qpay/.env`.

## Questions to check next

1. Read the release notes for changes since v2.0.0.
2. Find out what `POST /v2/auth/refresh` takes, from the Postman file or QPay support.
3. Find the callback format, so the server can log it without trusting it.
