# 交接笔记

> 项目：`/Users/callen/projects/shuzicangpin-x`（uni-app x，uvue + UTS），GitHub 私有仓库 jxst973393/shuzicangpin-x。
> 只做前端，后端测试地址 `http://10.239.158.40:8099`（`config/env.uts` 的 DEV_URL，旧地址 TEST_URL 保留作备用）。
> 更早的分阶段记录见 `docs/进度.md`；接口缺口见 `docs/缺失接口清单.md`；待测事项见 `docs/待联调清单.md`。

---

## 2026-10-12 ～ 10-23

### 1. 已完成

**全面切真实接口**
- `config/env.uts`：`DEMO_FILL = false`，所有 `MOCK_*` 都是 false。缺接口的页面会提示「接口不存在：路径」，并记入 `getMissingApis()`。
- `utils/request.uts`：
  - 15 秒超时；回调里出异常时一定 reject，避免页面一直转圈。
  - 新增 `postText`，兼容后端直接返回纯文本（实物下单返回的就是裸订单号）。
- 接口检测页 `pages/settings/api-check.uvue`，检测项在 `utils/api-catalog.uts`：每个接口最多等 20 秒，超时算失败，避免整页卡住。

**首页、商城、社区**
- `pages/home/index.uvue`、`api/home.uts`：各模块分开加载，单个接口失败不会让首页空白。
  - 轮播数据单独存放，数据到齐后再创建，下拉刷新时延迟 50ms 重建，原因见第 5 节。
  - 文章流加了分类 Tab，接 `/api/article/category/list`。
- `pages/mall/index.uvue`、`api/mall.uts`：
  - 同样分模块加载。
  - 「花藏精选」从 swiper 改成横向 scroll-view 卡片。
  - 「原创艺术」入口改为跳到新页面 `pages/product/list.uvue`（实物商品列表，有分类和搜索）。
- `api/community.uts`：
  - 关注 Tab：后端没有 `follow-list`，前端用「我的关注」名单 + 帖子列表筛选拼出结果。
  - 帖子的关注状态改用「我的关注」名单缓存判断。
  - 分页参数统一为 `current` / `size`。

**我的、藏品**
- `pages/mine/index.uvue`：「藏品展示」改成卡片样式（浅灰底、白色内框、名称、持有数量）。
- `api/user.uts`：「我的藏品」按后端实际字段读取（`collectionName` / `collectionCount` / `collectionCoverUrl`）。
- `pages/collection/mine-detail.uvue`、`pages/collection/detail.uvue`：藏品故事、藏品详情是图片地址时显示成图片（`utils/json.uts` 的 `descImages`）。
- 客服：`api/app.uts` 请求时带 `type=1`（1 是客服链接，2 是 Q 群链接）。

**实物商城（openapi-3 ～ openapi-5 新接口）**，代码主要在 `api/shop.uts`：
- 收货地址 `/api/user/address/*`：
  - `pages/address/index.uvue` 的省市区改成三级联动选择器：组件 `components/region-picker`，数据在 `utils/region.uts` 和 `utils/region-data.uts`（来自 china-division 2.7.0，约 40KB）。
  - 显示完整地址统一用 `addressText(a)`。
- 实物商品 `/api/product/{id}`、`/page`、`/category/list`：`pages/goods/detail.uvue` 会去掉描述里的 HTML，没有发行信息时隐藏那一块。
- 购物车 `/api/product/cart/*`（`pages/cart/index.uvue`）：勾选状态会同步到后端。
- 实物订单 `/api/product/order/*`：
  - 状态由后端确认：0 待支付、1 待发货、2 待收货、3 已完成、4 已取消。
  - `pages/order/shop.uvue` 增加了「全部」和「已取消」Tab。
  - `pages/order/shop-detail.uvue` 付款前先弹交易密码框。
- 优惠券 `/api/coupon/*`：
  - `pages/coupon/index.uvue` 增加「领券中心」，领取后重新拉列表，按后端的限领次数判断是否已领满。
  - 下单前用 `utils/shop.uts` 的 `pickCoupon` 选可用券，下单时传 `couponId`。

