from fastapi import FastAPI, HTTPException

from app.schemas import TicketInput, TriageResult
from app.triage import classify_ticket

app = FastAPI(
    title="Customer Support Ticket Triage",
    description="LLM-powered customer support ticket classification",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Customer Support Ticket Triage API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/triage", response_model=TriageResult)
def triage_ticket(ticket: TicketInput):

    try:
        result = classify_ticket(ticket)
        return result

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