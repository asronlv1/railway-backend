from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Backend is running on Railway!"
    }

@app.get("/health")
def health():
    return {
        "status": "ok"
    }

@app.get("/info")
def info():
    return {
        "project": "Railway Backend Project",
        "port": os.getenv("PORT", "not set")
    }
