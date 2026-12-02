"""商品接口测试用例：搜索数据驱动 + 详情。"""
import allure
import pytest
import yaml

from api.product_api import product_api
from common.http_client import client
from config.settings import get_data_dir


def load_data():
    with open(get_data_dir() / "product.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


DATA = load_data()


@allure.feature("商品")
@allure.story("搜索")
@pytest.mark.parametrize("case", DATA["search_cases"], ids=[c["desc"] for c in DATA["search_cases"]])
@pytest.mark.smoke
def test_search(case):
    resp = product_api.search(keyword=case["keyword"])
    data = client.assert_ok(resp)
    assert isinstance(data["list"], list)


@allure.feature("商品")
@allure.story("分类树")
def test_category_tree():
    assert client.assert_ok(product_api.category_tree_list()) is not None


@allure.feature("商品")
@allure.story("商品详情")
def test_detail():
    search_data = client.assert_ok(product_api.search(keyword="", page_size=1))
    product_id = search_data["list"][0]["id"]
    detail = client.assert_ok(product_api.detail(product_id))
    assert detail is not None