**其他接口修正**
- 换绑手机号参数改为 `newPhone`。
- 成交记录改为 `/api/market/tradeRecordList`。
- 他人帖子 `/api/post/user-posts` 补上 `keyword` 和 `sortBy` 参数。
- 文章详情的标题和作者区分「文章」和「公告」（`api/notice.uts`、`pages/notice/detail.uvue`）。

**支付**
- 藏品首发购买弹窗 `components/purchase-sheet` 可选「汇付天下」或「积分支付」（平台钱包，provider=5，用户确认后端支持）。
- 集市和实物订单的支付弹窗 `order-pay-sheet` 仍然只有汇付。

**打包**
- `utils/one-key.uts`：一键登录代码改用永远不成立的条件编译 `#ifdef ONE_KEY`，打包时不再引入 uni-verify 模块（DCloud 没开通这个服务，之前打包会失败）。

### 2. 关键决定

| 决定 | 原因 |
|---|---|
| 所有假数据开关都关掉 | 用户要看清哪些接口还缺；假数据函数保留了真实请求分支，以后改开关就能切回 |
| 页面各模块分开加载、各自处理失败 | 避免一个接口挂掉导致整页空白 |
| 轮播在数据到齐后再创建，刷新时延迟重建 | uvue 的 swiper 在创建后增减条目不会刷新 |
| 「花藏精选」用 scroll-view，不用 swiper | swiper 的 `previous-margin` 在只有 1～2 条时会错位 |
| 关注 Tab、关注状态由前端拼 | 后端没有 `follow-list`，帖子数据也不带 `isFollowed` |
| 订单的 `id` 优先存 `orderNo` | 后端的详情、支付、取消接口都用订单号 |
| 取消订单、确认收货时，`orderNo` 放在网址参数里 | 后端声明的是表单参数；放在网址参数里，后端普通方式也能接收 |
| 选优惠券用系统弹窗 `showActionSheet` | 实现最快；限制是最多显示 5 张券 |
| 省市区数据内置在 App 里 | 不依赖网络，也没有对应的后端接口 |

### 3. 未解决的问题（需要后端或后台处理）

| 现象 | 接口 | 要做什么 |
|---|---|---|
| 关注 Tab 由前端拼，翻页不准，只覆盖最近 200 条帖子 | `GET /api/post/follow-list`（不存在） | 后端提供这个接口 |
| 每次加载帖子都要多拉一次关注名单 | `/api/post/list`、`/api/post/detail/{id}` | 返回 `isFollowed` |
| 券类型不一致：同一张券在领券中心 `type=0`，在我的优惠券 `type=1`；显示「数字券」却能抵扣实物订单 | `/api/coupon/list`、`/api/coupon/my` | 统一类型，并给出类型对照表和适用范围 |
| 每人限领 5 次，前端不知道已领了几次 | `/api/coupon/list` | 返回「还能不能领」或「已领次数 + 每人限领次数」，告知字段名 |
| 不传订单金额时返回 500 | `/api/coupon/usable` | 改成提示「订单金额不能为空」 |
| 协议正文为空或还是测试文案 | `/api/configPolicy/getConfigPolicyInfo` | 后台填写正式协议 |
| 官方社群的二维码和链接是「11111」，`cnd.xingjitu.cc` 证书过期 | `/api/configPolicy/getHomeGroupInfo` | 后台修改配置，并续签证书 |
| 实物商品、购物车、订单、优惠券的返回字段文档里都没写 | 上述接口 | 前端按常见字段名做了兼容；显示空白时看控制台 `[API]` 日志对字段 |
| 售后没有接口，也没有对应状态；「退款售后」Tab 暂时为空 | `/api/aftersale/*` | 后端提供接口 |
| 文脉商品、文脉兑换，实物订单的删除、提醒发货、改地址、自提 | `/api/wenmai/*`、`/api/shop/order/delete\|remind\|address\|pickup` | 后端提供接口 |
| 还缺的其他接口：话题、消息、首页博物馆卡片、榜单、每日任务等 | 见 `docs/缺失接口清单.md` | 后端提供接口 |

