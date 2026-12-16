# e-Barimt (electronic VAT receipts): reference notes

Status on 16/12/2026: **almost nothing here is verified yet.** The official e-Barimt sites (ebarimt.mn, developer.itc.gov.mn, mta.mn) did not load from the build environment: some returned HTTP 503, some were blocked by its network. Everything under "Direct API" comes from third-party sources and is marked **UNVERIFIED**. Check each item against an official page before writing a spec on it.

These are reference notes, not a spec. Specs for `servers/` are written by me (see CLAUDE.md).

## Two ways to issue a receipt

| Route | Status |
|---|---|
| **Through QPay:** QPay issues the receipt for a QPay payment | VERIFIED on QPay's official docs (below) |
| **Direct:** the business runs the tax authority's PosAPI 3.0 itself | UNVERIFIED (below) |

The QPay route fits this repo best, because `servers/qpay/` already holds the QPay token and payment IDs.

## Route 1: through QPay (VERIFIED)

Source: https://developer.qpay.mn/mn/docs/ebarimt-3-0?version=3.0.0 (read 16/12/2026). Full QPay notes: `docs/qpay-api.md`.

- `POST /v2/ebarimt_v3/create` creates the receipt for a payment. Body: `payment_id`, `ebarimt_receiver_type` (`CITIZEN` or `COMPANY`).
- `DELETE /v2/ebarimt_v3/{payment_id}` cancels it.
- The invoice can carry `district_code`, `tax_type` (1, 2 or 3), `classification_code` and per-line tax fields.
- QPay must switch on the e-Barimt setup for your merchant before this works in production.
- Same auth as the rest of QPay: a Bearer token from `POST /v2/auth/token`.
- Verify the payment with `POST /v2/payment/check` before creating the receipt. Never poll payment status from a cron job.

UNVERIFIED: what the create call returns (receipt ID, lottery number, QR data). The page did not show a response example.

## Route 2: direct PosAPI 3.0 (all UNVERIFIED)

### Official links to try

| What | Link | Status |
|---|---|---|
| e-Barimt main site | https://ebarimt.mn | HTTP 503 on 16/12/2026 |
| Developer portal (ITC) | https://developer.itc.gov.mn | Loaded, but showed only its title |
| e-Barimt API docs | https://developer.itc.gov.mn/docs/ebarimt-api/ | HTTP 503. The path came from a third-party note |
| Tax Administration | https://www.mta.mn | Not reachable from the build environment |

### What third parties say (UNVERIFIED)

- **How it runs:** PosAPI 3.0 is a service the business installs on its own machine. Apps call it over REST, by default at `http://localhost:7080`, and it sends the data on to the tax authority. It holds the device credentials registered to the business's tax number (TIN). Source: the Odoo module listing `es_mongolian_ebarimt_posapi3` on apps.odoo.com.
- **Receipt request:** `branchNo`, `merchantTin`, `posNo`, and a type (B2C receipt, B2B receipt, or invoice). Source: the unofficial Python SDK docs at ebarimt-pos-sdk.readthedocs.io. That SDK also covers bank accounts and the goods and services classification list.
- **Central APIs:** these may use Keycloak OAuth, and a staging operator portal may exist at `st-operator.ebarimt.mn`. Source: a third-party note.
- **Field names often quoted, none confirmed:** `totalAmount`, `totalVAT`, `totalCityTax`, `districtCode`, `consumerNo`, `billIdSuffix`, `receipts[].items[]` with `classificationCode` and `barCode`.
- **Paths often quoted, none confirmed:** `POST /rest/receipt`, `DELETE /rest/receipt`, `GET /rest/info`, `GET /rest/sendData`, and a TIN lookup on `api.ebarimt.mn`.

### Not found at all

- How a business registers as an operator or merchant, registers a POS, or gets certificates.
- Which fields a receipt response returns (lottery number, QR data, receipt ID).
- Any deadline for sending receipt data to the tax authority.
- Which OS PosAPI runs on, and whether it ships as a Docker image.

## Next steps to verify

1. Open https://ebarimt.mn and https://developer.itc.gov.mn in a browser. Save the PosAPI 3.0 guide link and its version here.
2. Turn each UNVERIFIED line above into VERIFIED with a link, or delete it.
3. Ask QPay (support@qpay.mn) what `POST /v2/ebarimt_v3/create` returns, and how to switch on e-Barimt in the sandbox.
