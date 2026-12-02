"""订单接口对象：接口路径来自 mall-portal 的 OmsPortalOrderController.java。"""
from common.http_client import client


class OrderApi:
    def generate_confirm_order(self, cart_ids):
        return client.post("/order/generateConfirmOrder", json=cart_ids)

    def generate_order(self, order_param):
        return client.post("/order/generateOrder", json=order_param)

    def pay_success(self, order_id, pay_type=1):
        return client.post("/order/paySuccess", params={
            "orderId": order_id,
            "payType": pay_type,
        })

    def list(self, status=0, page_num=1, page_size=5):
        return client.get("/order/list", params={
            "status": status,
            "pageNum": page_num,
            "pageSize": page_size,
        })

    def detail(self, order_id):
        return client.get(f"/order/detail/{order_id}")

    def cancel_user_order(self, order_id):
        return client.post("/order/cancelUserOrder", params={"orderId": order_id})


order_api = OrderApi()
