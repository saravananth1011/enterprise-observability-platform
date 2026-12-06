import logging
import time

from fastapi import FastAPI
from pydantic import BaseModel
from opentelemetry import trace
from telemetry import configure_telemetry

logger = logging.getLogger("service-b")

app = FastAPI(title="Payment Service B")
configure_telemetry(app)

tracer = trace.get_tracer("payment-processing")


class PaymentRequest(BaseModel):
    order_id: str
    amount: float
    currency: str


@app.get("/health")
def health():
    return {"service": "service-b", "status": "healthy"}


@app.post("/process")
def process_payment(payment: PaymentRequest):
    logger.info("Processing payment for order %s", payment.order_id)

    with tracer.start_as_current_span("payment.validate") as span:
        span.set_attribute("payment.order_id", payment.order_id)
        span.set_attribute("payment.amount", payment.amount)
        span.set_attribute("payment.currency", payment.currency)

        time.sleep(0.2)

    logger.info("Payment completed for order %s", payment.order_id)

    return {
        "service": "service-b",
        "order_id": payment.order_id,
        "amount": payment.amount,
        "currency": payment.currency,
        "payment_status": "success",
    }
