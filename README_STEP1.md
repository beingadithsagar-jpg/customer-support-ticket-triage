# Customer Support Ticket Triage — Step 1

## Files
- `app/schemas.py`: allowed values and Pydantic v2 input/output models.
- `data/sample_tickets.csv`: 36 realistic sample tickets across fast food, e-commerce, and fintech.
- `requirements.txt`: Step 1 dependency.

## Setup and check (Python 3.10+ recommended)

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python -c "import csv; from app.schemas import TicketInput; rows=list(csv.DictReader(open('data/sample_tickets.csv', encoding='utf-8'))); [TicketInput(**r) for r in rows]; print(f'Validated {len(rows)} sample tickets')"
```

Expected final output: `Validated 36 sample tickets`

Run commands from the `customer_support_triage` project folder.
