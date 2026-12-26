#!/usr/bin/env python3
"""SignalVault Open-Source Webhook Consumer (Pure Python Stdlib).

Consumes daily SignalVault Discord Embed or Telegram Markdown JSON payloads
and delivers them into your Whop-role-gated Discord channel or private
Telegram broadcast channel.

Safety defaults:
  - `--dry-run` validates payload structure and limits with ZERO outbound requests.
  - Requires explicit `--live` flag AND environment variables (`DISCORD_WEBHOOK_URL`
    or `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHANNEL_ID`) to transmit.
  - Never prints credentials or webhook URLs.

Usage:
  python3 webhook_consumer.py --target discord  --payload samples/2026-12-26/discord_webhook_payload_2026-12-26.json --dry-run
  python3 webhook_consumer.py --target telegram --payload samples/2026-12-26/telegram_webhook_payload_2026-12-26.json --dry-run
  DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/..." python3 webhook_consumer.py --target discord --payload ... --live
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def validate_discord(raw: dict[str, Any]) -> dict[str, Any]:
    embeds = raw.get("embeds") or []
    if not (1 <= len(embeds) <= 10):
        raise ValueError(f"Invalid Discord embed count: {len(embeds)} (expected 1..10)")
    total_chars = 0
    for idx, emb in enumerate(embeds):
        t = emb.get("title", "")
        d = emb.get("description", "")
        f_txt = (emb.get("footer") or {}).get("text", "")
        if len(t) > 256 or len(d) > 4096:
            raise ValueError(f"Discord embed[{idx}] exceeds title/description length limit")
        total_chars += len(t) + len(d) + len(f_txt)
        for field in emb.get("fields") or []:
            total_chars += len(field.get("name", "")) + len(field.get("value", ""))
    if total_chars > 6000:
        raise ValueError(f"Discord combined embed chars ({total_chars}) > 6000")
    return {
        "username": raw.get("username", "SignalVault Deal-Flow Desk"),
        "embeds": embeds,
    }


def validate_telegram(raw: dict[str, Any], chat_id: str | None = None) -> dict[str, Any]:
    payload = dict(raw.get("payload") or {})
    text = str(payload.get("text") or "")
    if not text or len(text) > 4096:
        raise ValueError(f"Invalid Telegram message length: {len(text)} (expected 1..4096)")
    if chat_id:
        payload["chat_id"] = chat_id
    return payload


def post_json(url: str, body: dict[str, Any], retries: int = 2) -> tuple[int, str]:
    encoded = json.dumps(body).encode("utf-8")
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            url,
            data=encoded,
            method="POST",
            headers={
                "Content-Type": "application/json",
                "User-Agent": "SignalVault-Webhook-Consumer/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.status, resp.read().decode("utf-8", errors="ignore")[:240]
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt < retries:
                retry_after = float(exc.headers.get("Retry-After", "2"))
                time.sleep(min(retry_after, 10.0))
                continue
            return exc.code, exc.read().decode("utf-8", errors="ignore")[:240]
    return 0, "Retries exhausted"


def main() -> int:
    ap = argparse.ArgumentParser(description="SignalVault Discord/Telegram webhook consumer (stdlib)")
    ap.add_argument("--target", choices=["discord", "telegram"], required=True)
    ap.add_argument("--payload", required=True, help="Path to SignalVault webhook JSON file")
    ap.add_argument("--dry-run", action="store_true", help="Validate payload locally without sending")
    ap.add_argument("--live", action="store_true", help="Transmit validated payload to configured webhook/bot")
    args = ap.parse_args()

    if args.dry_run and args.live:
        print("Error: pass either --dry-run or --live, not both.", file=sys.stderr)
        return 2
    if not args.dry_run and not args.live:
        args.dry_run = True

    p = Path(args.payload)
    if not p.is_file():
        print(f"Error: payload file not found: {p}", file=sys.stderr)
        return 2

    raw = json.loads(p.read_text(encoding="utf-8"))

    if args.target == "discord":
        clean = validate_discord(raw)
        if args.dry_run:
            print(json.dumps({
                "mode": "DRY_RUN",
                "target": "discord",
                "valid": True,
                "embed_count": len(clean["embeds"]),
                "network_sends": 0,
            }, indent=2))
            return 0
        webhook_url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
        if not webhook_url.startswith("https://discord.com/api/webhooks/"):
            print("Error: set DISCORD_WEBHOOK_URL to a valid https://discord.com/api/webhooks/... URL.", file=sys.stderr)
            return 2
        status, snippet = post_json(webhook_url, clean)
        print(json.dumps({"mode": "LIVE", "target": "discord", "http_status": status, "ok": 200 <= status < 300}, indent=2))
        return 0 if 200 <= status < 300 else 1

    # Telegram
    chat_id = os.environ.get("TELEGRAM_CHANNEL_ID", "").strip()
    clean_tg = validate_telegram(raw, chat_id=chat_id or None)
    if args.dry_run:
        print(json.dumps({
            "mode": "DRY_RUN",
            "target": "telegram",
            "valid": True,
            "char_count": len(clean_tg["text"]),
            "parse_mode": clean_tg.get("parse_mode"),
            "network_sends": 0,
        }, indent=2))
        return 0

    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not bot_token or not chat_id:
        print("Error: set TELEGRAM_BOT_TOKEN and TELEGRAM_CHANNEL_ID in environment.", file=sys.stderr)
        return 2
    tg_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    status, _ = post_json(tg_url, clean_tg)
    print(json.dumps({"mode": "LIVE", "target": "telegram", "http_status": status, "ok": 200 <= status < 300}, indent=2))
    return 0 if 200 <= status < 300 else 1


if __name__ == "__main__":
    raise SystemExit(main())
