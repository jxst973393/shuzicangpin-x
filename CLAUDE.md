# 数字藏品 App（uni-app x 蒸汽模式版）

**uni-app x（uvue + UTS + `<script setup lang="uts">` + SCSS），manifest 中 `"uni-app-x": { "vapor": true }` 开启蒸汽模式**，发布到 iOS、Android、HarmonyOS 三端。
由 `~/projects/shuzicangpin`（普通 uni-app 版）迁移而来，两个工程并存对比；本工程不用 Pinia。
**只做前端**：后端已完整存在（含支付、实名、上链），前端负责复刻设计稿并调用后端接口。
开发者本人负责在 HBuilderX / DevEco Studio / Xcode 中编译到真机调试，会把截图和报错日志发过来。

## 产品逻辑

- 对方提供的功能逻辑（PPT）整理在 `docs/产品逻辑.md`：**设计稿看样式，交互流程以该文档为准**。

## 设计稿

- 全部在 `design/` 目录，宽度 750px，**1px = 1rpx**，所有尺寸直接用 rpx 写，不要换算。
- 部分长图是整页滚动截图（首页、商城、藏品详情等）。
- 同一页面的多个文件是不同状态，例如 `订单详情*.png` 是各订单状态，`登录/登录1/登录2` 是登录流程的不同步骤。
- 目前只有 PNG，没有设计源文件，间距、字号、颜色靠对照估算。颜色统一在 `uni.scss` 里维护，新发现的颜色先加变量再使用。
- 切图资源（藏品图、书法字、背景、图标）暂时没有，先用纯色占位或从设计稿裁剪临时图，放在 `static/images/`，文件名写清用途，后续替换。

## 开发规范

- 页面：`pages/<模块>/<页面>.uvue`；组件：`components/<名>/<名>.uvue`（easycom 免引入）；脚本文件一律 `.uts`，import 写全扩展名。
- 所有颜色、字号、圆角、间距引用 `uni.scss` 变量，禁止在页面里写死色值。
- 请求统一走 `utils/request.uts`，接口按模块写在 `api/*.uts`；接口文档到位前用 `mock/*.uts`。
- **注释要求**：每个页面/组件顶部写一行说明（对应哪张设计稿、做什么）；每个函数、computed、接口上方写注释说明用途和注意点，方便他人接手。
- 列表页统一处理：下拉刷新、上拉加载更多、空状态、加载失败重试（`components/list-status`）。
- 顶部统一自定义导航栏，状态栏高度、底部安全区、rpx 换算用 `utils/device.uts`。

### UTS（强类型）

- 数据结构在 `types/index.uts` 用 `type` 声明；对象字面量要 `as 类型`，空数组要写类型：`ref<Goods[]>([])`。
- 组件 props/emits 用类型声明：`defineProps<{ item: Goods }>()`、`defineEmits<{ (e: 'select', item: Goods): void }>()`。
- 判断用 `==`；可空类型 `T | null`，访问用 `?.`、`!`；不要在模块顶层写循环等语句，放进函数里。
- uni API 用 success/fail 回调（如 `uni.showModal`），不要依赖返回 Promise；不用 `Promise.all`，按顺序 `await`。
- ref、computed、onLoad、onPageScroll 等自动导入，不用 import。

### uvue 样式限制（App 端）

- 只支持**单个 class 选择器**：不能用后代、子代、组合（`.a.b`）、伪类（`:nth-child`）、标签选择器。状态用不同 class 名切换（如 `item item-active`）。
- 只有 flex 布局，**默认 `flex-direction: column`**，横排要写 `flex-direction: row`；没有 `display: inline-flex/block/grid`。
- **样式不继承**：文字必须包在 `<text>` 里，颜色字号写在 `text` 上；单行省略用 `lines: 1; text-overflow: ellipsis;`。
- `linear-gradient` 只能**两个颜色**，方向只能 `to bottom/right/...`；不支持背景图 `url()`。
- **不支持 `calc()`**：需要和安全区相加的尺寸在脚本里算好，用 `:style` 绑定。
- **不支持 `position: sticky`**：吸顶用「监听 onPageScroll + 显示 fixed 副本」（见商城、我的）。`fixed` 相对页面定位。
- `backdrop-filter` 各端不一致，统一用半透明底色。
- 蒸汽模式页面自带滚动，onPageScroll / onReachBottom / onPullDownRefresh 正常可用。
- `scroll-view` 横向用 `direction="horizontal"` 并给它 `flex-direction: row`；`swiper` 必须写高度，`circular`/`autoplay` 等布尔属性要显式传 `:circular="true"`。
- 组件样式默认隔离，外部 class 影响不到组件，需要给组件加间距时在外面包一层 view。

