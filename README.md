# Shift Log

A small API that keeps a shift log for a field station. The log is stored in Redis.

Run locally (needs a Redis server on localhost:6379):

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Settings (environment variables):

| Name | Meaning | Default |
| --- | --- | --- |
| STATION_NAME | Station name shown in every response | unknown |
| REDIS_HOST | Host name of the Redis server | localhost |
| REDIS_PORT | Port of the Redis server | 6379 |

Endpoints:

| Request | Result |
| --- | --- |
| GET /health | {"status": "ok", "station": "<STATION_NAME>", "redis": "ok"}, or 503 when Redis is unreachable |
| POST /entries?text=... | Adds an entry, returns it with status 201 |
| GET /entries | All entries of this station, oldest first |
