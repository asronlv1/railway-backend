from fastapi import FastAPI
from pydantic import BaseModel
import os
import psycopg2

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL")

class User(BaseModel):
    name: str
    role: str

def get_connection():
    return psycopg2.connect(DATABASE_URL)

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

init_db()

@app.get("/")
def home():
    return {"message": "Backend is running on Railway with PostgreSQL!"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users")
def get_users():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, role FROM users ORDER BY id")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return [
        {"id": row[0], "name": row[1], "role": row[2]}
        for row in rows
    ]

@app.post("/users")
def add_user(user: User):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (name, role) VALUES (%s, %s) RETURNING id",
        (user.name, user.role)
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()

    return {
        "message": "User added successfully",
        "user": {
            "id": new_id,
            "name": user.name,
            "role": user.role
        }
    }