## 底部导航

原生 TabBar 在 `App.uvue` 和 tab-bar 组件挂载时隐藏。
**四个一级页面都有侧边栏和消息入口**（左上角侧边栏图标 `side-drawer`、右上角铃铛），菜单点击统一走 `utils/drawer.uts`，使用 `components/tab-bar` 自定义组件。
设计稿里有**两种样式**，待确认用哪种：
1. `design/商城.png`、`design/社区.png` 底部：首页 / 商城 / 中间圆形山水图大按钮 / 社区 / 我的。
2. `design/首页.png` 底部：悬浮胶囊式，四个图标（首页 / 商城 / 钻石 / 笑脸）。
中间圆形按钮跳转哪个页面尚未确认。

## 3D 藏品展示

藏品详情里的 3D 模型：后端提供 GLB 文件，前端只需自动旋转、单指旋转、双指缩放。
方案：`web-view` 加载本地 `static/3d/viewer.html`，页面内用 Google `<model-viewer>`（auto-rotate + camera-controls），GLB 地址通过 URL 参数传入。
`model-viewer` 和 Draco 解码器需下载后放到 `static/3d/` 本地打包，不依赖外网 CDN。加载时先显示封面图。

## 页面清单（按模块，括号内为对应设计稿）

1. **基础**：登录（登录、登录1、登录2）、底部导航、侧边栏（侧边栏）
2. **首页**：首页（首页）、发售日历（发售日历）、公告详情（公告详情）、文脉专区（文脉专区）、榜单（榜单）
3. **商城与支付**：商城（商城）、实物藏品详情（实物藏品详情）、数字藏品详情（数字藏品详情、数字藏品详情-(1)）、文脉藏品详情（文脉藏品详情）、购物车（购物车）、立即支付（立即支付、立即支付-(1)）、优惠券（优惠券）、更换地址（更换地址）
4. **藏品集市**：集市（藏品集市、藏品集市1）、市场详情（市场详情-挂售、市场详情-求购）、挂售弹窗（挂售弹窗-批量下单、挂售弹窗-批量下单1）、寄售弹窗（寄售弹窗1、寄售弹窗2）、挂售详情（挂售详情）、批量购买订单（批量购买订单）、成交记录（成交记录）、藏品百科（藏品百科、藏品百科-筛选）、藏品图鉴（藏品图鉴）
5. **我的**：我的（我的、我的-(1)）、我的个人主页（我的个人主页）、他人个人主页（他人个人主页*）、博古架（博古架）、我的藏品详情（我的藏品详情）、转赠（转赠、转赠-(1)、转增支付）、接收（接收）、我的钱包（我的钱包）、邀请好友（邀请好友）、每日任务（每日任务）、阶段弹窗（阶段弹窗）、消息（消息、消息通知）、分享（分享）
6. **订单与售后**：我的订单（我的订单）、藏品订单（藏品订单）、订单详情（订单详情*）、售后（售后）、申请退款（申请退款）、申请退货退款（申请退货退款）、申请换货（申请换货）、退货原因（退货原因）
7. **社区**：社区（社区）、帖子详情（帖子详情、帖子详情分享）、发布（发布）、话题（话题）、话题选择（话题选择）
8. **设置**：设置（设置）、通用设置（通用设置）、账号安全（账号安全）、隐私信息（隐私信息）

## 待确认事项

- 后端接口文档、测试环境地址、鉴权方式（`utils/request.js` 中的 header 名、状态码约定是临时写法）
- 支付接口返回 SDK 参数还是 H5 收银台链接；实名认证是否需要人脸 SDK
- 底部导航用哪种样式，中间按钮去哪里
- 藏品集市的挂售、求购、寄售等二级交易功能需先确认合规，再决定是否上线

## 登录注册

