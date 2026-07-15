import logging

from fastapi import Request
from fastapi.responses import JSONResponse


logger = logging.getLogger(__name__)


async def global_exception_handler(
    request: Request,
    exc: Exception
):

    logger.exception(
        "Unhandled exception",
        extra={
            "path": request.url.path
        }
    )

    return JSONResponse(
        status_code=500,
        content={
            "message":
            "Internal Server Error"
        }
    )