# 花藏 · 数字藏品 App（uni-app x 蒸汽模式版）

## 多电脑同步（GitHub，必须遵守）

- 仓库：https://github.com/jxst973393/shuzicangpin-x（私有），分支 `main`。两台电脑都通过它同步。
- **开工前先 `git pull`**，确认本地是最新的再改。
- **每完成一段工作就 commit 并 push**，不要攒到最后；提交信息用中文写清做了什么，不加署名。
- **推送前确认没有密钥**：不提交 `.env`、证书（keystore / p12 / mobileprovision）、token、账号密码、`docs/api/samples/`；`.gitignore` 已排除这些，新增敏感文件前先检查。
- 不提交 `unpackage/`、`node_modules/`、`.venv/`、打包产物（apk / ipa / hap）、大数据文件（db / dump / zip）。
- 如果 pull 有冲突，先解决冲突再继续，不要强推覆盖另一台电脑的改动。

## 项目简介

- 数字藏品 App。主要功能：
  - 藏品首发购买、藏品集市（寄售 / 求购）、我的藏品与转赠；
  - 实物商城（商品、购物车、订单、优惠券、收货地址）；
  - 社区（帖子、评论、关注）；
  - 钱包、实名认证、邀请、任务等。
- 一套代码发布到 **iOS、Android、HarmonyOS（鸿蒙 NEXT）** 三端。
- **只做前端**：后端已完整存在（含支付、实名、上链），前端负责复刻设计稿并调用后端接口。
- 开发者本人在 HBuilderX、DevEco Studio、Xcode 中编译到真机调试，会把截图和报错日志发过来。
- 由 `~/projects/shuzicangpin`（普通 uni-app 版）迁移而来，本工程是正式版本。

## 技术栈与依赖

- **uni-app x**：`.uvue` 页面 + **UTS**（强类型 TypeScript 方言），`<script setup lang="uts">`，SCSS。
- **蒸汽模式**：在 `manifest.json` 里配置 `"uni-app-x": { "vapor": true }`。
- **不用 Pinia、不用 npm 依赖**。全局状态用 `reactive` 写在 utils 里，例如 `utils/auth.uts` 的 `authState`。
- 本地插件 `uni_modules/hc-nfc`：NFC 读取，是 UTS 插件。
- 3D 展示：`web-view` 加载本地 `static/3d/viewer.html`，页面里用 Google `<model-viewer>`。
  - `model-viewer` 和 Draco 解码器都放在 `static/3d/`，不走外网 CDN。
  - GLB 地址通过 URL 参数传入；加载时先显示封面图。
- 省市区数据内置在 `utils/region-data.uts`，来源是 npm `china-division@2.7.0`。

## 目录结构

| 目录 | 内容 |
|---|---|
| `pages/<模块>/<页面>.uvue` | 页面，在 `pages.json` 注册，统一 `navigationStyle: custom` |
| `components/<名>/<名>.uvue` | 可复用组件，按 easycom 规则免引入 |
| `api/*.uts` | 接口函数，按业务模块划分；函数上方注释写对应的后端路径和参数 |
| `mock/*.uts` | 假数据，配合 `config/env.uts` 的 `MOCK_*` 开关使用 |
| `types/index.uts` | 全部数据类型（`export type`） |
| `utils/` | 通用工具，见下表 |
| `config/env.uts` | 环境地址、`MOCK_*` 假数据开关、`FEATURE_*` 功能开关、`DEMO_FILL` 演示补位开关 |
| `uni.scss` | 全局颜色、字号、圆角、阴影变量 |
| `static/images/<模块>/` | 图片和临时切图；文件名要写清用途 |
| `design/` | 设计稿 PNG |
| `docs/` | 产品逻辑、接口文档（`docs/api/`）、缺失接口清单、待联调清单、进度 |
| `scripts/` | `api_probe.py`：开发者用自己的 token 探测接口；`api_fields.py` |

`utils/` 里的主要文件：

| 文件 | 作用 |
|---|---|
| `request.uts` | 请求封装 |
| `auth.uts` | 登录态 |
| `json.uts` | 宽松取值 |
| `device.uts` | 状态栏高度、安全区、rpx 换算 |
| `validate.uts` | 校验、`errorMessage` |
| `demo.uts` | 演示补位 |
| `drawer.uts` | 侧边栏菜单 |
| `shop.uts` | 实物商城入口、下单结果处理、选优惠券 |
| `market.uts` | 集市入口 |
| `order-actions.uts` | 藏品订单操作 |
| `post-actions.uts` | 社区点赞、收藏 |

