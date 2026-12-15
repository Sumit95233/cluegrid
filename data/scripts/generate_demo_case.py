"""Generate the ₹50 lakh demo fraud case fixtures."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1] / "demo_case"
ROOT.mkdir(parents=True, exist_ok=True)

(ROOT / "whatsapp_chat.txt").write_text(
    "[2026-01-10 10:15] Raju: Vendor payment will be split today.\n"
    "[2026-01-10 10:16] Rajesh: Invoice 7781 will cover the full amount.\n",
    encoding="utf-8",
)

with (ROOT / "bank_ledger.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle)
    writer.writerow(["date", "description", "amount", "account"])
    writer.writerow(["2026-01-10", "Payment to Trident Supplies", "5000000", "Payroll"])
