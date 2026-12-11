import csv
import io


def safe_cell(value):
    text = str(value) if value is not None else ""

    # Prevent spreadsheet formula injection
    if text.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + text

    return text


def export_to_csv(results: list[dict]) -> str:

    output = io.StringIO()

    fieldnames = [
        "id",
        "category",
        "priority",
        "sentiment",
        "team",
        "first_reply"
    ]

    writer = csv.DictWriter(
        output,
        fieldnames=fieldnames
    )

    writer.writeheader()

    for result in results:
        writer.writerow({
            field: safe_cell(result.get(field, ""))
            for field in fieldnames
        })

    return output.getvalue()