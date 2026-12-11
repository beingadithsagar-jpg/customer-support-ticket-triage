
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import Response

from app.schemas import TicketInput
from app.triage import classify_ticket
from app.bulk import process_csv
from app.export import export_to_csv


app = FastAPI(
    title="Customer Support Ticket Triage",
    description="LLM-powered customer support ticket classification",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Customer Support Ticket Triage API is running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Single ticket classification
@app.post("/triage")
def triage_ticket(ticket: TicketInput):
    try:
        return classify_ticket(ticket)

    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="AI classification temporarily unavailable"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Ticket classification failed"
        )


# Bulk CSV ticket classification
@app.post("/triage/bulk")
def bulk_triage(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV file"
        )

    try:
        content = file.file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="CSV file is empty"
            )

        return process_csv(content)

    except HTTPException:
        raise

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Bulk ticket classification failed"
        )

    finally:
        file.file.close()


# Export classified results to CSV
@app.post("/export")
def export_results(results: list[dict]):

    csv_content = export_to_csv(results)

    return Response(
        content=csv_content.encode("utf-8-sig"),
        media_type="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=classified_tickets.csv"
        }
    )
