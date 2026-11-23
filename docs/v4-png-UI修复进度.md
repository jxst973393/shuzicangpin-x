# Figma v4-png UI 差异修复进度与交接文档

> **对照基准**：`docs/v4-png-UI差异清单.md`
> **更新时间**：2026-11-21
> **当前总体进度**：**全部已完成（100%）** — 清单目标 **66 / 66 个文件** + 额外扫尾 **5 个文件**（共 71 个 `.uvue` + `uni.scss`）；全项目 136 个 `.uvue` 文件静态核验：**硬编码 CSS 色值 0 处、3 色以上渐变 0 处、`===`/`!==` 0 处、`calc()`/`sticky` 0 处、缺失静态图片路径 0 处**。

---

## 一、各模块完成状态总览

| 模块 | 状态 | 涉及文件数 | 说明 |
| --- | --- | --- | --- |
| **0. 全局变量（`uni.scss`）** | ✅ 已完成 | 1 | 补充 `$v4-chip-bg`、`$v4-wenmai-price`、`$v4-consign-border`、`$v4-cert-start/end` 等 36 行 `$v4-*` 语义色 |
| **1. 集市与核心页（清单第二节）** | ✅ 已完成 | 10 | 含 P0 #2/#4；`market/item`、`market/wiki`、`order/batch`、`market/listing`、`community/viewer`、`home/index`、`nav-search`、`market/detail`、`login/account`、`form-row` |
| **2. 商城与结算（清单第三节）** | ✅ 已完成 | 14 | 含 P0 #1 `result.uvue`、P0 #3 `purchase-sheet.uvue` 及 `pages/goods/detail.uvue`（M03/M06/M07/M08 弹层）全部 14 个文件 |
| **3. 订单与售后（清单第四节）** | ✅ 已完成 | 9 | 含 P0 #1 `shop-detail.uvue`、P0 #2、P0 #5；`order/list`、`order/detail`、`order/shop-detail`、`exchange/logistics`、`address/index`、`aftersale-order-summary`、`aftersale/type`、`aftersale/apply`、`aftersale/progress` |
| **4. 社区与权益服务（清单第五、七节）** | ✅ 已完成 | 15 | 含 P0 #6；`post-item`、`topic/index`、`community/detail`、`community/publish`、`topic-sheet`、`collection/transfer`、`transfer/detail`、`exchange/index`、`exchange/cards`、`exchange/custody`、`exchange/nfc`、`message/index`、`message/chat`、`pay-keypad`、`notice-dialog` |
| **5. 我的与个人主页（清单第六节）** | ✅ 已完成 | 18 | 含 54 处硬编码清理（`museum`）、37 处（`wallet`）等全部 18 个文件：`side-drawer`、`mine/index`、`collection/mine-detail`、`wallet/index`、`coupon/index`、`user/home`、`settings/index`、`settings/account`、`user/realname`、`museum/index`、`task/index`、`task/rewards`、`handbook/index`、`rank/index`、`invite/index`、`invite/records`、`invite/rewards`、`wenmai/points` |

---

## 二、已完成的核心修复明细

### P0 项（全部 6 项已完成）
1. **兑换完成页按钮错位 + 文脉跳转参数**：
   - `pages/order/result.uvue`：`kind == 'exchange'` 底部按钮改为 `[查看积分记录, 查看本笔订单]` 并补齐订单详情跳转、动态 `SAFE_BOTTOM`。
   - `pages/order/shop-detail.uvue`：文脉订单支付后传参由 `kind=pay` 改为 `kind=exchange`（附 `source=文脉专区`）。
2. **顶部导航与暖金渐变色带断层**：
   - `pages/order/batch.uvue`、`pages/order/detail.uvue`、`pages/order/shop-detail.uvue`、`pages/market/listing.uvue`、`pages/aftersale/progress.uvue`、`pages/transfer/detail.uvue`、`pages/exchange/custody.uvue` 全部由 `<page-nav :warm="true" />` 改为 `:glow="true"`，并与 `$v4-glow-warm → $v4-page-bg-warm` 无缝衔接。