- 页面：`pages/login/index`（本机号码一键登录，design/登录.png）→ 不可用时自动转 `pages/login/account`（密码 / 验证码登录，⇋ 切换，design/登录1、登录2；默认验证码登录，免注册（新手机号自动注册）；密码登录也要验证码）；`reset` 找回密码 / 设置登录密码（无设计稿，沿用登录样式）；`pages/common/agreement` 协议页。
- 登录态：`utils/auth.uts`（`authState` 响应式、`saveLogin` / `clearLogin`、`requireLogin()` 需要登录的操作前调用、`finishLogin()` 登录后跳回）。401 由 `utils/request.uts` 回调清登录态并跳登录页。
- 需要登录的操作：社区关注/点赞/发布、商城购物车、「我的」页（未登录显示登录入口）、侧边栏的每日任务/邀请好友/收货地址/优惠券。
- 退出登录：侧边栏 →「退出账号」（未登录时不显示）。
- **登录流程（按 docs/产品逻辑.md）**：验证码 / 密码登录 → 未设置密码提示设置（`afterLogin`）→ 未实名提示实名认证（`completeLogin`，`pages/user/realname`）→ 回到登录前页面（`finishLogin`）。每一步都可「稍后」。
- 需要实名的操作（购买、转赠、寄售）前调用 `requireRealName()`。
- 协议必须用户主动勾选，未勾选时弹窗确认（`askAgreement`）。
- 一键登录 SDK 未接入：只改 `utils/one-key.uts`（目前返回不可用 → 自动降级账号登录）。

## 接口联调

- 接口文档：`docs/api/openapi.json`（Apifox 导出）；与设计稿的对照、缺失接口、待后端确认的问题见 `docs/api/接口对照.md`。
- 文档大部分接口没写返回字段，**字段说明多写在接口 description 里（Java 字段注释）**，实在没有就用测试环境实际请求确认。
- 通用约定（已实测）：返回 `{ code, msg, data }`，`code` 为字符串 `"200"`；未登录时 HTTP 200 + `code: "401"`；分页入参 `current` / `size`，返回 `records` / `total`；Long、BigDecimal 等数字返回为字符串 → 读取统一用 `utils/json.uts`（jStr / jNum / jObj）。
- 鉴权：`Authorization: <token>`（无 Bearer，前缀在 `config/env.uts` 的 TOKEN_PREFIX）。
- mock 开关按模块：`config/env.uts` 的 `MOCK_AUTH`（登录注册/用户信息，已关闭）、`MOCK_POLICY`（协议，已关闭）、`USE_MOCK`（其余模块，仍开启）。联调一个模块就为它加一个开关并关闭。
- 开发环境控制台会打印 `[API] 方法 路径 参数 → 状态码 返回体`，真机联调出问题时把这段日志发过来。
- 测试环境是 HTTP：项目根目录 `AndroidManifest.xml`（usesCleartextTraffic）和 `Info.plist`（NSAllowsArbitraryLoads）放开了明文请求，**后端切 HTTPS 后删除这两个文件**。
- 已接入真实接口（待真机验证）：发送验证码、密码登录、验证码登录、注册、找回登录密码、退出登录、用户信息、服务条款 / 隐私协议。
- 登录返回（Apifox 实测）：`data.tokenInfo.tokenValue` 为 token（Sa-Token，`tokenName: Authorization`），另有 `qcCode` 邀请链接。
- **免注册**：没有注册页，验证码登录时新手机号自动注册（验证码类型 `login`）；找回 / 设置密码用 `reset_login_password`。
- **登录后设置密码**：`utils/auth.uts` 的 `afterLogin` 判断 `user.hasPassword`，为 false 时弹窗「去设置 / 稍后」，去设置进入 `pages/login/reset?mode=set`（手机号取当前账号，可「暂不设置」）。是否已设置密码：后端字段优先（`api/user.uts` 的 PASSWORD_FLAG_KEYS，字段名待后端确认）；取不到字段时用本机记录兜底（`utils/password-flag.uts`：密码登录成功、设置 / 找回密码成功会记录该手机号）；换手机 / 重装后无记录，按「新设备登录，为账号安全请重新设置密码」提示。
- mock 规则（仅 MOCK_AUTH = true 时）：验证码固定 `123456`；测试账号 `13800000000 / abc12345`。

## 开发计划

- 完成整个项目的阶段计划在 `docs/开发计划.md`（阶段 1–6），按顺序推进，每完成一个阶段打勾。

## 进度汇报规则

- 完整进度在 `docs/进度.md`：总览表、逐页状态（✅ 真接口 / 🟡 部分 / 🧪 假数据待接 / ⬜ 有接口未做 / ⛔ 缺接口）、剩余工作量、需要真机测试的清单、假接口 / 临时方案清单、待后端确认的问题。
- **每完成一项开发任务：更新 `docs/进度.md`，并在回复里给用户一张表：这次做了什么、哪些没做、还剩多少工作量、哪些需要测试、哪些是假接口。**

## 当前进度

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
