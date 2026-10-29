from uuid import UUID
from time import time
import os

from fastapi import Depends, HTTPException
from pydantic import Field
from .capabilities import read_lesson, list_practice
from .network_math import calculate_ipv4
from .operations import Operations, TraceOut, initialize
from .resilience_models import JobOut, JobEvents
from .schemas import StrictModel
from .telemetry import purge
from .start_rate import StartGate

MCP_TOOLS = [read_lesson, list_practice, calculate_ipv4]


class PurgeIn(StrictModel):
    confirm: bool = Field(strict=True)
    older_than_seconds: int = Field(default=86400, ge=60, le=2592000, strict=True)


def register(app, database, compare_handler, feature_tools):
    jobs = Operations(database, feature_tools)
    gate = StartGate()

    def admit_start():
        if os.getenv("START_RATE_LIMIT_ENABLED", "false").lower() != "true":
            return
        retry_after = gate.admit()
        if retry_after is not None:
            raise HTTPException(429, "START_RATE_LIMITED",
                                headers={"Retry-After": str(retry_after)})

    app.post("/jobs", response_model=JobOut, dependencies=[Depends(admit_start)])(jobs.start)
    app.get("/jobs/{identity}", response_model=JobOut)(jobs.result)
    app.get("/jobs/{identity}/events", response_model=JobEvents)(jobs.events)
    app.post("/jobs/{identity}/cancel", response_model=JobOut)(jobs.cancel)

    @app.get("/jobs/{identity}/trace", response_model=TraceOut)
    async def trace(identity: UUID):
        await jobs.result(identity)
        return jobs.trace(identity)

    @app.post("/telemetry/purge")
    def retention(request: PurgeIn):
        from fastapi import HTTPException
        if not request.confirm:
            raise HTTPException(403, "PURGE_CONFIRMATION_REQUIRED")
        return {"deleted_spans": purge(database(), time()-request.older_than_seconds),
                "audit_and_intent_deleted": False}