3. **数字首发购买弹窗升级 v4**：
   - `components/purchase-sheet/purchase-sheet.uvue`：全量替换旧 `$color-*` 为 `$v4-*`，补齐顶条 Grip、标题栏、顶部暖金保障条、白底圆角卡片、56rpx 步进器与支付方式黑框/黑圆勾选中态。
4. **集市单件详情 `H10` 精调**：
   - `pages/market/item.uvue`：移除 `.status-shade` 实色黑带遮罩；升级 3D 展示胶囊（`m04-cube.svg` + 50rpx）；复用 `<limit-tag>`；区分产品编号/存证图标与链上渐变编号牌；持有者头像 80rpx + V 标 + 矢量箭头；标题/字号/阴影统一 v4；底栏改用动态 `SAFE_BOTTOM`。
5. **售后摘要卡 / 申请页 / 进度页**：
   - `components/aftersale-order-summary/aftersale-order-summary.uvue`：补齐卖家头像/昵称/`>` 与链上编号牌。
   - `pages/aftersale/apply.uvue`：仅退款补齐「货物状态」红 `*` + 右箭头 + 交互选择；表单卡下方新增「最多可退 ¥xx，含运费 ¥0.00」；凭证改为「选填 / 最多 3 张」并移除强校验；`P13` 寄件地址卡去除重复内标题。
   - `pages/aftersale/progress.uvue`：原单卡复用 `<aftersale-order-summary>`；新增底部原路退回提示行；主按钮文案改为「查看申请资料」。
6. **话题最新页底部按钮**：
   - `pages/topic/index.uvue`：`X_TOPIC_LATEST` 补齐底部悬浮「参与话题」按钮（叠加 `SAFE_BOTTOM`），右上角切换为分享图标，接入 `@follow` 与 `:heart-follow="true"`。

### P1 项（已落地要点）
- **集市与核心**：`wiki.uvue` 筛选确认按钮实时命中数 `确认（N）` 与直角抽屉底边；`viewer.uvue` 单图隐藏圆点与 `64rpx` 留白；`home/index` + `nav-search` 高度/间距/涨跌角标防截断；`market/detail` 模板调用 `thousands()` 与去末行底线；`login/account` 修复登录按钮 `8rpx` 跳动、`form-row` 右侧字色加深。
- **商城（14/14）**：`mall/index`、`goods-card`、`price-text`、`limit-tag`、`tab-switch` 悬浮胶囊角标/价格排版/阴影规范；`wenmai/index` 消除 3 色渐变与卡片圆角阴影；`brand/index` 价格胶囊提亮对比度；`collection/detail` 独立圆角白卡、M10 发售历程弹窗纠偏；`goods/detail` 卡片圆角 `32rpx`、标题 `40rpx`、标签「实体藏品」、发行第 4 列「规格」、配送 48h 文案与箭头、M06 底对齐与去双分割线、M07/M08 弹层顶部暖金保障条 + `$v4-scrim` + 56rpx 步进器 + 支付黑框黑勾；`cart/index` 结算括号按勾选总件数计算；`cart/confirm` 支付选中勾与动态 `SAFE_BOTTOM`；`share-poster` 遮罩 `0.55` 与默认文案/布局对齐。
- **订单与地址**：`order/list` 4 色交付标签、Tab 高度/对齐、倒计时「自动取消」与按钮组合；`order/detail` & `order/shop-detail` 各状态 Hero 文案/副文案、卡内按钮与底栏防挤压；`exchange/logistics` 副标题显示真实订单号、修复时间轴 `6rpx` 断线；`address/index` 4 行表单（地址带定位图标）与纯白选中态。
- **社区与权益服务**：`post-item` 迁 `$v4-*` 与 `♡ 关注`；`collection/transfer` 补「邮寄」标签；`exchange/index` 补顶部保障条与创作者名；`exchange/cards` 补「可用权益卡（N）」「可兑换」胶囊与动态 `SAFE_BOTTOM`；`message/index` & `chat` 补头像 V 标与 LV 标签；`pay-keypad` 补支付方式行 `>` 箭头。
- **我的**：`side-drawer` 补更新日期/在线提示与黑底金字 LV 标；`mine/index` 去资产小眼睛、改占位文案、动态复用 `<post-item>`；`collection/mine-detail` 补系列胶囊；`wallet/index` 补「开通钱包，购买更方便」；`coupon/index` 精简为 3 Tab 带数量与文案修正；`user/home` 去多余入口/Tab 与统一本人动态卡；`settings/account` 补头像 V 标、手机号 `138 **** 1234` 与 `0.55` 遮罩；`museum` 补「个」单位与链条图标；`task` 补 3 态奖励胶囊；`handbook` 升级编号牌；`rank` 补副标题；`invite` 按钮改「下载图片」；`wenmai/points` 补来源副标题。

