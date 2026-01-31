from fastapi import FastAPI, Request
import os
import logging
from datetime import datetime, timezone
from uuid import uuid4

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("app")

app = FastAPI()

@app.get("/health/live")
def live():
    return {"status": "alive"}

@app.get("/health/ready")
def ready():
    return {"status":"ready","env":os.getenv("APP_ENV", "dev")}

@app.middleware("http")
async def add_corelation_if(request: Request, call_next):
    corr_id = request.headers.get("x-correlation-id") or str(uuid4())
    response = await call_next(request)
    response.headers["x-correlation-id"] = corr_id
    return response

@app.post("/echo")
async def echo(payload: dict, request: Request):
    corr_id = request.headers.get("x-correlation-id", "missing")
    logger.info("Echo called", extra={"correlation_id": corr_id})
    return {
        "received": payload,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "env": os.getenv("APP_ENV", "dev"),
    }