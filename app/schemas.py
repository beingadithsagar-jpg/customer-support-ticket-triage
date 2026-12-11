"""
Pydantic schemas and allowed values for the Customer Support Ticket Triage app.
Requires Pydantic v2.
"""
from enum import Enum
from pydantic import BaseModel, ConfigDict, Field, model_validator


class Category(str, Enum):
    BILLING = "Billing"
    BUG_REPORT = "Bug report"
    ACCOUNT = "Account"
    DELIVERY = "Delivery"
    OTHER = "Other"


class Priority(str, Enum):
    P1 = "P1"  # Critical: service/payment blocked, security concern, etc.
    P2 = "P2"  # High: major issue with meaningful impact.
    P3 = "P3"  # Normal: issue or request with a workaround.
    P4 = "P4"  # Low: minor question or non-urgent feedback.


class Sentiment(str, Enum):
    FRUSTRATED = "Frustrated"
    NEUTRAL = "Neutral"
    POSITIVE = "Positive"


class Team(str, Enum):
    PAYMENTS = "Payments"
    ENGINEERING = "Engineering"
    ACCOUNT_SUPPORT = "Account Support"
    LOGISTICS = "Logistics"
    GENERAL_SUPPORT = "General Support"


class TicketInput(BaseModel):
    """Input for one ticket. Subject + body together may not exceed 2,000 chars."""
    model_config = ConfigDict(str_strip_whitespace=True)

    id: str = Field(min_length=1, max_length=100)
    subject: str = Field(min_length=1, max_length=500)
    body: str = Field(min_length=1, max_length=2000)

    @model_validator(mode="after")
    def enforce_ticket_character_limit(self):
        total_characters = len(self.subject) + len(self.body)
        if total_characters > 2000:
            raise ValueError(
                f"Ticket subject and body must total 2,000 characters or fewer; "
                f"received {total_characters}."
            )
        return self


class TriageResult(BaseModel):
    """Structured result returned by the LLM after triage."""
    model_config = ConfigDict(
    str_strip_whitespace=True,
    extra="forbid"
)

    id: str = Field(min_length=1, max_length=100)
    category: Category
    priority: Priority
    sentiment: Sentiment
    team: Team
    first_reply: str = Field(min_length=1, max_length=600)


class StoredTicket(TicketInput):
    """Shape used later when returning a saved ticket from SQLite."""
    category: Category
    priority: Priority
    sentiment: Sentiment
    team: Team
    first_reply: str
