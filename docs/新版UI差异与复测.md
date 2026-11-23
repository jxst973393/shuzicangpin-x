# 新版 UI 差异与复测清单

当前验收以 `design/figma/v4/` 原图与模拟器同状态截图为准。以下历史记录属于导出包核对，需逐项按仓库 v4 原图复验。

## 已用仓库 v4 原图复拍

退货原因弹窗对照 `design/figma/v4/订单与售后-15.png`（未选）和 `订单与售后-23.png`（已选）。两张原图的可见手机区域均为约 375 × 812 点，底部还有黑色填边。模拟器以相同宽度展示组件，使用临时样例打开两种状态，未提交售后。弹层顶边已从 y=276 校正到 280，与原稿一致；底部按钮从 y=724 校正到 734。按纯色像素边界测量，两张运行图的卡片和按钮与原稿仍有约 1 点边缘差。

![左为仓库 v4 原稿，右为模拟器，上方未选，下方已选](UI核对/v4-退货原因.png)

### 本机号码一键登录

[登录-01 原稿、修改前与修改后](UI核对/v4-本机号码登录.jpg)。375 × 812 点模拟器使用脱敏号码预取样例进入。品牌字标的左边缘和投影此前被裁掉，现已按 v4 原图恢复，且使用透明底衔接页面渐变。主按钮实测从 (32, 382) 到 (343, 426)，与稿相同。另复拍登录-02 至 05 验证共用字标的位置。运营商真实取号待支持的设备验证。

### 登录、设置和通用弹窗

设计文件均取自本仓库 `design/figma/v4/`。运行图来自 375 点宽 iOS 模拟器。下表的坐标以页面左上角为原点，弹窗独立稿以面板为原点。已填写表单使用临时样例手机号、验证码、协议勾选状态及倒计时，没有发送短信或提交登录。退出和通用弹窗使用组件预览状态。

| v4 原图 | 模拟器对照结果 |
|---|---|
| 登录-02.png | 密码空表单的短信行由现行接口要求，主按钮比稿低 51 点。 |
| 登录-03.png | 验证码空表单主按钮位于 x=32、y=411，尺寸 311 × 44 点，与原稿一致。 |
| 登录-04.png | 已按稿将填完密码后的按钮间距比空表单增加 6 点。受必填短信行影响，按钮 y=468，稿为 417。 |
| 登录-05.png | 修正填写后的按钮间距，改后按钮位于 x=32、y=415，尺寸 311 × 44 点，与稿一致。 |
| 我的-20.png | 通用设置两组、两个开关。设计与运行均为黑色开启轨道，纵向边缘约 1 点差。 |
| 我的-34.png | 调整退出弹窗顶部、说明和底部留白，面板实测 295 × 154 点，与稿同尺寸。顶边 y=329，设计稿 y=330。 |
| 通用弹窗-01.png | 操作说明底部面板，主按钮 335 × 44 点，面板横向留白 20 点。 |
| 通用弹窗-02.png | 操作完成居中卡片宽 320 点，按钮宽 272 点、高 44 点。 |
| 通用弹窗-03.png | 分段说明底部面板，主按钮 335 × 44 点，距面板内容底边 20 点，系统安全区另计。 |

[登录四种状态对照](UI核对/v4-登录.png) · [设置与通用弹窗五种状态对照](UI核对/v4-设置与通用弹窗.png)。每行左边为 v4 原图、右边为运行截图，排列顺序与表格相同。

### 售后申请表单

| v4 原图（订单与售后） | 入口与状态 | 已按稿调整 |
|---|---|---|
| 06、24 | 订单详情 → 申请售后 → 换货，未填及已填 | 寄件与收货地址分行；收货地址相同时显示「同寄件地址」。 |
| 07、25 | 同入口 → 仅退款，未填及已填 | 退款上限提示、两位小数、凭证说明和已上传数量。 |
| 08、27 | 同入口 → 退货退款，未填及已填 | 表单行高、退货说明、地址卡和提交区留白。 |

每组按未填页首、未填页尾、已填页首、已填页尾排列。左列是 375 像素宽的设计图，右列是 375 点宽的 iOS 模拟器运行图。长设计稿与滚动页面按页首或页尾分别对齐。订单、联系方式和凭证使用本地样例；货物状态来自样例订单。系统状态栏、商品图及已上传图片的删除按钮在对照图中仍可见差别。键盘弹出后录入长文本、相册权限和真实售后提交待测。

[换货两态](UI核对/v4-申请换货.jpg) · [仅退款两态](UI核对/v4-申请退款.jpg) · [退货退款两态](UI核对/v4-申请退货退款.jpg)

### 售后类型与资料弹窗

以 375 点宽的 iOS 模拟器复拍。每张并排图从左到右为仓库原稿、修改前、修改后。订单状态跟随样例订单，照片使用已授权图片列表的样例数据。

| v4 原图 | 入口 | 实测 |
|---|---|---|
| [订单与售后-01](UI核对/v4-订单与售后-01.jpg) | 订单详情 → 申请售后 | 订单卡右上展示配送方式与订单状态。校正类型说明和卡片位置，页尾 y=750 的底色由 #F7F5F2 改为 #FAFAF9。 |
| [订单与售后-28](UI核对/v4-订单与售后-28.jpg) | 申请退货退款 → 未选原因 → 提交申请 | 面板顶边由 y=439 调到设计图的 y=388。原因与照片均空时提示两项待补充，照片保持选填。 |
| [订单与售后-29](UI核对/v4-订单与售后-29.jpg) | 申请退货退款 → 上传凭证 | 面板顶边由 y=370 调到设计图的 y=343。复拍覆盖最近照片六张、已选一张，核对计数、选中描边、三列间距及底部按钮。 |

真机相机、系统相册授权、取消后重选以及实际上传仍待测试。

### 售后进度页

三张图均从申请提交成功后的页面入口复拍，宽度 375 点。每张对照图从左至右为 v4 原图、修改前、修改后。调整了步骤条、申请信息卡、底部按钮和提示文案。

| 原图 | 核对状态 |
|---|---|
| [订单与售后-18](UI核对/v4-订单与售后-18.jpg) | 换货：原订单金额、等待商家处理、换货完成前的提示。 |
| [订单与售后-22](UI核对/v4-订单与售后-22.jpg) | 退货退款：四步流程、申请金额、商家同意后的寄回期限。 |
| [订单与售后-26](UI核对/v4-订单与售后-26.jpg) | 仅退款：三步流程、两位小数金额及原路退款说明。 |

订单封面、卖家和单号使用本地样例。截图使用样例提交时间；实际申请记录提交成功的本地时间。样例未返回售后编号，页面以「—」显示。商家后续处理状态与真实提交回执待接口联调。

### 商城及订单支付结果

以下五组图从左到右是 v4 原图、修改前、修改后，运行图均为同一台 375 点宽的 iOS 模拟器。使用本地结果页参数分别设置数量、交付方式、订单来源和状态，封面来自本地样例。五张稿的商品卡和操作区位置相同，已校正成功图标、标题、商品卡与按钮之间的间距。

| 设计及复拍 | 对照状态 | 次按钮 |
|---|---|---|
| [商城-16](UI核对/v4-商城-16.jpg) | 商城数字购买，编号分配中 | 继续浏览 |
| [商城-17](UI核对/v4-商城-17.jpg) | 商城实物购买，等待发货 | 继续浏览 |
| [商城-18](UI核对/v4-商城-18.jpg) | 购物车数字商品，两份 | 继续浏览 |
| [商城-19](UI核对/v4-商城-19.jpg) | 文脉兑换，实付单位为文脉 | 查看积分记录 |
| [订单与售后-36](UI核对/v4-订单与售后-36.jpg) | 从待付款订单完成支付 | 我的订单 |

