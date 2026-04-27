import os
import psycopg
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI()

REQUESTS = Counter(
    "http_requests_total",
    "Total HTTP requests by route",
    ["route"],
)

def db():
    return psycopg.connect(DATABASE_URL)

@app.get("/health")
def health():
    REQUESTS.labels(route="/health").inc()
    return {"status": "ok"}

@app.get("/users")
def users():
    REQUESTS.labels(route="/users").inc()
    with db() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, email FROM users LIMIT 25")
        rows = cur.fetchall()
    return [{"id": i, "email": e} for i, e in rows]

@app.get("/orders")
def orders():
    REQUESTS.labels(route="/orders").inc()
    with db() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, user_id, total_cents FROM orders LIMIT 25")
        rows = cur.fetchall()
    return [{"id": i, "user_id": u, "total_cents": t} for i, u, t in rows]

@app.get("/orders/{order_id}")
def order_detail(order_id: int):
    REQUESTS.labels(route="/orders/{id}").inc()
    with db() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT id, user_id, total_cents FROM orders WHERE id = %s",
            (order_id,),
        )
        row = cur.fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="not found")
    return {"id": row[0], "user_id": row[1], "total_cents": row[2]}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
