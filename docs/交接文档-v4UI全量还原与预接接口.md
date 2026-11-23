# 前端交接文档：Figma v4 全量 UI 还原、真机修复与预接接口

> **交接日期**：2026-11-23  
> **当前工作区**：`/Users/callen/projects/shuzicangpin-x_副本`（分支 `main`）  
> **最新本地提交**：`01ef754`（父提交 `1705c51`，共修改 111 个文件，+3623 / -2135 行）

---

## 一、仓库与合并状态（接手必看）

1. **已完成本地提交**：全部 UI 修复、真机 bug 修复、预接接口 UI 与对照文档均已提交到当前工作区的本地 `main` 分支（commit `01ef754`）。
2. **尚未推送 / 尚未合并到主项目目录**：
   - 未执行 `git push origin main`（待人工或有权限环境推送）。
   - 未合并到 `/Users/callen/projects/shuzicangpin-x`（主目录目前停在 `1705c51`，且工作区有旧版 `pages/market/item.uvue` 局部改动及未追踪的 `docs/v4-png-UI差异清单.md`）。
   - 如需将本次提交合并到 `/Users/callen/projects/shuzicangpin-x`，可在终端执行：
     ```bash
     cd /Users/callen/projects/shuzicangpin-x
     git stash push -u -m "pre-merge-v4" -- pages/market/item.uvue docs/v4-png-UI差异清单.md
     git fetch /Users/callen/projects/shuzicangpin-x_副本 main
     git merge --ff-only FETCH_HEAD
     ```
3. **请勿误提交历史删除文件**：`git status` 中存在大量历史遗留的 `D design/*.png`（旧版截图删除），本次提交刻意未暂存它们，后续提交也请避免 `git add -A` 误带入。
4. **本次新增的本交接文档**：`docs/交接文档-v4UI全量还原与预接接口.md` 为 `01ef754` 之后新写，如合并后需要一并入库，请单独补提交。

---

## 二、本轮都写了什么 / 修改了什么

### 1. 设计 Token 与基础工具
- `uni.scss`：新增 37 个 `$v4-*` 语义色变量，全仓 136 个 `.uvue` 文件已清零硬编码颜色与三段渐变。
- `utils/device.uts`：抬高悬浮胶囊底栏距底高度 `TABBAR_BOTTOM`（`SAFE_BOTTOM == 0` 时 `72rpx`，否则 `SAFE_BOTTOM + 24rpx`），并联动 `TABBAR_SPACE`，彻底避开安卓底部虚拟导航键。
- `static/images/community/c01-lv-gold.svg`、`static/images/community/c03-lv-bronze.svg`：按 Figma 原始矢量几何（与 `static/images/mine/u02-level.svg` 一致）新增金色（LV.5+）与铜色（LV.1–4）立体 V 翼星光等级徽章。

### 2. 全量 Figma v4 UI 还原（180 张画板差异清单 66/66 文件全部闭环）
- **导航栏与光晕接缝**：批量修复顶部 `:warm="true"` → `:glow="true"` 以及 21 处 `:neutral` / 默认导航栏接缝（统一 `:paper="true"` 或 `:white="true"`）。
- **交易结果与订单售后链路**：
  - `pages/order/result.uvue`：补齐文脉兑换成功页双按钮 `[查看积分记录, 查看本笔订单]`。
  - `pages/order/shop-detail.uvue`：文脉订单跳结果页正确透传 `kind=exchange`。
  - `components/purchase-sheet/purchase-sheet.uvue`、`pages/goods/detail.uvue`、`pages/exchange/index.uvue`：顶部拱形保障条统一升级为 4 列图标+文案条（`3D体验 / 兑换实物 / 藏品图鉴 / 七天无理由`）；商品详情结算弹窗加入 `sheetBodyMax` `scroll-view`。
  - `pages/market/item.uvue`：移除多余 `.status-shade`，恢复 50/50 并排「产品编号 / 存证证书」卡片、`<limit-tag>`、`24rpx` 圆角与动态 `SAFE_BOTTOM`。
  - `components/aftersale-order-summary/aftersale-order-summary.uvue`、`pages/aftersale/type.uvue`、`apply.uvue`、`progress.uvue`：全链路对齐 v4。
