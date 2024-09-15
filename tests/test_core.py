from budgetbites.core import Ledger
from pathlib import Path
import json


def test_add_and_summary(tmp_path: Path):
    ledger = Ledger(path=tmp_path / "ledger.json")
    ledger.add(2.5, "coffee", "americano", date="2024-09-05")
    ledger.add(7.0, "lunch", "noodles", date="2024-09-06")
    s = ledger.summary(days=9999)
    assert s["total"] == 9.5
    assert any("coffee" in line for line in s["lines"])  # sanity


def test_export_month_csv(tmp_path: Path):
    ledger = Ledger(path=tmp_path / "ledger.json")
    ledger.add(3, "snack", date="2024-09-10")
    out = tmp_path / "m.csv"
    path = ledger.export_month_csv("2024-09", str(out))
    assert Path(path).exists()
    content = out.read_text()
    assert "snack" in content

