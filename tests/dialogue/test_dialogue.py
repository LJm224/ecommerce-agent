import asyncio
import time
import pytest
from pydantic import ValidationError
from server.contracts.tools import Logistics, OrderKey
from server.dialogue.registry import ToolRegistry
from server.dialogue.service import reply


def fake_tools(handler, timeout=1):
    tools = ToolRegistry(timeout)
    tools.register('query_logistics', OrderKey, Logistics, handler)
    return tools


def test_follow_up_uses_fake_only():
    calls = []
    def lookup(actor, key):
        calls.append((actor, key.order_id))
        return Logistics(order_id=key.order_id, progress='测试位置')
    tools = fake_tools(lookup)
    _, pending = asyncio.run(reply('查物流', '', 'test-user', tools))
    assert not calls and pending == 'query_logistics'
    text, pending = asyncio.run(reply('DEMO-1001', pending, 'test-user', tools))
    assert '测试位置' in text and not pending and calls == [('test-user', 'DEMO-1001')]


def test_denies_extra_args_and_unknown_tools():
    tools = fake_tools(lambda *_: pytest.fail('invalid tool invocation'))
    with pytest.raises(ValidationError):
        asyncio.run(tools.call('query_logistics', 'buyer', {'order_id':'DEMO-1001','owner':'other'}))
    with pytest.raises(KeyError):
        asyncio.run(tools.call('create_after_sales_request', 'buyer', {}))


def test_timeout_does_not_report_success():
    tools = fake_tools(lambda *_: time.sleep(.05), timeout=.001)
    text, _ = asyncio.run(reply('查物流 DEMO-1001', '', 'buyer', tools))
    assert '超时' in text


def test_tool_failure_is_not_business_rejection():
    def unavailable(*_):
        raise ConnectionError('simulated')
    text, _ = asyncio.run(reply('查物流 DEMO-1001', '', 'buyer', fake_tools(unavailable)))
    assert '工具暂不可用' in text
