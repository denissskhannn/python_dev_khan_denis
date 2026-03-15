from __future__ import annotations

from datetime import date
from pydantic import BaseModel


class CommentRow(BaseModel):
    user_login: str
    post_header: str
    post_author_login: str
    comments_count: int


class GeneralRow(BaseModel):
    date: date
    login_count: int
    logout_count: int
    blog_actions_count: int
