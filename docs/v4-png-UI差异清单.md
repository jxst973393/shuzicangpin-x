# Figma v4-png UI 差异清单（给后续修复 Agent）

> **对照基准**：`design/figma/v4-png/`（180 张 2x PNG，宽 750px，1px = 1rpx）与 `design/figma/v4-png/_meta.xml`（183 个顶层画板，1x 坐标 × 2 = rpx），结合 `uni.scss` 现有变量逐模块核对。
> **生成时间**：2026-11-21
> **原则**：本文档仅列出 UI 差异，**未修改任何业务代码**；每节均明确区分 **「纯 UI 差异（可直接按图修复）」** 与 **「已知业务/接口限制差异（按项目约定保留，请勿误改）」**。

---

## 一、修复优先级总览

### P0 — 严重视觉断层 / 功能文案错位 / 仍停留在旧版风格
1. **兑换完成页按钮错位（`pages/order/result.uvue` + `pages/order/shop-detail.uvue`）**：`X_SUCCESS_POINTS` 底部按钮设计为 `[查看积分记录, 查看本笔订单]`，现代码错写成 `[继续浏览, 查看积分记录]`（缺失「查看本笔订单」主按钮）；且 `shop-detail.uvue` 文脉支付后误传 `kind=pay` 而非 `kind=exchange`。
2. **订单/挂售/批量详情页顶部导航与渐变色带断层（`pages/order/batch.uvue`、`pages/order/detail.uvue`、`pages/order/shop-detail.uvue`、`pages/market/listing.uvue`）**：`<page-nav :warm="true" />` 背景为 `$v3-wallet-bg`（`#F1E2C6`），但下方 `.glow` 渐变起点为 `#FDECD3`（`$v4-glow-warm`），交界处出现明显色带断层，应统一改用 `:glow="true"`。
3. **数字首发购买弹窗仍为旧版 v1/v2 视觉（`components/purchase-sheet/purchase-sheet.uvue`）**：共 33 处 `$color-*` 旧变量，缺顶条 Grip、标题栏、v4 卡片层级与一体步进器，与 `M08` / `X_CASH_DIGITAL_ORDER` 差异显著。
4. **藏品集市单件详情未做 v4 精调（`pages/market/item.uvue`）**：顶部硬加 `rgba(0,0,0,0.62)` 实色黑带遮罩、未复用 `<limit-tag>`、旧版编号牌图与底栏写死 `padding-bottom: 52rpx`。
5. **售后申请 & 售后进度多处结构缺失（`pages/aftersale/apply.uvue`、`pages/aftersale/progress.uvue`、`components/aftersale-order-summary/aftersale-order-summary.uvue`）**：订单摘要卡缺卖家头像/昵称/编号牌；仅退款缺「货物状态」选择交互与「最多可退 ¥xx，含运费 ¥0.00」说明行；凭证要求（设计「选填 / 最多 3 张」vs 代码「必填 / 最多 6 张」）冲突；售后进度页原订单卡简陋且缺底部提示语。
6. **话题最新页底部「参与话题」按钮缺失（`pages/topic/index.uvue`）**：`.body-latest` 已预留 `padding-bottom: 168rpx`，但模板未渲染底部按钮。

### P1 — 明显布局 / 元素 / 样式差异
- **商城**：`M02` 两列商品卡角标贴角而非悬浮胶囊、`M05` 精选兑换无居中放大画廊且使用 App 端不支持的三色渐变、`M11` 价格胶囊对比度过低、`M04` 信息卡拆散（非独立圆角白卡 & 权益统计卡未合并 & 底部阶段条无斜切箭头）、`M03` 发行数据少第 4 列规格、`M07`/`M08` 弹层缺顶部拱起暖金保障条与支付选中勾、`M09` 结算括号按 SKU 数而非总件数。
- **订单**：`P05` 订单卡「邮寄」标签误用金色（应浅灰）、待付款倒计时缺「自动取消」、各状态按钮组合/标题文案与 `P14-P19` 有出入；`X_ORDER_LOGISTICS` 副标题缺订单号、时间轴圆点连线有 `6rpx` 断口；`P10` 更换地址多出一行「所在地区」且选中项底色误用浅金。
- **我的与社区**：`P02` 我的动态手写简化卡（缺头像 V 标/话题胶囊/分享/多出删除）；`U07` 本人主页多出「商城」Tab、「收藏」按钮、花藏号/钱包地址；`U03` 优惠券多了第 4 个「领券中心」Tab 且无数量；`U16` 博古架展台数缺「个」字、编号牌缺链条图标；`U17` 榜单缺副标题；`U01`/`X_UTIL_SELECT` 缺顶部保障条、状态胶囊。

### P2 — 全局规范清理（静态扫描结果）
- **59 个 `.uvue` 文件含硬编码 hex/rgba 色值**（违反 `CLAUDE.md`「页面里禁止写死色值」），其中重灾区：`pages/museum/index.uvue`（54 处）、`pages/wallet/index.uvue`（37 处）、`pages/handbook/index.uvue`（23 处）、`components/pay-keypad/pay-keypad.uvue`（22 处）、`pages/task/index.uvue`（21 处）、`pages/invite/index.uvue`（21 处）、`pages/rank/index.uvue`（19 处）、`pages/collection/mine-detail.uvue`（17 处）、`pages/goods/detail.uvue`（16 处）、`pages/aftersale/apply.uvue`（15 处）、`pages/wenmai/points.uvue`（15 处）。
- **页面底色不统一**：v4 设计稿页面底色多为暖纸白 `#FAFAF9`（`$v4-page-bg-warm`），大量页面与 `<page-nav :neutral="true">` 仍用 `$v4-home-bg`（`#F7F7F7`）或 `$v2-bg`（`#F7F5F2`）。
- **56 个文件仍零使用 `$v4-*` 变量**（混用 `$v2-text: #1F1A17` / `$v3-navy: #141A26` 代替 `$v4-text-primary: #111827`，`$v2-text-2` / `$v2-text-3` 代替 `$v4-text-2` / `$v4-text-3`）。
- **多处弹窗遮罩偏浅**：`pages/settings/index.uvue`、`pages/settings/account.uvue`、`pages/goods/detail.uvue` 使用 `0.35`，`pages/collection/detail.uvue`、`components/share-poster` 使用 `0.5`，v4 统一为 `$v4-scrim`（`0.55`）。
- **底部安全区写死**：`pages/market/item.uvue`（`52rpx`）、`pages/cart/confirm.uvue`（`60rpx`）、`pages/exchange/cards.uvue`（`60rpx`）、`pages/order/result.uvue`（`32rpx`）未动态叠加 `SAFE_BOTTOM`。

