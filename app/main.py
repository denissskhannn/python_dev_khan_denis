from __future__ import annotations

from fastapi import FastAPI, Depends, Query, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db1, get_db2
from app.schemas import CommentRow, GeneralRow
from app.services import build_comments_dataset, build_general_dataset


app = FastAPI()


@app.get("/api/comments", response_model=list[CommentRow])
def api_comments(
    login: str = Query(...),
    db1: Session = Depends(get_db1),
    db2: Session = Depends(get_db2),
):
    data = build_comments_dataset(db1, db2, login)
    return data


@app.get("/api/general", response_model=list[GeneralRow])
def api_general(
    login: str = Query(...),
    db1: Session = Depends(get_db1),
    db2: Session = Depends(get_db2),
):
    data = build_general_dataset(db1, db2, login)
    return data
