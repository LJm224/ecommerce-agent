"""Whitelist of read tools. A timeout stops waiting, not the worker thread."""
import asyncio
from collections.abc import Callable
from pydantic import BaseModel


class ToolRegistry:
    def __init__(self, timeout: float = 2.0):
        self.timeout = timeout
        self._tools = {}

    def register(self, name: str, args_model: type[BaseModel], result_model: type[BaseModel], handler: Callable):
        if name in self._tools:
            raise ValueError(f"duplicate tool: {name}")
        self._tools[name] = (args_model, result_model, handler)

    async def call(self, name, actor, payload):
        args_type, result_type, handler = self._tools[name]
        args = args_type.model_validate(payload)
        result = await asyncio.wait_for(asyncio.to_thread(handler, actor, args), self.timeout)
        return result_type.model_validate(result)
