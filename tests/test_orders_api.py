import pytest

from pywmapi.auth.api import signin
from pywmapi.common import *
from pywmapi.orders import *
from tests.test_auth_api import get_test_signin_dict


def test_get_orders():
    result1 = get_orders("mirage_prime_systems")
    assert isinstance(result1, list)
    assert len(result1) > 0
    result2 = get_orders("heavy_trauma")
    assert isinstance(result2, list)
    assert len(result2) > 0


def test_get_orders_flow_fields():
    orders = get_orders("flow")
    assert isinstance(orders, list)
    assert len(orders) > 0

    for order in orders[:10]:
        assert order.user is not None
        assert order.user.status is not None
        assert order.user.status.name in ("ingame", "online", "offline")
        assert order.order_type is not None
        assert order.order_type.name in ("sell", "buy")
        assert isinstance(order.user.ingame_name, str)
        assert order.user.ingame_name != ""
        assert order.user.ingameName == order.user.ingame_name
        assert order.user.lastSeen == order.user.last_seen
        assert isinstance(order.platinum, int)

    assert any(o.mod_rank is not None for o in orders)


@pytest.mark.skip("No third-party support for sign-in in API")
def test_get_current_orders():
    d = get_test_signin_dict()
    sess = signin(**d)
    get_current_orders(sess)


@pytest.mark.skip("No third-party support for sign-in in API")
def test_add_delete_order():
    d = get_test_signin_dict()
    sess = signin(**d)
    # "Flame Gland" item id
    new_item = OrderNewItem(
        item_id="5be5f5a23ffcc7038857f119",
        order_type=OrderType.sell,
        platinum=1000,
        quantity=1,
        rank=0,
        visible=False,
        subtype=None,
    )
    new_order = add_order(sess, new_item)
    delete_order(sess, new_order.id)
