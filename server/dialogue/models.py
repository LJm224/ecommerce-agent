from sqlalchemy import Column, ForeignKey, Integer, MetaData, String, Table, Text

metadata = MetaData()
chats = Table("chat_sessions", metadata,
    Column("id", String(36), primary_key=True), Column("owner", String(80), nullable=False),
    Column("pending", String(40), nullable=False))
messages = Table("chat_messages", metadata,
    Column("id", Integer, primary_key=True),
    Column("chat_id", ForeignKey("chat_sessions.id"), nullable=False, index=True),
    Column("role", String(12), nullable=False), Column("content", Text, nullable=False))
