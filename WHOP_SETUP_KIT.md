# SignalVault — Whop MoR + Discord/Telegram Channel Setup Kit

This runbook binds the daily **BM8 SignalVault** public-filing engine (`SEC Form D` + `SBA 504/7(a)` + `NY OCM Cannabis`) to automated **Whop Merchant of Record** subscription tiers with role-gated Discord channels, private Telegram broadcast channels, and 1-click self-serve cancellation.

- **Live Public Sample Storefront:** https://bm8-signalvault.pages.dev/
- **Open-Source Sample & Consumer Repo:** https://github.com/silentdirectivellc-hub/signalvault-deal-flow-samples

---

## 1. Whop Merchant of Record Product Tiers (Zero Stripe Contagion)

Create three recurring subscription products inside your Whop Company Dashboard (Whop acts as Merchant of Record, handling sales tax/VAT, chargeback protection, and 1-click buyer cancellation inside Whop Hub):

| Tier Name | Monthly Price | Whop App Gates Attached | Signal Streams Included |
| :--- | ---: | :--- | :--- |
| **Pro Broker Feed** | `$99/mo` | Discord Role (`@SignalVault-Pro`) + Telegram Channel (`SignalVault Pro`) | Daily non-pooled **SEC Form D** operating raises + **SBA 504/7(a)** commercial borrowers |
| **Desk + CSV + Webhook Feed** | `$249/mo` | Discord Role (`@SignalVault-Desk`) + Telegram Channel (`SignalVault Desk`) + File Drop App | All 3 streams (**SEC Form D**, **SBA 504/7(a)**, **NY OCM Cannabis**) + daily zero-PII CSV/JSON + custom webhook routing |
| **NY Cannabis Vendor Radar** | `$149/mo` | Discord Role (`@SignalVault-NY-OCM`) + Telegram Channel (`NY Cannabis Radar`) | Daily **NY OCM** active & newly issued dispensary, CAURD, cultivator, processor & microbusiness licenses (`data.ny.gov` verified) |

### 1-Click Cancel Guarantee Policy Text (Paste into Whop Product Description)

> Cancel in one click from your Whop Hub at any time before your next billing date. No annual lock-in, no cancellation emails, and no retention calls. All alerts contain entity-level public filing records only (zero personal PII) with direct clickable `.gov` verification links.

---

## 2. Bind Discord Role-Gated Channels (5 Minutes)

1. Create a private Discord server (`SignalVault Deal-Flow Desk`) with three read-only announcement channels:
   - `#pro-broker-feed` (viewable only by `@SignalVault-Pro` and `@SignalVault-Desk`)
   - `#desk-csv-webhooks` (viewable only by `@SignalVault-Desk`)
   - `#ny-cannabis-radar` (viewable only by `@SignalVault-NY-OCM` and `@SignalVault-Desk`)
2. In Whop Dashboard -> **Apps** -> add **Discord**, link your server, and map each Whop plan to its corresponding Discord role (Whop automatically grants roles on checkout and revokes roles immediately upon cancellation).
3. In Discord -> Channel Settings -> **Integrations -> Webhooks -> New Webhook** for each room. Store the URLs strictly in environment variables (never commit to Git):
   - `DISCORD_WEBHOOK_URL_PRO`
   - `DISCORD_WEBHOOK_URL_DESK`
   - `DISCORD_WEBHOOK_URL_NY_OCM`

---

## 3. Bind Private Telegram Channels via Whop Bot (5 Minutes)

1. Create private Telegram broadcast channels matching the three tiers above.
2. Add the official **Whop Telegram Bot** as an Administrator (with invite-link permission) and connect each channel to its matching Whop plan so subscribers receive single-use auto-expiring invite links and automatic removal on cancel.
3. Add your dedicated publisher bot (created via `@BotFather`) as an Administrator with `Post Messages` permission only. Store `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHANNEL_ID` strictly in your runtime environment.

---

## 4. Test Locally Before Going Live (Dry-Run First)

```bash
# Validate today's Discord Embed payload (0 network requests)
python3 consumer/webhook_consumer.py \
  --target discord \
  --payload samples/2026-12-26/discord_webhook_payload_2026-12-26.json \
  --dry-run

# Validate today's Telegram Markdown payload (0 network requests)
python3 consumer/webhook_consumer.py \
  --target telegram \
  --payload samples/2026-12-26/telegram_webhook_payload_2026-12-26.json \
  --dry-run
```

## 5. Automated Daily Dispatch (07:30 ET Weekday Schedule)

```bash
# 1. Generate daily zero-PII digest + formatted webhook payloads
python3 tools/bm8_signalvault/signalvault_engine.py \
  --generate-digest \
  --dry-run-webhook \
  --date "$(date -u +%Y-%m-%d)"

# 2. Deliver to Whop-gated Discord room (only when DISCORD_WEBHOOK_URL is bound)
DISCORD_WEBHOOK_URL="$DISCORD_WEBHOOK_URL_DESK" \
  python3 consumer/webhook_consumer.py \
  --target discord \
  --payload "data/bm8_signalvault/discord_webhook_payload_$(date -u +%Y-%m-%d).json" \
  --live

# 3. Deliver to Whop-gated Telegram channel (only when bot token + channel ID are bound)
TELEGRAM_BOT_TOKEN="$TELEGRAM_BOT_TOKEN" \
TELEGRAM_CHANNEL_ID="$TELEGRAM_CHANNEL_ID_DESK" \
  python3 consumer/webhook_consumer.py \
  --target telegram \
  --payload "data/bm8_signalvault/telegram_webhook_payload_$(date -u +%Y-%m-%d).json" \
  --live
```

---

## 6. Wire Live Whop Checkout Links into Storefront

Once the three Whop plans are published, update the `WHOP_PLAN_URLS` map inside `sites/bm8-signalvault/index.html` and re-deploy via `python3 tools/bm8_signalvault/deploy_cf.py --deploy`.

---

*Independent Commercial Data Notice (16 CFR 461.2): SignalVault (Silent Directive LLC) is an independent commercial data publisher and is not affiliated with, endorsed by, or acting on behalf of the U.S. SEC, U.S. SBA, New York State Office of Cannabis Management, or any government agency. Underlying public filings are freely available directly from the official `.gov` sources linked in every alert.*
