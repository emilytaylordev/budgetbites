from __future__ import annotations

import csv
import json
from dataclasses import dataclass, asdict
from datetime import datetime, date, timedelta
from pathlib import Path
from typing import Dict, List, Optional


import os
LEDGER_PATH = Path(os.getenv("BUDGETBITES_HOME", Path.home() / ".budgetbites")) / "ledger.json"


def _today_iso() -> str:
    return date.today().isoformat()


def _ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


@dataclass
class Entry:
    date: str
    amount: float
    category: str
    note: str = ""


class Ledger:
    def __init__(self, path: Path = LEDGER_PATH):
        self.path = path
        _ensure_parent(self.path)
        if not self.path.exists():
            self._write([])

    def _read(self) -> List[Dict]:
        try:
            return json.loads(self.path.read_text())
        except Exception:
            return []

    def _write(self, data: List[Dict]) -> None:
        self.path.write_text(json.dumps(data, indent=2))

    def add(self, amount: float, category: str, note: str = "", date: Optional[str] = None) -> Dict:
        d = date or _today_iso()
        entry = asdict(Entry(date=d, amount=float(amount), category=category, note=note))
        data = self._read()
        data.append(entry)
        self._write(data)
        return entry

    def summary(self, days: int = 7) -> Dict:
        data = self._read()
        cutoff = date.today() - timedelta(days=days)
        total = 0.0
        lines: List[str] = []
        by_cat: Dict[str, float] = {}
        for e in data:
            try:
                e_date = datetime.fromisoformat(e["date"]).date()
            except Exception:
                continue
            if e_date < cutoff:
                continue
            total += float(e["amount"]) 
            by_cat[e["category"]] = by_cat.get(e["category"], 0.0) + float(e["amount"])
            lines.append(f"{e['date']} ${float(e['amount']):.2f} {e['category']} {e.get('note','')}")
        if by_cat:
            lines.append("-- by category --")
            for k, v in sorted(by_cat.items(), key=lambda kv: (-kv[1], kv[0])):
                lines.append(f"{k}: ${v:.2f}")
        return {"total": total, "lines": lines}

    def export_month_csv(self, ym: str, out_path: str) -> str:
        data = self._read()
        rows = [e for e in data if str(e.get("date",""))[:7] == ym]
        with open(out_path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["date", "amount", "category", "note"])
            w.writeheader()
            for r in rows:
                w.writerow(r)
        return out_path
