from fastapi import FastAPI
from app.database import mongo_db

app = FastAPI(title="Core API")

@app.post("/logs")
def save_log(data: dict):
    mongo_db.events.insert_one(data)
    return {"status": "ok"}
