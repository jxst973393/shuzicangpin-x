# 新版 UI 对照表（design/v2，2026-10-31）

设计稿共 174 张，宽 375px（1px = 2rpx）。功能不变，只重做布局和样式。
状态：✅ 已按新版改完 ｜ ⬜ 待改 ｜ ➕ 新设计里新增的页面或弹层

全局：旧样式变量已改为新版配色；二级导航 page-nav、设置行 setting-cell、订单卡、场次卡、商品卡、帖子卡、文字 Tab 已按新版调整，未逐页重做的页面也会整体接近新风格。

改造顺序：①基础（样式变量、底部导航、顶部栏）→ ②首页 → ③商城 / 藏品详情 / 下单 → ④集市 → ⑤我的 / 订单 / 售后 → ⑥社区 → ⑦设置及其他 → ⑧各类弹层、支付和结果页

## 第二版设计稿 design/figma/v3（2026-11-02，Figma 导出 PNG，375px，1px = 2rpx）

共 35 张：首页-出行、个人中心、藏品集市（9 张）、市场详情（3 张：主页 / 卖同款弹层 / 发布寄售弹层）、成交详情（4 张）、用户信息（6 张）、藏品百科、藏馆、话题专区、动态、发布动态、文脉积分记录、花藏、Nav（底部导航）、Frame（组件汇总）。
有 v3 图的页面以 v3 为准；新样式变量 `$v3-*` 在 uni.scss 末尾。
底部导航按 v3：首页 / 分类（商城页）/ 订单（我的订单，普通页面）/ 我的；社区仍是原生 Tab 页，入口放在首页「花藏社区」卡片（2026-11-02 用户确认）。

## ① 基础 / ② 首页

| 设计稿 | 页面 / 组件 | 状态 |
|---|---|---|
| H17 首页 · 优化版 → v3 首页-出行 | `pages/home/index` | ✅ 按 v3（发售日历竖卡 + 百科 / 藏馆块 + 社区入口） |
| v3 Nav 底部导航 | `components/tab-bar` | ✅ 图标从 Nav.png 1 倍图裁剪放大（偏糊），待换切图 |
| H17 顶部搜索 | `components/nav-search` | ✅ |
| H17 文章条目 | `components/article-item` | ✅ |
| H18 更多活动 | `pages/play/index`（合成活动） | ⬜ |
| H01 公告详情 | `pages/notice/detail` | ⬜ |
| H02 发售日历 | `pages/calendar/index` | ✅ |
| H11 消息、U06 消息通知、X_MESSAGES_CHAT* 私信 | `pages/message/*` | ⬜（私信 ➕，后端无接口） |
| X_SEARCH 搜索 | `pages/search/index` | ⬜ |
| P01 侧边栏 | `components/side-drawer` | ⬜ |
| L01–L03、X_LOGIN_* 登录 | `pages/login/*` | ✅ |

## ③ 商城 / 藏品 / 下单

| 设计稿 | 页面 | 状态 |
|---|---|---|
| M02 商城 | `pages/mall/index` |✅ |
| H10 / M04 数字藏品详情、M10 发售历程、X_MEDIA_VIEW（v3 藏品集市-3） | `pages/collection/detail` | ✅ 按 v3 |
| M03 实物藏品详情、M06 文脉藏品详情 | `pages/goods/detail` | ✅ 价格 / 按钮按 v3 |
| M05 文脉专区、M07 确认文脉兑换、X_POINTS 文脉积分记录（v3 文脉积分记录） | `pages/wenmai/*` | ⬜ 后端无文脉接口，暂不改 |
| M11 品牌专区 | `pages/product/list` | ⬜ |
| M08 确认订单、M09 购物车、X_CART_* | `pages/cart/index`、下单确认 | ✅ |
| X_PAY_*、X_PASSWORD_PAY*、X_SUCCESS_* | 支付密码弹窗、支付结果页 | ⬜（结果页 ➕） |
| M01 分享 | `components/share-poster` | ⬜ |

## ④ 藏品集市

