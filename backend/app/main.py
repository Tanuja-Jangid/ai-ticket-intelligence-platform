from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from .schemas import TicketIn, TicketOut, Metrics
from .model import TicketAI
import pandas as pd
from pathlib import Path

app = FastAPI(title="AI Support Ticket Intelligence API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
ai = TicketAI()
_tickets = []
_next_id = 1

@app.get("/")
def root():
    return {"message": "AI Support Ticket Intelligence API is running"}

@app.post("/api/tickets", response_model=TicketOut)
def create_ticket(ticket: TicketIn):
    global _next_id
    text = ticket.subject + " " + ticket.message
    category, confidence = ai.predict_category(ticket.subject, ticket.message)
    sentiment = ai.sentiment(text)
    priority = ai.priority(text, sentiment)
    item = {
        "id": _next_id,
        **ticket.model_dump(),
        "category": category,
        "sentiment": sentiment,
        "priority": priority,
        "summary": ai.summarize(ticket.subject, ticket.message),
        "suggested_reply": ai.reply(ticket.customer, category, priority),
        "confidence": confidence,
    }
    _next_id += 1
    _tickets.append(item)
    return item

@app.get("/api/tickets", response_model=list[TicketOut])
def list_tickets():
    return list(reversed(_tickets))

@app.get("/api/metrics", response_model=Metrics)
def metrics():
    categories = {}
    for t in _tickets:
        categories[t["category"]] = categories.get(t["category"], 0) + 1
    return {
        "total": len(_tickets),
        "high_priority": sum(1 for t in _tickets if t["priority"] == "High"),
        "negative": sum(1 for t in _tickets if t["sentiment"] == "Negative"),
        "categories": categories,
    }

@app.post("/api/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)
    created = []
    for _, row in df.iterrows():
        created.append(create_ticket(TicketIn(customer=str(row["customer"]), subject=str(row["subject"]), message=str(row["message"]))))
    return {"created": len(created), "tickets": created}
