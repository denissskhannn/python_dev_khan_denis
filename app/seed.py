# app/seed.py
from __future__ import annotations

from datetime import datetime

from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.db import BaseDB1, BaseDB2, engine_db1, engine_db2, SessionLocalDB1, SessionLocalDB2
from app.models_db1 import User, Blog, Post
from app.models_db2 import SpaceType, EventType, Log


def recreate_schema() -> None:
    BaseDB1.metadata.drop_all(bind=engine_db1)
    BaseDB2.metadata.drop_all(bind=engine_db2)

    BaseDB1.metadata.create_all(bind=engine_db1)
    BaseDB2.metadata.create_all(bind=engine_db2)


def seed_db1(db: Session) -> None:
    users = [
        User(id=1, login="alice", email="alice@example.com"),
        User(id=2, login="bob", email="bob@example.com"),
        User(id=3, login="denis", email="denis@example.com"),
    ]
    db.add_all(users)

    blogs = [
        Blog(id=1, owner_id=1, name="Alice Blog", description="Alice writes about art."),
        Blog(id=2, owner_id=2, name="Bob Blog", description="Bob writes about food."),
    ]
    db.add_all(blogs)

    posts = [
        Post(id=1, header="How do I draw everyday", text="Discipline!!!", author_id=1, blog_id=1),
        Post(id=2, header="How did I eat 5 kg of chicken", text="Lots of oil", author_id=2, blog_id=2),
    ]
    db.add_all(posts)

    db.commit()


def seed_db2(db: Session) -> None:
    space_types = [
        SpaceType(id=1, name="global"),
        SpaceType(id=2, name="blog"),
        SpaceType(id=3, name="post"),
    ]
    event_types = [
        EventType(id=1, name="login"),
        EventType(id=2, name="comment"),
        EventType(id=3, name="create_post"),
        EventType(id=4, name="delete_post"),
        EventType(id=5, name="logout"),
    ]
    db.add_all(space_types + event_types)
    db.commit()

    logs = [
        Log(id=1, datetime=datetime(2026, 3, 10, 9, 0), user_id=3, space_type_id=1, event_type_id=1, post_id=None),
        Log(id=2, datetime=datetime(2026, 3, 10, 9, 10), user_id=3, space_type_id=3, event_type_id=2, post_id=1),
        Log(id=3, datetime=datetime(2026, 3, 10, 9, 12), user_id=3, space_type_id=3, event_type_id=2, post_id=1),
        Log(id=4, datetime=datetime(2026, 3, 10, 9, 20), user_id=3, space_type_id=1, event_type_id=5, post_id=None),

        Log(id=5, datetime=datetime(2026, 3, 11, 10, 0), user_id=3, space_type_id=1, event_type_id=1, post_id=None),
        Log(id=6, datetime=datetime(2026, 3, 11, 10, 5), user_id=3, space_type_id=2, event_type_id=3, post_id=None),
        Log(id=7, datetime=datetime(2026, 3, 11, 10, 30), user_id=3, space_type_id=1, event_type_id=5, post_id=None),
    ]
    db.add_all(logs)
    db.commit()


def main() -> None:
    recreate_schema()

    db1 = SessionLocalDB1()
    db2 = SessionLocalDB2()
    try:
        seed_db1(db1)
        seed_db2(db2)
    finally:
        db1.close()
        db2.close()


if __name__ == "__main__":
    main()
