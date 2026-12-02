"""商品接口对象：接口路径来自 mall-portal 的 PmsPortalProductController.java。"""
from common.http_client import client


class ProductApi:
    def search(self, keyword=None, page_num=1, page_size=5, sort=0):
        return client.get("/product/search", params={
            "keyword": keyword,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        })

    def detail(self, product_id):
        return client.get(f"/product/detail/{product_id}")

    def category_tree_list(self):
        return client.get("/product/categoryTreeList")


product_api = ProductApi()
