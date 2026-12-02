"""会员接口测试用例：登录正反向 + 登录后鉴权。"""
import allure
import pytest
import yaml

from api.member_api import member_api
from common.http_client import client
from common.utils import unique_username, unique_phone
from config.settings import get_data_dir


def load_data():
    with open(get_data_dir() / "member.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


DATA = load_data()


@allure.feature("会员")
@allure.story("登录")
@pytest.mark.parametrize("case", DATA["login_cases"], ids=[c["desc"] for c in DATA["login_cases"]])
@pytest.mark.smoke
def test_login(case):
    resp = member_api.login(case["username"], case["password"])
    assert resp.status_code == 200
    body = resp.json()
    assert body.get("code") == case["expect_code"], f"{case['desc']} -> {body.get('message')}"
    if case["expect_code"] == 200:
        assert "token" in body["data"]


@allure.feature("会员")
@allure.story("登录态")
def test_member_info():
    data = client.assert_ok(member_api.info())
    assert data is not None


@allure.feature("会员")
@allure.story("注册")
def test_register():
    username = unique_username()
    resp = member_api.register(username, "123456", unique_phone(), "123456")
    # mall 的注册需真实短信验证码，此处仅验证接口连通与参数校验分支
    assert resp.status_code == 200
    assert resp.json().get("code") is not None
