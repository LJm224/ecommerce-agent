import pytest
from server.aftersales.models import orders
from server.aftersales.service import query_order, query_logistics
from server.contracts.tools import NotFound, OrderKey


@pytest.mark.parametrize('lookup', [query_order, query_logistics])
def test_owner_only(db, lookup):
    db.execute(orders.insert().values(order_id='DEMO-9999', owner='buyer', product='杯', status='出库',
                                      paid_fen=965, progress='运输中'))
    key = OrderKey(order_id='DEMO-9999')
    assert lookup(db, 'buyer', key).order_id == key.order_id
    with pytest.raises(NotFound):
        lookup(db, 'other', key)