---

## 二、藏品集市与市场 + 登录/首页抽查

### 1. `H10｜数字藏品详情.png` → `pages/market/item.uvue`
**纯 UI 差异**
- **顶部状态栏遮罩（`.status-shade`）**：设计图顶部大图通透无黑条；现代码叠加 `rgba(0,0,0,0.62)` 实色半透明条，产生硬边黑带。
- **「3D 展示」胶囊（`.d3`）**：设计为 `icon/cube`（28rpx）+ 24rpx 白字（高 50rpx）；现代码用字符 `⬡`、高 48rpx、字号 22rpx。
- **底色/卡片/文字变量（`.page` / `.card`）**：页底用 `$v4-home-bg`（应 `$v4-page-bg-warm` `#FAFAF9`），卡片上距 `20rpx`（设计 `24rpx`）且缺 `$v4-card-shadow`，正文混用 `$v2-text*`。
- **标题与限量标签（`.name` / `.limit`）**：标题 `38rpx bold`（设计 `40rpx medium #111827`）；限量标签手写无圆角且用旧变量，未复用 `<limit-tag>`。
- **产品编号 / 存证两格（`.cell` / `.serial`）**：两格共用 `h04-chain.svg`（设计左格金色圆章、右格证书图标）；编号牌用旧图 `temp-serial-chain.png` + 纯色底 `$v4-serial-bg`（设计为渐变 `$v4-chain-start → $v4-chain-end`、高 `36rpx`、字号 `22rpx`）。
- **持有者行（`.owner`）**：头像 `76rpx`（设计 `80rpx`）且缺右下认证 `V` 角标；右侧用全角空格 + 文本 `›`（设计为 28rpx 矢量箭头）。
- **详情/须知/技术信息卡**：三卡标题现为 `bold` 且 `.title-sm` 仅 `30rpx`（设计统一 `32rpx medium`）；须知正文 `22rpx / 38rpx`（设计 `24rpx / 34rpx`）；技术信息值未加粗、`.copy-icon` 仅 `22rpx`（设计 `28rpx`）。
- **底部购买栏（`.bar` / `.buy`）**：`padding-bottom` 写死 `52rpx` 未用 `SAFE_BOTTOM`；售价 `40rpx bold`（设计 `44rpx semibold` 偏底对齐）；按钮字 `30rpx regular`（设计 `32rpx medium`）。

**已知业务/接口限制差异**
- 右格「存证证书」与技术信息右上「查看存证信息 ›」无独立证书页；简介/详情文案/持有者依赖接口字段。

### 2. `H12｜藏品百科.png`、`H13｜藏品百科 · 筛选.png` → `pages/market/wiki.uvue`
**纯 UI 差异**
- **H12**：页底与导航 `:neutral` 为 `#F7F7F7`（设计 `#FAFAF9`）；`.card` 缺 `$v4-card-shadow`；`.name` / `.creator-name` 用 `$v3-navy` / `$v2-text-2`（应 `$v4-text-primary` / `$v4-text-2`）。
- **H13 确认按钮缺实时命中数（`.dbtn`）**：设计为「`确认（36）`」，现代码写死「`确认`」（前端可由 `all` + 草稿条件直接算出）。
- **H13 抽屉细节**：左下角多了 `border-bottom-left-radius: 32rpx`（设计左下贴底直角）；`.chip`（`#F5F6F7`）、`.chip-on`（`#B38947`）、`.dbtn-gray`（`#E5E7EB`）硬编码，选中态用 `$v3-wallet-bg` / `$v4-serial-text`（应 `$v4-gold-soft` / `$v4-gold-deep`）；`.drawer-head` 高 `92rpx` 偏下。

**已知业务/接口限制差异**
- 百科复用集市接口无数字/实物类型与热销/即将退市字段，故快捷胶囊与筛选分组按现有字段调整。

### 3. `X_ORDER_BATCH｜二级批量购买订单.png`、`P07｜批量购买订单.png` → `pages/order/batch.uvue`
**纯 UI 差异**
- **导航与渐变断层**：`<page-nav :warm="true" />`（`#F1E2C6`）与 `.glow`（`#FDECD3`）产生色差断层，应改用 `:glow="true"`。
- **底色与阴影**：页底及渐变终点为 `#F7F7F7`（应 `#FAFAF9`），卡片缺 `$v4-card-shadow`。
- **两版画板风格混拼**：状态头把 `P07`「交易完成」与 `X_ORDER_BATCH`「数字寄存」绿标混拼，副标题「本次批量购买 N 件」截断不完整；绿标用 `$v4-ok-bg/$v4-ok-text`（应 `$v4-success-soft/$v4-success`）；商品卡多了 `P07` 顶栏与右箭头。
- **硬编码与间距**：硬编码 `#E04545`、`#E5E7EB`、`#F3F4F6`、`#FDECD3`，文字用 `$v3-navy`；订单信息卡标题与首行缺 `16~20rpx` 间距。

**已知业务/接口限制差异**
- 后端 `CollectionOrder` 无卖家头像/逐件编号列表/运费/支付方式/删除接口，建议整体对齐 `X_ORDER_BATCH`。

