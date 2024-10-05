import argparse
from .core import Ledger


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="budgetbites", description="Tiny expense tracker")
    sub = p.add_subparsers(dest="cmd", required=True)

    addp = sub.add_parser("add", help="Add an expense entry")
    addp.add_argument("amount", type=float, help="Amount, e.g. 3.5")
    addp.add_argument("category", type=str, help="Category, e.g. coffee")
    addp.add_argument("note", nargs="*", help="Optional note")
    addp.add_argument("--date", dest="date", help="ISO date override (YYYY-MM-DD)")
    addp.add_argument("--tag", dest="tag", help="Optional tag, e.g. commute")

    listp = sub.add_parser("list", help="List recent entries and totals")
    listp.add_argument("--days", type=int, default=7, help="How many days back")

    exp = sub.add_parser("export", help="Export a monthly CSV report")
    exp.add_argument("month", help="YYYY-MM, e.g. 2024-09")
    exp.add_argument("--out", default="report.csv", help="Output file path")

    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    ledger = Ledger()

    if args.cmd == "add":
        note = " ".join(args.note) if args.note else ""
        if args.tag:
            note = (note + f" #" + args.tag).strip()
        entry = ledger.add(amount=args.amount, category=args.category, note=note, date=args.date)
        print(f"added: {entry['date']} ${entry['amount']:.2f} {entry['category']} {entry['note']}")
    elif args.cmd == "list":
        summary = ledger.summary(days=args.days)
        for line in summary["lines"]:
            print(line)
        print(f"total: ${summary['total']:.2f}")
    elif args.cmd == "export":
        path = ledger.export_month_csv(args.month, args.out)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
