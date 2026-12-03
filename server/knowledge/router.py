from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from server.contracts.tools import Evidence, Search
from server.db import session
from .service import search_knowledge

router = APIRouter(prefix='/knowledge', tags=['A · 知识'])


@router.post('/search')
def search(args: Search, db: Session = Depends(session)) -> Evidence:
    return search_knowledge(db, args)