### 4. 下一步（按顺序）

1. 用户在真机上重新编译。先修编译错误：本轮批量替换改动很多，可能还有「未定义」或「未导入」的报错。
2. 按测试表把实物流程走一遍：商品详情 → 加购物车 → 结算 → 选券 → 下单 → 输入交易密码付款 → 订单各 Tab → 取消或确认收货。
3. 根据控制台 `[API]` 日志修正字段映射：商品、购物车、订单、优惠券、文章分类、实物商品分类。
4. 后端给出券类型对照表后，修正 `toCoupon` 的 `kind` 和优惠券页的标签。
5. 后端出 `follow-list` 和 `isFollowed` 后，去掉 `api/community.uts` 里的 `followPostsFallback` 和关注名单缓存。
6. 后端出售后、文脉、订单的删除 / 提醒 / 改地址 / 自提接口后，逐个接入。接入方式：改 `api/shop.uts`、`api/aftersale.uts` 里的请求路径和字段。
7. 待确认：集市和实物订单的支付弹窗要不要也加「积分支付」。

### 5. 注意事项（踩过的坑、临时写法）

- **uvue 模板里不要写 `x!.field`**：iOS 会直接闪退。用非空的 computed 代替。
- **UTS 顶层的 `const` / `let` 必须先声明，再写引用它的函数**：否则 Kotlin 编译报「unresolved reference」。
- **swiper 在创建后增减条目不会刷新**：数据到齐后再创建，并给它一个会变化的 `:key`。同一帧里先关再开等于没重建，要延迟一下。
- **不支持的 CSS**：`lines`（会有编译警告）、`max-width: 100%`。另外子元素溢出父元素的部分默认会被裁掉。
- **批量文本替换容易出错**：本轮出过两次。
  - `pages/goods/detail.uvue` 里变量和函数都叫 `addressText`，导致地址回填失败。
  - `api/notice.uts` 漏导入 `jStrAny`，同一段改动还被误用到公告列表。
  - 改完要检查导入，并确认替换只改了想改的那一处。
- **后端可能直接返回纯文本**：实物下单返回裸订单号，要用 `postText`。
- **临时写法，以后要改**：
  - `followPostsFallback` 和关注名单缓存（`api/community.uts`）。
  - 优惠券的 `couponReceivedUp` 按猜测的字段名判断（`api/shop.uts`）。
  - 券类型 `type=2` 当作实体券，其余当作数字券。
  - `pickCoupon` 最多显示 5 张券。
  - 一键登录被禁用了：要开通时，把 `utils/one-key.uts` 里的 `ONE_KEY` 改回 `APP`，再把 `ONE_KEY_ENABLED` 改成 true。
- **安全约束**：不要用用户的账号或 token 调后端接口。要验证接口，让用户自己运行 `scripts/api_probe.py`。
- **用户的工作习惯**：
  - 全程用中文回复。
  - 每个函数和组件都写注释。
  - 每完成一个任务就提交并推送，提交信息里不加署名。
  - 回复末尾给一张表：已做 / 没做 / 剩余 / 待测 / 假接口。

### 2026-10-26 补充（openapi-6）

- 集市 `api/market.uts`、`pages/market/index.uvue`：列表改用新版 `collectionByCategoryId`（地板价、总成交、24H 涨跌），排序交给后端，新增「涨幅」「我喜欢」。
- 市场详情 `pages/market/detail.uvue`：新增「喜欢」按钮（`POST /api/market/collection/{id}/follow`）和地板价走势柱状图（`/api/market/floorTrend`，区间 24h / 7d / 30d）。
- 话题 `api/topic.uts`：列表用 `/api/post/topicList`，话题帖子用 `/api/post/topicPosts`；话题详情没有单独接口，从列表里查。帖子会显示话题名。
- 社区关注 Tab 改用 `topicPosts?feed=follow`；原来的 `followPostsFallback` 只在这个接口不存在时才用，确认可用后可以删掉。
- 发售日历 `api/calendar.uts`：
  - 数据：先用 `saleCalendar/month` 取本月和下月有发售的日期，再逐日调 `day` 取场次，最多取 15 天。日历接口失败时，退回首发列表。
  - 开售提醒：调 `remind` / `cancelRemind`（需要 phaseId），本机也会记一份。
  - 「我的开售提醒」页 `pages/calendar/reminders.uvue`（发售日历右上角进入）。