待付款订单的次按钮已改为打开订单列表，主按钮保留查看本笔订单。实物商品直接购买会向订单详情传递购买来源，结果页使用已确认订单的状态和真实编号。上述截图仅验证结果页渲染；纯数字购物车仍需确认结算接口，真实交易与收银台回跳待联调。

### 集市寄售发布、出售成功和处理记录

375 点宽 iOS 模拟器使用本地藏品与求购单复拍。每组三列分别为仓库 v4 原图、修改前、修改后。

| 原图 | 核对结果 |
|---|---|
| [集市-24](UI核对/v4-藏品集市与市场-24.jpg) | 寄售发布页的商品卡、明细和两个按钮已按共同结果页排版；寄售入口传递两位小数挂牌价，收款账户显示汇付钱包。 |
| [集市-29](UI核对/v4-藏品集市与市场-29.jpg) | 出售成功弹窗从左下移至正中，商品与费用明细合入灰底卡，两个按钮等宽。以 x=100 测量，面板白底起止 y=186–625，与原图相同。成交价 199.00、费用 4.98 时，展示净额 194.02。 |
| [集市-30](UI核对/v4-藏品集市与市场-30.jpg) | 处理记录页补齐头部渐变，校正卡片和行间距，按钮固定在安全区上方。回执有 createTime 时传入记录页。 |

复拍未提交寄售或出售。封面与钱包数据使用本地样例；成功弹窗后的求购列表为样例空态。真实交易回执及后台结算金额仍需联调。

### 发布求购、确认出售及资产管理密码

复拍入口为市场详情的「发布求购」及「当前求购 → 出售 → 确认出售」。每组三列分别为 v4 原稿、修改前和修改后的 375 点宽模拟器截图。

| 设计稿 | 核对结果 |
|---|---|
| [集市-26](UI核对/v4-藏品集市与市场-26.jpg) | 调整表单和钱包卡片圆角、底部按钮留白；在售数量读取市场总数，样例有 142 件，当前页仅加载 1 条。 |
| [集市-27](UI核对/v4-藏品集市与市场-27.jpg) | 校正收款账户卡，去掉原来的「可用 ¥已开通」。有藏品编号时显示编号牌。渠道仅展示汇付钱包，因此面板短于带微信选项的原稿。 |
| [集市-28](UI核对/v4-藏品集市与市场-28.jpg) | 密码卡下方保留本次出售的信息；显示扣费后的预计到账、收款账户和「忘记资产管理密码？」。取消回到确认面板。 |

样例成交金额 199.00、费用 4.98，确认页和密码页均展示净额 194.02。密码格用四个样例圆点复拍。尚未验证真实键盘、账户余额、编号字段和真实交易提交。

### 集市单件、批量购买成功页

使用本地已完成的二级订单样例，从订单详情的支付结果入口进入，375 点宽 iOS 模拟器复拍。每组三列依次为仓库 v4 原图、修改前和修改后。

| 原图 | 对照结果 |
|---|---|
| [集市-18](UI核对/v4-藏品集市与市场-18.jpg) | 批量成功页按回执逐份展示藏品名称、编号、单价。两件各 199 元时实付 ¥398.00，末行状态为绿色。无明细的旧回执沿用汇总布局。 |
| [集市-20](UI核对/v4-藏品集市与市场-20.jpg) | 单件成功页收到真实编号时显示链上编号牌，实付金额保留两位小数，底部为「前往集市」。 |

本地样例验证了字段传递和渲染。当前 OpenAPI 对订单详情的响应未声明属性，批量成交的逐份字段仍待真实回执确认。测试未发起购买。

### 批量订单的明细与汇总

| 入口 | v4 原图与模拟器复拍 | 检查内容 |
|---|---|---|
| 我的订单 → 已完成二级批量订单 | [订单与售后-03](UI核对/v4-订单与售后-03.jpg) | 三行各 199 元，各自显示编号。商品总价和实付均为 597.00 元。页尾另截成交时间与删除入口。 |
| 批量购买成功 → 查看本笔订单 | [藏品集市与市场-19](UI核对/v4-藏品集市与市场-19.jpg) | 两件汇总为 398.00 元，核对编号、数量、账户及底部「我的订单」「我的藏品」。 |

样例订单仅在隔离模拟器内使用。订单与售后-03 是长图，页尾按固定操作栏对齐。真实回执缺少逐件明细时显示汇总，删除入口目前提示暂未开放。

### 支付密码键盘

[通用密码输入-01、02 对照图](UI核对/v4-通用支付密码.jpg)按原稿的面板区域裁切。左列为 v4，中列为修改前，右列为修改后。375 点宽模拟器从实物待付款订单详情展示键盘，分别使用空密码和三位样例。已核对六格位置、当前格描边、金额宽度、关闭和钱包图标、键盘分隔线与安全区底色。采样确认当前格底色为 #F9F7F4，普通格为 #F3F3F5。优惠、返积分和支付账户使用样例文字以匹配稿内状态；真实订单的优惠与返积分明细仍待接口核实。本轮核对范围为面板本身。

### 消息与私信

| v4 设计图与运行图 | 核对内容 |
|---|---|
| [消息-01](UI核对/v4-消息-01.jpg) | 修正分类卡片边距、未读数和内容不足一屏时的背景。私信行使用回执中的等级和认证状态。 |
| [消息-02](UI核对/v4-消息-02.jpg) | 校正文本气泡、发送键、藏品卡片宽高和价格颜色，卡片与上一条消息对齐。 |
| [消息-03](UI核对/v4-消息-03.jpg) | 展开后显示「照片」，短会话最后一条贴近输入栏，展开按钮变为浅金底。 |

三张运行图均为 375 点宽 iOS 模拟器，本地响应提供会话、文字与卡片。样例头像、封面与系统状态栏随环境变化。私信接口和照片发送仍待后端联调。

### 设置首页和隐私设置

| 入口 | 实测 |
|---|---|
| 侧边栏 → 设置 | [我的-24 对照](UI核对/v4-我的-24.jpg)。两组设置行分割线缩进到文字起点，修正卡片圆角、灰色箭头和退出按钮底部留白。版本号来自运行环境。 |
| 设置 → 隐私设置 | [我的-12 对照](UI核对/v4-我的-12.jpg)。补齐「对他人展示我的商品」，调整开关区域高度和说明。公告更新日期按返回值展示。 |

隐私数据为模拟器本地样例。旧回执省略商品展示字段时，该行显示「暂不可用」。真实保存及系统权限跳转待真机联调。

### 账号安全与昵称编辑

| 入口 | v4 与 375 点 iOS 模拟器对照 |
|---|---|
| 设置 → 账户与安全 | [我的-05](UI核对/v4-我的-05.jpg)。补齐资产管理密码行，支付与资产密码的设置状态按回执显示。修正卡片圆角、账号安全分组上间距和整屏背景。 |
| 账户与安全 → 昵称 | [我的-33](UI核对/v4-我的-33.jpg)。打开弹层时保留账号页背景和底部双按钮。点击输入框开始编辑。修正蒙层透明度、弹层圆角和输入框底色。 |

复拍使用临时用户资料，未执行保存、注销或密码操作。资产管理密码设置及重置接口仍待提供。

### 实名认证表单与成功页

| 入口和状态 | v4 对照 |
|---|---|
| 账号与安全 → 实名认证 → 填写并勾选协议 | [我的-31](UI核对/v4-我的-31.jpg)。按稿校正提示条、资料卡、协议和底栏；输入框失焦时只展示脱敏值。 |
| 实名认证 → 已认证 | [我的-32](UI核对/v4-我的-32.jpg)。修正顶部渐变、资料行距和按钮位置；认证时间取自详情回执，缺少该字段时省略时间行。 |

