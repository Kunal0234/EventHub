from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database import get_db
from app.routers import events
from app.routers import events, auth

app = FastAPI()
app.include_router(events.router)
app.include_router(events.router)
app.include_router(auth.router)

@app.get("/")
def home():
    return {"message": "Welcome to EventHub API"}

@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"message": "PostgreSQL connected successfully"}