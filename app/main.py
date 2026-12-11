from fastapi import FastAPI, HTTPException, UploadFile, File
from app.schemas import TicketInput, TriageResult
from app.triage import classify_ticket
from app.bulk import process_csv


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
    return {
        "status": "healthy"
    }


# Single ticket classification endpoint
@app.post("/triage", response_model=TriageResult)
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


# Bulk CSV classification endpoint
@app.post("/triage/bulk")
def bulk_triage(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    try:
        content = file.file.read(1024 * 1024 + 1)

        if len(content) > 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="CSV file exceeds 1 MB"
            )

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