隔离模拟器以本地样例复拍，未提交认证。时间字段名待后端确认。

### 消息通知设置

[我的-14 原稿、修改前与修改后](UI核对/v4-我的-14.jpg)。新增「订阅藏品上新」与作者上新说明，设置页返回前台时读取系统通知授权状态。按稿调整三行高度、卡片圆角、分割线与底部提示。截图使用模拟授权状态和本地订阅回执（发售日历开、活动开、藏品关）；旧回执缺藏品字段时显示「暂不可用」。实际系统权限和推送送达仍待真机联调。

### 优惠券的三个状态

| 我的 → 卡券 | 375 点 iOS 模拟器对照 |
|---|---|
| [我的-06 可使用](UI核对/v4-我的-06.jpg) | 两张券分别展示数字券、实体券标签，有效期只显示到日期，券面右侧保留去使用按钮。 |
| [我的-10 已使用](UI核对/v4-我的-10.jpg) | 日期取用户券的核销时间。回执无核销日期时省略日期行。 |
| [我的-11 已过期](UI核对/v4-我的-11.jpg) | 四张灰色券面保留原有效期。底部说明从当前券面额和门槛生成，多种面额时显示通用说明。 |

三个状态使用本地样例 2 / 1 / 4 张，商品封面使用项目现有样例。实际封面、数量和核销日期以服务端回执为准。

### 更换收货地址

| 选择地址的入口状态 | 对照结果 |
|---|---|
| [订单与售后-05](UI核对/v4-订单与售后-05.jpg) | 有默认地址时回填表单并勾选对应行。地图预览按 v4 底图展示，点击后打开地图选点。非编辑状态下显示脱敏姓名、手机号。 |
| [订单与售后-19](UI核对/v4-订单与售后-19.jpg) | 点第二个地址后回填门牌号和联系人，选中行显示浅金背景。点「保存并使用」才向上一页回传；原样使用已有地址不写入服务端。 |

模拟器使用两个本地地址样例。修改前的第二行截图来自地址管理入口，旧选择入口一点击就返回。真实门牌号若与街道合并在 detailAddress 中，保留完整地址；分开返回的 region 和 detail 分栏展示。地图 SDK 的授权与实际定位仍待真机确认。

[我的-13 邀请海报三栏对照](UI核对/v4-我的-13.jpg)。入口为我的 → 邀请好友。模拟器使用样例码生成二维码，码点取决于链接内容。顶部状态栏、系统底栏和用户数据因运行环境不同。

[我的-07 邀请记录三栏对照](UI核对/v4-我的-07.jpg)。从邀请好友 → 邀请记录进入。使用本地三条样例复拍，认证、持仓和奖励分别按各自数据展示；真实接口文档缺少的字段已列入联调清单。

[我的-18 奖励明细三栏对照](UI核对/v4-我的-18.jpg)。从邀请记录卡头进入。数量按实际样例计算，截图使用两页样例和一条超期记录核对。

[我的-09 解锁展台](UI核对/v4-我的-09-解锁展台.jpg)和[我的-17 规则说明](UI核对/v4-我的-17-规则说明.jpg)已核对弹层区域。入口分别为藏馆「如何解锁」和「规则说明」。无解锁藏品信息时省略购买入口，规则需与正式服务端确认。

历史代码基线为 main 的 ca6f734，默认 dev。核对 13 个导出包的同名最新稿，排除两张备选首页及一张透明素材。每张设计稿的原文件已与上轮提取件按 SHA-256 比对。

## 历史对照记录

| 编号 | 页面或弹窗 | 设计对照及原因 |
|---|---|---|
| 1 | 我的页侧栏按钮 | 设计稿为三点三横线，模拟器为叠层。菜单图标宽约 16 点。 |
| 2 | 我的订单／出售 | 原生截图缺右栏标题。右栏 flex 为 0，设计稿的「出售」从距左约 228 点处开始。 |
| 3 | 会员成长值 | 接口缺少下一等级门槛时，现有条件会移除整条进度轨道，导致后续卡片上移。保留轨道，数值缺失时沿用当前等级提示。 |
| 4 | 配图浏览底色 | 三个状态的顶部和底部空白均为 #0D0D0F，页面样式为 #111113。 |
| 5 | 确认出售弹窗 | 「求购金额」「出售数量」标签用色 #666666，实现为 #999999。 |
| 6 | 订单金额 | 「需付款」为 #111827，实现为 #666666。 |
| 7 | 寄存订单详情 | 「提货时结算」是辅助信息，稿为 #999999，实现跟随主值 #111827。 |
| 8 | 藏馆展台详情和解锁弹窗 | 「基础收益」「放置增益」「已解锁展台」标签稿为 #666666，实现为 #888888。 |
| 9 | 藏馆首页 | 「已放置展台」说明为 #999999，页面用 #888888。 |
| 10 | 账户与安全 | 设置项主文字稿为 #111827，代码用 #141A26。注销说明稿为 #999999，代码用 #A39C95。 |
| 11 | 商城推荐区 | 「花藏推荐」标题取色 #1A1A1A，源码为 #111827。 |
| 12 | 密码登录 | 新版登录 API 要求密码和短信码，表单比设计稿多一行。保留短信及滑块验证。 |
| 13 | 钱包服务 | 设计稿有三张服务卡，实际按后端可用钱包展示。开户与支付能力取决于服务端。 |

## M04 首发详情的 dev 模拟器复测

左图是本次指定的设计稿，右图是 iPhone 17 Pro 上已登录账户的运行截图。两边都折算到 375 点宽，底部对齐。截图采于调整后的 iOS 编译成功并同步模拟器之后。

![同宽购买区对照](UI核对/M04-dev-购买区.png)

- 本次样品为影青玉壶春瓶。dev 显示本期 500 份、价格 10.99、当前为优先购、无优先购资格。设计稿展示 2,000 份、188 元、公售可买。阶段顺序和购买资格按实际场次显示。
- 复测可见暖色限量面板、提前时间提示、金色当前阶段、白色箭头分隔、下一场倒计时及独立的寄售入口。横向比较时左右内边距一致，三段高度均约 46 点。底部安全区取自设备。
- 现有接口的阶段类型只定义公开售卖与优先购。后端阶段名称明确为优先抢时展示该名称。两个阶段同为公售时保留两段。提前分钟数来自优先场与下一公售场的开售时差。
- 可买的公售状态、仅一场、有四场以上需横滑，以及实际发售切换，仍需对应测试场次确认。此次未下单。

## 设置与通用弹窗的 375 点复测

左为新版稿，右为 iOS 模拟器。自上而下是通用设置、退出确认、操作说明、相关说明和完成提示。独立弹窗按卡片边缘对齐，底部弹层截去系统安全区。

![设置和弹窗对照](UI核对/设置与通用弹窗-375.jpg)

- 通用设置通过 dev 运行入口复拍。黑色开启轨道在设计稿为 44 × 26 点，运行图为 44 × 27 点，左边缘同为 301 点。页面只保留设计图上的清理缓存、视频自动播放和图片高清模式。移除了仅存本机偏好、其他模块未读取的上传开关。
- 另四张使用独立模拟器的临时渲染样例，打开现有组件并传入设计稿文案。退出操作没有执行。三个通用弹窗的黑色主按钮实测高度均为 44 点，底部弹层按钮宽 335 点、居中弹窗按钮宽 272 点，与设计稿一致。真实业务入口及 Android、HarmonyOS 待复核。

