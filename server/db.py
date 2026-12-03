import os
from collections.abc import Iterator

from fastapi import Request
from sqlalchemy import create_engine
from sqlalchemy.orm import Session


def database_url() -> str:
    return os.getenv("DATABASE_URL", "sqlite:///./demo.db")


def engine_for(url: str):
    options = {"check_same_thread": False} if url.startswith("sqlite") else {}
    return create_engine(url, connect_args=options, pool_pre_ping=True)


def session(request: Request) -> Iterator[Session]:
    with Session(request.app.state.engine) as db:
        yield db


def demo_actor() -> str:
    # Single local demo user; replace with verified auth before multi-user use.
    return "buyer-demo"