- **商城 / 藏品详情 / 社区 / 我的 / 侧边栏 / 任务 / 图鉴 / 邀请 / 榜单 / 设置**：
  - `pages/collection/detail.uvue`：藏品详情图改为全宽 `750rpx` 铺满、卡片 `24rpx` 圆角、`$v4-cream-bg` 信息条。
  - `components/post-item/post-item.uvue`、`pages/community/detail.uvue`、`pages/mine/index.uvue`、`components/side-drawer/side-drawer.uvue`、`pages/user/home.uvue`、`pages/market/detail.uvue`：全站 6 处统一接入立体 V 翼星光等级徽章 SVG；社区单图采用 `mode="widthFix"` + `max-height: 720rpx`（无灰边）；看图器 `pages/community/viewer.uvue` 移除 `max-height: 880rpx` 限制使竖图左右撑满。
  - `components/side-drawer/side-drawer.uvue`：移除旧版多余第 4 组菜单。
  - `pages/topic/index.uvue`：补齐底部「参与话题」悬浮按钮。
  - `pages/task/index.uvue`：补齐「本月已签 N / 30 天」进度文案。
  - `pages/market/deals.uvue`：价格统一接入 `thousands()` 千分位格式化。
  - `pages/settings/index.uvue`：退出登录按钮改为 `position: fixed; bottom: 0` 吸底。

### 3. 真机兼容与 UTS 规范修复
- **锁死一屏无法滚动修复**：移除 56 个滚动页面根节点上多余的 `.page { flex: 1; }`（在 uni-app x Vapor 模式下，根节点没有内层竖向 `<scroll-view>` 时写 `flex: 1` 会把页面高度锁死为一屏，导致无法下滑和触底翻页）。
- **iOS 闪退修复**：清除 `pages/ship/index.uvue`、`pages/verify/result.uvue` 模板里的 `!.` 强解包。
- **App 端时间轴竖线修复**：`pages/calendar/index.uvue`、`pages/exchange/logistics.uvue` 改用 `align-self: stretch` + 绝对定位竖线，解决单条/末条日程竖线塌陷不显示问题。
- **路由与 UTS 语法修复**：修复 `components/pay-password/pay-password.uvue` 无效路由 `/pages/settings/asset-password`；移除 `pages/market/wiki.uvue` 展开运算符；移除 `pages/calendar/index.uvue`、`pages/wenmai/index.uvue` 的 `Promise.all`。

### 4. 缺失 UI 预接（后端补字段即自动点亮）
- **类型与解析层**：`types/index.uts`、`api/collection.uts`、`api/handbook.uts`、`api/order.uts`、`api/shop.uts`、`api/message.uts`、`api/community.uts`。
- **已预接页面**：
  1. `pages/collection/detail.uvue`：买家叠层头像 +「已有 N 人购买」、权益条「实物权益」、创作者 V 标与立体 `V LV.N` 徽章。
  2. `pages/collection/mine-detail.uvue`：返回 `modelUrl` 时底部展示「3D 鉴赏」并跳 `/pages/common/model3d`。
  3. `pages/handbook/index.uvue`：已点亮链上编号牌（`displaySerial`）与创作者名（`creatorName`）。
  4. `pages/order/list.uvue`、`pages/order/detail.uvue`、`pages/order/shop-detail.uvue`：卖家/店铺头像与名称、金色链上编号牌、送达时间。
  5. `pages/message/chat.uvue`：藏品/商品分享卡片气泡（点击跳藏品详情）+ 输入栏左侧 `+` 展开面板（「分享藏品」「发送图片」）。
  6. `pages/user/home.uvue`：展示「点亮 N 件 · M 个系列」（复用 `getMyCollections('', 1, 50)` 的 `total`）。

