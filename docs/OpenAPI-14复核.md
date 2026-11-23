# OpenAPI-14 接口复核

对比第 11 版完整包及第 12、13 版增量。第 14 版共 162 条路径，之前出现过的路径全部保留。新增 GET /api/user/selectAuthInfo。POST /api/user/address/add 的请求模型移除了 id 和 isDefault，修改地址的模型保留这两项。登录、短信和滑块的路径与请求结构相对上一版没有变化。

## 当前外网测试环境的匿名只读结果

| 接口 | HTTP | 业务结果 |
|---|---|---|
| /api/carousel/list、/api/announcement/page、/api/market/collectionCategory、/api/product/category/list | 200 | 200，成功 |
| /api/market/collectionByCategoryId | 200 | 401，请先登录；分类 14 带空 keyword 和省略 keyword 均如此 |
| /api/post/list、/api/saleCalendar/month | 200 | 401，请先登录 |
| /api/activity/list、/api/home/museums | 404 | 当前地址无对应路由，两者也未列入这次导出 |

实名详情、地址写入及已登录用户看到的市场和帖子数据，需要用手机联调。实名接口未给出响应字段模型，页面仅读取能识别的姓名与证件号，并脱敏显示。
