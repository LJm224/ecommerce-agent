import logging
import re

logger = logging.getLogger(__name__)
from server.contracts.tools import NotFound
from .registry import ToolRegistry


async def reply(text: str, pending: str, actor: str, tools: ToolRegistry) -> tuple[str, str]:
    """One read at most per turn. Deterministic adapter for developing without a model key."""
    if '人工' in text:
        return '人工工单模块尚未接通，未创建工单。', ''
    if any(w in text for w in ('退款', '售后', '退货')):
        return '当前仅支持只读演示，未审核、计算退款或提交申请。', ''
    match = re.search(r'(?<![A-Z0-9])DEMO-[0-9]{4}(?![A-Z0-9])', text.upper())
    intent = ('query_logistics' if '物流' in text or '到哪' in text else
              'query_order' if '订单' in text else pending if match or text.isdigit() else '')
    if match and not intent:
        intent = 'query_order'
    if intent and not match:
        return '请补充订单号，例如 DEMO-1001。', intent
    try:
        if intent:
            result = await tools.call(intent, actor, {'order_id': match.group()})
            if intent == 'query_logistics':
                return f'{result.order_id}：{result.progress}。', ''
            return f'{result.order_id}：{result.product}，状态为{result.status}。', ''
        result = await tools.call('search_knowledge', actor, {'query': text})
        if result.hits:
            h = result.hits[0]
            return f'{h.snippet}【{h.source} · v{h.version}】', ''
        return '没有检索到支持该答复的资料，暂时无法确认。', ''
    except NotFound:
        return '未找到可访问的订单，请核对订单号。', intent
    except TimeoutError:
        return '查询超时，本轮未完成。请稍后重试。', intent
    except Exception:
        logger.exception('Read tool failed')
        return '工具暂不可用，本轮查询失败，未提交任何申请。', intent