- 待确认：
  - 后端确认：月接口只用来判断哪天有发售，场次状态以日接口为准（前端已按此实现）。
  - `saleCalendar/month`、`day` 的返回结构文档没写，前端做了兼容解析：月份接口按日期数组或对象数组，日期接口会递归找带 `phaseId` 的场次。
  - 走势的 `range` 参数除了 `7d`，`24h`、`30d` 可能不被后端支持。

### 2026-10-27 活动中心（夺宝 / 抽奖 / 合成）

- 接口早已在 `docs/api/openapi.json` 里（`/api/group/*`、`/api/cardDraw/*`、`/api/synthesis/*`），之前漏看了。现在由 `api/play.uts` 统一调用。
- 新增页面：
  - `pages/play/index`：活动中心，分夺宝、抽奖、合成三个 Tab。
  - `pages/play/synthesis`：合成活动详情，可以按方案合成。
  - `pages/play/records`：参与记录。夺宝里未支付的订单可以继续支付或取消。
- **2026-10-27 用户确认：夺宝、抽奖不上线**，由 `config/env.uts` 的 `FEATURE_GROUP` / `FEATURE_DRAW`（都是 false）关闭；只保留合成，侧边栏和标题显示「合成活动」。
- 入口：侧边栏「活动中心」。首页专区没有配置时，用第一个夺宝和第一个合成活动的封面图当入口。
- 待确认：
  - 参与夺宝的接口没有活动 ID 或团 ID 参数，现在按文档只传了次数、支付方式、交易密码。
  - 支付方式取值前后不一致：参与接口写的是 2=人民币、5=钻石，订单里写的是 1=人民币、2=钻石、3=coin。
  - 抽奖奖池、合成方案（`syList` 里的 SynthesisAssist）、各类记录的返回字段都没写，前端按常见字段名做了兼容。
  - 夺宝属于付费抽奖类玩法，上线前要先确认合规。

---

## 历史进度（2026-10 前，原 CLAUDE.md「当前进度」节迁移至此）

- [x] 工程骨架（manifest 开启 vapor）、类型定义、请求封装、mock
- [x] 自定义底部导航（悬浮胶囊：首页/商城/钻石→社区/笑脸→我的）
- [x] 首页、商城、社区、我的（从普通 uni-app 版迁移）
- [x] 登录注册全流程（已接真实接口：验证码、密码/验证码登录、注册、找回密码、退出、用户信息、协议）
- [x] 侧边栏（「我的」左上角打开，design/侧边栏.png；含「退出账号」，其余菜单页面待开发）
- [x] 发售日历（时间轴分组、倒计时、开售提醒/立即购买/售罄状态）、公告列表 + 公告/文章正文
- [x] 通用二级页导航 `components/page-nav`（返回 + 左对齐标题），后续二级页统一使用
- [x] 「我的」第一批（接真实接口，字段按文档 / 兼容多种命名，**待真机核对**，开关 `MOCK_MINE`）：
  - 动态 Tab（`/api/post/my-posts`，删除走 `DELETE /api/post/delete/{id}`）、藏品展示 Tab（`getCollectionByGroup`）
  - 个人主页 `pages/user/home`、钱包 `pages/wallet/index`（开通返回 URL 时用 `pages/common/webview` 打开）
  - 藏品图鉴 `pages/handbook/index`、订单列表 / 详情 `pages/order/list`、`pages/order/detail`（组件 `order-card`，操作在 `utils/order-actions.uts`）
  - 订单「取消 / 支付」接口 `keepCollectionOrder` 的 type 取值未确认：`api/order.uts` 的 `ORDER_ACTION_CONFIRMED = false`，确认后改 true