### 4. `X_MEDIA_VIEW｜藏品细节.png` → `pages/community/viewer.uvue`
**纯 UI 差异**
- `.foot` 左右留白仅 `32rpx`（设计 `64rpx`），`caption` 分隔符多写了双空格 `  ·  ` 且无 `line-height`。
- `urls.length == 1` 时仍渲染孤立圆点指示条。
- `.page` 硬编码 `#0d0d0f`（`uni.scss` 已有 `$v4-viewer-bg: #111113`）。

### 5. 已对齐重点页抽查残余差异
- **`H17｜首页 · 优化版-1.png`（`pages/home/index.uvue`、`components/nav-search/nav-search.uvue`）**：
  - `.cal-scroll` 高 `200rpx`（内容 `184rpx`）叠加 `.sec-head-act` `margin-top: 24rpx`，总间距 `40rpx`（设计 `24rpx`）。
  - `nav-search.uvue` `.bar` 高 `100rpx`（设计 `88rpx`）、搜索框残留空 `.divider`、`.nav-solid` 背景用 `$v2-bg`（`#F7F5F2`）而非首页 `$v4-page-bg`（`#F8F8F8`）。
  - 收藏集市涨跌角标 `.market-change` 写死 `width: 64rpx`，两位小数易截断（宜改 `min-width: 64rpx; padding: 0 6rpx`）。
- **`H05｜市场详情 · 当前寄售.png`（`pages/market/detail.uvue`）**：
  - 表头排序用单箭头字符 `价格 ↑/↓`（设计为 24rpx 双箭头图标）；列表末行多余 `border-bottom`；已实现的 `thousands()` 未在模板调用（总成交量缺千分位、最高价带 `.00`）；出售成功弹层（L856–870）硬编码 `#ECFDF5`/`#059669`/`#E04545`。
- **`L02｜密码登录.png`（`pages/login/account.uvue`、`components/form-row/form-row.uvue`、`components/auth-layout/auth-layout.uvue`）**：
  - `account.uvue` `.btn-filled` 额外设 `margin-top: 80rpx`（未填态 `72rpx`），输满时按钮向下跳动 `8rpx`（设计均 `72rpx`）。
  - `form-row.uvue` `.right-text`（「忘记密码」）用 `$v4-text-3`（`#999999`）偏浅（设计约 `#666666`）。

---

## 三、商城（24 张画板）

### 1. `M02｜商城.png` → `pages/mall/index.uvue`、`components/goods-card/goods-card.uvue`、`components/limit-tag/limit-tag.uvue`
**纯 UI 差异**
- **硬编码与旧变量**：`pages/mall/index.uvue` 局部定义 `$m02-page-bg: #fafaf9`（应 `$v4-page-bg-warm`）、`.indicator-dot` 硬编码 `rgba(255,255,255,0.4)`；标题/文字/角标大量使用 `$v2-text` / `$v2-text-3` / `$v2-price`（应 `$v4-text-primary` / `$v4-text-3` / `$v4-cinnabar`）。
- **导航与 Banner**：`.nav-bar` 高 `100rpx`（设计 `108rpx`），标题 `font-weight: 500` 偏细；`.banner` 多出 `margin-top: 8rpx`，缺左侧顶部浅金胶囊标签槽位且 `.banner-title` 仅 `32rpx`（设计 `36~40rpx`）。
- **专区双卡**：`.zone` 纯白无阴影无描边；`.zone-sub` / `.thumb-name` 仅 `20rpx` 偏小（设计 `22rpx`）。
- **花藏精选**：`.featured-name` 仅 `24rpx`（设计 `28rpx/600`）；价格未加粗（设计 `30~32rpx/700 #111827`）；`.featured` 写死高度 `386rpx` 会裁切卡片底部阴影。
- **花藏推荐标题与 Tab**：`.section-head-recommend` 缩成 `28rpx` 且左右 padding 为 `36rpx`（与全页 `32rpx` 不齐），右侧箭头图标与上方「花藏精选」不统一；`tab-switch.uvue` 高 `88rpx`（设计 `63rpx`）、间距 `64rpx` 偏大、指示条 `40rpx` 悬空 `bottom: 6rpx`（设计贴底且更宽）。
- **两列商品卡（`goods-card.uvue` + `price-text.uvue`）**：
  - 状态角标 `.badge` 为贴角直角（设计为左上内缩 `16rpx` 的全圆角悬浮胶囊）。
  - 类型标签 `.type` 缺少浅金描边与青绿态（「即将发售」）。
  - `price-text.uvue` 现金价 `¥` 与数字同字号 `28rpx/500`（设计 `¥` 小 + 数字大粗 `30~32rpx`）；文脉价用 `$v2-gold`（`#B08A57`）偏黄暗（设计偏橙棕 `#C96A2B`）。
  - 作者行缺少认证 `V` 徽章，右侧用字符 `›` 非 SVG。
- **限量标签（`limit-tag.uvue`）**：高 `32rpx`（M04/M05 为 `36rpx`），右侧份数底用浅灰 `$v4-badge-bg`（M04/M05 设计为浅暖金 `$v4-gold-soft`）。

**已知业务/接口限制差异**：轮播无 tag/副标题字段、首发列表无售罄状态与作者字段、「关注」Tab 与文脉接口暂缺。

### 2. `M05｜文脉专区.png` → `pages/wenmai/index.uvue`
**纯 UI 差异**
- **三色渐变风险与硬编码**：`.points` 用三色渐变（App 端仅支持两色），且硬编码 `#66382b`、`#f1e2ca`、`#dfc49d` 及多处 `rgba(...)`。
- **页底与积分卡**：页底/导航用 `#F7F7F7`（设计 `#FAFAF9`）；`.points-art` 纹理平铺整卡（设计集中在右侧）；`.points-value` 字重 `600` 略细。
- **精选兑换横滑**：未实现居中放大画廊（仅写死 `i == 1` 放大且左起滚动）；缺少作者小头像；`.feat-tag` 仅描边无深青绿半透明底；`.feat-line` 把标签推到了最右（设计紧跟名称）。
- **全部兑换藏品**：分类未选中字色 `$v2-text` 过深（设计 `#666666`）；卡片圆角 `32rpx` 偏大（设计 `24rpx`）且无轻阴影；`.card-tag` 全部写死金色未区分灰/金/青绿三态；文脉价格用 `$v3-step-tag-text` 偏深棕。

