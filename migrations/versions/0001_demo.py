"""Initial schema; immutable snapshot, independent of application metadata."""
from alembic import op
import sqlalchemy as sa

revision = "0001_demo"
down_revision = None
branch_labels = depends_on = None


def upgrade():
    op.create_table("kb_chunks", sa.Column("source", sa.String(80), primary_key=True),
        sa.Column("version", sa.Integer, nullable=False), sa.Column("product", sa.String(80), nullable=False),
        sa.Column("category", sa.String(80), nullable=False), sa.Column("keywords", sa.Text, nullable=False),
        sa.Column("snippet", sa.Text, nullable=False))
    op.create_table("biz_orders", sa.Column("order_id", sa.String(32), primary_key=True),
        sa.Column("owner", sa.String(80), nullable=False), sa.Column("product", sa.String(80), nullable=False),
        sa.Column("status", sa.String(40), nullable=False), sa.Column("paid_fen", sa.Integer, nullable=False),
        sa.Column("progress", sa.String(120), nullable=False))
    op.create_table("chat_sessions", sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("owner", sa.String(80), nullable=False), sa.Column("pending", sa.String(40), nullable=False))
    op.create_table("chat_messages", sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("chat_id", sa.String(36), sa.ForeignKey("chat_sessions.id"), nullable=False),
        sa.Column("role", sa.String(12), nullable=False), sa.Column("content", sa.Text, nullable=False))
    op.create_index("ix_chat_messages_chat_id", "chat_messages", ["chat_id"])


def downgrade():
    for table in ["chat_messages", "chat_sessions", "biz_orders", "kb_chunks"]:
        op.drop_table(table)
