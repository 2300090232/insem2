from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Medical Appointment API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # adjust for production
    allow_methods=["*"],
    allow_headers=["*"],
)

class Appointment(BaseModel):
    id: int
    patient_name: str
    doctor: str
    time: datetime
    notes: str | None = None

# in-memory store for demo
_db: List[Appointment] = []

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/appointments", response_model=List[Appointment])
def list_appointments():
    return _db

@app.post("/api/appointments", response_model=Appointment)
def create_appointment(a: Appointment):
    # simple validation: ensure unique id
    for ex in _db:
        if ex.id == a.id:
            return a
    _db.append(a)
    return a