**已知业务/接口限制差异**：`/api/wenmai/goods/list` 暂 404、`WenmaiGoods` 缺 `creatorAvatar`。

### 3. `M11｜品牌专区.png` → `pages/brand/index.uvue`
**纯 UI 差异**
- 硬编码 10 处色值（`#fafaf9`、`#111827`、`#9ca3af`、`#66382b`、`#dfc49d` 等）。
- 店铺卡无阴影仅加底边线；商品图价格胶囊 `.g-price` 底色 `rgba(0,0,0,0.25)` 过淡，浅色图上白字难以辨认（设计约 `0.55~0.65`）；`.shop-sub` 仅 `20rpx` 偏小；缺少分类下方的排序/筛选行与「品牌」标签（同时受接口限制）。

**已知业务/接口限制差异**：后端无品牌店铺接口，现降级按实物分类展示（搜索占位/按钮文案相应调整）。

### 4. `M04｜数字藏品详情.png`、`M10｜发售历程.png` → `pages/collection/detail.uvue`
**纯 UI 差异（M04）**
- 顶部导航栏高 `88rpx`（设计 `108rpx`）；收藏态/白导航时图标退化为 Unicode `♥/♡`；「3D 鉴赏」按钮高 `60rpx`、`bottom: 48rpx`、无描边、用 `◎` 字符（设计高 `54rpx`、`bottom: 135rpx`、半透明白描边 + 线框 3D 图标）。
- **卡片结构偏差**：页底 `$v2-bg`（应 `#FAFAF9`）；价格标题卡 `.base` 做成通栏负边距上叠封面且把 `.steps` 塞进内部（设计为左右留白 `24rpx` 的独立圆角白卡 + 独立阶段条卡）；标题 `34rpx` 偏小；手写限量标签无圆角；阶段条缺「· 查看发售历程」；权益条与发行统计/寄存被拆成两块（设计为合并大白卡，顶部 `80rpx` 浅金条无缝衔接）；四列统计无千分位且数字与「份」同字号；寄存行缺右侧 chevron。
- 集市参考卡把缩略图包进浅灰条且缺金色左竖线；作者头像 `80rpx`（设计 `88rpx`）且「进入主页」按钮高 `52rpx` 偏矮（设计 `62rpx`）；「藏品详情」长图被包进白卡多出左右白边。
- 底部 `SalePanel` 硬编码 `#eee0cc/#fdf6ec/#fff`；阶段条仅用白竖线分割，缺失设计稿的 **3 段右向箭头/燕尾斜切拼接造型**；副标题用 Unicode `ⓘ`；底栏按钮间距 `12rpx` 偏窄（设计 `20rpx`）。

**纯 UI 差异（M10 发售历程弹窗）**
- 遮罩 `0.5`（应 `0.55`），硬编码 `#e5e7eb`/`#b42328`/`#fff1ef`；关闭按钮用文本 `✕` 且顶对齐（设计 `40rpx` 线性图标居中）；阶段名为「第 1 期」（设计「第一阶段」）；状态标签偏小；提示文案「预约**只**记录…」应为「预约**仅**记录…」；右侧「到货提醒」按钮色值偏黄且在在售/售罄态下隐藏（设计进行中且有后续阶段即显示）。

**已知业务/接口限制差异**：封面单图无 `1/8`、无买家头像人数、无实物权益标识、首发无链上地址哈希、作者无 V 标与 LV8。

### 5. `M03｜实物藏品详情.png`、`M06｜文脉藏品详情.png`、`M07`/`M08` 弹层 → `pages/goods/detail.uvue`、`components/purchase-sheet/purchase-sheet.uvue`
**纯 UI 差异（`pages/goods/detail.uvue`）**
- **M03**：页底 `$v2-bg`（应 `#FAFAF9`）；返回用旧 PNG；计数 `.counter` 位置偏下（`bottom: -40rpx`）；卡片圆角 `24rpx`（设计 `32rpx`）；价格用 `$v2-price`（应 `$v4-cinnabar`）且仅 `56rpx`（设计 `68rpx`）；标题 `34rpx bold`（设计 `40rpx medium`）；标签文案「实物藏品」偏小（设计「实体藏品」`104×40rpx`）；服务条用 Unicode `◆`；发行数据少第 4 列「规格」且数值单位未分离；配送行缺右箭头与「付款后 48 小时内发货」；硬编码 16 处色值。
- **M06**：硬编码 `#fafaf9`/`#851e1e`/`#fdf6ec`/`#fff`/`#f6f7f8`；价格行 `align-items: center`（设计底对齐）；寄存行缺右箭头；非数字文脉时出现双分割线。
- **M07 / M08 确认弹层**：遮罩 `0.35`（应 `0.55`），弹层底 `#F7F7F7`（应 `#FAFAF9`）；**缺失弹层顶部拱起的暖金保障条（`3D体验 · 兑换实物 · 藏品图鉴 · 七天无理由`）及 M08 标题下 4 列图标条**；M07 商品副标题缺「· 支付成功后显示编号」；步进器高 `52rpx`（设计 `56rpx`）；M08 支付方式卡缺 `2rpx` 黑框与右侧 `40rpx` 黑底白勾选中图标；硬编码 `#e5e7eb`/`#66382b`/`#f3f4f6`。
- **`components/purchase-sheet/purchase-sheet.uvue`**：整组件仍为旧版 v1/v2 视觉（见 P0 第 3 条）。

**已知业务/接口限制差异**：实物/文脉无分阶段发售条与 3D 鉴赏按钮、不展示微信支付、确认订单走收银台链路。

