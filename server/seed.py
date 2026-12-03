"""Insert missing synthetic fixtures only. Never reset existing work."""
from sqlalchemy import select
from sqlalchemy.orm import Session
from server.db import database_url, engine_for
from server.knowledge.models import chunks
from server.aftersales.models import orders


def seed(db: Session):
    rows = [(chunks, dict(source="POL-SHIP-01", version=1, product="MUG", category="配送",
                         keywords="发货 配送 包邮 运费", snippet="本模拟店铺的陶瓷杯免基础配送费。")),
            (orders, dict(order_id="DEMO-1001", owner="buyer-demo", product="陶瓷杯", status="已发货",
                          paid_fen=3990, progress="模拟包裹已到达分拨中心")),
            (orders, dict(order_id="DEMO-2002", owner="buyer-other", product="帆布袋", status="已签收",
                          paid_fen=2500, progress="模拟包裹已签收"))]
    for table, row in rows:
        key = next(iter(table.primary_key))
        if db.scalar(select(key).where(key == row[key.name])) is None:
            db.execute(table.insert().values(**row))
    db.commit()


if __name__ == "__main__":
    with Session(engine_for(database_url())) as db:
        seed(db)