## 179 个状态的核对记录

入口、几何测量及需准备的业务条件见[逐张离线记录](新设计稿逐张离线核对.md)。下表按当前源码重新检查实现文件、图中可对应的静态文字和样式。动态内容、遮挡、键盘、安全区和滚动仍需同状态运行截图。

| 新版设计 | 当前实现 | 已定位差异编号 |
|---|---|---|
| H18｜更多活动 | [more](../pages/activity/more.uvue) | [已核对 8 张活动卡及页尾，模拟器首屏与页尾拼接](UI核对/v4-H18-更多活动.jpg) |
| H17｜首页 · 优化版-1 | [index](../pages/home/index.uvue) | 待同状态截图复核 |
| H05｜市场详情 · 当前寄售 | [detail](../pages/market/detail.uvue) | 待同状态截图复核 |
| H06｜市场详情 · 当前求购 | [detail](../pages/market/detail.uvue) | 待同状态截图复核 |
| H07｜成交记录 | [deals](../pages/market/deals.uvue) | 待同状态截图复核 |
| H03｜卖同款 · 我的藏品 | [sell-same-panel](../components/sell-same-panel/sell-same-panel.uvue) | 待同状态截图复核 |
| X_CANCEL_LISTING_CONFIRM｜取消挂售确认 | [cancel-listing-dialog](../components/cancel-listing-dialog/cancel-listing-dialog.uvue) | 待同状态截图复核 |
| H04｜发布寄售 | [consign-sheet](../components/consign-sheet/consign-sheet.uvue) | 待同状态截图复核 |
| H08｜批量购买 · 设置条件 | [batch-sheet](../components/batch-sheet/batch-sheet.uvue) | 待同状态截图复核 |
| H09｜批量订单确认 | [batch](../pages/market/batch.uvue) | 待同状态截图复核 |
| H14｜数字藏品订单 | [order-pay-sheet](../components/order-pay-sheet/order-pay-sheet.uvue) | 待同状态截图复核 |
| H10｜数字藏品详情 | [item](../pages/market/item.uvue) | 待同状态截图复核 |
| H12｜藏品百科 | [wiki](../pages/market/wiki.uvue) | 待同状态截图复核 |
| H13｜藏品百科 · 筛选 | [wiki](../pages/market/wiki.uvue) | 待同状态截图复核 |
| H15｜藏品集市 · 列表 | [index](../pages/market/index.uvue) | 待同状态截图复核 |
| H16｜藏品集市 · 宫格 | [index](../pages/market/index.uvue) | 待同状态截图复核 |
| X_SUCCESS_MARKET｜支付成功 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_SUCCESS_BATCH｜支付成功 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_LIST_SUCCESS｜寄售已发布 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_ORDER_BATCH｜二级批量购买订单 | [batch](../pages/order/batch.uvue) | [已复拍](UI核对/v4-藏品集市与市场-19.jpg) |
| X_ORDER_WANTED_SELL｜求购出售处理记录 | [sell-record](../pages/market/sell-record.uvue) | 待同状态截图复核 |
| X_MEDIA_VIEW｜藏品细节 | [viewer](../pages/community/viewer.uvue) | [集市-25 四栏对照](UI核对/v4-藏品集市与市场-25.jpg) |
| X_BATCH_PARAMS｜批量条件已填写 | [batch-sheet](../components/batch-sheet/batch-sheet.uvue) | 待同状态截图复核 |
| X_LISTING_FORM｜寄售信息已填写 | [consign-sheet](../components/consign-sheet/consign-sheet.uvue) | 待同状态截图复核 |
| X_PAY_MARKET｜支付密码 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| X_PAY_BATCH｜支付密码 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| X_LIST_PASSWORD｜确认寄售密码 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| X_LISTING_CANCELLED｜挂售已取消 | [sell-same-panel](../components/sell-same-panel/sell-same-panel.uvue) | 待同状态截图复核 |
| X_WANTED_FORM｜发布求购 | [want-sheet](../components/want-sheet/want-sheet.uvue) | 待同状态截图复核 |
| X_WANTED_SELL｜确认出售 | [detail](../pages/market/detail.uvue) | 5 |
| X_WANTED_SELL_SUCCESS｜出售成功 | [detail](../pages/market/detail.uvue) | 待同状态截图复核 |
| X_WANTED_SELL_PASSWORD｜资产管理密码 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| P05｜我的订单 | [list](../pages/order/list.uvue) | 待同状态截图复核 |
| P14｜订单详情 · 待付款 · 邮寄 | [detail](../pages/order/detail.uvue) | 6 |
| P18｜订单详情 · 待发货 · 邮寄 | [detail](../pages/order/detail.uvue) | 待同状态截图复核 |
| P17｜订单详情 · 待发货 · 寄存 | [detail](../pages/order/detail.uvue) | 7 |
| P15｜订单详情 · 交易完成 · 邮寄 | [detail](../pages/order/detail.uvue) | 待同状态截图复核 |
| P16｜订单详情 · 交易完成 · 寄存 | [detail](../pages/order/detail.uvue) | 7 |
| P07｜批量购买订单 | [batch](../pages/order/batch.uvue) | [已复拍](UI核对/v4-订单与售后-03.jpg) |
| P08｜挂售详情 | [listing](../pages/market/listing.uvue) | 待同状态截图复核 |
| P10｜更换地址 | [index](../pages/address/index.uvue) | [已复拍](UI核对/v4-订单与售后-05.jpg) |
| P12｜申请退款 | [apply](../pages/aftersale/apply.uvue) | 待同状态截图复核 |
| P13｜申请退货退款 | [apply](../pages/aftersale/apply.uvue) | 待同状态截图复核 |
| P11｜申请换货 | [apply](../pages/aftersale/apply.uvue) | 待同状态截图复核 |
| P19｜订单详情 · 待付款 · 寄存 | [detail](../pages/order/detail.uvue) | 6、7 |
| P22｜选择退货原因弹层 | [reason-sheet](../components/reason-sheet/reason-sheet.uvue) | 待同状态截图复核 |
| P02｜售后类型 | [type](../pages/aftersale/type.uvue) | 待同状态截图复核 |
| X_ORDERS_UNPAID｜我的订单 · 待付款 | [list](../pages/order/list.uvue) | 待同状态截图复核 |
| X_ORDERS_DISPATCH｜我的订单 · 待发货 | [list](../pages/order/list.uvue) | 待同状态截图复核 |
| X_ORDERS_RECEIPT｜我的订单 · 待收货 | [list](../pages/order/list.uvue) | 待同状态截图复核 |
| X_ORDERS_AFTERSALE｜我的订单 · 退款售后 | [list](../pages/order/list.uvue) | 待同状态截图复核 |
| X_ORDERS_TRANSFER｜我的订单 · 转赠 | [list](../pages/order/list.uvue) | 待同状态截图复核 |
| X_ORDER_POSTAL_RECEIPT｜邮寄订单待收货 | [detail](../pages/order/detail.uvue) | 待同状态截图复核 |
| X_ORDER_STORED_RECEIPT｜寄存提货订单待收货 | [detail](../pages/order/detail.uvue) | 7 |
| X_ORDER_PICKUP_REQUESTED｜提货申请已提交 | [detail](../pages/order/detail.uvue) | 7 |
| X_ORDER_LOGISTICS｜订单物流跟踪 | [logistics](../pages/exchange/logistics.uvue) | 待同状态截图复核 |
| X_ADDRESS_SELECTED｜地址已选 | [index](../pages/address/index.uvue) | [已复拍](UI核对/v4-订单与售后-19.jpg) |
| X_REASON_SELECTED｜原因已选 | [reason-sheet](../components/reason-sheet/reason-sheet.uvue) | 待同状态截图复核 |
| X_AFTERSALE_SWAP_FILLED｜换货已填 | [apply](../pages/aftersale/apply.uvue) | 待同状态截图复核 |
| X_AFTERSALE_REFUND_FILLED｜退款已填 | [apply](../pages/aftersale/apply.uvue) | 待同状态截图复核 |
| X_AFTERSALE_RETURN_FILLED｜退货退款已填 | [apply](../pages/aftersale/apply.uvue) | 待同状态截图复核 |
| X_AFTERSALE_SWAP_PROGRESS｜换货申请进度 | [progress](../pages/aftersale/progress.uvue) | 待同状态截图复核 |
| X_AFTERSALE_REFUND_PROGRESS｜退款申请进度 | [progress](../pages/aftersale/progress.uvue) | 待同状态截图复核 |
| X_AFTERSALE_RETURN_PROGRESS｜退货退款申请进度 | [progress](../pages/aftersale/progress.uvue) | 待同状态截图复核 |
| X_SUCCESS_PERSONAL｜原笔订单支付结果 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_AFTERSALE_VALIDATION｜申请校验 | [apply](../pages/aftersale/apply.uvue) | 待同状态截图复核 |
| X_AFTERSALE_IMAGE｜选择凭证图 | [apply](../pages/aftersale/apply.uvue) | 待同状态截图复核 |
| X_PAY_PERSONAL｜确认原笔订单支付 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| M02｜商城 | [index](../pages/mall/index.uvue) | 11 |
| M05｜文脉专区 | [index](../pages/wenmai/index.uvue) | 待同状态截图复核 |
| M04｜数字藏品详情 | [detail](../pages/collection/detail.uvue) | 已对照优先购不可买状态，见上方截图 |
| M03｜实物藏品详情 | [detail](../pages/goods/detail.uvue) | 待同状态截图复核 |
| M06｜文脉藏品详情 | [detail](../pages/goods/detail.uvue) | 待同状态截图复核 |
| M01｜分享 | [share-poster](../components/share-poster/share-poster.uvue) | [商城-01 三栏对照](UI核对/v4-商城-01.jpg) |
| M07｜确认文脉兑换 | [detail](../pages/goods/detail.uvue) | 待同状态截图复核 |
| M08｜确认订单 | [detail](../pages/goods/detail.uvue) | 待同状态截图复核 |
| M09｜购物车 | [index](../pages/cart/index.uvue) | 待同状态截图复核 |
| M10｜发售历程 | [detail](../pages/collection/detail.uvue) | 待同状态截图复核 |
| X_CART_CASH_ORDER｜购物车订单确认 | [confirm](../pages/cart/confirm.uvue) | 待同状态截图复核 |
| X_CART_PHYSICAL_ORDER｜购物车实物订单确认 | [confirm](../pages/cart/confirm.uvue) | 待同状态截图复核 |
| X_CASH_DIGITAL_ORDER｜确认数字订单 | [confirm](../pages/cart/confirm.uvue) | 待同状态截图复核 |
| X_CART_GROUPED_PREVIEW｜分别确认商品 | [confirm](../pages/cart/confirm.uvue) | 待同状态截图复核 |
| X_SUCCESS_CASH｜支付成功 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_SUCCESS_CASH_DIGITAL｜支付成功 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_SUCCESS_CART｜支付成功 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_SUCCESS_POINTS｜兑换完成 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_ORDER_CASH_PHYSICAL｜商城实物购买订单 | [shop-detail](../pages/order/shop-detail.uvue) | 待同状态截图复核 |
| X_PAY_CASH｜支付密码 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| X_PAY_CASH_DIGITAL｜支付密码 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| X_PAY_CART｜支付密码 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| X_PAY_POINTS｜确认文脉兑换 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| M11｜品牌专区 | [index](../pages/brand/index.uvue) | 待同状态截图复核 |
| P09｜转赠 · 已接收 | [detail](../pages/transfer/detail.uvue) | [转赠-01 实拍](UI核对/v4-转赠-01.jpg) |
| P21｜转赠 · 物流跟踪弹层 | [detail](../pages/transfer/detail.uvue) | [转赠-03 实拍](UI核对/v4-转赠-03.jpg) |
| P20｜转赠 · 已转赠 | [detail](../pages/transfer/detail.uvue) | [转赠-02 实拍](UI核对/v4-转赠-02.jpg) |
| X_TRANSFER_RECIPIENT_PRESET｜接收人已填 | [transfer](../pages/collection/transfer.uvue) | [转赠-06 实拍](UI核对/v4-转赠-06.jpg) |
| X_TRANSFER_SUCCESS｜转赠完成记录 | [result](../pages/order/result.uvue) | [转赠-08 实拍](UI核对/v4-转赠-08.jpg) |
| X_TRANSFER_RECIPIENT_INVALID｜接收人校验 | [transfer](../pages/collection/transfer.uvue) | [转赠-04 实拍](UI核对/v4-转赠-04.jpg) |
| X_TRANSFER_PASSWORD｜转赠密码 | [pay-password](../components/pay-password/pay-password.uvue) | [转赠-07 实拍](UI核对/v4-转赠-07.jpg) |
| X_TRANSFER_FORM｜转赠 · 输入接收人 | [transfer](../pages/collection/transfer.uvue) | [转赠-05 实拍](UI核对/v4-转赠-05.jpg) |
| C03｜社区 · 全部 | [index](../pages/community/index.uvue) | [社区-03 实拍](UI核对/v4-社区-03.jpg) |
| X_FEED_FOLLOW｜社区 · 关注 | [index](../pages/community/index.uvue) | [社区-07 实拍](UI核对/v4-社区-07.jpg) |
| X_FEED_HOT｜社区 · 热门 | [index](../pages/community/index.uvue) | [社区-08 实拍](UI核对/v4-社区-08.jpg) |
| C04｜话题 · 复用 Page 1 | [index](../pages/topic/index.uvue) | [社区-04 实拍](UI核对/v4-社区-04.jpg) |
| C06｜发布 · 复用 Page 1 | [publish](../pages/community/publish.uvue) | [社区-06 实拍](UI核对/v4-社区-06.jpg) |
| C01｜帖子详情 | [detail](../pages/community/detail.uvue) | [社区-01 实拍](UI核对/v4-社区-01.jpg) |
| X_POST_SUNN｜Sunn的动态 | [detail](../pages/community/detail.uvue) | [社区-10 实拍](UI核对/v4-社区-10.jpg) |
| X_POST_SELF_01｜本人的看展记录 | [detail](../pages/community/detail.uvue) | [社区-11 实拍](UI核对/v4-社区-11.jpg) |
| X_POST_SELF_02｜本人的收藏感受 | [detail](../pages/community/detail.uvue) | [社区-15 实拍](UI核对/v4-社区-15.jpg) |
| X_COMMENT_INPUT｜评论 | [detail](../pages/community/detail.uvue) | [社区-16 弹窗对照](UI核对/v4-社区-16.jpg) |
| X_COMMENT_INPUT｜回复 | [detail](../pages/community/detail.uvue) | [社区-17 弹窗对照](UI核对/v4-社区-17.jpg) |
| X_POST_XH_EXHIBITION｜小红的看展记录 | [detail](../pages/community/detail.uvue) | [社区-12 实拍](UI核对/v4-社区-12.jpg) |
| X_POST_SELF_NEW｜本人新发布的动态 | [detail](../pages/community/detail.uvue) | [社区-13 实拍](UI核对/v4-社区-13.jpg) |
| X_TOPIC_LATEST｜话题 · 最新 | [index](../pages/topic/index.uvue) | [社区-09 实拍](UI核对/v4-社区-09.jpg) |
| X_AUTHOR_XH｜小红设计师的主页 | [home](../pages/user/home.uvue) | [社区-14 实拍](UI核对/v4-社区-14.jpg) |
| X_AUTHOR_EMMA｜Emma的主页 | [home](../pages/user/home.uvue) | [社区-19 实拍](UI核对/v4-社区-19.jpg) |
| X_PUBLISH_FILLED｜发布已填写 | [publish](../pages/community/publish.uvue) | [社区-18 实拍](UI核对/v4-社区-18.jpg) |
| X_PUBLISH_RESULT｜发布完成 | [result](../pages/order/result.uvue) | [社区-20 三栏对照](UI核对/v4-社区-20.jpg) |
| X_IMAGE_PREVIEW｜本帖配图连续浏览 | [viewer](../pages/community/viewer.uvue) | [社区-22](UI核对/v4-社区-22.jpg) |
| X_IMAGE_PREVIEW_NEW｜已发布两图 | [viewer](../pages/community/viewer.uvue) | [社区-23](UI核对/v4-社区-23.jpg) |
| C02｜帖子详情分享 | [share-poster](../components/share-poster/share-poster.uvue) | [社区-02 三栏对照](UI核对/v4-社区-02.jpg) |
| C05｜话题选择 | [topic-sheet](../components/topic-sheet/topic-sheet.uvue) | [社区-05 实拍](UI核对/v4-社区-05.jpg) |
| X_PUBLISH_LEAVE_CONFIRM｜保留当前发布 | [publish](../pages/community/publish.uvue) | [社区-21 实拍](UI核对/v4-社区-21.jpg) |
| P06｜我的钱包 | [index](../pages/wallet/index.uvue) | [我的-04 双状态复拍](UI核对/v4-我的-04.jpg) |
| U03｜优惠券 · 可使用 | [index](../pages/coupon/index.uvue) | [已复拍](UI核对/v4-我的-06.jpg) |
| U03｜优惠券 · 已使用 | [index](../pages/coupon/index.uvue) | [已复拍](UI核对/v4-我的-10.jpg) |
| U03｜优惠券 · 已过期 | [index](../pages/coupon/index.uvue) | [已复拍](UI核对/v4-我的-11.jpg) |
| P01｜侧边栏 | [side-drawer](../components/side-drawer/side-drawer.uvue) | [我的-01 三栏对照](UI核对/v4-我的-01.jpg) |
| U07｜我的个人主页 | [home](../pages/user/home.uvue) | 待同状态截图复核 |
| U07｜我的个人主页-1 | [home](../pages/user/home.uvue) | 待同状态截图复核 |
| U10｜他人个人主页 · 动态 | [home](../pages/user/home.uvue) | 待同状态截图复核 |
| U10｜他人个人主页 · 商城 | [home](../pages/user/home.uvue) | 待同状态截图复核 |
| U10｜他人个人主页 · 发售藏品 | [home](../pages/user/home.uvue) | 待同状态截图复核 |
| U13｜设置 | [index](../pages/settings/index.uvue) | [已复拍](UI核对/v4-我的-24.jpg) |
| U02｜账号与安全 | [account](../pages/settings/account.uvue) | [已复拍](UI核对/v4-我的-05.jpg) |
| U04｜隐私设置 | [privacy](../pages/settings/privacy.uvue) | [已复拍](UI核对/v4-我的-12.jpg) |
| U04｜隐私设置-1 | [privacy](../pages/settings/privacy.uvue) | 待同状态截图复核 |
| U06｜消息通知 | [settings](../pages/message/settings.uvue) | [已复拍](UI核对/v4-我的-14.jpg) |
| U09｜通用设置 | [general](../pages/settings/general.uvue) | 已复拍，见设置与通用弹窗对照 |
| U05｜邀请好友 | [index](../pages/invite/index.uvue) | [我的-13 已复拍](UI核对/v4-我的-13.jpg) |
| X_ACCOUNT_KYC｜实名认证 | [realname](../pages/user/realname.uvue) | [已复拍](UI核对/v4-我的-31.jpg) |
| X_ACCOUNT_KYC_SUCCESS｜实名认证成功 | [realname](../pages/user/realname.uvue) | [已复拍](UI核对/v4-我的-32.jpg) |
| U16｜博古架 · 复用 Page 1 藏馆 | [index](../pages/museum/index.uvue) | [藏馆主页实拍](UI核对/v4-藏馆主页.jpg) |
| U16｜博古架 · 增益弹窗 | [index](../pages/museum/index.uvue) | [我的-08、我的-29 与 U16 弹窗区域复拍](UI核对/v4-藏馆收益说明与增益弹窗.jpg) |
| U14｜任务中心 | [index](../pages/task/index.uvue) | [U14 与我的-25 同状态原稿，模拟器首屏及滚动页尾](UI核对/v4-U14-我的-25-任务中心.jpg) |
| U14｜任务中心-奖励明细 | [rewards](../pages/task/rewards.uvue) | [七条已领取任务三栏对照](UI核对/v4-U14-任务奖励明细.jpg) |
| U15｜藏品图鉴 | [index](../pages/handbook/index.uvue) | [U15 和我的-27 两张原稿、首屏及滚动页尾](UI核对/v4-U15-我的-27-藏品图鉴.jpg)；两张稿为同一状态。[同一张网络彩色封面的点亮与未点亮效果](UI核对/v4-图鉴彩色封面灰度复测.jpg)。 |
| U17｜榜单 | [index](../pages/rank/index.uvue) | [我的-30 藏品榜三栏复拍](UI核对/v4-我的-30.jpg) |
| X_POINTS｜文脉积分记录 | [points](../pages/wenmai/points.uvue) | [我的-35 已复拍](UI核对/v4-我的-35.jpg) |
| X_RACK_SELECT｜选择放入此展位的藏品 | [index](../pages/museum/index.uvue) | 待同状态截图复核 |
| X_UTIL_PROFILE_EDIT｜编辑昵称 | [account](../pages/settings/account.uvue) | [已复拍](UI核对/v4-我的-33.jpg) |
| X_LOGOUT_CONFIRM｜退出登录确认 | [index](../pages/settings/index.uvue) | 已复拍，见设置与通用弹窗对照 |
| P02｜我的 · 订单与动态 | [index](../pages/mine/index.uvue) | 1、2、3 |
| P04｜我的 · 藏品展示 | [index](../pages/mine/index.uvue) | 1、2、3 |
| U08｜我的藏品详情 · 优化版 | [mine-detail](../pages/collection/mine-detail.uvue) | [375 点宽展台对照](UI核对/v4-U08-我的藏品详情.jpg) |
| X_INVITE_RECORDS｜邀请记录 | [records](../pages/invite/records.uvue) | 待同状态截图复核 |
| X_RACK_INCOME｜展台收益说明 | [index](../pages/museum/index.uvue) | 待同状态截图复核 |
| X_RACK_UNLOCK｜解锁展台 | [index](../pages/museum/index.uvue) | 8 |
| X_RACK_RULES｜规则说明 | [index](../pages/museum/index.uvue) | 待同状态截图复核 |
| U05-1｜邀请记录 | [rewards](../pages/invite/rewards.uvue) | 待同状态截图复核 |
| U01｜权益兑换邮费支付 | [index](../pages/exchange/index.uvue) | 待同状态截图复核 |
| X_UTIL_SELECT｜选择权益卡牌 | [cards](../pages/exchange/cards.uvue) | 待同状态截图复核 |
| X_UTIL_PASSWORD｜权益操作密码 | [pay-password](../components/pay-password/pay-password.uvue) | 待同状态截图复核 |
| X_UTIL_ENTITLEMENT_PROGRESS｜权益兑换记录 | [result](../pages/order/result.uvue) | 待同状态截图复核 |
| X_UTIL_NFC｜NFC验真 | [nfc](../pages/exchange/nfc.uvue) | 待同状态截图复核 |
| X_UTIL_CUSTODY_ORDER｜寄回托管订单 | [custody](../pages/exchange/custody.uvue) | 待同状态截图复核 |
| H11｜消息 | [index](../pages/message/index.uvue) | [已复拍](UI核对/v4-消息-01.jpg) |
| X_MESSAGES_CHAT｜私信 | [chat](../pages/message/chat.uvue) | [已复拍](UI核对/v4-消息-02.jpg) |
| X_MESSAGES_CHAT_MORE｜私信 · 更多功能 | [chat](../pages/message/chat.uvue) | [已复拍](UI核对/v4-消息-03.jpg) |
| X_UTIL_INFO｜操作说明 | [notice-dialog](../components/notice-dialog/notice-dialog.uvue) | 已复拍，见设置与通用弹窗对照 |
| X_CONTEXT_INFO｜相关说明 | [notice-dialog](../components/notice-dialog/notice-dialog.uvue) | 已复拍，见设置与通用弹窗对照 |
| X_ACTION_FEEDBACK｜操作提示 | [notice-dialog](../components/notice-dialog/notice-dialog.uvue) | 已复拍，见设置与通用弹窗对照 |
| X_PASSWORD_PAY｜输入支付密码 · 未输入 | [pay-keypad](../components/pay-keypad/pay-keypad.uvue) | [已复拍](UI核对/v4-通用支付密码.jpg) |
| X_PASSWORD_PAY_TYPING｜输入支付密码 · 输入中 | [pay-keypad](../components/pay-keypad/pay-keypad.uvue) | [已复拍](UI核对/v4-通用支付密码.jpg) |
| L01｜一键登录 | [index](../pages/login/index.uvue) | [已复拍](UI核对/v4-本机号码登录.jpg) |
| L02｜密码登录 | [account](../pages/login/account.uvue) | 12 |
| L03｜验证码登录 | [account](../pages/login/account.uvue) | 待同状态截图复核 |
| X_LOGIN_PASSWORD｜密码已填写 | [account](../pages/login/account.uvue) | 12 |
| X_LOGIN_CODE｜验证码已填写 | [account](../pages/login/account.uvue) | 待同状态截图复核 |

