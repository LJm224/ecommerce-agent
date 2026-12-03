from uuid import uuid4
from typing import Literal
from fastapi import APIRouter, Depends, Request
from sqlalchemy import select
from sqlalchemy.orm import Session
from server.contracts.tools import NotFound, Payload, Text
from server.db import demo_actor, session
from .models import chats, messages
from .service import reply

router = APIRouter(prefix='/sessions', tags=['B · 对话'])


class Chat(Payload):
    id: str


class Send(Payload):
    text: Text


class Message(Payload):
    role: Literal['user', 'assistant']
    content: str


@router.post('', status_code=201)
def create(db: Session = Depends(session), actor: str = Depends(demo_actor)) -> Chat:
    chat_id = str(uuid4())
    db.execute(chats.insert().values(id=chat_id, owner=actor, pending=''))
    db.commit()
    return Chat(id=chat_id)


def owned(db, chat_id, actor):
    row = db.execute(select(chats).where(chats.c.id == chat_id, chats.c.owner == actor)).mappings().first()
    if row is None:
        raise NotFound()
    return row


@router.get('/{chat_id}/messages')
def history(chat_id: str, db: Session = Depends(session), actor: str = Depends(demo_actor)) -> list[Message]:
    owned(db, chat_id, actor)
    rows = db.execute(select(messages.c.role, messages.c.content).where(
        messages.c.chat_id == chat_id).order_by(messages.c.id)).mappings()
    return [Message(**r) for r in rows]


@router.post('/{chat_id}/messages')
async def send(chat_id: str, body: Send, request: Request, db: Session = Depends(session),
               actor: str = Depends(demo_actor)) -> Message:
    chat = owned(db, chat_id, actor)
    answer, pending = await reply(body.text, chat['pending'], actor, request.app.state.tools)
    db.execute(messages.insert(), [dict(chat_id=chat_id, role=r, content=c)
                                   for r, c in [('user', body.text), ('assistant', answer)]])
    db.execute(chats.update().where(chats.c.id == chat_id).values(pending=pending))
    db.commit()
    return Message(role='assistant', content=answer)
