import logging
from contextlib import contextmanager
from typing import ContextManager

import psycopg2
from psycopg2 import pool

from core.base import BaseDatabase
from core.config import settings

logger = logging.getLogger(__name__)


class PostgresDatabase(BaseDatabase):
    def __init__(self, min_conn, max_conn, dsn):
        self.pool = pool.SimpleConnectionPool(min_conn, max_conn, dsn=dsn)

    @contextmanager
    def connect(self) -> "ContextManager[psycopg2.extensions.connection]":
        connection = self.pool.getconn()
        try:
            yield connection
            connection.commit()
        except Exception as e:
            connection.rollback()
            logger.error("Error occured while connecting to PostgresSQL: %s", e)
            raise
        finally:
            self.pool.putconn(connection)

    def execute(self, query, params=None):
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query, params)
                try:
                    return cursor.fetchall()
                except psycopg2.ProgrammingError as e:
                    logger.error("Error occured while executing query: %s", e)


postgres_db = PostgresDatabase(
    1,
    10,
    dsn=settings.db.url
)
