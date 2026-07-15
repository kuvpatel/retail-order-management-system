import logging
import sys

from pythonjsonlogger import jsonlogger

from app.logging.correlation_context import (
    correlation_id
)


class CorrelationIdFilter(logging.Filter):

    def filter(self, record):

        record.correlation_id = (
            correlation_id.get()
        )

        return True


def configure_logging():

    handler = logging.StreamHandler(
        sys.stdout
    )

    formatter = jsonlogger.JsonFormatter(
        "%(asctime)s "
        "%(levelname)s "
        "%(name)s "
        "%(message)s "
        "%(correlation_id)s"
    )

    handler.setFormatter(
        formatter
    )

    handler.addFilter(
        CorrelationIdFilter()
    )

    root = logging.getLogger()

    root.handlers.clear()

    root.setLevel(logging.INFO)

    root.addHandler(handler)