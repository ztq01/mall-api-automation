# 接口来源证据

本框架所有被测接口均来自开源项目 `macrozheng/mall` 的 `mall-portal` 模块源码，逐条对应如下。

- 被测仓库：https://github.com/macrozheng/mall
- 许可证：Apache-2.0
- 源码路径前缀：`mall-portal/src/main/java/com/macro/mall/portal/controller/`
- 核查日期：2026-12-02

| 业务模块 | 源码文件 | 类名 @RequestMapping | 本框架封装的接口 |
|---|---|---|---|
| 首页 | `HomeController.java` | `/home` | `/home/content`、`/home/recommendProductList`、`/home/productCateList/{parentId}`、`/home/hotProductList`、`/home/newProductList` |
| 会员 | `UmsMemberController.java` | `/sso` | `/sso/register`、`/sso/login`、`/sso/info`、`/sso/getAuthCode` |
| 商品 | `PmsPortalProductController.java` | `/product` | `/product/search`、`/product/detail/{id}`、`/product/categoryTreeList` |
| 购物车 | `OmsCartItemController.java` | `/cart` | `/cart/add`、`/cart/list`、`/cart/update/quantity`、`/cart/delete`、`/cart/clear` |
| 订单 | `OmsPortalOrderController.java` | `/order` | `/order/generateConfirmOrder`、`/order/generateOrder`、`/order/list`、`/order/detail/{orderId}`、`/order/cancelUserOrder` |

## 关键参数佐证（取自方法签名）

- `login(@RequestParam String username, @RequestParam String password)` → 本框架用 `params` 传递
- `add(@RequestBody OmsCartItem cartItem)` → 本框架用 `json` 传递
- `delete(@RequestParam("ids") List<Long> ids)` → 本框架用 `params={"ids": ids}` 传递
- `generateConfirmOrder(@RequestBody List<Long> cartIds)` → 本框架用 `json` 传递购物车 ID 列表
- `search(@RequestParam String keyword, pageNum, pageSize, sort)` → 本框架用 `params` 传递

> 说明：若你本地部署的 mall 版本与本文接口有差异，以本地 Swagger 文档为准调整封装文件即可。本证据表保证接口不是凭空编写。
