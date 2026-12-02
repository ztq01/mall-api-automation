"""首页接口测试用例：功能正确性 + 参数边界。"""
import allure
import pytest
import yaml

from api.home_api import home_api
from common.http_client import client
from config.settings import get_data_dir


def load_data():
    with open(get_data_dir() / "home.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


DATA = load_data()


@allure.feature("首页")
@allure.story("首页内容")
@pytest.mark.smoke
def test_home_content():
    resp = home_api.content()
    data = client.assert_ok(resp)
    assert data is not None
    assert "subjectList" in data or "recommendProductList" in data


@allure.feature("首页")
@allure.story("推荐商品")
@pytest.mark.parametrize("case", DATA["recommend_pages"],
                         ids=[f"size{c['page_size']}_page{c['page_num']}" for c in DATA["recommend_pages"]])
def test_recommend_product_list(case):
    resp = home_api.recommend_product_list(case["page_size"], case["page_num"])
    data = client.assert_ok(resp)
    assert isinstance(data, list)
    assert len(data) <= case["page_size"]


@allure.feature("首页")
@allure.story("商品分类")
@pytest.mark.parametrize("parent_id", DATA["cate_parent_ids"])
def test_product_cate_list(parent_id):
    resp = home_api.product_cate_list(parent_id)
    assert client.assert_ok(resp) is not None


@allure.feature("首页")
@allure.story("热门与新上商品")
@pytest.mark.parametrize("api_func", [home_api.hot_product_list, home_api.new_product_list])
def test_product_lists(api_func):
    data = client.assert_ok(api_func())
    assert isinstance(data, list)