---

## 三、已完成静态校验 & 真机回归提示

### 1. 全量静态扫描结果（136 个 `.uvue` 文件）
- 锁死 1 屏高度的 `.page { flex: 1 }` 页面：**0 个**（已批量修复 56 个滚动页，含 `pages/community/index.uvue`）
- 模板强制解包 `!.`（iOS 闪退风险）：**0 处**（已修复 `pages/ship/index.uvue`、`pages/verify/result.uvue`）
- 弹层/底栏遮挡与留白：已为 `pages/goods/detail.uvue` 下单弹层补齐 `<scroll-view class="sheet-body">`，为 `topic/index`、`order/detail`、`order/batch`、`transfer/detail`、`verify/result` 动态叠加 `SAFE_BOTTOM`，为 `collection/transfer`、`cart/confirm`、`exchange/custody`、`order/result` 的 `<scroll-view>` 末尾补齐底部占位；已修正 `pages/message/chat.uvue` 顶部导航高度偏移（`88rpx → 100rpx`）与 `:paper="true"`
- 硬编码 CSS 色值（排除注释）：**0 处**（已顺带清理额外 5 个扫尾文件：`components/reason-sheet/reason-sheet.uvue`、`components/setting-cell/setting-cell.uvue`、`pages/market/index.uvue`、`pages/product/list.uvue`、`pages/settings/pay-password.uvue`）
- 3 色以上 `linear-gradient`：**0 处**
- `<script>` 中 `===` / `!==`：**0 处**
- `<style>` 中 `calc()` / `position: sticky`：**0 处**
- `<template>` 中缺失 `/static/...` 图片路径：**0 处**

### 2. 编译与提交前提醒
- **重要（`uni.scss` 缓存）**：本次在 `uni.scss` 新增了 37 行 `$v4-*` 变量，HBuilderX 运行前如报 `Undefined variable`，需删除 `unpackage/cache` 和 `unpackage/dist` 后重新编译运行。
- 注意：`git status` 中存在此前已被删除的旧 `design/*.png` 文件（非本轮操作），提交时只 `git add` 本轮修改的 `uni.scss`、`components/`、`pages/`、`docs/`，不要误提交无关删除。
- 建议真机/模拟器重点回归 6 项 P0 页面（兑换结果页、订单/售后暖金渐变页、数字首发购买弹窗、集市单件详情、售后申请与进度、话题最新页）并同步更新 `docs/progress.md`。

---

## 四、已知业务/接口限制（按项目约定保留，请勿误改）
- 钱包仅保留平台钱包 + 汇付钱包，不展示微信支付/易宝钱包/脱敏卡号。
- 无后端接口/字段项（如品牌店铺接口、文脉列表接口 404、订单卖家信息/链上编号/删除接口、3D 模型资源、作者等级 `LV8`、权益资格接口、私信卡片消息等）均保留现有兼容降级逻辑。
