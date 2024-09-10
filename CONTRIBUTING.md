Development notes

- Keep CLI behavior minimal and predictable.
- Prefer small iterative changes.
- Data is stored under `~/.budgetbites/ledger.json`.
- Avoid breaking the JSON shape.

Run CLI locally

- `python -m budgetbites.cli add 3.50 coffee latte`
- `python -m budgetbites.cli list --days 14`
- `python -m budgetbites.cli export 2024-09 --out report.csv`

