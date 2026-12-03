import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from server.aftersales.models import orders
from server.db import demo_actor
from server.main import create_app
from server.seed import seed


@pytest.fixture
def client(db, migrated):
    seed(db)
    seed(db)
    assert db.scalar(select(func.count()).select_from(orders)) == 2
    with TestClient(create_app(migrated)) as client:
        yield client


def test_api_contracts(client):
    base = '/api/v1'
    assert client.get('/health').json()['status'] == 'ok'
    assert client.post(base+'/knowledge/search', json={'query':' '}).status_code == 422
    assert client.get(base+'/orders/DEMO-2002').status_code == 404
    assert client.get(base+'/orders/DEMO-1001').json()['paid_fen'] == 3990
    assert client.get(base+'/orders/nope').status_code == 422
    assert client.get('/openapi.json').status_code == 200


def test_two_turn_history_and_isolation(client):
    chat = client.post('/api/v1/sessions')
    assert chat.status_code == 201
    url = '/api/v1/sessions/'+chat.json()['id']+'/messages'
    def send(text):
        res = client.post(url, json={'text':text})
        assert res.status_code == 200
        return res.json()['content']
    assert '补充订单号' in send('查物流')
    assert '分拨中心' in send('DEMO-1001')
    assert 'POL-SHIP-01' in send('包邮吗')
    assert '未审核' in send('我要退款')
    assert len(client.get(url).json()) == 8
    client.app.dependency_overrides[demo_actor] = lambda: 'buyer-other'
    assert client.get(url).status_code == 404
    assert client.post(url, json={'text':'包邮吗'}).status_code == 404
