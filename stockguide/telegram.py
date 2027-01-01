"""Send the day's alerts (data/alerts_<market>.md) to Telegram.

Needs two repository secrets: TELEGRAM_BOT_TOKEN (from @BotFather) and
TELEGRAM_CHAT_ID (your chat with the bot). Without the token this does nothing.
Without the chat id it looks for the newest chat that messaged the bot, so
sending the bot any message once is enough to start.
"""
import html
import os
import re

import requests

from .config import DATA_DIR

API = "https://api.telegram.org/bot{token}/{method}"


def to_html(md: str) -> str:
    """The alert files' small Markdown (### headings, - bullets, **bold**) as Telegram HTML."""
    out = []
    for line in md.splitlines():
        t = html.escape(line.strip(), quote=False)
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        if t.startswith("### "):
            t = f"<b>{t[4:]}</b>"
        elif t.startswith("- "):
            t = "• " + t[2:]
        out.append(t)
    return "\n".join(out).strip()


def chat_id(token: str) -> str | None:
    cid = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if cid:
        return cid
    r = requests.get(API.format(token=token, method="getUpdates"), timeout=30).json()
    chats = [u["message"]["chat"]["id"] for u in r.get("result", []) if "message" in u]
    return str(chats[-1]) if chats else None


def send(text: str) -> bool:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not token or not text:
        return False
    cid = chat_id(token)
    if not cid:
        print("Telegram: no chat found. Send your bot any message, or set TELEGRAM_CHAT_ID.")
        return False
    r = requests.post(API.format(token=token, method="sendMessage"), timeout=30,
                      data={"chat_id": cid, "text": text[:4000], "parse_mode": "HTML",
                            "disable_web_page_preview": "true"})
    if not r.ok:
        print(f"Telegram: sending failed ({r.status_code}).")
    return r.ok


def run(app_url: str = "") -> None:
    parts = [p.read_text() for p in sorted(DATA_DIR.glob("alerts_*.md"))]
    if not parts:
        return
    text = "\n\n".join(to_html(p) for p in parts)
    if app_url:
        text += f'\n\n<a href="{html.escape(app_url)}">Open the Stock Guide</a>'
    if send(text):
        print("Telegram: alerts sent.")