### 6. `M09｜购物车.png` → `pages/cart/index.uvue`
**纯 UI 差异**
- 页底/导航 `#F7F7F7`（应 `#FAFAF9`）；硬编码 `#e5e7eb`/`#f3f4f6`/`#e04545`；卡片阴影 `$v2-shadow-card` 偏重（应 `$v4-card-shadow`）；类型标签偏小、步进器高 `52rpx`（设计 `56rpx`）。
- **结算括号数量口径差异**：设计按勾选总件数（如 1 种商品买 2 件显示 `结算 (2)`），现代码按 SKU 条目数计算（显示 `结算 (1)`）。

### 7. `M01｜分享.png` → `components/share-poster/share-poster.uvue`
**纯 UI 差异**
- 遮罩 `0.5`（应 `0.55`）；默认 `desc` 写死「超赞的数字藏品」（设计「有趣的藏品」，实物未传时会误显）；二维码 `120rpx`（设计 `128rpx` 带圆角白底）；底部 4 项圆圈 `92rpx`（设计 `96rpx`）、总宽 `600rpx`（设计 `686rpx` 均分）、「QQ好友」缺空格；硬编码 10 处色值且残留未用 `.save` 样式。

### 8. `X_CART_*` → `pages/cart/confirm.uvue`
**纯 UI 差异**
- 页底 `#F7F7F7`（应 `#FAFAF9`）；硬编码 `#f3f4f6`/`#e04545`；警告条字色 `$v3-wallet-text` 偏浅（应 `$v4-gold-deep`）；支付卡缺右侧 `40rpx` 黑底白勾选中图标；底栏 `padding-bottom: 60rpx` 写死未用 `SAFE_BOTTOM`；左侧「商品小计」+ 多余说明行（设计「支付总额」+ 按钮「确认支付」）。

**已知业务/接口限制差异**：缺数字商品购物车结算接口，混合购物车降级为同页提交实物订单；仅保留钱包余额。

### 9. `X_SUCCESS_CASH` / `X_SUCCESS_POINTS` → `pages/order/result.uvue`
**纯 UI 差异**
- **【P0 错位】`kind == 'exchange'` 底部按钮错位**：设计为 `[查看积分记录, 查看本笔订单]`，现代码为 `[继续浏览, 查看积分记录]`（缺「查看本笔订单」）。
- **调用方错传参数（`pages/order/shop-detail.uvue` L310–316）**：文脉订单支付后误传 `kind=pay`（应 `kind=exchange`），导致标题/标签/单位/交付方式/来源全按实物现金显示。
- 行高偏高、底部安全区未叠加 `SAFE_BOTTOM`、返回用旧 PNG；同文件 `.rights-*`/`.transfer-*` 硬编码 11 处色值。

---

## 四、订单与售后（36 张画板）

### 1. 我的订单（`P05`、`X_ORDERS_*`）→ `pages/order/list.uvue`（及未引用的 `components/order-card/order-card.uvue`）
**纯 UI 差异**
- 页底/导航 `#F7F7F7`（应 `#FAFAF9`）；搜索栏上距 `4rpx` 偏紧（设计 `16rpx`）、图标用深黑 SVG（设计浅灰 `#999999` `32rpx`）。
- **Tab 栏偏矮偏小**：高 `52rpx`（设计 `73rpx`）、字号 `26rpx`（设计 `28rpx`）、指示条距文字 `5rpx` 偏紧（设计 `12rpx`）且左右未与下方卡片 `32rpx` 对齐。
- **交付/类型标签（`.tag`）配色错误**：代码把「邮寄」也画成金色 `$v3-wallet-bg`；设计区分 4 色——`邮寄`（浅灰 `#F5F5F4/#666666`）、`寄存/转赠`（浅金 `$v4-gold-soft/$v4-gold-deep`）、`受赠`（浅绿 `$v4-success-soft/$v4-success`）、`寄售`（白底金边 `#F3AD57/#A75C18`），且代码字号 `18rpx` 偏小（设计 `22rpx`）。
- 链上编号胶囊用旧 `$v2-gold-bg`（应 `$v4-serial-bg/$v4-serial-border`）；转赠地址条偏小且复制图标偏深。
- 待付款倒计时缺「自动取消」、字号 `22rpx` 偏小（设计 `24rpx #E04545`）；`.btn-light` 边框 `1rpx $v2-line`（设计 `2rpx $v4-border-strong`）。
- **按钮组合/文案差异**：已转赠主按钮设计「继续转赠」（代码「查看详情」）；待发货邮寄/寄存设计双按钮（代码单按钮）；退款售后设计 `[查看申请资料, 查看进度]`（代码单按钮）。
- 废弃组件 `components/order-card/order-card.uvue` 全项目零引用且仍为旧版样式。

**已知业务/接口限制差异**：订单接口缺卖家头像/名称与链上编号；实物订单后端暂缺售后状态。

### 2. 订单详情各状态（`P14–P19`、`X_ORDER_*`）→ `pages/order/detail.uvue`、`pages/order/shop-detail.uvue`
**纯 UI 差异**
- **顶部导航与渐变断层**：两页均传 `:warm="true"`（`#F1E2C6`）+ 硬编码 `#FDECD3` 渐变，应改 `:glow="true"`；页底 `#F7F7F7` 应改 `#FAFAF9`。
- **Hero 状态标题与副文案**：待付款设计「等待付款」+「剩余 mm:ss，超时订单将自动取消」（代码「待付款」、缺后半句）；已完成设计「交易完成」（`detail.uvue` 写「已完成」）；待发货邮寄设计「等待卖家发货」+ 承诺发货副文案（代码「待发货」、副文案空）；待发货寄存设计「寄存中 · 可提货」；寄存提货待收货设计「提货运输中」（代码统一「待收货」）。
- **顶部地址/寄存/物流卡**：`detail.uvue` 寄存卡标题固定「寄存 · 平台保管」且缺右侧 `说明 >` / `查看藏品 >`；`shop-detail.uvue` 待发货邮寄缺预计发货行、待收货邮寄隐藏了地址 `修改 >`、已签收仍写「商品已发出」、寄存待收货用卡车图标而非印章图标。
- **商品卡与卡内按钮**：`detail.uvue` 缺卡内「去支付 / 申请售后」小按钮与「订单运费：提货时结算」行，已完成态状态字误用金色（设计灰 `#999999`）；`shop-detail.uvue` 寄存待发货隐藏了「取消订单」、待收货按钮组合多出按钮、运费文案（包邮/待确认/提货时结算）不符、订单信息卡多出「物流信息」行。
- **底部栏**：两页待付款都在「去支付」按钮内塞入倒计时并缩小字号至 `24rpx`，且两按钮等宽挤压左侧价格折行。
- **`X_ORDER_CASH_PHYSICAL` 未独立实现**：设计稿为极简版下单后详情（标题旁附「快递寄送」胶囊、无地址卡、底部 `[我的订单, 返回商品]`），现统一走完整版 `shop-detail.uvue`。

