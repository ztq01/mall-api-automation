"""订单接口测试用例：确认订单、下单、查询、取消。"""
import allure
import pytest

from api.cart_api import cart_api
from api.order_api import order_api
from api.product_api import product_api
from common.http_client import client

pytestmark = pytest.mark.usefixtures("clean_cart")


@pytest.fixture
def cart_item_id():
    data = client.assert_ok(product_api.search(keyword="", page_size=1))
    product = data["list"][0]
    pid = product["id"]
    # 商品详情返回 skuStockList，确认订单要求购物车项带 productSkuId
    detail = client.assert_ok(product_api.detail(pid))
    sku_id = detail["skuStockList"][0]["id"]
    client.assert_ok(cart_api.add(pid, 1, sku_id))
    items = client.assert_ok(cart_api.list())
    return [i for i in items if i["productId"] == pid][0]["id"]


@allure.feature("订单")
@allure.story("确认订单")
def test_generate_confirm_order(cart_item_id):
    data = client.assert_ok(order_api.generate_confirm_order([cart_item_id]))
    assert data is not None


@allure.feature("订单")
@allure.story("订单列表")
def test_order_list():
    data = client.assert_ok(order_api.list(status=0))
    # mall 的空结果分页只返回 total/totalPage，无 list 字段
    assert isinstance(data.get("total"), int)