### 藏馆 · 选择放入展位的藏品

我的 → 藏馆 → 空展位。[我的-36 对照图](UI核对/v4-我的-36.jpg) 从左到右是原稿、修改前、修改后。标题和列表为系统状态栏留出安全区，较无状态栏原稿下移约 40 点；底部双按钮对齐。商品图和名称使用本地样例。用本机测试服务验证换选 902 后尝试选中寄售中的 903，最终收到 collectionItemId=902。

### 藏馆主页 · 我的-28 与 U16

[两份原稿与两种运行状态](UI核对/v4-藏馆主页.jpg)。从左至右为我的-28 有效画面、U16 主页、32 个展位已解锁、7 个展位已解锁。三列展台的中心约为 x=69、188、306 点，顶部卡片从 y=95 开始。状态栏和安全区随系统变化。服务端当前只给展位计数和已上架列表，运行时先排列已上架藏品，再排空位和锁定位；设计图中穿插的具体占位顺序待位置字段。复拍用本地样例，藏品图、编号与余额按接口内容展示。

### 文脉积分记录 · 我的-35

[原稿、修改前、修改后、消耗筛选](UI核对/v4-我的-35.jpg)。在 375 点宽 iOS 模拟器上复核 5 条本地流水样例。调整了积分卡高度与圆角、列表间距和页尾背景。业务名称和备注分行显示，日期缩为月日时分。消耗页只显示 −199 的兑换流水。样例无登录昵称，标题仅显示当前账户。