### 5. 新增/更新的文档
- `docs/v4-png-UI差异清单.md`：180 张 Figma v4 画板全量审计清单。
- `docs/v4-png-UI修复进度.md`：逐模块修复记录与收口结果。
- `docs/v4-预接UI与接口字段对照.md`：所有预接 UI 的接口地址、可接受 JSON 字段别名与未返回时的降级逻辑。
- `docs/progress.md`：已同步追加本轮 UI 还原进度。

---

## 三、剩余问题与待办事项

### 1. 代码合并与推送（最高优先级）
- 本次 commit `01ef754` 仅在 `/Users/callen/projects/shuzicangpin-x_副本` 的本地 `main` 分支，需人工合并到 `/Users/callen/projects/shuzicangpin-x` 并 `git push origin main`。

### 2. 依赖后端补字段或新接口的功能
- **单字段自动点亮（前端已写完，等后端补字段）**：详见 `docs/v4-预接UI与接口字段对照.md` 中的 8 大模块（`buyerAvatars`/`buyerCount`/`hasPhysicalRights`/`creatorLevel`/`creatorVerified`/`modelUrl`/`displaySerial`/`creatorName`/`sellerName`/`sellerAvatar`/`deliveryTime`/`cardTitle` 等）。
- **需后端新增独立接口的功能**（详见 `docs/缺失接口清单.md`）：
  - 私信发送图片 / 发送藏品分享卡片（`pages/message/chat.uvue` `+` 面板已就绪，点击当前提示「即将开放」，等 `POST /api/message/send` 扩展消息类型后接入）。
  - 话题详情页与话题帖子列表（`pages/topic/index.uvue` 当前走 `api/topic.uts` 兜底）。
  - 社区帖子/评论的「个人认证」标签：接口已定义 `userAuthState`，测试环境账号普遍为 `0`，用 `userAuthState == 1` 的实名账号即可验证。

### 3. 真机回归待测项
> ⚠️ **编译前必做**：因 `uni.scss` 新增了 `$v4-*` 变量，在 HBuilderX 重新编译运行前，务必先删除 `unpackage/cache` 和 `unpackage/dist` 目录再重新打包。

建议在 iOS + Android 真机重点回归：
1. **滚动与触底加载**：社区、藏品集市、商城、订单列表、图鉴、发售日历、个人主页（确认移除了 `.page { flex: 1 }` 后滑动与上拉加载正常）。
2. **悬浮底栏与安全区**：Android 带底部虚拟导航键机型，确认悬浮 TabBar 不再与系统按键重叠。
3. **关键视觉细节**：6 处立体 V 翼等级徽章 SVG、社区单图 `widthFix` 与看图器竖图铺满、日历/物流时间轴单条竖线、藏品详情全宽图与购买弹窗 4 列保障条、订单详情与售后全流程。
4. **预接 UI 降级与点亮**：接口未返回新字段时页面无空白/报错；后端补字段后直接刷新验证自动点亮。

### 4. 不可破坏的业务与工程约束（接手 Agent 必读）
- **钱包体系**：严格只保留「平台钱包 + 汇付钱包」，不得按设计图新增其他第三方钱包通道。
- **uni-app x Vapor / UTS 硬约束**（见 `CLAUDE.md`）：
  - 仅单类名 CSS 选择器，严禁硬编码颜色（必须走 `uni.scss` 变量），`linear-gradient` 最多 2 个色标，禁用 `calc()` 和 `position: sticky`。
  - UTS 中禁用 `===` / `!==`、禁用对象/数组展开 `...`、禁用 `Promise.all`、模板中禁用 `x!.field` 强解包。
  - 普通滚动页根节点 `.page` **不要**加 `flex: 1`（除非内层有独立竖向 `<scroll-view>` 或属于全屏不滚动页）。