- [x] 按产品逻辑修正：登录后实名认证（KYC）；个人主页 Tab 改为 商城 / 动态 / 藏品，本人【编辑资料】（`pages/user/edit`）、他人【关注】（`?userId=`）；社区点作者进主页；四个一级页面加侧边栏 + 消息入口，侧边栏补藏品图鉴 / 藏品帮 DNA / NFC 验真 / 寄回托管；「我的」加会员中心入口、实名状态、功能区（图鉴 / 邀请 / NFC / 寄回托管 / 卡券）
- [x] 「我的」第二批（字段多为兼容写法，**待真机核对**）：
  - 设置 `pages/settings/*`：设置首页、账号与安全、支付密码（`reset_pay_password` 验证码 + 6 位数字）、隐私设置、通用设置、关于花藏（检查更新）；设置行组件 `setting-cell`
  - 隐私开关、视频自动上传暂存本机（`utils/local-settings.uts`），后端无接口
  - 邀请好友 `pages/invite/index`（邀请码 = 花藏号，二维码 = 用户信息 qrCode，邀请链接按登录返回格式拼接待确认；「立即邀请」用 uni.shareWithSystem 系统分享，失败时复制文案）
  - 任务中心 `pages/task/index`（签到；其他任务无接口）、榜单 `pages/rank/index`（仅藏品榜接 getBang，其余榜待后端）
  - 客服中心（`utils/drawer.uts` 的 openService：链接用 web-view，文本弹窗可复制）
- [x] 商城与藏品详情（接真实接口，`MOCK_MALL`，**待真机核对**；测试环境目前无首发数据）：
  - 商城商品流 / 花藏精选 = 首发列表（`api/collection.uts`、`api/mall.uts`）；轮播接 carousel（position=mall，无数据时不显示）；文脉专区、原创艺术、购物车仍为 mock
  - 藏品详情 `pages/collection/detail`：阶段条倒计时、按后端 buttonStatusCode 控制购买按钮、阶段切换时自动刷新
  - 购买弹窗 `purchase-sheet`：数量（按阶段限购）、支付钱包（已开通的）、购买须知（BUY_POLICY）；下单需登录 + 实名；结果有链接则 web-view 支付，有订单 id 进订单详情，否则进待付款列表
  - 发售日历改用首发列表（今天起，按开售时间分组）；开售提醒暂存本机（无接口，不推送）
  - 首页发售日历模块取最近 2 个首发；公告列表 / 详情接真实接口（正文 HTML）
- [x] 社区接真实接口（`MOCK_COMMUNITY`，待真机核对）：列表（全部 / 热门）、帖子详情 `pages/community/detail`（评论 / 回复 / 删除、收藏、分享、删除自己的帖子）、发布 `pages/community/publish`（多图上传）；点赞 / 收藏统一在 `utils/post-actions.uts`，详情改动通过 `post:changed / post:deleted / post:published` 事件同步列表。后端 Long ID 一律以字符串传参
- [x] 阶段 1 我的藏品：编号列表 `pages/collection/items`、我的藏品详情 `mine-detail`、转赠 `transfer`、支付密码弹窗组件 `pay-password`（转赠 / 寄售 / 购买共用）、藏品详情的发售历程弹窗。整体计划见 `docs/开发计划.md`
- [x] 阶段 2 第 1 轮 藏品集市：集市首页 `pages/market/index`、市场详情 `pages/market/detail`、购买寄售；入口统一走 `utils/market.uts`（受 `FEATURE_MARKET` 控制）；下单结果处理统一为 `utils/order-actions.uts` 的 handleOrderResult
- [ ] 设置页及侧边栏其余菜单页面
- 鸿蒙：`manifest.json` 的 `app-harmony.distribute.bundleName` 待填；`.hbuilderx/launch.json` 鸿蒙输出目录已设为工程内 `unpackage/dist/*/app-harmony`

