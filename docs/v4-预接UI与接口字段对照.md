# v4 预接 UI 与接口字段对照文档

> 本文档记录**前端已按 Figma v4 设计图全部写好 UI 并做好容错解析**、但当前后端接口尚未返回对应字段（或后端尚在开发中）的模块。  
> **自动对接机制**：后端只要在对应接口的响应 JSON 中补上表格中的任意一个字段名（前端已用 `jStrAny / jNumAny / jBoolAny / parseImages` 做了多别名兼容），前端**无需再改代码**即可自动点亮对应 UI；接口暂未返回时，页面自动隐藏该区块或回退到默认文案，不影响现有流程。

---

## 一、已预接 UI 清单（后端补字段即自动生效）

### 1. 藏品详情页（`M04`）— 买家头像、实物权益、创作者等级/认证

- **前端文件**：`pages/collection/detail.uvue`、`api/collection.uts`、`types/index.uts`（`LaunchDetail`）
- **对接接口**：`GET /api/collection/detail/{id}`（或当前发售详情接口）

| UI 区块 | 前端类型字段 | 后端可返回字段名（任选其一） | 类型 / 取值 | 未返回时降级行为 |
| --- | --- | --- | --- | --- |
| 叠层买家头像 | `buyerAvatars` | `buyerAvatars` | `string[]`（头像 URL 数组，最多展示前 4 个） | 隐藏头像组 |
| 已购人数文案 | `buyerCount` | `buyerCount` / `soldCount` / `buyUserCount` | `number`（> 0 显示「已有 N 人购买」） | 隐藏该行 |
| 权益保障条「实物权益」 | `hasPhysicalRights` | `hasPhysicalRights` / `physicalRights` / `canExchangePhysical` | `boolean` / `0\|1` | 仅展示「防伪溯源 · 区块链存证 · 藏品图鉴」 |
| 创作者头像 V 标 | `creatorVerified` | `creatorVerified` / `creatorAuth` / `creatorAuthState` | `boolean` 或 `1`（已认证） | 不显示右下角 V 标 |
| 创作者立体 `V LV.N` 徽章 | `creatorLevel` | `creatorLevel` / `authorLevel` | `number`（> 0 显示 `LV.N`，>=5 金色徽章，否则铜色徽章） | 不显示等级徽章 |

---

### 2. 我的藏品详情页（`U08`）— 3D 鉴赏入口

- **前端文件**：`pages/collection/mine-detail.uvue`、`api/collection.uts`、`types/index.uts`（`OwnedItemDetail`）
- **对接接口**：`GET /api/user/collection/detail/{itemId}`（个人持有藏品详情）

| UI 区块 | 前端类型字段 | 后端可返回字段名（任选其一） | 类型 / 取值 | 未返回时降级行为 |
| --- | --- | --- | --- | --- |
| 底部「3D 鉴赏 / 滑动旋转 · 查看器身纹饰」卡片（点击进入 `/pages/common/model3d`） | `modelUrl` | `modelUrl` / `model3dUrl` / `glbUrl` / `threeDUrl` | `string`（GLB 模型 URL） | 不显示 3D 鉴赏卡片，保留原上链信息与转赠/寄售操作 |

---

### 3. 藏品图鉴页（`U15`）— 已点亮编号牌 & 创作者名

- **前端文件**：`pages/handbook/index.uvue`、`api/handbook.uts`、`types/index.uts`（`HandbookItem`）
- **对接接口**：`GET /api/handbook/list`（图鉴列表）

| UI 区块 | 前端类型字段 | 后端可返回字段名（任选其一） | 类型 / 取值 | 未返回时降级行为 |
| --- | --- | --- | --- | --- |
| 已点亮卡片内链上编号牌 | `displaySerial` | `displaySerial` / `serial` / `serialNo` | `string`（如 `#0018/500`） | 仅显示「已点亮」角标 |
| 卡片下方创作者名 | `creatorName` | `creatorName` / `authorName` / `artistName` | `string` | 隐藏创作者行 |

---

### 4. 藏品订单列表 & 详情（`P05` / `P14`）— 卖家信息、链上编号、预计送达

- **前端文件**：`pages/order/list.uvue`、`pages/order/detail.uvue`、`api/order.uts`、`types/index.uts`（`CollectionOrder`）
- **对接接口**：`GET /api/order/list`、`GET /api/order/detail/{id}`

| UI 区块 | 前端类型字段 | 后端可返回字段名（任选其一） | 类型 / 取值 | 未返回时降级行为 |
| --- | --- | --- | --- | --- |
| 卖家/发行方头像 | `sellerAvatar` | `sellerAvatar` / `merchantAvatar` / `shopAvatar` / `creatorAvatar` | `string`（URL） | 不显示头像 |
| 卖家/发行方名称 | `sellerName` | `sellerName` / `merchantName` / `shopName` / `creatorName` | `string` | 列表回退「集市购买 / 首发购买」；详情回退默认来源 |
| 商品下方金色链上编号牌 | `displaySerial` | `displaySerial` / `serial` / `serialNo` | `string` | 隐藏编号牌 |
| 订单信息「送达时间」 | `deliveryTime` | `deliveryTime` / `estimatedDelivery` / `expectDeliveryTime` | `string` | 隐藏该行 |

---

