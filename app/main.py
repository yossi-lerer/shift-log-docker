import json
import os
from datetime import datetime, timezone

import redis
from fastapi import FastAPI
from fastapi.responses import JSONResponse

STATION = os.getenv("STATION_NAME", "unknown")
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))

# Every station keeps its own list in Redis
KEY = f"entries:{STATION}"

app = FastAPI(title="Shift Log")
db = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True, socket_connect_timeout=2)


def redis_down():
    return JSONResponse(
        status_code=503,
        content={"status": "error", "station": STATION, "redis": f"cannot reach {REDIS_HOST}:{REDIS_PORT}"},
    )


@app.get("/health")
def health():
    try:
        db.ping()
    except redis.RedisError:
        return redis_down()
    return {"status": "ok", "station": STATION, "redis": "ok"}


@app.post("/entries", status_code=201)
def add_entry(text: str):
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "station": STATION,
        "text": text,
    }
    try:
        db.rpush(KEY, json.dumps(entry))
    except redis.RedisError:
        return redis_down()
    return entry


@app.get("/entries")
def list_entries():
    try:
        items = db.lrange(KEY, 0, -1)
    except redis.RedisError:
        return redis_down()
    return [json.loads(item) for item in items]
