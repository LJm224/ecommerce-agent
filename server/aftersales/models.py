from sqlalchemy import Column, Integer, MetaData, String, Table

metadata = MetaData()
orders = Table("biz_orders", metadata,
    Column("order_id", String(32), primary_key=True), Column("owner", String(80), nullable=False),
    Column("product", String(80), nullable=False), Column("status", String(40), nullable=False),
    Column("paid_fen", Integer, nullable=False), Column("progress", String(120), nullable=False))
