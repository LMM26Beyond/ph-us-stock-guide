from stockguide import telegram


def test_alert_markdown_becomes_telegram_html():
    md = "### PSE, data of Mon 07 Dec 2026\n\n- **Market trend changed: Mixed → Downtrend.**\n- Bought A & B <now>."
    assert telegram.to_html(md) == ("<b>PSE, data of Mon 07 Dec 2026</b>\n\n• <b>Market trend changed: Mixed → Downtrend.</b>\n"
                                    "• Bought A &amp; B &lt;now&gt;.")


def test_does_nothing_without_a_token(monkeypatch):
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    assert telegram.send("hello") is False
