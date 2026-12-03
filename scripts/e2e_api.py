"""Isolated, ephemeral SQLite server for the Playwright suite only."""
import os
import uvicorn
from alembic import command
from alembic.config import Config
from sqlalchemy.orm import Session
from server.db import engine_for
from server.seed import seed


def main():
    url = 'sqlite:///file:deskline_e2e?mode=memory&cache=shared&uri=true'
    os.environ['DATABASE_URL'] = url
    engine = engine_for(url)
    # Keep one connection alive until the test server stops.
    with engine.connect():
        command.upgrade(Config('alembic.ini'), 'head')
        with Session(engine) as db:
            seed(db)
        uvicorn.run('server.main:app', host='127.0.0.1', port=18431)


if __name__ == '__main__':
    main()
