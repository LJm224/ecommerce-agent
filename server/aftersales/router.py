from typing import Annotated
from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session
from server.contracts.tools import ORDER_PATTERN, Logistics, OrderInfo, OrderKey
from server.db import demo_actor, session
from .service import query_logistics, query_order

router = APIRouter(prefix='/orders', tags=['C · 业务'])
OrderId = Annotated[str, Path(pattern=ORDER_PATTERN)]


@router.get('/{order_id}')
def order(order_id: OrderId, db: Session = Depends(session), actor: str = Depends(demo_actor)) -> OrderInfo:
    return query_order(db, actor, OrderKey(order_id=order_id))


@router.get('/{order_id}/logistics')
def logistics(order_id: OrderId, db: Session = Depends(session), actor: str = Depends(demo_actor)) -> Logistics:
    return query_logistics(db, actor, OrderKey(order_id=order_id))
