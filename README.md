# BudgetBites

BudgetBites is a tiny solo project that helps track small, everyday expenses quickly from the terminal. The goal is to keep it simple: add an expense, list a summary, and export a monthly CSV without fuss.

Planned scope (v0):
- Add expense entries to a local JSON ledger
- List totals by day and by category
- Export a monthly CSV report
- No external services; local-first

Why: I wanted a low-friction way to log coffee/snacks/ride-shares and see where the small stuff adds up, without opening spreadsheets.

Status: early scaffolding. Roadmap next:
- Configurable data path via env var
- Category aliases (e.g. "coffee"→"food:coffee")
- Daily budget warning
