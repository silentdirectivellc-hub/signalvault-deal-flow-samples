# SignalVault Deal-Flow Samples & Webhook Consumer

Live public sample storefront: **https://bm8-signalvault.pages.dev/**

Daily entity-level, zero-PII B2B deal-flow triggers sourced directly from official federal and state public registries — formatted for Whop-role-gated Discord and Telegram channels, plus clean CSV/JSON drops for deal desks.

## Live Public Sample Snapshot (`2026-12-26`)

| Signal Stream | Primary Official Source | Verified Corpus | Latest Filing / Grant | Sample File |
| :--- | :--- | ---: | :--- | :--- |
| **SEC Form D Operating Raises** | [efts.sec.gov](https://efts.sec.gov/) | 2,003 filings (10-day window) | `2026-12-23` | [`samples/2026-12-26/daily_signal_digest_2026-12-26.json`](samples/2026-12-26/daily_signal_digest_2026-12-26.json) |
| **SBA 504 & 7(a) Commercial Borrowers** | [data.sba.gov](https://data.sba.gov/dataset/7-a-504-foia) | 373,324 total (62,077 SBA 504 + 40,806 SBA 7(a) 2020+) | `2026-12-26` | [`samples/2026-12-26/daily_signal_preview_2026-12-26.csv`](samples/2026-12-26/daily_signal_preview_2026-12-26.csv) |
| **NY OCM Cannabis License Radar** | [data.ny.gov](https://data.ny.gov/resource/jskf-tt3q.json) | 2,386 active / 3,081 total OCM licenses | `2026-12-18` | [`samples/2026-12-26/daily_signal_digest_2026-12-26.md`](samples/2026-12-26/daily_signal_digest_2026-12-26.md) |

### Highlighted SEC Form D Operating Raises (Non-Pooled)

| Company | Industry | Location | Offering Size | Exemption | Official SEC Filing |
| :--- | :--- | :--- | ---: | :--- | :--- |
| EVPWR Bplus LLC | Other | Scottsdale, AZ | $6,930,000 | Rule 506(b) | [CIK 0002171694](https://www.sec.gov/Archives/edgar/data/2171694/000217169426000001/xslFormDX01/primary_doc.xml) |
| Springphy AI, Inc. | Other Technology | Orange, CT | $5,000,000 | Rule 506(b) | [CIK 0002171700](https://www.sec.gov/Archives/edgar/data/2171700/000217170026000001/xslFormDX01/primary_doc.xml) |
| Healthcare Automation Services Inc. | Other Technology | Phoenixville, PA | $4,025,000 | Rule 506(b) | [CIK 0002171456](https://www.sec.gov/Archives/edgar/data/2171456/000217145626000001/xslFormDX01/primary_doc.xml) |
| 608 Azalea, LLC | Residential | Prosper, TX | $4,000,000 | Rule 506(c) | [CIK 0002171927](https://www.sec.gov/Archives/edgar/data/2171927/000217192726000001/xslFormDX01/primary_doc.xml) |
| NZE, LLC | Manufacturing | Scottsdale, AZ | $3,000,000 | Rule 506(b) | [CIK 0002171369](https://www.sec.gov/Archives/edgar/data/2171369/000217136926000001/xslFormDX01/primary_doc.xml) |

### Highlighted NY OCM Active Cannabis Grants

| Licensed Entity | License Number | Category | Location | Issued | Official Record |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Two Oaks Brooklyn LLC | `OCM-CAURD-26-000374` | Adult-Use Conditional Retail Dispensary License | Brooklyn, NY | 2026-12-18 | [data.ny.gov](https://data.ny.gov/resource/jskf-tt3q.json?license_number=OCM-CAURD-26-000374) |
| Breuklyn Flower Inc. | `OCM-PT3B-26-000190` | Adult-Use Processor Type Three-Branding | New York, NY | 2026-12-18 | [data.ny.gov](https://data.ny.gov/resource/jskf-tt3q.json?license_number=OCM-PT3B-26-000190) |
| CG Farms LLC | `OCM-PT3B-26-000191` | Adult-Use Processor Type Three-Branding | New York, NY | 2026-12-18 | [data.ny.gov](https://data.ny.gov/resource/jskf-tt3q.json?license_number=OCM-PT3B-26-000191) |

## Repository Contents

- [`samples/2026-12-26/daily_signal_digest_2026-12-26.json`](samples/2026-12-26/daily_signal_digest_2026-12-26.json) — Structured multi-stream JSON digest with verified `.gov` source URLs
- [`samples/2026-12-26/daily_signal_digest_2026-12-26.md`](samples/2026-12-26/daily_signal_digest_2026-12-26.md) — Human-readable analyst brief
- [`samples/2026-12-26/daily_signal_preview_2026-12-26.csv`](samples/2026-12-26/daily_signal_preview_2026-12-26.csv) — Zero-PII CSV preview ready for CRM/enrichment workflows
- [`samples/2026-12-26/discord_webhook_payload_2026-12-26.json`](samples/2026-12-26/discord_webhook_payload_2026-12-26.json) — Ready-to-POST Discord Embed JSON
- [`samples/2026-12-26/telegram_webhook_payload_2026-12-26.json`](samples/2026-12-26/telegram_webhook_payload_2026-12-26.json) — Ready-to-POST Telegram Markdown payload
- [`consumer/webhook_consumer.py`](consumer/webhook_consumer.py) — Open-source zero-dependency Python stdlib Discord & Telegram webhook consumer (`--dry-run` by default)
- [`WHOP_SETUP_KIT.md`](WHOP_SETUP_KIT.md) — Step-by-step Whop MoR subscription tier & Discord/Telegram role-gating runbook

## Quickstart (Open-Source Webhook Consumer)

```bash
# Dry-run validation (0 outbound network calls)
python3 consumer/webhook_consumer.py --target discord --payload samples/2026-12-26/discord_webhook_payload_2026-12-26.json --dry-run
python3 consumer/webhook_consumer.py --target telegram --payload samples/2026-12-26/telegram_webhook_payload_2026-12-26.json --dry-run
```

## SignalVault Subscription Tiers (Whop MoR · 1-Click Cancel)

- **Pro Broker Feed — $99/mo:** Daily SEC Form D operating raises + SBA 504/7(a) borrowers in Whop-gated Discord & Telegram rooms.
- **Desk + CSV + Webhook Feed — $249/mo:** All 3 streams + daily zero-PII CSV/JSON drops + custom Discord/Telegram webhook routing.
- **NY Cannabis Vendor Radar — $149/mo:** Daily NY OCM active dispensary, CAURD, cultivator, and processor license alerts.

Cancel in one click from your Whop Hub at any time. See [`WHOP_SETUP_KIT.md`](WHOP_SETUP_KIT.md) for deployment details.

---

*Independent Commercial Data Notice (16 CFR 461.2): SignalVault (Silent Directive LLC) is an independent commercial data publisher and is not affiliated with, endorsed by, or acting on behalf of the U.S. SEC, U.S. SBA, NY OCM, or any government agency. All source filings are publicly accessible at no cost via the official .gov links cited.*
