"""Run the ClueGrid evaluation harness."""
import json
from pathlib import Path

golden = json.loads((Path(__file__).parent / "golden_qa.json").read_text(encoding="utf-8"))
print(f"Loaded {len(golden)} evaluation questions")