### 我的钱包 · 我的-04

[原稿、修改前、汇付已开通、汇付未开通](UI核对/v4-我的-04.jpg)。入口为我的 → 我的钱包。第一张卡顶约 y=122，第二张约 y=308；右侧按钮面板延伸至 x=367。按现有业务约定展示平台积分与汇付两张卡，原稿中的智付、易宝及卡号尾号未展示。两种开户状态均用本地只读样例复拍。

### 我的-01 · 侧边栏

[原稿、修改前、修改后](UI核对/v4-我的-01.jpg)。375 点宽模拟器，抽屉宽 285 点；第一组菜单从约 y=126 上移到原图 y=118。调整组间留白、头像认证标、圆角及昵称字号。样例昵称、等级和任务数仅用于复拍。系统状态栏和遮罩后的底页随运行环境变化。

### 社区配图浏览

社区-22、23 对照图分别展示设计稿、修改前、修改后。模拟器宽 375 点，仅将原稿的照片区域作临时配图，通过页面参数传入作者、标题与两张图。已复核上下张切换。底部系统手势条由设备控制。

### 藏品细节 · 集市-25

[设计稿、修改前、四图中的第二张、仅封面](UI核对/v4-藏品集市与市场-25.jpg)。通过模拟器市场详情、寄售单详情两个入口的页面处理函数打开浏览页。四图样例切换到铭文图后，两个入口的标题、照片、圆点和页脚截图一致。旧数据只有文字描述和封面时显示 1/1。接口响应为本地样例。

