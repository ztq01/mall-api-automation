"""全局 fixture：登录并注入 token，购物车用例前置清理。"""
import pytest

from api.member_api import member_api
from common.http_client import client
from config.settings import get_account
import allure


@pytest.fixture(scope="session", autouse=True)
def login_session():
    """会话级登录：所有用例复用同一 token，避免重复登录。"""
    account = get_account()
    resp = member_api.login(account["username"], account["password"])
    assert resp.status_code == 200, "登录接口不可达，请检查 base_url 与服务是否启动"
    body = resp.json()
    assert body.get("code") == 200, f"登录失败: {body.get('message')}，请检查测试账号"
    data = body["data"]
    # tokenHead 自带尾随空格（"Bearer "），先 strip 再拼接，避免双空格导致 401
    client.set_token(data["tokenHead"].strip() + " " + data["token"])
    yield
    # 会话结束可在此做清理


@pytest.fixture
def clean_cart():
    """购物车用例前置：清空当前测试账号购物车，避免历史数据干扰。"""
    from api.cart_api import cart_api
    cart_api.clear()
    yield
    cart_api.clear()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """把每条用例结果挂到 Allure 报告。"""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        allure.dynamic.severity("normal")
