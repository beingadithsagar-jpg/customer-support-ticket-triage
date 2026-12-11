import csv
import io

from pydantic import ValidationError

from app.schemas import TicketInput
from app.triage import classify_ticket


def process_csv(content: bytes):

    decoded_content = content.decode("utf-8-sig")

    csv_file = io.StringIO(decoded_content)
    reader = csv.DictReader(csv_file)

    required_columns = {"id", "subject", "body"}

    if not required_columns.issubset(reader.fieldnames or []):
        raise ValueError(
            "CSV must contain id, subject and body columns"
        )

    results = []
    errors = []

    for row_number, row in enumerate(reader, start=2):

        try:
            ticket = TicketInput(
                id=row["id"],
                subject=row["subject"],
                body=row["body"]
            )

            result = classify_ticket(ticket)

            results.append(
                result.model_dump(mode="json")
            )

        except ValidationError:
            errors.append({
                "row": row_number,
                "id": row.get("id", ""),
                "error": "Invalid ticket data"
            })

        except Exception:
            errors.append({
                "row": row_number,
                "id": row.get("id", ""),
                "error": "Ticket classification failed"
            })

    return {
        "total": len(results) + len(errors),
        "successful": len(results),
        "failed": len(errors),
        "results": results,
        "errors": errors
    }