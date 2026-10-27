# 花藏 · 数字藏品 App

uni-app x（uvue + UTS，蒸汽模式）一套代码，发布到 iOS、Android、HarmonyOS。只做前端，后端接口已存在。

## 运行

1. 用 **HBuilderX**（蒸汽模式要求：鸿蒙 5.0+、iOS 5.11+、Android 5.21+）导入本目录。
2. 菜单「运行 → 运行到手机或模拟器」，选择 Android / iOS / 鸿蒙设备。
3. 鸿蒙需安装 DevEco Studio，并在 `manifest.json` 中填写 `app-harmony.distribute.bundleName`。

## 目录

| 目录 | 说明 |
|---|---|
| `pages/` | 页面（首页、商城、社区、我的、登录注册、发售日历、公告等） |
| `components/` | 可复用组件（easycom 规则，免引入） |
| `api/` | 接口，按模块划分；每个函数注释里写了对应的后端接口 |
| `mock/` | 接口未就绪时的假数据 |
| `types/index.uts` | 数据类型定义 |
| `utils/` | 请求封装、登录态、校验、时间格式化等 |
| `config/env.uts` | 接口环境、按模块的 mock 开关 |
| `design/` | 设计稿（750 宽，1px = 1rpx） |
| `docs/api/` | 接口文档（Apifox 导出）及与设计稿的对照 `接口对照.md` |

## 开发约定

详见 [`CLAUDE.md`](CLAUDE.md)：设计稿规则、uvue 样式限制、UTS 写法、注释要求、接口联调说明、当前进度。

## 接口联调

- 当前环境：外网测试地址 `https://h5.dingdingmen.com.cn/test-api`；内网测试地址 `http://10.239.158.40:8099`（手机需同网络 / VPN）保留备用；原测试环境 `http://115.159.226.64/prod-api` 保留备用（切换见 `config/env.uts` 的 `CURRENT_ENV`）。
- 已接真实接口：登录注册、用户信息、首发 / 商城 / 发售日历 / 藏品详情与购买、藏品集市（寄售 / 求购 / 批量）、我的藏品与转赠、社区、关注粉丝、收藏、订单、钱包、签到、图鉴、邀请、榜单、公告、协议、藏馆收益、文脉积分（代币接口）、版本更新。
- 仍为假数据（后端暂无接口）：按模块开关见 `config/env.uts` 的 `MOCK_xxx`，接口约定见 `docs/缺失接口清单.md`，待测事项见 `docs/待联调清单.md`。
- 开发环境控制台会打印 `[API]` 请求日志，联调问题请附上这段日志。
- 测试环境为 HTTP，根目录 `AndroidManifest.xml`、`Info.plist` 临时放开了明文请求，后端切 HTTPS 后删除。
