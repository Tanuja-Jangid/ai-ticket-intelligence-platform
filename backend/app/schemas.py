from pydantic import BaseModel
from typing import List, Optional

class TicketIn(BaseModel):
    customer: str
    subject: str
    message: str

class TicketOut(BaseModel):
    id: int
    customer: str
    subject: str
    message: str
    category: str
    sentiment: str
    priority: str
    summary: str
    suggested_reply: str
    confidence: float

class Metrics(BaseModel):
    total: int
    high_priority: int
    negative: int
    categories: dict
