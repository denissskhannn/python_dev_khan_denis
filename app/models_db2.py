from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db import BaseDB2


class SpaceType(BaseDB2):
    __tablename__ = "space_type"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)


class EventType(BaseDB2):
    __tablename__ = "event_type"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)


class Log(BaseDB2):
    __tablename__ = "logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    datetime: Mapped[datetime] = mapped_column(DateTime, nullable=False)

    user_id: Mapped[int] = mapped_column(nullable=False)

    space_type_id: Mapped[int] = mapped_column(ForeignKey("space_type.id"), nullable=False)
    event_type_id: Mapped[int] = mapped_column(ForeignKey("event_type.id"), nullable=False)

    post_id: Mapped[Optional[int]] = mapped_column(nullable=True)
