"""统一 HTTP 请求封装：base_url、token 注入、日志、状态码断言。"""
import logging

import requests

from config import settings

logger = logging.getLogger(__name__)


class ApiClient:
    def __init__(self):
        self.session = requests.Session()
        self.base_url = settings.get_base_url()
        self.timeout = settings.get_timeout()
        self.token = None

    def set_token(self, token: str):
        """设置登录后返回的 token，后续请求自动带上 Authorization 头。"""
        self.token = token
        self.session.headers.update({"Authorization": token})

    def request(self, method: str, path: str, **kwargs):
        url = self.base_url + path
        kwargs.setdefault("timeout", self.timeout)
        logger.info("REQUEST %s %s | params=%s json=%s", method, url,
                    kwargs.get("params"), kwargs.get("json"))
        resp = self.session.request(method, url, **kwargs)
        logger.info("RESPONSE %s %s | status=%s", method, path, resp.status_code)
        return resp

    def get(self, path: str, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs):
        return self.request("POST", path, **kwargs)

    def assert_ok(self, resp, expected_code=None):
        """断言 HTTP 层与业务层返回码。mall 的业务码在响应体 code 字段。"""
        code = expected_code if expected_code is not None else settings.get_success_code()
        assert resp.status_code == 200, f"HTTP 状态码异常: {resp.status_code}"
        body = resp.json()
        assert body.get("code") == code, f"业务码异常: {body.get('code')} / {body.get('message')}"
        return body.get("data")


client = ApiClient()