工程根目录的 `AndroidManifest.xml`、`Info.plist` 放开了 HTTP 明文请求，因为测试环境是 HTTP。**后端切 HTTPS 后删除这两个文件。**

## 工作约定

- **只改前端，不改后端。接口以现有后端为准。**
  - 接口文档在 `docs/api/openapi.json`；后端新给的文档是 Apifox 导出的 OpenAPI。
  - 文档没写返回字段时，以真机控制台的 `[API]` 日志为准。
- **后端有接口，就必须接真实接口。**
  - 没有接口时用假数据，但 api 函数里要写好真实请求分支：`if (MOCK_X) return mock`，然后是真实请求加字段转换。以后只改开关就能切换，页面不用动。
  - 约定的路径和字段写进 `docs/缺失接口清单.md`。
- **设计稿看样式，交互流程以 `docs/产品逻辑.md` 为准。**
- **安全**：
  - 不用用户的账号或 token 调用需要登录的接口，测试环境也不行。
  - 需要实测时，让开发者自己运行 `scripts/api_probe.py`。
  - 不使用公开文档里出现的后台账号。
  - `docs/api/samples/` 不入库。
- **每完成一个任务**：
  - 提交并推送到 GitHub，提交信息里不加署名。
  - 更新 `docs/progress.md`。
  - 回复里给一张表：已做 / 没做 / 剩余 / 待测 / 假接口。
- **全程用中文回复。**

## 设计稿规则

- **UI 唯一设计基准为本仓库的 `design/figma/v4/` 原图。** 首页采用 `H17-首页 · 优化版-1.png`。页面和弹窗逐张对照，同一业务状态下把模拟器截图等比换算到设计稿宽度，逐项核对布局、颜色、字号、间距和交互状态。
- 设计稿中出现微信支付时，按项目实际渠道展示汇付天下，对照其余布局、字号、颜色和间距。
- `uni.scss` 新增变量后，HBuilderX 可能还用缓存的旧版本，报 `Undefined variable`：停止运行，删掉 `unpackage/cache`、`unpackage/dist` 后重新运行。
- 长图是整页滚动截图。同一页面的多个文件表示不同状态，例如 `订单详情*.png`，`登录`、`登录1`、`登录2`。
- 验收记录写明 v4 文件名、模拟器型号、画面状态、实测偏差和改后截图。长图按实际视口分段比较，导出填边与系统安全区单独标注。
- 新颜色先在 `uni.scss` 里加变量再使用，**页面里禁止写死色值**。
- v4 缺图或缺状态时，在复测清单标明缺少的画面，等待对应设计确认。

## 代码规范

### 文件与注释

- 页面、组件文件的开头写注释：对应哪张设计稿、做什么、数据来自哪里、入口在哪。
- **每个函数、computed、接口函数上方都写注释**，说明用途和注意点。
- 脚本文件一律用 `.uts`，import 路径写全扩展名，例如 `'@/api/shop.uts'`。
- ref、computed、watch、onLoad、onShow、onPageScroll 等自动导入，不用 import。

### 接口层

- 请求统一走 `utils/request.uts` 的 `get`、`post`、`del`、`postText`。页面不直接调用 `uni.request`。
- 后端返回约定：
  - 返回 `{ code, msg, data }`，`code` 是字符串 `"200"`。
  - 未登录时 HTTP 状态码是 200，`code` 是 `"401"`。
  - 路径不存在时 HTTP 404，或 `data.status` 为 404，前端提示「接口不存在」。
  - 有的接口直接返回纯文本（比如下单返回订单号），这种用 `postText`。
- 鉴权：请求头 `Authorization: <token>`，不带 Bearer 前缀。
- 分页参数用 `current`、`size`；返回里取 `records`、`total`，统一用 `rawPage()` 解析。
- Long、BigDecimal 类型返回的是字符串。
  - **ID 一律当字符串处理**。
  - 只在请求体要求是数字时，才用 `parseInt` 转换。
