# app/services.py
from __future__ import annotations

from collections import defaultdict
from typing import Any

from sqlalchemy import select, func, case, and_
from sqlalchemy.orm import Session

from app.models_db1 import User, Post
from app.models_db2 import Log, EventType, SpaceType


def get_user_by_login(db1: Session, login: str) -> User | None:
    stmt = select(User).where(User.login == login)
    return db1.scalars(stmt).first()


def build_comments_dataset(db1: Session, db2: Session, login: str) -> list[dict[str, Any]]:
    user = get_user_by_login(db1, login)
    if not user:
        return []

    comment_stmt = (
        select(
            Log.post_id.label("post_id"),
            func.count(Log.id).label("comments_count"),
        )
        .join(EventType, EventType.id == Log.event_type_id)
        .join(SpaceType, SpaceType.id == Log.space_type_id)
        .where(Log.user_id == user.id)
        .where(EventType.name == "comment")
        .where(SpaceType.name == "post")
        .where(Log.post_id.is_not(None))
        .group_by(Log.post_id)
        .order_by(Log.post_id)
    )
    comment_rows = db2.execute(comment_stmt).all()

    post_ids = [r.post_id for r in comment_rows]
    if not post_ids:
        return []

    posts_stmt = select(Post.id, Post.header, Post.author_id).where(Post.id.in_(post_ids))
    posts = db1.execute(posts_stmt).all()
    post_by_id = {p.id: p for p in posts}

    author_ids = list({p.author_id for p in posts})
    authors_stmt = select(User.id, User.login).where(User.id.in_(author_ids))
    authors = db1.execute(authors_stmt).all()
    author_login_by_id = {a.id: a.login for a in authors}

    result: list[dict[str, Any]] = []
    for r in comment_rows:
        post = post_by_id.get(r.post_id)
        if not post:
            continue
        result.append(
            {
                "user_login": user.login,
                "post_header": post.header,
                "post_author_login": author_login_by_id.get(post.author_id, "<missing>"),
                "comments_count": int(r.comments_count),
            }
        )

    return result


def build_general_dataset(db1: Session, db2: Session, login: str) -> list[dict[str, Any]]:
    user = get_user_by_login(db1, login)
    if not user:
        return []

    day = func.date(Log.datetime)

    stmt = (
        select(
            day.label("date"),
            func.sum(case((EventType.name == "login", 1), else_=0)).label("login_count"),
            func.sum(case((EventType.name == "logout", 1), else_=0)).label("logout_count"),
            func.sum(
                case(
                    (
                        and_(
                            SpaceType.name == "blog",
                            EventType.name.in_(("create_post", "delete_post")),
                        ),
                        1,
                    ),
                    else_=0,
                )
            ).label("blog_actions_count"),
        )
        .join(EventType, EventType.id == Log.event_type_id)
        .join(SpaceType, SpaceType.id == Log.space_type_id)
        .where(Log.user_id == user.id)
        .group_by(day)
        .order_by(day)
    )

    rows = db2.execute(stmt).all()
    return [
        {
            "date": r.date,
            "login_count": int(r.login_count or 0),
            "logout_count": int(r.logout_count or 0),
            "blog_actions_count": int(r.blog_actions_count or 0),
        }
        for r in rows
    ]
