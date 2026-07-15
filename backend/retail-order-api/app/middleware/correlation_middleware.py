import logging
import time
import uuid

from fastapi import Request

from app.logging.correlation_context import correlation_id

logger = logging.getLogger(__name__)


async def request_middleware(
    request: Request,
    call_next
):

    request_id = request.headers.get(
        "X-Correlation-Id"
    )

    if not request_id:
        request_id = str(uuid.uuid4())

    token = correlation_id.set(
        request_id
    )

    start = time.perf_counter()

    try:

        logger.info(
            "Request started",
            extra={
                "method": request.method,
                "path": request.url.path
            }
        )

        response = await call_next(
            request
        )

        duration_ms = round(
            (time.perf_counter() - start) * 1000,
            2
        )

        logger.info(
            "Request completed",
            extra={
                "method": request.method,
                "path": request.url.path,
                "status_code": response.status_code,
                "duration_ms": duration_ms
            }
        )

        response.headers[
            "X-Correlation-Id"
        ] = request_id

        return response

    finally:

        correlation_id.reset(token)