- 字段名不确定时，用 `utils/json.uts` 的 `jStr`、`jNum`、`jStrAny(o, [多个候选名])` 等函数宽松取值。
- 后端数据转前端类型，在 api 文件里写 `toXxx(item: any): Xxx` 函数。

### UTS 写法

- 类型都写在 `types/index.uts`。
  - 对象字面量要写 `as 类型`。
  - 空数组要写清类型，例如 `ref<Goods[]>([])`、`[] as Goods[]`。
- props 和 emits 用泛型声明：`defineProps<{ item: Goods }>()`、`defineEmits<{ (e: 'select', item: Goods): void }>()`。
- 比较用 `==`。可空类型写 `T | null`，访问用 `?.` 和 `??`。
- 不能用展开运算符。箭头函数要返回对象时，写成代码块形式再 `return`。
- **模块顶层的 `const` / `let` 必须写在引用它的函数之前**，否则 Kotlin 编译会报 unresolved reference。
- 模块顶层不要写循环等语句，放进函数里。
- uni API 用 success / fail 回调，不要依赖它返回 Promise。不用 `Promise.all`，按顺序 `await`。
- **模板里禁止写 `x!.field` 强制解包**，iOS 会直接闪退。改用非空的 computed，或在 `v-if` 内部用 `?.`。
- 导入的函数名不能和页面里的 ref 同名。
- 不用 DOM / BOM API（document、window、localStorage）。区分平台用条件编译：`#ifdef APP`、`APP-HARMONY`、`APP-IOS`、`APP-ANDROID`。

### uvue 样式限制（App 端）

- 只支持**单个 class 选择器**。不能用后代、子代、组合、伪类、标签选择器。状态用不同的 class 名切换，例如 `item item-active`。
- 布局只有 flex，**默认是 `flex-direction: column`**，横排要写 `row`。
- **样式不继承**：文字必须包在 `<text>` 里，颜色、字号写在 `text` 上。
- 单行省略号：`white-space: nowrap; overflow: hidden; text-overflow: ellipsis;`。**不支持 `lines` 属性**，会有编译警告。
- 不支持：`calc()`、`position: sticky`、`max-width: 100%`、背景图 `url()`。
  - `linear-gradient` 只能写两个颜色。
  - `backdrop-filter` 各端表现不一致，用半透明底色代替。
- 子元素超出父元素的部分默认会被裁剪，负 margin 超出父元素也会被裁掉。
- 需要和安全区相加的尺寸，在脚本里算好，用 `:style` 绑定。
- 吸顶效果：监听 `onPageScroll`，显示一个 fixed 定位的副本（商城、我的页面就是这样做的）。
- 组件样式默认隔离。要给组件加外边距，在外面包一层 view。
- 横向滚动：`scroll-view direction="horizontal"`，内部再包一层 `flex-direction: row`。Tab 较多时，`tab-switch` 外面也包横向 scroll-view。
- **swiper**：
  - 必须写高度；布尔属性要显式写成 `:circular="true"`。
  - **创建后增减条目不会刷新**：等数据到齐后再创建，并给它一个会变化的 `:key`。
  - 刷新时先销毁，延迟一下再重建。
  - 只有 1～2 条时不要用 `previous-margin` / `next-margin`，用 scroll-view 代替。

### 页面约定

- 顶部统一用自定义导航栏：二级页用 `components/page-nav`，一级页带侧边栏和消息入口。
- 状态栏高度、底部安全区用 `utils/device.uts`。顶部上边距用 `statusBarTop()`（不要再直接用 `STATUS_BAR_HEIGHT`），兼容 iPhone Duo。
- **iPhone Duo 适配**（只对 Duo 生效，`utils/device.uts` 的 `duoState`）：
  - 判断依据：iOS 手机且系统右侧安全区 ≥ 40（Duo 的状态栏 / 摄像头在右侧竖列）；普通 iPhone 锁竖屏，右侧安全区为 0，不受影响。
  - Duo 外屏、内屏横放：底部导航改为右侧竖排（在状态栏下方），顶部导航和页面内容右侧让位；内屏竖放：导航回到底部，顶部按系统安全区让出状态栏。
  - App 端没有 `uni.onWindowResize`，且展开 / 合上后 `getWindowInfo` 的宽高、`statusBarHeight` 不更新（安全区会更新）；尺寸变化靠 `tab-bar` / `page-nav` / `nav-search` 里的页面级 `onResize` 调 `onDuoResize()`。
  - 新增一级页面用 `tabbarSpaceOf()`、`duoState.side`；固定在顶部的导航加 `right: duoState.navRight`。
  - 已知限制：内屏很宽时 rpx 按实际宽度放大，文字图片偏大；`pages.json` 的 `rpxCalcMaxDeviceWidth` 在 App 端实测无效。
  - 标准基座和云打包目前是 iOS 26 SDK，Duo 上会以带黑边的手机窗口运行，这套适配要等打包 SDK ≥ iOS 27.1 才会生效。