### 5. 实物 / 文脉订单列表 & 详情（`P05` / `P14`）— 店铺信息、编号牌、送达时间

- **前端文件**：`pages/order/list.uvue`、`pages/order/shop-detail.uvue`、`api/shop.uts`、`types/index.uts`（`ShopOrder`）
- **对接接口**：`GET /api/shop/order/list`、`GET /api/shop/order/detail/{id}`

| UI 区块 | 前端类型字段 | 后端可返回字段名（任选其一） | 类型 / 取值 | 未返回时降级行为 |
| --- | --- | --- | --- | --- |
| 店铺/商家头像 | `sellerAvatar` | `sellerAvatar` / `shopAvatar` / `merchantAvatar` / `creatorAvatar` | `string`（URL） | 不显示头像 |
| 店铺/商家名称 | `sellerName` | `sellerName` / `shopName` / `merchantName` / `creatorName` | `string` | 回退「文脉兑换 / 花藏商城」 |
| 商品下方金色编号牌 | `displaySerial` | `displaySerial` / `serial` / `serialNo`（支持挂在订单根对象或首件商品对象上） | `string` | 隐藏编号牌 |
| 订单信息「送达时间」 | `deliveryTime` | `estimatedDelivery` / `expectDeliveryTime` / `deliveryTip` | `string` | 隐藏该行 |

---

### 6. 私信聊天页（`X_MESSAGES_CHAT` / `X_MESSAGES_CHAT_MORE`）— 藏品分享卡片 & `+` 扩展面板

- **前端文件**：`pages/message/chat.uvue`、`api/message.uts`、`types/index.uts`（`ChatMessage`）
- **对接接口**：`GET /api/message/chat`（私信列表）

| UI 区块 | 前端类型字段 | 后端可返回字段名（任选其一） | 类型 / 取值 | 未返回时降级行为 |
| --- | --- | --- | --- | --- |
| 藏品/商品分享卡片气泡（封面、标题、编号、价格，点击跳转藏品详情） | `cardTitle`<br>`cardImage`<br>`cardPrice`<br>`cardSerial`<br>`cardId` | `cardTitle` / `collectionName` / `goodsName`<br>`cardImage` / `collectionImage` / `goodsImage`<br>`cardPrice` / `price`<br>`cardSerial` / `displaySerial`<br>`cardId` / `collectionId` / `goodsId` | `string` | `cardTitle` 为空时按普通文本气泡渲染 |
| 输入栏左侧 `+` 展开面板（「分享藏品」「发送图片」） | 前端已就绪 | 需后端新增发送卡片消息 / 图片消息参数（当前点击提示「即将开放」，支持后端补接口后在 `sendChat` 中直接透传） | — | 面板可正常展开/收起 |

---

### 7. 社区帖子 & 评论（`C01` / `C02` / `C03`）— 等级徽章 & 个人认证标签

- **前端文件**：`components/post-item/post-item.uvue`、`pages/community/detail.uvue`、`api/community.uts`、`types/index.uts`（`Author` / `PostComment`）
- **对接接口**：`GET /api/post/list`、`GET /api/post/detail/{id}`、`GET /api/post/comment/list`

| UI 区块 | 前端类型字段 | 后端可返回字段名（任选其一） | 类型 / 取值 | 说明 |
| --- | --- | --- | --- | --- |
| 立体 `V LV.N` 等级徽章 | `author.level` / `comment.level` | `userLevel` / `level` / `vipLevel` / `memberLevel` | `number`（1–8；>=5 金色，否则铜色） | OpenAPI 已定义 `userLevel`，账号有等级即自动展示 |
| 「个人认证」标签 | `author.verified` / `comment.verified` | `userAuthState` / `authState` / `verified` | `1` 或 `true` | 测试账号当前多为 `0`，实名认证账号（`userAuthState == 1`）自动展示 |

---

### 8. 个人主页（`U07`）— 点亮件数与系列数

- **前端文件**：`pages/user/home.uvue`
- **数据来源**：复用 `getOwnedCollectionCount()` 与 `getMyCollections('', 1, 50)` 的 `total` 字段
- **显示效果**：当 `litSeriesCount > 0` 时自动显示「点亮 N 件 · M 个系列」；否则仅显示「点亮 N 件」。

---

## 二、仍待后端独立提供接口的模块（见 `docs/缺失接口清单.md`）

以下功能涉及独立后端接口或业务规则，不在单字段自动点亮范围内，后续后端出接口时按 `docs/缺失接口清单.md` 逐项接入：

1. **私信发送图片 / 发送藏品卡片**：`POST /api/message/send` 扩展消息类型（`msgType: 'image' | 'card'`）及对应字段。
2. **话题详情页接口**（`pages/topic/index.uvue`）：当前走 `api/topic.uts` 兜底/占位，后端提供话题详情与话题下帖子列表接口后替换即可。
3. **钱包体系**：按业务约束，前端**仅保留平台钱包与汇付钱包**（不包含设计图中的多余第三方钱包通道）。

---

## 三、联调自检建议

1. 后端在任意上述接口补齐字段后，无需发版改前端，直接刷新对应页面即可看到 UI 自动点亮。
2. 若后端最终字段名与上表别名均不一致，只需在对应 `api/*.uts` 的 `jStrAny / jNumAny / jBoolAny` 数组中追加一个别名即可，无需改动 `.uvue` 模板或样式。