| 设计稿 | 页面 | 状态 |
|---|---|---|
| H15 / H16 集市列表 / 宫格（v3 藏品集市） | `pages/market/index` | ✅ 按 v3 |
| H05 / H06 市场详情（v3 藏品集市-1） | `pages/market/detail` | ✅ 按 v3 藏品集市-1：大图头部、发行数据、流转中心、公告、藏品详情、链上凭证，寄售 / 求购列表为底部弹层 |
| H07 成交记录（v3 成交详情） | `pages/market/deals` | ✅ 按 v3：四统计卡 + 走势区间 + 成交记录 |
| H08 / H09 批量购买、X_BATCH_PARAMS | `components/batch-sheet`、批量订单 | ⬜ |
| H03 卖同款、H04 发布寄售、X_LISTING_*、X_LIST_*（v3 市场详情-1 / -2） | `pages/market/sell`、`components/consign-sheet` | ✅ 按 v3 |
| X_WANTED_* 求购 / 出售 | `components/want-sheet` 等 | ⬜ |
| H12 / H13 藏品百科（v3 藏品百科） | `pages/market/wiki` | ✅ 按 v3（筛选抽屉沿用旧版） |

## ⑤ 我的 / 订单 / 售后

| v3 藏品集市-2 我的藏品详情 | `pages/collection/mine-detail` | ✅ 按 v3 墨绿展台 |

| 设计稿 | 页面 | 状态 |
|---|---|---|
| P02 / P04 我的 → v3 个人中心 | `pages/mine/index` | ✅ 按 v3 |
| U07 我的个人主页、U10 他人主页、X_AUTHOR_*（v3 用户信息-*） | `pages/user/home` | ✅ 按 v3 |
| P06 我的钱包 | `pages/wallet/index` | ⬜ |
| P05 我的订单、X_ORDERS_* | `pages/order/list`、`pages/order/shop` | ✅ |
| P14–P19 订单详情（邮寄 / 寄存）、X_ORDER_* | `pages/order/detail`、`shop-detail` | ⬜ |
| H14 数字藏品订单、P07 批量购买订单、P08 挂售详情 | 订单相关页 | ⬜ |
| P02 售后类型、P11–P13 申请、P22 原因、X_AFTERSALE_* | `pages/aftersale/*` | ⬜（进度页 ➕） |
| P09 / P20 / P21 转赠、X_TRANSFER_* | `pages/transfer/*` | ⬜ |
| P10 更换地址、X_ADDRESS_SELECTED | `pages/address/index` | ⬜ |
| U03 优惠券 | `pages/coupon/index` | ⬜ |
| U05 邀请好友、X_INVITE_RECORDS | `pages/invite/index` | ⬜（邀请记录 ➕） |
| U17 榜单 | `pages/rank/index` | ⬜ |
| X_RACK_* 展台（藏馆，v3 藏馆） | `pages/museum/index` | ✅ 顶部和网格按 v3；展台底座仍为临时图 |
| X_UTIL_* NFC / 托管 / 权益 | `pages/verify`、`pages/ship` 等 | ⬜ |
| X_ACCOUNT_KYC* 实名 | `pages/user/realname` | ⬜ |

## ⑥ 社区

| 设计稿 | 页面 | 状态 |
|---|---|---|
| C03 社区、X_FEED_FOLLOW / HOT（v3 动态） | `pages/community/index`、`components/post-item` | ✅ 按 v3（无底部导航，左上返回首页） |
| C01 / C02 帖子详情、X_COMMENT_*、X_IMAGE_PREVIEW* | `pages/community/detail` | ⬜ |
| C04 话题、X_TOPIC_LATEST（v3 话题专区）、C05 话题选择 | `pages/topic/*`、`components/topic-sheet` | ✅ 话题页按 v3；话题选择弹层待改 |
| C06 发布、X_PUBLISH_*（v3 发布动态） | `pages/community/publish` | ✅ 按 v3 |

## ⑦ 设置

| 设计稿 | 页面 | 状态 |
|---|---|---|
| U13 设置、U02 账号与安全、U04 隐私设置、U09 通用设置、X_UTIL_PROFILE_EDIT | `pages/settings/*`、`pages/user/edit` | ⬜ |
| X_LOGOUT_CONFIRM、X_ACTION_FEEDBACK、X_CONTEXT_INFO | 通用确认 / 提示弹层 | ⬜（各底部弹层已统一白底大圆角 + 黑色按钮） |

## 需要设计方提供

- **切图**：底部导航 4 个图标（选中 / 未选中）、首页「收藏集市」书法标题、各功能图标、头图背景。设计稿 PNG 只有 1 倍图，还带水印，不能直接裁剪使用。
- 有标注的源文件（Figma / 蓝湖 / MasterGo 链接）更好，尺寸和颜色可以直接取值，不用估。