**已知业务/接口限制差异**：接口缺 `pickup_requested` 独立状态（`X_ORDER_PICKUP_REQUESTED`）、卖家信息、链上编号、运单号与预计送达时间、删除订单接口。

### 3. 订单物流跟踪（`X_ORDER_LOGISTICS`）→ `pages/exchange/logistics.uvue`
**纯 UI 差异**
- 副标题写死「本笔订单对应运单」，未展示已传入的订单号（设计 `订单 2026101814220801 对应运单`）。
- 「联系快递」按钮复用旧 `.phone`（高 `52rpx`、字 `22rpx`、`$v2-line` 边框），设计为 `148×56rpx`、`24rpx`、`2rpx solid $v4-border-strong`。
- 时间轴首节点 `32rpx` 偏大（设计 `24rpx`），且非首节点 `margin-top: 6rpx` 导致每个节点上方出现 `6rpx` 断线。
- 硬编码 `#E5E7EB`、`#F5F6F7`；非 `tracking=1` 分支仍为旧 v2 样式。

### 4. 挂售详情（`P08`）→ `pages/market/listing.uvue`
**纯 UI 差异**
- 导航 `:warm` 与 `.glow` `#FDECD3` 断层（应 `:glow="true"`）；页底 `#F7F7F7`（应 `#FAFAF9`）。
- 副文案设计「已在藏品集市挂售，买家下单后将自动成交」（代码「成交状态以订单为准」）；头像 `36rpx` 偏小（设计 `40~44rpx`）；「寄售」描边标签偏紧；底部 `.tip` 直接把背景圆角写在 `<text>` 上（原生端易裁切，应外包 `<view>`）；硬编码 6 处色值。

**已知业务/接口限制差异**：无单条挂售详情接口，缺「收款方式」与「挂售编号」两行。

### 5. 更换地址（`P10`、`X_ADDRESS_SELECTED`）→ `pages/address/index.uvue`
**纯 UI 差异**
- 表单设计为 4 行（`地址` 右侧带金色定位图标、`门牌号`、`联系人`、`手机号`）；现代码为 5 行（多出「所在地区」行、最后一行叫「电话」、「地址」行缺金色定位图标）。
- 已有地址选中态：设计选中项仍为纯白底（仅黑圆勾区分）、无右侧 `✎` 编辑图标、无「长按地址可删除」文案；现代码 `.row-on` 给了浅金底色 `$v3-wallet-bg` 并多出 `✎` 与提示文案。
- 硬编码 6 处色值（`#F1EFE7`、`#F3F4F6`、`#98A2B3`）。

### 6. 售后全流程（`P02`、`P11–P13`、`P22`、`X_AFTERSALE_*`）→ `pages/aftersale/*`、`components/aftersale-order-summary`
**纯 UI 差异**
- **订单摘要卡（`components/aftersale-order-summary/aftersale-order-summary.uvue`）**：头部写死纯文字「原订单商品」（设计为 `卖家头像 + 卖家昵称 >` + 右侧状态/原订单金额）；名称下仅灰字规格，缺失金色链上编号牌 `ChainPlate`；硬编码 `#F3F4F6`/`#F2F2F2`。
- **售后类型（`pages/aftersale/type.uvue`）**：副标题与「退货退款 / 退款」描述文案与 `P02` 有出入；页底 `#F7F7F7`（应 `#FAFAF9`）、卡片无轻阴影、图标底用旧 `$v3-wallet-bg`。
- **售后申请（`pages/aftersale/apply.uvue`）**：
  - `P12` 货物状态行缺红色 `*` 必填星号、缺右箭头且不可选（静态展示）；
  - `P12` 表单卡下方右侧完全缺失灰色提示行「`最多可退 ¥199.00，含运费 ¥0.00`」；
  - 补充描述与凭证：设计右上为「`选填`」、限制「`最多 3 张`」；现代码右上为「`至少上传 1 张凭证`」（强校验必填）、`MAX_IMAGES = 6`；
  - `P13` 我的寄件地址卡内多了一行重复标题「我的寄件地址」，把地址压成单行小字（设计卡内直接展示收件人手机 + 详细地址 + `修改 >`）；
  - 硬编码 15 处色值。
- **售后进度（`pages/aftersale/progress.uvue`）**：
  - 原订单商品卡简陋（缺价格、编号牌、件数、交付标签，未复用摘要卡样式）；
  - 申请信息卡下方完全缺失提示行 `ⓘ 退款将原路退回支付账户，预计 1–3 个工作日到账`；
  - 底部主按钮文案设计「`查看申请资料`」（代码「`查看售后订单`」）；
  - 硬编码 6 处色值，且 `:warm="true"` 与 `#FDECD3` 存在导航渐变断层。

---

## 五、社区与转赠（31 张画板）

### 1. 社区首页 & 帖子卡片（`C03`、`X_FEED_*`）→ `pages/community/index.uvue`、`components/post-item/post-item.uvue`
**纯 UI 差异**
- `components/post-item/post-item.uvue` 全篇 0 个 `$v4-*` 变量（全部旧 `$v2-*`/`$v3-*`），且 `.feed-cert` 硬编码 `#ff984c`/`#e64b2d`。
- 在 `C04` 话题讨论区，设计图关注按钮为带心形图标的 `♡ 关注` 胶囊；现代码复用 `post-item` 仅显示 `+ 关注` 且 `pages/topic/index.uvue` 未传 `@follow`。

