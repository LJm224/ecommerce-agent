from sqlalchemy import select
from sqlalchemy.orm import Session
from server.contracts.tools import Logistics, NotFound, OrderInfo, OrderKey
from .models import orders


def _owned(db: Session, actor: str, key: OrderKey):
    row = db.execute(select(orders).where(orders.c.owner == actor,
                                          orders.c.order_id == key.order_id)).mappings().first()
    if row is None:
        raise NotFound()
    return row


def query_order(db: Session, actor: str, key: OrderKey) -> OrderInfo:
    row = _owned(db, actor, key)
    return OrderInfo(**{k: row[k] for k in OrderInfo.model_fields})


def query_logistics(db: Session, actor: str, key: OrderKey) -> Logistics:
    row = _owned(db, actor, key)
    return Logistics(order_id=row['order_id'], progress=row['progress'])
