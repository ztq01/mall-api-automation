"""购物车接口测试用例：加购、数量修改、删除、清空。"""
import allure
import pytest

from api.cart_api import cart_api
from api.product_api import product_api
from common.http_client import client

pytestmark = pytest.mark.usefixtures("clean_cart")


def first_product_id():
    data = client.assert_ok(product_api.search(keyword="", page_size=1))
    return data["list"][0]["id"]


@allure.feature("购物车")
@allure.story("加购与查看")
@pytest.mark.smoke
def test_add_and_list():
    pid = first_product_id()
    client.assert_ok(cart_api.add(pid, 1))
    items = client.assert_ok(cart_api.list())
    assert any(item["productId"] == pid for item in items)


@allure.feature("购物车")
@allure.story("修改数量")
def test_update_quantity():
    pid = first_product_id()
    client.assert_ok(cart_api.add(pid, 1))
    items = client.assert_ok(cart_api.list())
    item_id = [i for i in items if i["productId"] == pid][0]["id"]
    client.assert_ok(cart_api.update_quantity(item_id, 3))
    items = client.assert_ok(cart_api.list())
    assert [i for i in items if i["id"] == item_id][0]["quantity"] == 3


@allure.feature("购物车")
@allure.story("删除与清空")
def test_delete_and_clear():
    pid = first_product_id()
    client.assert_ok(cart_api.add(pid, 1))
    items = client.assert_ok(cart_api.list())
    ids = [i["id"] for i in items]
    client.assert_ok(cart_api.delete(ids))
    assert client.assert_ok(cart_api.list()) == []
