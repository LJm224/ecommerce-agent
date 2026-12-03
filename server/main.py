from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from .aftersales import service as biz
from .aftersales.router import router as orders
from .contracts.tools import Evidence, Logistics, NotFound, OrderInfo, OrderKey, Search
from .db import database_url, engine_for
from .dialogue.registry import ToolRegistry
from .dialogue.router import router as dialogue
from .knowledge.router import router as knowledge
from .knowledge.service import search_knowledge


def create_app(url: str | None = None) -> FastAPI:
    engine = engine_for(url or database_url())

    @asynccontextmanager
    async def lifespan(app):
        yield
        engine.dispose()

    app = FastAPI(title='电商客服与售后智能体 · 本地开发', version='0.1.0', lifespan=lifespan)
    app.state.engine = engine
    tools = ToolRegistry()

    def bind(fn):
        def run(actor, args):
            with Session(engine) as db:
                return fn(db, actor, args)
        return run

    tools.register('search_knowledge', Search, Evidence, bind(lambda db, _, args: search_knowledge(db, args)))
    tools.register('query_order', OrderKey, OrderInfo, bind(biz.query_order))
    tools.register('query_logistics', OrderKey, Logistics, bind(biz.query_logistics))
    app.state.tools = tools
    for router in (knowledge, dialogue, orders):
        app.include_router(router, prefix='/api/v1')

    @app.get('/health')
    def health():
        return {'status': 'ok', 'mode': 'demo'}

    @app.exception_handler(NotFound)
    async def not_found(request, exc):
        return JSONResponse(status_code=404, content={'detail': '未找到可访问的记录'})

    return app


app = create_app()