## 2026-11-02 新 UI 第二版（design/figma/v3）
- 设计稿已放入 design/figma/v3（只有 PNG，无 SVG / 切图）；新增 $v3-* 样式变量。
- 已按 v3 完成：市场详情（流转中心四宫格，地板价走势移到成交详情）、成交详情。
- 待确认：v3 底部导航为 首页 / 分类 / 订单 / 我的，社区入口去哪里。
- 继续按 v3 完成：我的藏品详情（墨绿展台）、用户主页（浅色头部、藏品四列）、藏品百科（等高白卡）；这几页模板里的强制解包已去掉。
- 底部导航改为 首页 / 分类 / 订单 / 我的（订单点开我的订单页）；社区入口放首页「花藏社区」卡片；首页按 v3 重排，模板去掉 home! 强制解包。
- 「我的」页按 v3 个人中心重做：会员中心（任务 / 签到）、实名认证、我的资产 + 钱包、购买 / 出售、服务功能、藏品库搜索。
- 数字藏品详情（首发）按 v3 藏品集市-3 调整；实物详情价格改黑、按钮深藏青；两页模板去掉强制解包。v3 藏品集市-1（集市化的藏品详情）未采用：首发详情需要购买 / 阶段逻辑，集市信息已在市场详情页。
- v3 继续：动态（社区，去掉底部导航、返回首页）、帖子卡片、话题专区、发布动态、藏馆；文脉积分记录因后端无文脉接口暂缓。
- 卖同款列表、发布寄售弹层按 v3；其余底部弹层（购买、下单、批量、求购、话题、原因）统一白底大圆角、黑色按钮、黑色勾选。
- 统一新版风格（无新稿）：藏品订单详情、实物订单详情、钱包（深色 / 深藏青卡 + 金字）、设置各页（暖灰底 + 白色大圆角分组）；订单详情模板去掉强制解包。
- 注意：uni.scss 新增变量后 HBuilderX 可能缓存旧版报 Undefined variable，需停止运行并清 unpackage/cache、unpackage/dist 后重新运行。
- 统一新版风格（批量）：售后、转赠、编号列表、地址、优惠券、邀请、榜单、消息、搜索、兑换 / 物流、公告、DNA、图鉴、品牌专区、开售提醒、批量购买、挂售、我的交易、社群、用户编辑 / 关注 / 实名、活动、合成、设置子页：旧变量统一换成新版（暖灰底、白卡大圆角、黑色主按钮、金色强调），没有改布局和逻辑。已检查页面里用到的样式变量都在 uni.scss 里定义。
- 藏品集市按 v3：全部 / 甄选 / 活动 / 自由（marketType 0/1/2/3）、关注（999）+ 系列胶囊、右上排序、默认宫格新版卡片；卡片的创作者行、24H 成交量后端无字段未显示。
- 无接口功能前端预接：发行方公告、私信页、集市卡片创作者 / 已喜欢 / 24H 成交、我的收益率 / 卡券 / 任务签到数、藏馆收益面板、卖同款批量寄售 / 下架、寄售收款方式说明、文脉专区 v3；约定见 docs/缺失接口清单.md 末尾。
- 市场详情改为 v3 藏品集市-1 布局（大图头部、发行总量 / 流通量 / 地板价、流转中心、发行方公告、藏品详情取首发描述、链上凭证与信息，底部最低在售 / 最高求购 + 求购 + 立即购买；寄售 / 求购列表改为底部弹层）。链上信息字段 txHash / chainAddress / protocol / secondCreation、creatorId 待后端在 getCollectionMarketInfo 返回。

## 2026-11-08 对比新设计稿 + 后端讨论清单
- 「集市-中式.zip」与 design/figma/v3 逐张像素对比：32 张页面无改动，只是 1.5 倍高清重导出（宽 563px）；另有 3 张新的水墨背景图 image 1049*。未替换入库。
- 新增 `docs/后端讨论清单.md`：按「整块缺接口 / 现有接口补字段 / 需确认修正 / 钱包支付 / 后台配置」整理，给后端开会用。

