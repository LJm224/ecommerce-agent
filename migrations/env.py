from alembic import context
from server.db import database_url, engine_for
from server.knowledge.models import metadata as kb
from server.dialogue.models import metadata as chat
from server.aftersales.models import metadata as biz

metadata = [kb, chat, biz]
if context.is_offline_mode():
    context.configure(url=database_url(), target_metadata=metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()
else:
    with engine_for(database_url()).begin() as connection:
        context.configure(connection=connection, target_metadata=metadata)
        context.run_migrations()
