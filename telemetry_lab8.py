import logging

from fastapi import APIRouter
from opentelemetry import metrics, trace

router = APIRouter()
logger = logging.getLogger("lab8.telemetry")
tracer = trace.get_tracer("lab8.telemetry")
meter = metrics.get_meter("lab8.telemetry")
demo_requests = meter.create_counter(
    "lab8_demo_requests",
    description="Number of demonstration requests for laboratory 8",
    unit="1",
)


@router.get("/telemetry-demo", tags=["lab8"])
def telemetry_demo():
    with tracer.start_as_current_span("lab8.demo_work"):
        demo_requests.add(1, {"route": "/telemetry-demo"})
        logger.warning("LAB8: demo request processed successfully")
    return {"status": "ok", "lab": 8, "telemetry": "generated"}