**已知业务/接口限制差异**：后端缺作者等级字段，未显示昵称右侧 `V LV.8` 徽章；帖子详情无按热度排序评论接口。

### 2. 话题页（`C04`、`X_TOPIC_LATEST`）→ `pages/topic/index.uvue`
**纯 UI 差异**
- **`X_TOPIC_LATEST` 底部「参与话题」按钮缺失**：`.body-latest` 已设 `padding-bottom: 168rpx`，但模板中完全未渲染底部按钮。
- `X_TOPIC_LATEST` 右上角设计为分享图标，现代码仍为筛选排序图标。
- 硬编码 3 处色值（`#27342e`、`#555d52`、`rgba(34,65,53,0.60)`）。

### 3. 帖子详情 / 发布 / 话题选择（`C01`、`C02`、`C05`、`C06`）→ `pages/community/detail.uvue`、`pages/community/publish.uvue`、`components/topic-sheet/topic-sheet.uvue`
**纯 UI 差异**
- `detail.uvue`（4 处）、`publish.uvue`（5 处）、`topic-sheet.uvue`（2 处）存在硬编码色值（`#9ca3af`、`#cba066`、`#e5e7eb`、`#f5f5f4`、`rgba(0,0,0,0.55)`）且 0 个 `$v4-*` 变量。

### 4. 转赠（`P09`、`P20`、`P21`、`X_TRANSFER_*`）→ `pages/collection/transfer.uvue`、`pages/transfer/detail.uvue`
**纯 UI 差异**
- `pages/collection/transfer.uvue`（`X_TRANSFER_FORM`）：转赠藏品卡右下角缺失灰色「`邮寄`」交付标签；硬编码 12 处色值。
- `pages/transfer/detail.uvue`（`P09`/`P20`）：硬编码 6 处色值（含 `#FDECD3`、`#E5E7EB`、`#F3F4F6`、`#F5F6F7`），同样需核对 `:warm` 与 `#FDECD3` 渐变衔接。

---

## 六、我的（36 张画板）

### 1. 侧边栏（`P01`）→ `components/side-drawer/side-drawer.uvue`
**纯 UI 差异**
- 菜单多出设计稿没有的第 4 组（合成活动 / 藏品帮DNA / 我的社群），且该组用旧 PNG 图标，与前 3 组线性 SVG 风格割裂。
- 「榜单」右侧缺更新时间（`10/20 更新`），「客服中心」右侧缺「`在线`」。
- 等级标签 `.lv` 为浅金胶囊纯文字 `V LV.9`（设计为金色 V 标 + 黑底金字徽章）；退出文字用 `$v3-up` 偏亮红。

### 2. 我的主页（`P02`、`P04`）→ `pages/mine/index.uvue`
**纯 UI 差异**
- 资产预估行多出一个小眼睛显隐图标（设计图无）。
- 动态发布框占位文案设计为「`发表你对中国文物的见解…`」（代码为「`发表你的文博动态…`」）。
- **「我的动态」列表项未对齐社区样式（L130–148）**：设计图复用完整 `post-item`（头像右下 V 标、橙红渐变星标「个人认证」、话题胶囊 `# 国宝文物`、底部 `评论 / 点赞 / 分享` 三栏、无右上删除）；现代码手写简化 `.moment`，缺 V 标、缺话题胶囊、缺分享入口、右上角多出「删除」文字。

### 3. 我的藏品详情（`U08`）→ `pages/collection/mine-detail.uvue`
**纯 UI 差异**
- 编号牌下方设计为系列胶囊「`青铜器图鉴`」（半透明描边）；现代码显示持仓状态标签（如 `持有中`）。
- 硬编码 17 处色值且 0 个 `$v4-*` 变量。

**已知业务/接口限制差异**：因接口暂缺 3D 模型资源，底部「3D 鉴赏 / 滑动旋转 · 查看器身细节」降级为「藏品鉴赏 / 点击藏品 · 查看器身细节」。

### 4. 我的钱包（`P06`）→ `pages/wallet/index.uvue`
**纯 UI 差异**
- 未开通卡片右下角缺浅灰文案「`开通钱包，购买更方便`」。
- 全文件硬编码 **37 处色值**（未提取到 `uni.scss`）。

**已知业务/接口限制差异**：按后端确认只展示平台钱包 + 汇付钱包，无脱敏卡号/可用余额/易宝钱包。

### 5. 优惠券（`U03` 三态）→ `pages/coupon/index.uvue`
**纯 UI 差异**
- 分段 Tab 设计仅 3 项且带数量（`可使用 2 / 已使用 1 / 已过期 4`）；现代码为 4 项（多了「领券中心」）且不带数量。
- 门槛文案「`满1000元使用`」（设计「`满1000元可用`」）；有效期「`有效期至2026.12.31`」缺空格（设计「`有效期至 2026.12.31`」）。
- 硬编码 10 处色值。

### 6. 个人主页（`U07`、`U10`、`X_AUTHOR_*`）→ `pages/user/home.uvue`
**纯 UI 差异**
- 顶部成就胶囊设计「`点亮 12 件 · 3 个系列`」（代码「`持有 N 件`」）。
- 本人主页头部多出 `藏馆 ›`、`花藏号`、`钱包地址` 及粉丝行额外的「`收藏`」按钮（设计仅单个「`编辑资料`」）。
- 本人主页 Tab 设计仅 2 项（`动态 / 发售藏品`），现代码多出第 3 项「`商城`」。
- 本人动态传 `:profile="isSelf"` 导致隐藏了「个人认证」标签和头像 V 标、加了 `···`（设计 `U07` 与社区卡片完全一致）。
- 硬编码 10 处色值。

