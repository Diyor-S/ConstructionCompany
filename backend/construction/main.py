import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.db import postgres_db as db

logger = logging.getLogger(__name__)

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)


@app.on_event("startup")
def startup_event():
    logging.info("Application startup...")


@app.on_event("shutdown")
def shutdown_event():
    logging.info("Application shutdown...")
    logging.info("Cleaning up resources...")
    db.pool.closeall()
    logging.info("Clean up complete!")
