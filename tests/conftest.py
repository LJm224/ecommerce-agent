import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy.orm import Session
from server.db import engine_for


@pytest.fixture
def migrated(tmp_path, monkeypatch):
    url = 'sqlite:///' + (tmp_path / 'test.db').as_posix()
    monkeypatch.setenv('DATABASE_URL', url)
    command.upgrade(Config('alembic.ini'), 'head')
    return url


@pytest.fixture
def db(migrated):
    engine = engine_for(migrated)
    with Session(engine) as session:
        yield session
    engine.dispose()