- 底部导航用 `components/tab-bar`（贴底白条：首页 / 分类（商城页）/ 订单（打开我的订单，普通页面）/ 我的），原生 TabBar 已隐藏。社区仍是原生 Tab 页，但不在底部导航里，入口在首页「花藏社区」卡片，社区页左上角返回首页。
- 列表页统一用 `components/list-status`，并处理：下拉刷新、上拉加载、空状态、加载失败重试。
  - 用 `reqId` 丢弃过期的请求结果。
  - 切换 Tab 时，如果加载失败，要清空旧列表。
- 页面里有多个独立模块时，**每个模块单独加载、单独处理失败**，不要一个接口失败让整页空白。
- 需要登录的操作前调用 `requireLogin()`；需要实名的操作（购买、转赠、寄售）前调用 `requireRealName()`。
- 页面之间同步数据用 `uni.$emit` / `uni.$on`，例如 `address:selected`、`post:changed`、`shopOrder:changed`。在 `onUnload` 里调用 `$off`。
- 后台富文本（HTML）用 `rich-text` 显示，或者去掉标签显示纯文本；后台填的是图片地址时显示成图片。

## 登录与支付（长期规则）

- **登录**：
  - 优先本机号码一键登录 `pages/login/index`，不可用时自动降级到账号登录 `pages/login/account`（验证码或密码，免注册）。
  - 登录后的顺序：未设置密码提示设置 → 未实名提示实名认证 → 回到登录前的页面。每一步都可以选「稍后」。
  - 协议必须用户主动勾选。
- **一键登录**：
  - 要在 DCloud 开通服务并勾选 uni-verify 模块。
  - 未开通时，`utils/one-key.uts` 用永远不成立的条件编译 `ONE_KEY`，避免打包时引入这个模块。
- **支付**：
  - 人民币支付走汇付钱包；钱包未开通时引导去开通。
  - 平台钱包（provider=5）就是积分；藏品首发购买可以选积分支付。
  - 下单结果的处理统一放在 `utils/order-actions.uts`（藏品）和 `utils/shop.uts`（实物）：有支付链接就用 web-view 打开，有订单号就进订单详情。
- **3D 藏品**：在 `pages/common/model3d` 里用 web-view 加载 `static/3d/viewer.html?src=GLB 地址`。

## 常用命令

本工程不需要 `npm install`，安装、运行、构建都在 HBuilderX 里完成：

- **运行**：
  1. 用 HBuilderX 导入本目录。蒸汽模式要求：Android 5.21+、iOS 5.11+、鸿蒙 5.0+。
  2. 菜单「运行 → 运行到手机或模拟器」，选择设备。
  3. 改了原生配置、插件或条件编译后，要选「重新编译并运行」；还不行就先卸载 App 再运行。
- **打包**：菜单「发行 → 原生 App-云打包」。
  - 鸿蒙需要 DevEco Studio，并在 `manifest.json` 里填写 `app-harmony.distribute.bundleName`。
  - 鸿蒙的构建输出目录在 `.hbuilderx/launch.json` 里设置。
- **切换环境**：改 `config/env.uts` 的 `CURRENT_ENV`。可选值：`ext` 是外网测试地址 `https://h5.dingdingmen.com.cn/test-api`，`dev` 是内网测试地址 `10.239.158.40:8099`（当前使用），另外还有备用测试环境和线上环境。
- **切换假数据**：改 `config/env.uts` 的 `MOCK_*` / `DEMO_FILL`。
- **检查接口**：
  - App 内：设置 → 关于花藏 → 接口检查（`pages/settings/api-check`，开发环境才显示），一键检测 `utils/api-catalog.uts` 里列出的 GET 接口。
  - 命令行：开发者自己运行下面的命令，token 由开发者本人提供。
    ```bash
    python3 scripts/api_probe.py
    ```
