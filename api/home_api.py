"""首页接口对象：接口路径来自 mall-portal 的 HomeController.java。"""
from common.http_client import client


class HomeApi:
    def content(self):
        return client.get("/home/content")

    def recommend_product_list(self, page_size=4, page_num=1):
        return client.get("/home/recommendProductList",
                          params={"pageSize": page_size, "pageNum": page_num})

    def product_cate_list(self, parent_id=0):
        return client.get(f"/home/productCateList/{parent_id}")

    def hot_product_list(self):
        return client.get("/home/hotProductList")

    def new_product_list(self):
        return client.get("/home/newProductList")


home_api = HomeApi()
