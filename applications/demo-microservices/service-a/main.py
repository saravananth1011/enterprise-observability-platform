import logging
import os
import requests

from fastapi import FastAPI, HTTPException
from telemetry import configure_telemetry

logger = logging.getLogger("service-a")

app = FastAPI(title="Checkout Service A")
configure_telemetry(app)

PAYMENT_SERVICE_URL = os.getenv(
    "PAYMENT_SERVICE_URL",
    "http://service-b:8000",
)


@app.get("/health")
def health():
    return {"service": "service-a", "status": "healthy"}


@app.get("/checkout")
def checkout():
    logger.info("Checkout request received")

    try:
        response = requests.post(
            f"{PAYMENT_SERVICE_URL}/process",
            json={
                "order_id": "ORDER-1001",
                "amount": 2500,
                "currency": "INR",
            },
            timeout=10,
        )
        response.raise_for_status()

        logger.info("Payment service completed successfully")

        return {
            "service": "service-a",
            "checkout_status": "completed",
            "payment": response.json(),
        }

    except requests.RequestException as exc:
        logger.exception("Payment service request failed")
        raise HTTPException(
            status_code=502,
            detail="Payment service unavailable",
        ) from exc
