
from app.database import Base, engine
import app.models.base

from fastapi import FastAPI

from app.api.customer_controller import router 
from app.api.order_controller import router as order_router

from app.logging.logger import configure_logging
from app.middleware.correlation_middleware import request_middleware
from app.exceptions.handlers import global_exception_handler
from app.api.product_controller import router as product_router
from app.api.report_controller import router as report_router
from fastapi.middleware.cors import CORSMiddleware

configure_logging()


app = FastAPI(
    title="Retail Customer Order API",
    version="1.0.0",
    description="Customer and Order Management (Python 3.14.2)",
)

origins = [
    "http://localhost:5175",
    "http://127.0.0.1:5175",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "status": "running",
        "service": "Retail Customer Order API"
    }

app.middleware("http")(
    request_middleware
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)

app.include_router(router)
app.include_router(order_router)
app.include_router(product_router)
app.include_router(report_router)