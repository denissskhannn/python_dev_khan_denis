from __future__ import annotations

from pathlib import Path
from typing import Generator

from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session, sessionmaker, DeclarativeBase


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB1_PATH = DATA_DIR / "authors_database.db"
DB2_PATH = DATA_DIR / "activity_logs.db"

DB1_URL = f"sqlite:///{DB1_PATH}"
DB2_URL = f"sqlite:///{DB2_PATH}"


class BaseDB1(DeclarativeBase):
    pass


class BaseDB2(DeclarativeBase):
    pass


def _enable_sqlite_foreign_keys(dbapi_connection, connection_record) -> None:
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON;")
    cursor.close()


engine_db1 = create_engine(
    DB1_URL,
    connect_args={"check_same_thread": False},
)

engine_db2 = create_engine(
    DB2_URL,
    connect_args={"check_same_thread": False},
)

event.listen(engine_db1, "connect", _enable_sqlite_foreign_keys)
event.listen(engine_db2, "connect", _enable_sqlite_foreign_keys)

SessionLocalDB1 = sessionmaker(bind=engine_db1, autoflush=False, autocommit=False)
SessionLocalDB2 = sessionmaker(bind=engine_db2, autoflush=False, autocommit=False)


def get_db1() -> Generator[Session, None, None]:
    db = SessionLocalDB1()
    try:
        yield db
    finally:
        db.close()


def get_db2() -> Generator[Session, None, None]:
    db = SessionLocalDB2()
    try:
        yield db
    finally:
        db.close()
