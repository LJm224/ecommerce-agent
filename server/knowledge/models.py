from sqlalchemy import Column, Integer, MetaData, String, Table, Text

metadata = MetaData()
chunks = Table("kb_chunks", metadata,
    Column("source", String(80), primary_key=True), Column("version", Integer, nullable=False),
    Column("product", String(80), nullable=False), Column("category", String(80), nullable=False),
    Column("keywords", Text, nullable=False), Column("snippet", Text, nullable=False))