## 2026-11-09 iPhone Duo 适配
- 只对 Duo 生效：判断「iOS 手机 + 右侧安全区 ≥ 40」（Duo 状态栏在右侧竖列）。外屏 / 内屏横放时底部导航改为右侧竖排（`components/tab-bar`），顶部导航和首页 / 商城 / 我的内容右侧让位；内屏竖放时导航回到底部，顶部按安全区让出状态栏。
- 新增 `utils/device.uts`：`duoState`、`statusBarTop()`、`tabbarSpaceOf()`、`onDuoResize()`；24 个页面 / 组件的 `STATUS_BAR_HEIGHT` 改为 `statusBarTop()`（普通手机数值不变）。
- 模拟器验证：Duo 外屏、内屏竖放、内屏横放正常；iPhone 18 Pro 不受影响（仍是底部导航）。验证时用的是本地改成 iOS 27.2 SDK 标记的测试基座（不入库）。
- 已知限制：① 标准基座 / 云打包是 iOS 26 SDK，Duo 上实际以带黑边的手机窗口运行，本适配要等打包 SDK ≥ 27.1 才生效；② 内屏很宽时 rpx 按实际宽度放大，文字图片偏大，`rpxCalcMaxDeviceWidth` 在 App 端无效，待定方案；③ 展开 / 合上时已打开的二级页（非 page-nav）顶部边距要重新进入页面才更新。
- 2026-11-09 决定：Duo 内屏横放字偏大先不改。原因：App 端 rpx 固定按屏宽换算，`rpxCalcMaxDeviceWidth` 等只支持 Web（uni-app x 官方文档）；只对 Duo 生效的修法不存在，全局改 px 会影响所有手机。等打包 SDK ≥ iOS 27.1（Duo 才会铺满）时再评估，届时看 DCloud 是否支持 App 端限制 rpx。

## 2026-11-10 对照 v3 设计稿逐页检查 UI 与功能
- 方法：所有 MOCK_* / DEMO_FILL 临时打开（测试后端外网连不上），iPhone 18 Pro 模拟器逐页截图与「集市-中式.zip」1.5 倍设计稿对照；检查完已恢复开关（全部 false）。
- 首页：收藏集市加成交滚动条、价格、24h 涨跌；头图左侧加浅色渐变保证标题可读；文章条目字号按设计；发售日历时间带年份。
- 我的：任务 / 签到插图、会员中心 V 徽章、钱包图标与地址复制、实名认证右侧地址；订单入口按设计（待付款 / 待收货 / 退款售后 / 发布中 / 已卖出）；服务功能 4 项；藏品库 4 列。
- 集市：系列胶囊加「全部」（逐个系列请求合并）并默认选中；市场详情千分位、流转中心图标、公告「查看全文」、底部价格格式。
- 成交详情：柱状图改折线图（含最新价气泡）、加「全部」区间、价格排序、钱包标签、相对时间、超过 10 条可展开。求购弹层按成交详情-3 重做（最高单价 / 下单数量 / 下一步）。
- 藏品详情：白色顶栏「花藏」、价格去 .00、「兑换实物」「藏品图鉴」原来点了没反应，已接上。
- 商城：文脉 / 品牌专区改为图片卡，去掉花藏精选横条；文脉价格「188 文脉」样式。
- 用户主页：右上分享 / 「···」侧边栏、Tab 均分；帖子卡片加分享，主页内帖子显示时间和「···」。侧边栏按 v3 抽屉重做（头像昵称、列表、底部退出）。
- 藏馆展台换设计稿红色 / 银色展台；藏品百科卡片等高；我的藏品详情寄售 / 分享图标。
- 全局：pages.json 页面容器底色设为 #F7F5F2，内容短的页面下方不再露白。
- **修复闪退隐患**：10 个页面模板里有 `x!.field` 强制解包（兑换、物流、转赠详情、验真结果、公告、协议、任务、社群、帖子详情、一键登录、账号设置），已改为非空 computed。
- 新增临时切图（文件名 temp-*，从设计稿裁剪，待设计方正式切图替换）：static/images/mine/temp-*、mall/temp-zone-*、museum/temp-stand-*。
- 未改 / 待定：集市顶部「全部 / 甄选 / 活动 / 自由」Tab 与右上百科 / 我的 / 宫格入口设计稿没有，保留功能；首页头图设计为浅色图，实际取后台轮播图；成交详情折线下方浅绿填充未做。
- 新增会员中心页 pages/member/index（设计稿未出，按 v3 会员中心卡片风格）：等级 + 成长值进度、提升等级（任务中心 / 签到中心）、等级权益；「我的」的「查看更多」和等级标签进入；接口 /api/member/info、/api/member/levels 预接。
- 文脉专区：三个胶囊改为页内切换（文脉商品 / 积分记录 / 获取规则），不再跳到积分页和任务中心；商品接口未上线时显示「即将上架」。

