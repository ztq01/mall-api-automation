"""购物车接口对象：接口路径来自 mall-portal 的 OmsCartItemController.java。"""
from common.http_client import client


class CartApi:
    def add(self, product_id, quantity=1):
        # 源码中 add 接收 @RequestBody OmsCartItem，字段按实际 DTO 调整
        return client.post("/cart/add", json={
            "productId": product_id,
            "quantity": quantity,
        })

    def list(self):
        return client.get("/cart/list")

    def update_quantity(self, cart_item_id, quantity):
        return client.get("/cart/update/quantity", params={
            "id": cart_item_id,
            "quantity": quantity,
        })

    def delete(self, ids):
        return client.post("/cart/delete", params={"ids": ids})

    def clear(self):
        return client.post("/cart/clear")


cart_api = CartApi()