- **调试**：开发环境下控制台会打印 `[API] 方法 路径 参数 → 状态码 返回体`。真机出问题时把这段日志发过来。

## 用户的长期要求（汇总）

- 全程中文回复；每个任务结束给「已做 / 没做 / 剩余 / 待测 / 假接口」表格，并更新 `docs/progress.md`。
- 有接口必用真实接口；没接口的功能前端先做好，按约定路径预接（假数据只靠 `MOCK_*` 开关切换），约定写进 `docs/缺失接口清单.md`。
- 夺宝、抽奖已屏蔽（`FEATURE_GROUP` / `FEATURE_DRAW` = false），只保留合成。
- 安全：不用用户账号 / token 调接口，不用公开文档里的后台账号，不邀请未验证的 GitHub 用户。
- 每个函数、组件、页面都写注释；模板禁止强制解包；swiper 数据变化换 `:key`。

## 当前进度（2026-11-06）

- 后端接口已对接完成，所有 `MOCK_*` 开关为 false；当前环境 `CURRENT_ENV = 'dev'`。
- 新 UI（v3）已全部落地：首页、底部导航、我的、藏品集市、市场详情（按藏品集市-1）、成交详情、数字藏品 / 实物详情、我的藏品详情、用户主页、藏品百科、社区 / 话题 / 发布、藏馆、文脉专区、卖同款与各类弹层；无新稿的页面已统一新版配色。
- 无接口功能已在前端预接（发行方公告、私信、集市卡片创作者等字段、收益率 / 任务签到、藏馆收益明细、链上凭证），后端按 `docs/缺失接口清单.md` 末尾的约定提供即可生效。
- 待办：等设计方高清切图替换临时图；等后端补接口；售后进度页未做（后端无售后状态）；新 UI 改动尚未真机完整回归。
- 详细进度和交接笔记见 `docs/progress.md`。

## 文档索引

| 文件 | 内容 |
|---|---|
| `docs/progress.md` | 进度与交接笔记（详细进度写在这里，本文件只放概要） |
| `docs/新UI对照.md` | 新设计稿与页面的对照和完成状态 |
| `docs/进度.md` | 早期逐页状态表 |
| `docs/产品逻辑.md` | 交互流程 |
| `docs/开发计划.md` | 阶段计划 |
| `docs/缺失接口清单.md` | 后端还缺的接口，以及前端约定的路径和字段 |
| `docs/待联调清单.md` | 等接口到位后要切换的开关和测试要点 |
| `docs/api/` | 接口文档与对照 |

## v4 新 UI 重做（进行中，新对话从这里接着做）

- 设计稿：`design/figma/v4`（375px 宽，**1px = 2rpx**）；首页用「H17-首页 · 优化版-1」。
- **严格按设计图**：文案、元素、顺序、配色都按图（颜色从 PNG 取色，新颜色先加到 `uni.scss` 的 `$v4-*` 变量）；缺图先从设计稿裁临时图放 `static/images/<模块>/temp-*`。
- 接口和设计冲突：界面按图做，接口要求写进 `docs/缺失接口清单.md`；没有接口的按约定地址写好调用，失败时显示为空。
- 通用结果页 `pages/order/result`（kind = pay / exchange / consign / sell / post）；配图浏览 `pages/community/viewer`。
- 每批做完：更新 `docs/progress.md` → commit + push（不加署名）→ 回复末尾给「已做 / 没做 / 剩余 / 待测 / 假接口」表格。全程中文，每个函数和组件写注释。
- 已完成：登录、首页、商城（部分）、我的、设置、订单与售后（大部分）、藏品集市（大部分）、社区（全部）。
- 剩余（按顺序）：藏品集市 05 成交详情 / 07 批量确认 / 08 二级详情 / 25 看图 / 30 出售记录 → 转赠 8 张 → 权益与服务 6 → 消息 3 → 通用弹窗 3 → 通用密码输入 2 → 单页 H18、U05、U08、U14、U15、U16、C04、C06 → 商城 02/03/04/06/07/08/09/14/15/20–24 → 我的-18 → 订单与售后 03/28/29 → 最后按严格按图复查已完成模块（如「我的」常用功能缺典当行、租赁）。