## 2026-11-11 新设计稿 v4（集市-中式-2）
- 设计稿放入 design/figma/v4（按模块画板切成单页，共 197 张：首页与发售、商城、我的、订单与售后、社区、藏品集市与市场、登录、消息、转赠、权益与服务、通用弹窗、通用密码输入，以及单页 H17 / H18 / U05 / U08 / U14 / U15 / U16 / C04 / C06）。
- 已改（按用户选定的 H17 首页 · 优化版）：
  - 底部导航改为悬浮胶囊：首页 / 商城 / 社区 / 我的（社区回到底部导航，原「订单」入口去掉，可从「我的」进订单）；图标为设计稿裁剪的临时图。
  - 首页：浅色头图（默认临时图）、无侧边栏按钮；左「发售日历」卡（图 + 时间 + 名称 + 限量 + 价格）、右「更多活动」卡（藏品百科 / 藏馆 + 立即查看）；去掉花藏社区卡和专区横条；收藏集市卡用书法标题。
  - 社区页：去掉返回按钮，右上改为搜索，加底部导航，发布按钮在导航上方。
- 待做：v4 其余页面（商城、我的、市场、订单售后、社区详情、登录、消息、转赠、权益服务、通用弹窗、支付密码等）逐页对照修改；模拟器上 tab 图标疑似缓存旧图，需清缓存重新运行确认。

## 2026-11-11 v4 逐模块对照（本机）
- 商城模块第一批：文脉专区按商城-05 重做；新增支付成功 / 兑换完成页 pages/order/result（商城-16~19），实物订单余额支付成功后进入；支付密码弹窗按通用密码输入-01 重做（账户、商品、金额、取消 / 确认）；藏品详情发售历程弹窗按商城-11（阶段状态标签、去集市看看 / 提醒）。
- 我的模块第一批：我的主页（我的-02/03：深色用户卡 + 成长值、资产卡、我的订单 / 出售、常用功能 8 项）、侧边栏（我的-01）、我的钱包（我的-04）、优惠券（我的-06/10/11）、文脉积分记录（我的-35）、设置（我的-24 加协议 / 退出登录）。
- 我的模块待改：账号与安全（05/33 编辑昵称弹层）、邀请记录（07）、藏馆弹窗（08/09/17/29/36）、隐私设置（12）、邀请好友（13）、消息通知（14）、个人主页（15/16/21~23）、我的藏品详情（19）、通用设置（20）、任务中心与奖励明细（25/26）、藏品图鉴（27）、藏馆（28）、榜单（30）、实名认证与结果（31/32）。
- 我的模块第二批：账号与安全 + 编辑昵称弹层（05/33）、实名认证 + 认证成功（31/32）、隐私设置（12）、消息通知（14）、通用设置（20）、任务中心（25，当月签到日历 + 任务列表）；setting-cell 支持副标题、开关改黑色。
- 我的模块仍待改：邀请好友 / 邀请记录 / 奖励明细（07/13/18）、藏馆及弹窗（08/09/17/28/29/36）、个人主页（15/16/21~23）、我的藏品详情（19）、藏品图鉴（27）、榜单（30）。
- 我的模块第三批：邀请好友（13）+ 新增邀请记录页（07）、榜单（30）、藏品图鉴（27）、藏馆 + 4 个弹层（08/09/17/28/29/36）；搜索页支持 keyword 参数。
- 我的模块仍待改：个人主页（15/16/21~23）、我的藏品详情（19）、奖励明细（18，邀请奖励明细，需后端字段）。
