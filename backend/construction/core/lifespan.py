from contextlib import contextmanager
from typing import TYPE_CHECKING

from core.db import postgres_db as db

if TYPE_CHECKING:
    from fastapi import FastAPI


@contextmanager
def lifespan(app: "FastAPI"):
    # APP start up
    yield

    # APP shut down
    db.pool.closeall()
