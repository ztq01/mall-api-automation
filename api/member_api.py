"""会员接口对象：接口路径来自 mall-portal 的 UmsMemberController.java。"""
from common.http_client import client


class MemberApi:
    def register(self, username, password, telephone, auth_code):
        return client.post("/sso/register", params={
            "username": username,
            "password": password,
            "telephone": telephone,
            "authCode": auth_code,
        })

    def login(self, username, password):
        return client.post("/sso/login", params={
            "username": username,
            "password": password,
        })

    def info(self):
        return client.get("/sso/info")

    def get_auth_code(self, telephone):
        return client.get("/sso/getAuthCode", params={"telephone": telephone})


member_api = MemberApi()