### 社区发布与话题选择

社区-05、06、18、21 各自保存了设计稿、修改前、修改后三栏。375 点宽 iOS 模拟器使用本地话题和照片，分别复现带三张图的输入页、已填文字与两张配图、话题选择和离开确认。新动态中的话题胶囊可清除，底部按钮随编辑状态确定高度。通过编辑页返回处理函数打开确认弹窗；未上传图片或实际发布。

### 社区发布成功 · 社区-20

[原稿、修改前、修改后](UI核对/v4-社区-20.jpg)。375 点宽 iOS 模拟器走发布页面处理函数，本机测试服务接收两张配图的样例帖子。核对成功图标、封面、摘要、五行信息和双按钮。分别验证回本人主页、按返回的 postId 进入新帖详情，以及无 ID 时返回社区。未向业务服务器发布内容。

### 社区评论、回复弹窗

社区-16、17 的对照图各为原稿、修改前、修改后，截取同宽模拟器的弹窗区域。顶边从约 y=498 调至 456；复核引用对象、字数、工具栏和按钮。使用本地服务验证顶级评论和回复草稿分开保存，回复请求携带对应 rootId、parentId；回复提交后顶级评论草稿仍可恢复。图片附件与提及通知依赖后端支持。

### 商城与社区分享海报

商城-01 和社区-02 均以 375 点宽模拟器与各自设计稿逐张比对，三栏依次为原稿、修改前、修改后。面板顶部约 y=578，四个操作分别是保存海报、分享至动态、微信好友和 QQ 好友。验证两种来源的海报均能生成临时图片，分享至动态打开预填来源文案与原图的编辑页。测试使用本地样例；二维码按实际地址生成，与稿中示意码不同。微信和 QQ 按钮沿用系统分享，需真机确认目标应用是否可选。

### 社区话题的默认与最新排序

社区-04 与 09 使用 375 点宽 iOS 模拟器复拍。默认态调整了正文内边距和作者行间距，按接口字段展示浏览与分享次数。最新态补上搜索，校正双图高度和悬浮参与按钮。每张对照图依次为设计、修改前和修改后。另有[默认态长图下段](UI核对/v4-社区-04下段.jpg)。测试帖子使用本地样例，未执行关注或发帖。

