from __future__ import annotations

from typing import List, Optional

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import BaseDB1


class User(BaseDB1):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    login: Mapped[str] = mapped_column(String, nullable=False, unique=True)

    owned_blogs: Mapped[List["Blog"]] = relationship(back_populates="owner")
    authored_posts: Mapped[List["Post"]] = relationship(back_populates="author")


class Blog(BaseDB1):
    __tablename__ = "blog"

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    owner: Mapped["User"] = relationship(back_populates="owned_blogs")
    posts: Mapped[List["Post"]] = relationship(back_populates="blog")


class Post(BaseDB1):
    __tablename__ = "post"

    id: Mapped[int] = mapped_column(primary_key=True)
    header: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)

    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    blog_id: Mapped[int] = mapped_column(ForeignKey("blog.id"), nullable=False)

    author: Mapped["User"] = relationship(back_populates="authored_posts")
    blog: Mapped["Blog"] = relationship(back_populates="posts")
