from app.ingestion.whatsapp_parser import parse_whatsapp


def test_parse_whatsapp():
    text = "[2026-01-10 10:15] Raju: Vendor payment.\n"
    assert parse_whatsapp(text) == [
        {"timestamp": "2026-01-10 10:15", "sender": "Raju", "text": "Vendor payment."}
    ]