### 社区列表三种标签

社区-03、07、08 使用 375 点宽 iOS 模拟器复拍，三栏为原稿、修改前、修改后。核对了昵称旁等级、个人认证、双图高度、关注人数、活动卡和底部导航。测试使用本地帖子与用户资料。热门的「更多」展开为可滚动的活动列表，原稿仅给出收起态。社区-03 两帖间有一枚脱离作者行的 LV.7，实装等级只跟随对应作者，因此第二帖起点比稿件靠上。

### 社区动态详情

社区-01、10、11、12、13、15 已逐图对照本人和他人、已关注和未关注、无评论和嵌套回复状态。[社区-01 滚动下段](UI核对/v4-社区-01下段.jpg)补充了长稿底部。修正了标题、分享、本人管理入口、认证徽章及回复归属。社区-10 原稿互动栏写 86 条评论而回复标题写 213，实装两个位置读取同一份帖子评论数。截图使用本地数据，作者头像、动态计数和时间以接口响应展示。

### 社区作者主页

社区-14 与 19 对照了有动态、无动态两种作者主页状态。修正了社区入口的「动态 / 作品」双标签、作者徽章、粉丝数与发行份数排版。无动态时预览首件作品，作品标签展示完整列表。375 点模拟器使用本地样例，作品接口供数仍待后端确认。

### 转赠表单、确认与回执

转赠-04 至 08 在 375 点宽模拟器复拍。已比较未填写、接收人已填、自转提示、密码输入及完成页。手机号或地址查得接收人后，按接口要求发送花藏号；切换输入后丢弃过期查询。完成页使用回执的时间、交易哈希，缺失时隐藏。使用本机样例服务验证一次手机号查询到完成页的流程。转赠-07 稿标注资产管理密码、本次支付 199 文脉，但接口要求交易密码，转赠表单注明免费；实装展示交易密码、转赠费用免费，待后端确认。

### 转赠详情与运单

转赠-01、02、03 已在 375 点宽 iOS 模拟器复拍。已接收显示转赠人，已转赠显示接收人，头像、等级与认证按返回值显示。无运单时隐藏物流入口，只有运单号时显示暂无轨迹；另用五条和二十条轨迹核对了弹层及长列表的高度。未拨号或执行删除，未验证真实接口。

### 权益与服务-06 · NFC 验真

入口为寄回托管订单 → 实物标签。375 点模拟器原先显示系统状态栏，插图顶部约在 y=102，v4 对应位置是 y=58。此页单独隐藏状态栏，调整标题、状态标签间距与底部主按钮颜色。复拍时以本地样例标签和匹配的验真响应触发成功态。实体读卡、真实验真和寄回流程待真机检查。[设计图、修改前和修改后](UI核对/v4-权益与服务-06.jpg)

### 权益与服务-05 · 权益兑换记录

从藏品详情发起权益兑换，提交后无外部收银台链接时进入结果页。原页面缺履约标签、作者、商品权益、当前状态、申请时间和支付方式。按设计补充有值的字段，缩短顶部渐变范围，并对齐商品卡、费用卡和底部按钮。375 点模拟器使用本地样例参数复拍成功态。[设计、修改前和修改后](UI核对/v4-权益与服务-05.jpg)。真实兑换回执待联调。

### 权益与服务-02、04 · 选卡与权益操作验证

原选卡页把两项服务都计入可用权益，密码弹窗叠在地址确认页上。现在支持从兑换信息读取可用与已使用的卡，后者置灰、不可选择。确认地址与协议后返回选卡页展示权益、编号和本次邮费。用同宽 iOS 模拟器与本地样例测了两张卡、一张可用、返回选卡页收到已确认的邮费及四位密码输入外观。未提交兑换。[选卡对照](UI核对/v4-权益与服务-02.jpg) · [弹窗对照](UI核对/v4-权益与服务-04.jpg)

### 权益与服务-01、03 · 实物兑换与寄回托管

375 点 iOS 模拟器从选卡页分别进入两个页面。兑换弹层改用藏品展台背景，带出标题、编号、获得时间及故事缩略图，调整地址卡、协议和邮费按钮的垂直间距。托管资料页对齐顶部渐变、卡片圆角、资料行与底部按钮，文保仓寄回资料有值时才显示复制入口。复拍使用样例地址、邮费、图片和 NFC 匹配状态。展台使用 v4 原图无文字区域提取的临时纹理，标题和藏品信息独立渲染。[兑换弹层对照](UI核对/v4-权益与服务-01.jpg) · [寄回托管对照](UI核对/v4-权益与服务-03.jpg)

### 我的藏品详情与任务奖励明细

[我的-19](UI核对/v4-我的-19.jpg) 和 [U08 优化版](UI核对/v4-U08-我的藏品详情.jpg) 各自与同一状态的模拟器截图比对。修复了展台偏亮、主图偏大、故事缩略图复用主图、右侧按钮间距及首屏下方露出故事卡的问题。系列名、故事封面均取当前藏品数据，模拟器以透明藏品图样例复拍，另验证故事入口可滚动至正文。正式数据的透明底及 3D 模型打开效果待验证。

[我的-26](UI核对/v4-我的-26.jpg) 单独对照原图顶部 375 × 812 手机区域，底部黑色导出余边未计入界面。使用七条已领取任务复拍，调整描述间距、奖励标签右边距与卡券颜色。

### 本人及他人个人主页

375 点 iOS 模拟器分别复拍本人动态、本人发售藏品、他人动态、他人商城和他人发售藏品。调整了头部、粉丝统计间距、等宽标签和双列卡片；编号、类别、发行方及官方认证均按返回字段显示。本人发售列表改取本人的作品接口，本人帖子保留帖子本身的等级及话题；作者资料缺省时使用本人的资料补齐。另复拍社区入口的作者主页及无动态状态，确认其发行统计和作品标签仍可见。模拟器使用本机样例，未操作关注或下单。

本人两图从左到右为原稿、修改后；他人三图为原稿、修改前、修改后。[本人动态](UI核对/v4-我的-15.jpg) · [本人发售藏品](UI核对/v4-我的-16.jpg) · [他人动态](UI核对/v4-我的-21.jpg) · [他人商城](UI核对/v4-我的-22.jpg) · [他人发售藏品](UI核对/v4-我的-23.jpg)

### 商城品牌专区与文脉确认兑换

[商城-07 品牌专区](UI核对/v4-商城-07.jpg)依次为原稿的内容区、修改前、修改后和滚至第四家店。375 点宽模拟器上核对了分类行、排序行、店铺卡间距、三列商品和价格标签。另用本地 HTTP 404 复测了品牌接口缺失时的分类列表与「查看商品」入口。

[商城-08 确认文脉兑换](UI核对/v4-商城-08.jpg)依次为原稿、修改前和修改后。修改前页面底栏盖住了协议和兑换按钮；现在弹窗可完整显示商品、数量、协议与确认操作。收藏和模型入口按数据展示，轮播页码放在系统状态栏下方以免遮挡。商品图为本地样例，图像裁切效果还取决于正式素材。未提交兑换或操作真实账户。

### 商城-09 实物商品确认订单

[原稿、修改前与修改后](UI核对/v4-商城-09.jpg)使用 375 点宽 iOS 模拟器。已补齐标题下的服务项目、余额支付和暂未开通的微信支付行；核对了地址、价格、数量、优惠券、协议和支付按钮。实物结算按金额查询可用券，本机样例返回空列表时显示「暂无可用优惠券」。有选券时不在按钮上展示折前价格，支付金额以订单返回为准。实物订单建单后进入订单支付流程；截图复测未发起建单或付款。
