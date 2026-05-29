# iPhone Scraper
A Python project that tracks iPhone prices and availability across multiple Saudi retailers (Extra and Jarir), compares them, and generates reports for price differences and changes over time.

It also stores historical snapshots to detect price drops, stock changes, and market differences between stores.

---
## What it Does
- Scrapes iPhone listings from:
  - Extra (Unbxd API)
  - Jarir (official API)
- Loads product specifications from a CSV file
- Merges data from both retailers into a unified dataset
- Stores historical snapshots for tracking changes over time
- Detects:
  - Price differences between stores
  - Stock availability changes
  - New or removed products
  - Price updates over time
- Generates reports and sends email notifications (if configured)

---
## Project Structure
```
.
├── run.py             # Main entry point
├── scraper_extra.py   # Extra store scraper (Unbxd API)
├── scraper_jarir.py   # Jarir store scraper (API-based)
├── merge.py           # Merge specs + store data
├── storage.py         # Save/load snapshots (history system)
├── analyze.py         # Detect price & availability changes
├── report.py          # Generate reports + email sending
└── skus.csv           # Product specifications input file

```
---
## Generated Files
```
.
└── data/
    ├── latest.json
    ├── reports/
    └── history/
```

---
## Setup
### Install Dependencies:
```bash
pip install -r requirements.txt
```

---
## Run
```bash
python run.py
```

---
## Example Console Output
```
Got Extra.
Got 1/3 Jarir.
Got 2/3 Jarir.
Got 3/3 Jarir.
Merged Extra and Jarir.
Saved snapshots.
Got price advantages.
Got latest changes.
```

---
## Disclaimer
This project is intended for educational and personal use only  
Use responsibly and avoid excessive or abusive requests
