import warnings

from pywmapi.common import *
from pywmapi.items import *


def test_list_items():
    list_items()


def test_get_item():
    get_item("mirage_prime_systems")
    get_item("heavy_trauma")


def test_get_item_flow_returns_target_and_set_list():
    item = get_item("flow")
    assert isinstance(item, tuple)
    assert len(item) == 2

    target_item, items_in_set = item

    assert target_item.slug == "flow"
    assert target_item.en is not None
    assert target_item.en.item_name == "Flow"

    assert isinstance(items_in_set, list)
    assert len(items_in_set) >= 1
    assert any(i.slug == "flow" for i in items_in_set)
    assert all(i.en is not None and i.en.item_name for i in items_in_set)


def test_get_item_tuple_indexing_compat():
    item = get_item("flow")
    assert item[0].en.item_name == "Flow"
    assert isinstance(item[1], list)


def test_items_get_orders_emits_no_warning():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        orders = get_orders("flow")
    assert caught == []
    assert isinstance(orders, list)
    assert len(orders) > 0