### 7. 设置 / 账号与安全 / 隐私 / 消息通知 / 通用 / 实名（`U13`、`U02`、`U04`、`U06`、`U09`、`X_ACCOUNT_KYC*`）
**纯 UI 差异**
- `pages/settings/index.uvue`（`U13`/`X_LOGOUT_CONFIRM`）：退出弹窗遮罩 `0.35` 偏浅（应 `$v4-scrim: 0.55`）；硬编码 10 处色值。
- `pages/settings/account.uvue`（`U02`/`X_UTIL_PROFILE_EDIT`）：头像缺右下认证 `V` 标；手机号脱敏为 `159******25`（设计 `138 **** 1234`）；编辑昵称弹层遮罩 `0.35`（应 `0.55`）；硬编码 8 处色值。
- `pages/user/realname.uvue`（`X_ACCOUNT_KYC*`）：硬编码 5 处色值。

**已知业务/接口限制差异**：`U02` 无独立「资产管理密码」功能；`U04`/`U06` 线上隐私与订阅接口暂 404。

### 8. 博古架/藏馆（`U16*`、`X_RACK_*`）→ `pages/museum/index.uvue`
**纯 UI 差异**
- 右上解锁展台卡数字缺单位「`个`」（设计 `32 个`）。
- 展位底部红色编号牌 `.serial` 缺左侧链条图标；空展位文案写「添加藏品」（设计仍显示展位编号牌），未解锁展位写死「查看解锁方式」（设计显示具体解锁条件）。
- 全文件硬编码 **54 处色值**（全项目最多）且 0 个 `$v4-*`。

### 9. 任务中心（`U14*`）→ `pages/task/index.uvue`、`pages/task/rewards.uvue`
**纯 UI 差异**
- 签到卡头部右侧多显示 `积分 N`（设计图无）；月份行缺左右翻月箭头 `< >`（右侧受限于缺月度历史接口）。
- 任务奖励胶囊只支持积分浅金态，未支持设计图的「藏品 ×1」浅灰胶囊与「卡券 ×1」浅红胶囊。
- `task/index.uvue` 硬编码 21 处色值、`task/rewards.uvue` 硬编码 6 处色值。

### 10. 藏品图鉴（`U15`）→ `pages/handbook/index.uvue`
**纯 UI 差异**
- 已点亮卡片底部为「`持有 N 份`」（设计为白底金色链上编号牌 `AC2343#003/900` + 创作者名，未点亮也显示创作者名——部分受限于接口缺编号与创作者字段）。
- 硬编码 **23 处色值** 且 0 个 `$v4-*`。

### 11. 榜单（`U17`）→ `pages/rank/index.uvue`
**纯 UI 差异**
- 「藏品榜」大标题下方完全缺失灰色副标题「`每日 10:00 更新 · 按 24 小时成交热度排序`」。
- 硬编码 **19 处色值**。

### 12. 邀请好友 & 文脉积分记录（`U05*`、`X_INVITE_RECORDS`、`X_POINTS`）
**纯 UI 差异**
- `pages/invite/index.uvue`（`U05`）：右下按钮为 `↗ 分享给好友`（设计为下载图标 + `下载图片`）；硬编码 21 处色值且 0 个 `$v4-*`。
- `pages/invite/records.uvue`（6 处）、`pages/invite/rewards.uvue`（8 处）硬编码色值。
- `pages/wenmai/points.uvue`（`X_POINTS`）：明细行仅显示时间，缺来源副标题（如 `签到第 3 天 · 10-20 08:02`）；硬编码 15 处色值。

---

## 七、权益与服务、消息、通用密码输入（14 张画板）

### 1. 权益兑换邮费支付（`U01`）→ `pages/exchange/index.uvue`
**纯 UI 差异**
- 缺失弹层顶部外露的浅金圆角保障条（`3D体验 · 兑换实物 · 藏品图鉴 · 七天无理由`）。
- 藏品编号牌右侧缺失创作者名（`· 小红设计师`）。
- 硬编码 12 处色值。

### 2. 选择权益卡牌（`X_UTIL_SELECT`）→ `pages/exchange/cards.uvue`
**纯 UI 差异**
- 分区标题写死「`权益服务`」（设计为「`可用权益卡（N）`」）；第 1 张卡右下角缺失浅金胶囊「`可兑换`」（现代码仅灰字 `资格待确认`，受限于后端缺权益资格接口）。
- 底部安全区写死 `padding-bottom: 60rpx`，未用 `SAFE_BOTTOM`；硬编码 11 处色值。

### 3. 寄回托管 / NFC 验真（`X_UTIL_CUSTODY_ORDER`、`X_UTIL_NFC`）
**纯 UI 差异**
- `pages/exchange/custody.uvue` 硬编码 10 处色值（含 `#FDECD3`、`#F3AD57`、`#A75C18`）；`pages/exchange/nfc.uvue` 硬编码 3 处色值。

### 4. 消息与私信（`H11`、`X_MESSAGES_CHAT`、`X_MESSAGES_CHAT_MORE`）→ `pages/message/index.uvue`、`pages/message/chat.uvue`
**纯 UI 差异**
- `pages/message/index.uvue`：私信行头像缺认证 `V` 标、时间左侧缺浅金 `LV8` 标签；硬编码 5 处色值。
- `pages/message/chat.uvue`：双方头像缺认证 `V` 标；输入栏左侧缺圆形 `+` 扩展按钮与藏品分享卡片消息样式（受限于后端私信仅支持文本且暂 404）；硬编码 4 处色值。

### 5. 通用弹窗与数字键盘支付密码（`X_UTIL_INFO` / `X_CONTEXT_INFO` / `X_ACTION_FEEDBACK` / `X_PASSWORD_PAY*`）
**纯 UI 差异**
- `components/pay-keypad/pay-keypad.uvue`：支付方式行右侧缺失 `>` 箭头图标（设计 `智付钱包 (6218) >`）；全文件硬编码 **22 处色值**。
- `components/notice-dialog/notice-dialog.uvue`：硬编码 `#ecfdf5`（已有 `$v4-success-soft`）且 0 个 `$v4-*` 变量。
