# Figma v4 逐张验收记录

按 [Figma 原文件](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=58-5719) 的 183 张顶层画板记录。已验收表示已有原稿对照和模拟器核对证据。各画板的真实接口缺失项见 [缺失接口清单](缺失接口清单.md)。

按用户确认的验收尺度，字号、间距、圆角和色值的细微差异可接受。验收重点为主要布局和信息层级、真实数据、按钮与导航、关键组件状态。复用画板可共用同一轮模拟器证据，独有状态和交互仍单独核对。

模拟器使用已登录的 iPhone 18 Pro 和新建的 iPhone 13 mini（375×812 点）。各条目记录实际验证状态。13 mini 的系统刘海和状态栏与原稿的灵动岛不同。

## 已确认的剩余差异

| 涉及界面 | 实际差异或待验证条件 |
| --- | --- |
| 集市单件详情 | 深色封面上的白色状态栏已用真实藏品封面复验，iOS 构建成功。证书、独立详情图和链上信息待样本。 |
| 商城与结算 | 商城轮播无配置，品牌专区用实际商品分类，缺店铺资料及排序字段。支付方式以订单或汇付天下为准；含商品的购物车、实际支付回跳及售后需对应真实订单。 |
| 社区与话题 | 话题最新页右上仍是排序入口，原稿为分享入口。讨论和个人动态的非空状态待帖子接口稳定返回。 |
| 邀请与个人服务 | 邀请页使用系统分享，原稿为下载图片。邀请、积分等记录缺非空样本，隐私展示、部分榜单、任务及展台接口返回 404。 |
| 权益卡 | 藏品身份来自持有详情，两项服务为固定入口，页面已改为显示资格待确认。原稿可用数量与使用状态待实际权益数据。 |

## 登录

| 画板 | 状态 |
| --- | --- |
| [L01｜一键登录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=59-3567) | 待补验 · 375×812 点模拟器实测无运营商能力时回退验证码登录；真实本机号码授权页待可用设备 |
| [L02｜密码登录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=59-3615) | 已验收 · 375×812 点模拟器核对空表单、禁用按钮、忘记密码入口及切换到验证码 |
| [L03｜验证码登录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=59-3669) | 已验收 · 375×812 点模拟器核对验证码空表单、禁用按钮及切换到密码登录；未发送短信 |
| [X_LOGIN_PASSWORD｜密码已填写](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=59-3721) | 已验收 · 375×812 点模拟器使用本地测试输入验证密码遮蔽、填完按钮和手机号分组；未提交登录 |
| [X_LOGIN_CODE｜验证码已填写](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=59-3776) | 待补验 · 375×812 点模拟器用本地测试输入核对验证码与按钮状态，未发送短信，获取后倒计时待验证 |

## 首页与发售

| 画板 | 状态 |
| --- | --- |
| [H02｜发售日历](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=46-1432) | 已验收 · 日期列表与月历 |
| [H18｜更多活动](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=492-11280) | 已验收 · 375×812 点模拟器核对已有五张图片卡、金色标题和查看按钮，登录后逐一打开百科、藏馆、邀请、图鉴和任务中心。原稿另 3 项缺现有入口 |
| [H17｜首页 · 复用 Page 1](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=59-3313) | 已跳过 · 按用户要求沿用首页前次结果 |
| [H01｜公告详情](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=61-3366) | 已验收 · 375×812 点模拟器核对两条真实公告的标题、封面、发布方和日期，实测进入正文并返回。原稿摘要、具体公告类型及认证待字段 |
| [H17｜首页 · 优化版](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=166-10228) | 已跳过 · 按用户要求沿用首页前次结果 |
| [H17｜首页 · 优化版](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=265-10778) | 已跳过 · 按用户要求沿用首页前次结果 |
| [X_SEARCH｜搜索](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=61-3454) | 已验收 · 375×812 点模拟器对照搜索框、历史、页签和两列卡片。实测历史去重、换词清除旧结果、首发与集市分别进入详情、活动打开图鉴。动态接口对测试词成功返回 0 条，有帖结果待样本 |

## 藏品集市与市场

| 画板 | 状态 |
| --- | --- |
| [H05｜市场详情 · 当前寄售](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=44-1234) | 待补验 · 375×812 点模拟器从集市列表打开西汉九鼎，复验真实寄售 #73、¥10、卡片进入单件详情及底部按钮；累计成交量、24H 统计和最新成交缺样本 |
| [H06｜市场详情 · 当前求购](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=44-1399) | 待补验 · 375×812 点模拟器切求购页签，复验真实 ¥10 地板走势、日期轴、求购 0 条和发布入口布局；「查看更多」实际打开成交详情，待有数据求购行 |
| [H07｜成交记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=44-1599) | 待补验 · 375×812 点模拟器从市场详情进入，复验真实 7 天／24H／30 天切换、小时／日期刻度及无成交空态；30 天数据最高 ¥200、最新 ¥10，待有数据的成交行 |
| [H03｜卖同款 · 我的藏品](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=45-1019) | 已验收 · 375×812 点模拟器从市场详情打开原稿式底部弹层，核对标题、圆角、遮罩、6 件真实持有、编号与 ¥10 参考价。实测单件定价、批量勾选、列表滚动和关闭后留在市场详情。额外批量操作沿用现有功能；持有列表未返回在售条目，挂售详情另验 |
| [X_CANCEL_LISTING_CONFIRM｜取消挂售确认](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=45-1161) | 已验收 · 375×812 点模拟器从真实挂售 #116 打开原稿居中确认弹层，核对名称、编号和两按钮，点「再想想」退出，未取消挂售 |
| [H04｜发布寄售](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=45-1307) | 已验收 · 375×812 点模拟器从真实持有详情打开共用寄售弹层，核对藏品、编号、费率 5% 与汇付账户。原稿示例为 2.5% 和智付，按实际配置显示 |
| [H08｜批量购买 · 设置条件](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=45-1482) | 已验收 · 375px 等宽模拟器截图核对，真实限量与地板价；原入口打开和关闭正常，在售 1 件时加号保持 1 |
| [H09｜批量订单确认](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=45-1631) | 待补验 · 已调整卡片、总额红色和底部尺寸；原稿的优惠券及微信支付不适用现有接口，未执行预锁单或支付 |
| [H14｜数字藏品订单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=45-1813) | 已验收 · 375×812 点模拟器复验真实 #73、¥10、不可用券及汇付天下未开通，按钮显示去开通汇付钱包，开户提示可取消。已开通钱包及付款结果待样本，未提交 |
| [H10｜数字藏品详情](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=46-1593) | 待补验 · 375×812 点模拟器从真实寄售行进入，核对编号 #73、¥10 价格、详情卡和封面预览；已针对深色封面改为白色状态栏并加深背景，iOS 构建通过；登录后在 375×812 点模拟器打开真实 #73，确认白色时间和系统图标在深色封面上清楚可见；证书、独立详情图、介绍和链上字段待样本 |
| [H12｜藏品百科](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=47-1920) | 已验收 · 375×812 点模拟器核对真实藏品和限量，修复背景断层，点击卡片进入市场详情。多卡样本及原稿类型字段缺数据 |
| [H13｜藏品百科 · 筛选](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=47-2033) | 已验收 · 375×812 点模拟器打开抽屉，选择暂无地板价后确认得到空态，重置后恢复真实藏品。筛选条件依接口，缺原稿结果预览数 |
| [H15｜藏品集市 · 列表](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=47-1595) | 已验收 · 375×812 点模拟器登录后对照导航、间距、空态及汉器系列真实行（总成交 0、日成交 0、地板价 ¥10），实测地板价排序和打开详情；缺明确退市状态，地板价缺失显示横线 |
| [H16｜藏品集市 · 宫格](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=47-1789) | 已验收 · 模拟器实测汉器系列真实藏品，以宫格展示并打开详情；系列位置与实际数据一致 |
| [X_SUCCESS_MARKET｜支付成功](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=62-3593) | 待补验 · 市场单买支付结果已对照，仅接口确认完成触发；无已交付逐件编号 |
| [X_SUCCESS_BATCH｜支付成功](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=62-3670) | 待补验 · 结果判定验证拒绝待付款、取消、未知状态及非二级订单，只在二级订单已完成时使用订单真实金额与数量跳转；真实收银台往返待样本，缺逐件单价与编号 |
| [X_LIST_SUCCESS｜寄售已发布](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=62-3744) | 待补验 · 寄售结果已对照，沿用后端确认及真实价格 |
| [X_ORDER_BATCH｜二级批量购买订单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=62-3818) | 待补验 · 375×812 点模拟器最新构建打开缺单号的结果入口，实际显示加载失败。已校验订单匹配与二级类型；真实已付款和未付款批量单详情待样本 |
| [X_ORDER_WANTED_SELL｜求购出售处理记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=62-3901) | 缺数据或流程 · 备有求购出售处理记录页，已对照展示，现流程没有该页入口 |
| [X_MEDIA_VIEW｜藏品细节](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=62-4073) | 待补验 · 375×812 点模拟器从寄售单件点封面进入，核对暗底、计数与关闭返回，已修复并复验浅色状态栏；本轮复验真实封面 1/1；多图切换与铭文说明待相应资源 |
| [X_BATCH_PARAMS｜批量条件已填写](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=62-4085) | 已验收 · 375×812 点模拟器以实际地板价 ¥10 验最高单价可输入、当前 1 件在售、数量 1 及关闭；真实匹配数由下一步预锁返回，填写页无预估数，未预锁 |
| [X_LISTING_FORM｜寄售信息已填写](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=62-4291) | 已验收 · 375×812 点模拟器输入 ¥20，显示手续费 ¥1、预计收益 ¥19，未同意条款时提交禁用；已关闭，未发布寄售 |
| [X_PAY_MARKET｜支付密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=96-8762) | 缺数据或流程 · 现有集市单买走收银台，原稿站内密码不适用 |
| [X_PAY_BATCH｜支付密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=96-8979) | 缺数据或流程 · 批量走现有收银台，原稿站内密码不适用 |
| [X_LIST_PASSWORD｜确认寄售密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=96-9218) | 待补验 · 寄售确认密码的藏品卡、真实编号和价格已对照 |
| [X_LISTING_CANCELLED｜挂售已取消](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=287-10756) | 待补验 · 现有取消成功提示已对照，待适合测试的挂售记录 |
| [X_WANTED_FORM｜发布求购](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=295-10866) | 已验收 · 375×812 点模拟器实测从当前求购打开表单，以真实藏品填写 ¥10、合计回显、数量从 1 增到 2、关闭后返回市场详情。未提交 |
| [X_WANTED_SELL｜确认出售](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=295-11063) | 待补验 · 确认出售弹层样式已对照，缺本单费用、到手净额和编号 |
| [X_WANTED_SELL_SUCCESS｜出售成功](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=300-10968) | 缺数据或流程 · 接口仅确认受理，已提交状态不按原稿显示结算成功 |
| [X_WANTED_SELL_PASSWORD｜资产管理密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=311-16545) | 待补验 · 已核对求购出售密码原稿，保留当前密码及真实单据信息 |

## 商城

| 画板 | 状态 |
| --- | --- |
| [M02｜商城](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=63-3879) | 已验收 · 375×812 点模拟器对照导航、专区、精选和推荐，复验真实西汉九鼎、品牌缩略图及文脉 404 提示；此前已点验购物车。轮播接口当前返回空数组，宣传图及轮播点击待真实配置 |
| [M05｜文脉专区](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=63-4205) | 待补验 · 375×812 点模拟器对照积分卡、全部分类、纹理和连续背景，复验真实 10 文脉及 404 时「文脉商品暂不可用」。待有真实商品复验精选横滑、分类和网格；缺精选作者头像 |
| [M04｜数字藏品详情](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=63-4462) | 已验收 · 西汉九鼎，滚动至长图末尾 |
| [M03｜实物藏品详情](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=63-4661) | 已验收 · 375×812 点模拟器以真实商品对照封面、¥188、库存 5 件、配送、收货信息和底栏。此前由品牌点入、滑至正文并验证购买须知和购买弹层；已用最新版复验。当前样本缺独立详情图、发行阶段及链上信息 |
| [M06｜文脉藏品详情](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=63-4846) | 待补验 · 封面、发行参数和兑换底栏按原稿调整；仅真实数字类型显示寄存，兑换须知使用页面说明。文脉商品接口仍返回 404，详情需真实商品，缺 3D、期次、作者等级和收藏状态 |
| [M01｜分享](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-4118) | 已验收 · 模拟器核对西汉九鼎真实海报、二维码、取消和分享至动态；第三方渠道仍通过系统分享 |
| [M07｜确认文脉兑换](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-4337) | 待补验 · 兑换弹层、寄存提示、商品卡和数量按原稿调整，缺价显示横线。等待真实文脉商品复验弹层 |
| [M08｜确认订单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-4541) | 已验收 · 375×812 点模拟器复验真实地址、商品、钱包余额和确认订单，数量 1 增至 2 时按 ¥188.00、¥376.00 分别查询可用券，接口均返回空。取消保留选券等六分支离线通过；有券样本及实际付款待验，未提交 |
| [M09｜购物车](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-4775) | 待补验 · 375×812 点模拟器已登录复验真实空购物车，底色连续、全选未选中，合计 ¥0.00、结算 (0) 禁用；待真实商品核对分组列表、数量和勾选 |
| [M10｜发售历程](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-4874) | 已验收 · 真实单阶段，打开及关闭 |
| [X_CART_CASH_ORDER｜购物车订单确认](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-5086) | 待补验 · 确认页已对照；待有实物条目验证地址与金额 |
| [X_CART_PHYSICAL_ORDER｜购物车实物订单确认](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-5181) | 待补验 · 375×812 点模拟器使用真实空购物车复验无选中商品时的引导，隐藏无意义的金额和提交栏；有选中条目时待复验商品、地址及金额 |
| [X_CASH_DIGITAL_ORDER｜确认数字订单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-5286) | 缺数据或流程 · 数字商品缺独立结算接口 |
| [X_CART_GROUPED_PREVIEW｜分别确认商品](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=65-5346) | 待补验 · 已按现有商品类型展示分组，实物组使用实物小计检查可用券，应付及支付方式以订单为准。测试账号购物车为空，待带有两类商品的真实样本 |
| [X_SUCCESS_CASH｜支付成功](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=66-4704) | 待补验 · 已对照共用支付结果页，真实实物支付后可进入；待已有已支付交易验收 |
| [X_SUCCESS_CASH_DIGITAL｜支付成功](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=66-4773) | 缺数据或流程 · 共用结果布局已适配，暂无独立数字成功入口 |
| [X_SUCCESS_CART｜支付成功](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=66-4842) | 缺数据或流程 · 共用结果布局已适配，暂无单独购物车成功入口 |
| [X_SUCCESS_POINTS｜兑换完成](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=66-4911) | 缺数据或流程 · 兑换结果布局已适配，未找到现有文脉兑换使用此结果模板的入口 |
| [X_ORDER_CASH_PHYSICAL｜商城实物购买订单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=66-4980) | 待补验 · 375×812 点模拟器用真实已取消单复验连续浅金导航、脱敏收件人、¥188 与运费 ¥0；原稿为待发货，需对应样本，缺来源和返回商品路由字段 |
| [X_PAY_CASH｜支付密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=96-9453) | 待补验 · 原稿居中密码组件已对照；当前实物建单后走收银台或待付款订单原有流程 |
| [X_PAY_CASH_DIGITAL｜支付密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=96-9738) | 缺数据或流程 · 数字订单没有独立支付流程，密码样式已按共用组件调整 |
| [X_PAY_CART｜支付密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=96-9996) | 待补验 · 原稿密码组件已对照；实物购物车建单后沿用现有支付，数字购物车缺接口 |
| [X_PAY_POINTS｜确认文脉兑换](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=96-10088) | 缺数据或流程 · 原稿密码组件已对照，现有文脉兑换流程无该独立密码弹层 |
| [M11｜品牌专区](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=306-11011) | 已验收 · 375×812 点模拟器复验浅金头部、实际手机分类及 ¥188 商品卡；此前点卡片已进入实物详情。原稿的品牌身份、标签、排序筛选和独立店铺页待数据 |

## 订单与售后

| 画板 | 状态 |
| --- | --- |
| [P05｜我的订单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=23-895) | 已验收 · 375×812 点模拟器验证通用列表、状态切换、无匹配搜索及清除恢复、真实已取消订单进入详情并返回。状态文案修正后重新打开原订单，仍正确显示已取消、¥188 及 ¥0 运费。各独立订单状态按对应画板记录 |
| [P14｜订单详情 · 待付款 · 邮寄](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=24-1049) | 待补验 · 邮寄待付款卡片、实际金额和倒计时已对照 |
| [P18｜订单详情 · 待发货 · 邮寄](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=24-1158) | 待补验 · 邮寄待发货状态已对照；缺预估发货时间 |
| [P17｜订单详情 · 待发货 · 寄存](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=24-1285) | 待补验 · 寄存待发货状态已对照；缺库位、入库编号 |
| [P15｜订单详情 · 交易完成 · 邮寄](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=25-1263) | 待补验 · 邮寄完成状态已对照；缺签收时间与承运商 |
| [P16｜订单详情 · 交易完成 · 寄存](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=25-1395) | 待补验 · 寄存完成状态已对照；缺仓库入库时间 |
| [P07｜批量购买订单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=25-1511) | 待补验 · 批量订单按真实接口展示单价、总额和状态；逐件入库和编号待接口字段，不再显示全部已入库 |
| [P08｜挂售详情](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=25-1626) | 已验收 · 375×812 点模拟器由「我的交易」打开真实寄售 #116，显示本人头像、昵称和 ¥230，取消弹层可退出。已出售页签真实空态；缺独立挂售单号、挂售时间及收款方式样本 |
| [P10｜更换地址](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=26-1747) | 已验收 · 375×812 点模拟器核对定位入口、地址表单、真实默认地址与底栏，点击已有地址可回填。原稿静态地图改由现有系统选点入口提供，未保存或删除地址 |
| [P12｜申请退款](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=27-1808) | 待补验 · 退款表单按原稿调整，数量到达上下限时按钮显示浅色，待真实可申请退款订单 |
| [P13｜申请退货退款](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=27-1924) | 待补验 · 退货退款表单按原稿调整，寄件信息用双层地址卡，待真实可申请退货退款订单 |
| [P11｜申请换货](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=27-2048) | 待补验 · 换货表单按原稿调整，换新地址用双层地址卡，待真实可申请换货订单 |
| [P19｜订单详情 · 待付款 · 寄存](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=36-1902) | 待补验 · 寄存待付款状态已对照，保留真实金额和倒计时 |
| [P22｜选择退货原因弹层](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=36-2105) | 待补验 · 原因选择弹层已调整，沿用现有可选项 |
| [P02｜售后类型](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=47-5575) | 待补验 · 售后类型和订单摘要按原稿调整，使用已有接口 |
| [X_ORDERS_UNPAID｜我的订单 · 待付款](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-4844) | 待补验 · 375×812 点模拟器分组复验选中标签及真实 0 条，切换时清除上一页订单；倒计时和操作区待真实待付款单 |
| [X_ORDERS_DISPATCH｜我的订单 · 待发货](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-5103) | 待补验 · 375×812 点模拟器分组复验页签和 0 条空态；非空卡片及操作待真实样本 |
| [X_ORDERS_RECEIPT｜我的订单 · 待收货](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-5362) | 待补验 · 375×812 点模拟器分组复验页签和 0 条空态；非空卡片及操作待真实样本 |
| [X_ORDERS_AFTERSALE｜我的订单 · 退款售后](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-5629) | 待补验 · 375×812 点模拟器分组复验空态；现有实物订单适配层对售后页签直接返回空，真实进度卡片待服务支持 |
| [X_ORDERS_TRANSFER｜我的订单 · 转赠](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-5945) | 待补验 · 原稿已核对，375×812 点模拟器复验转出、接收接口均返回 404，随后切回全部恢复 7 条实物订单。现有「已完成」为额外页签 |
| [X_ORDER_POSTAL_RECEIPT｜邮寄订单待收货](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-6204) | 待补验 · 邮寄待收货与物流摘要按原稿调整，缺预计送达时间 |
| [X_ORDER_STORED_RECEIPT｜寄存提货订单待收货](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-6337) | 待补验 · 寄存提货待收货按原稿调整，使用实际已发货状态 |
| [X_ORDER_PICKUP_REQUESTED｜提货申请已提交](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-6453) | 缺数据或流程 · 提货申请成功沿用原提示，接口缺独立处理中标志 |
| [X_ORDER_LOGISTICS｜订单物流跟踪](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-6571) | 待补验 · 订单物流跟踪已对照，需真实物流单和轨迹 |
| [X_ADDRESS_SELECTED｜地址已选](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-6643) | 已验收 · 375×812 点模拟器核对管理模式回填与金色选中态；实物结算点击已有地址可返回商品，重新打开确认弹层时回显地址与真实金额，未创建订单 |
| [X_REASON_SELECTED｜原因已选](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=67-6737) | 待补验 · 原因选择回显按原稿调整，待表单交互 |
| [X_AFTERSALE_SWAP_FILLED｜换货已填](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=68-5538) | 待补验 · 已填写换货态按原稿调整 |
| [X_AFTERSALE_REFUND_FILLED｜退款已填](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=68-5679) | 待补验 · 已填写退款态按原稿调整 |
| [X_AFTERSALE_RETURN_FILLED｜退货退款已填](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=68-5795) | 待补验 · 已填写退货退款态按原稿调整 |
| [X_AFTERSALE_SWAP_PROGRESS｜换货申请进度](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=68-5921) | 待补验 · 换货进度框架按原稿调整，缺实际处理进度与时间 |
| [X_AFTERSALE_REFUND_PROGRESS｜退款申请进度](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=68-6051) | 待补验 · 退款进度框架按原稿调整，缺实际处理进度与时间 |
| [X_AFTERSALE_RETURN_PROGRESS｜退货退款申请进度](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=68-6171) | 待补验 · 退货退款进度框架按原稿调整，缺实际处理进度与时间 |
| [X_SUCCESS_PERSONAL｜原笔订单支付结果](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=68-6415) | 待补验 · 与实物现有支付结果对照，实际订单信息以服务端确认状态展示 |
| [X_AFTERSALE_VALIDATION｜申请校验](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=309-11057) | 待补验 · 校验提示按原稿调整，沿用现有表单校验 |
| [X_AFTERSALE_IMAGE｜选择凭证图](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=309-11183) | 待补验 · 凭证入口按原稿调整，相册选择为系统组件 |
| [X_PAY_PERSONAL｜确认原笔订单支付](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=309-11311) | 待补验 · 原稿为居中密码，已调整共用组件；实物待付页保留实际数字键盘及收银台流程 |

## 转赠

| 画板 | 状态 |
| --- | --- |
| [P09｜转赠 · 已接收](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=26-1538) | 待补验 · 接收详情视觉已调整；转赠列表接口返回 404，模拟器无可打开的记录 |
| [P21｜转赠 · 物流跟踪弹层](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=26-1626) | 待补验 · 已对照弹层框架，现有接口缺运单、承运商、客服电话及轨迹 |
| [P20｜转赠 · 已转赠](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=36-2015) | 待补验 · 转赠详情视觉已调整；转赠列表接口返回 404，模拟器无可打开的记录 |
| [X_TRANSFER_RECIPIENT_PRESET｜接收人已填](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=69-5919) | 待补验 · 已按原稿调整真实接收人展示 |
| [X_TRANSFER_SUCCESS｜转赠完成记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=69-6119) | 待补验 · 已对照完成页，当前成功返回缺交易时间和链上存证 |
| [X_TRANSFER_RECIPIENT_INVALID｜接收人校验](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=309-11420) | 待补验 · 本人校验失败弹层已调整 |
| [X_TRANSFER_PASSWORD｜转赠密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=309-11594) | 待补验 · 沿用现有密码校验与转赠提交，去除与支付无关的购入价 |
| [X_TRANSFER_FORM｜转赠 · 输入接收人](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=311-11392) | 待补验 · 转赠卡、输入和说明已对照。当前持有样本点击未进入表单，待支持转赠的藏品复验接收人查询 |

## 社区

| 画板 | 状态 |
| --- | --- |
| [C03｜社区 · 全部](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=71-6068) | 待补验 · 之前等宽截图确认两图和金色指示条，三个页签可切换；375×812 点模拟器本轮帖子接口 HTTP 200 但业务码 500，已核到重试状态，三图和帖子交互待恢复，缺作者等级 |
| [X_FEED_FOLLOW｜社区 · 关注](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=71-6237) | 待补验 · 关注页签已切换并显示真实内容；无关注总数字段，当前样本的部分图片未正常加载 |
| [X_FEED_HOT｜社区 · 热门](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=71-6376) | 待补验 · 热门页签已切换，接口当前无热门活动，待真实活动样本；未增加更多入口 |
| [C04｜话题 · 复用 Page 1](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=71-6525) | 待补验 · 375×812 点模拟器对照默认原纹理及头图，复验白色状态栏、真实青铜器话题及平台返回统计；话题帖子服务返回业务码 500，已核加载失败态，待真实讨论内容 |
| [C06｜发布 · 复用 Page 1](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=71-6802) | 已验收 · 375×812 点模拟器复验白色导航和连续页面底色，真实话题回填，内容为空时发布禁用。多图片预填和放弃确认见相应画板，未发布 |
| [C01｜帖子详情](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=71-6866) | 待补验 · 评论及回复卡、输入区、帖子布局已适配；未加无接口的评论热度排序及作者等级 |
| [X_POST_SUNN｜Sunn的动态](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-6862) | 待补验 · 原稿已核对，共用动态详情显示实际作者；待评论数据 |
| [X_POST_SELF_01｜本人的看展记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-6996) | 待补验 · 原稿已核对，共用本人动态详情；待真实数据 |
| [X_POST_SELF_02｜本人的收藏感受](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-7128) | 待补验 · 原稿已核对，共用动态详情；待真实数据 |
| [X_COMMENT_INPUT｜评论](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=492-11546) | 待补验 · 评论弹层和计数已按原稿调整，保持现有文本提交 |
| [X_COMMENT_INPUT｜回复](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=493-11678) | 待补验 · 回复引用、输入和计数已按原稿调整 |
| [X_POST_XH_EXHIBITION｜小红的看展记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-7260) | 待补验 · 原稿已核对，共用作者动态详情；待真实数据 |
| [X_POST_SELF_NEW｜本人新发布的动态](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-7391) | 待补验 · 原稿已核对，共用本人动态详情与真实无评论状态 |
| [X_TOPIC_LATEST｜话题 · 最新](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-7489) | 待补验 · 按原稿调整独立头图颜色、讨论区和参与按钮，切换排序时隐藏旧结果。原稿右上为分享图标，当前为排序快捷入口。375×812 点模拟器已复验最新头图、选中页签和底部入口，点「参与话题」打开并预填青铜器。默认和最新帖子接口均返回业务码 500，非空讨论列表待样本 |
| [X_AUTHOR_XH｜小红设计师的主页](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-7620) | 待补验 · 作者主页头部、数据与展品区域已对照；展示实际作者 |
| [X_AUTHOR_EMMA｜Emma的主页](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-7733) | 待补验 · 作者主页及空态已对照 |
| [X_PUBLISH_FILLED｜发布已填写](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-7870) | 已验收 · 375×812 点模拟器对照已填写标题、正文、话题标签与黑色发布按钮；此前复验商品分享带入真实封面。本轮使用本地测试输入并从离开提示放弃，未发布；原稿的两张配图使用示例素材 |
| [X_PUBLISH_RESULT｜发布完成](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-7941) | 待补验 · 原稿已对照；新帖跳转需发布结果带帖子 ID |
| [X_IMAGE_PREVIEW｜本帖配图连续浏览](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-8024) | 待补验 · 配图滑动、页码和关闭入口沿用 |
| [X_IMAGE_PREVIEW_NEW｜已发布两图](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-8043) | 待补验 · 共用图片浏览器已调整；待真实多图片验收 |
| [C02｜帖子详情分享](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-8062) | 待补验 · 海报和底部弹层已对照；沿用现有二维码与系统分享，未加入特定平台 SDK |
| [C05｜话题选择](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=75-8193) | 已验收 · 375×812 点模拟器复验真实话题、选中回填、无匹配搜索及重开时清空搜索、保留已选话题。缺原稿官方标识 |
| [X_PUBLISH_LEAVE_CONFIRM｜保留当前发布](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=314-11142) | 已验收 · 模拟器复验离开提示、继续编辑、选中话题与图片保留 |

## 我的

| 画板 | 状态 |
| --- | --- |
| [P06｜我的钱包](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=26-1838) | 已验收 · 375×812 点模拟器对照堆叠卡片及真实 10 文脉、汇付天下未开户，实测打开文脉明细及返回。账户类型及开户状态取实际接口，复验未开户中性色卡及开户提示可取消。原稿的易宝卡、账户尾号和支付余额待接口 |
| [U03｜优惠券 · 可使用](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=37-2120) | 待补验 · 375×812 点模拟器复验可使用空态及分类；最新版复验空态文字对比度；实测从领券中心切回，可用券接口成功返回 0 条，真实券卡待样本 |
| [U03｜优惠券 · 已使用](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=37-2242) | 待补验 · 375×812 点模拟器实测切换已使用，接口成功返回 0 条；非空卡片及用券时间待样本 |
| [U03｜优惠券 · 已过期](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=36-2218) | 已验收 · 模拟器核对真实过期券、金额、无门槛、有效时间和分类切换；该券无封面；同轮实测领券中心成功返回 0 条 |
| [P01｜侧边栏](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=76-7663) | 已验收 · 模拟器复验真实账户、打开、关闭和优惠券入口；保留既有额外菜单，无数据的状态提示已移除 |
| [U07｜我的个人主页](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=76-7860) | 待补验 · 375×812 点模拟器复验白色状态栏、真实持有 6 件、粉丝及关注入口，点击关注对象进入他人主页。动态接口报错，待帖子样本核对 |
| [U07｜我的个人主页](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=511-15064) | 已验收 · 375×812 点模拟器实测发售藏品页签和真实寄售 #116、¥230。原稿显示发行藏品和限量角标，现有本人接口提供寄售编号及价格 |
| [U10｜他人个人主页 · 动态](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=76-8009) | 待补验 · 375×812 点模拟器由真实关注列表进入，核对头像、昵称、已关注状态及页签；本人和他人的帖子接口返回业务码 500，当前显示重试 |
| [U10｜他人个人主页 · 商城](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=494-12431) | 待补验 · 375×812 点模拟器复验商城页签和真实失败状态，店铺商品接口返回 404，待真实商品列表 |
| [U10｜他人个人主页 · 发售藏品](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=494-12657) | 待补验 · 375×812 点模拟器复验发售藏品页签；作品接口返回 404，目前显示暂无可展示的发售藏品 |
| [U13｜设置](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=77-7830) | 已验收 · 模拟器核对分组、实际运行版本、退出按钮及消息通知入口 |
| [U02｜账号与安全](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=77-7920) | 已验收 · 375×812 点模拟器核对基本资料、安全分组、真实昵称与等级、脱敏手机号、实名状态，编辑入口能打开并返回。支付密码状态和独立资产管理密码项缺对应字段或流程 |
| [U04｜隐私设置](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=77-8023) | 待补验 · 375×812 点模拟器核对系统权限、政策公告分组；线上隐私读取返回 404，已复验「展示设置暂不可用」及隐私政策、更新公告的跳转。真实开关状态待复验，缺「展示我的商品」字段 |
| [U06｜消息通知](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=77-8109) | 待补验 · 375×812 点模拟器核对系统设置入口、分组和提示；订阅接口 404，修复并复验「订阅设置暂不可用」。真实开关状态、收藏品上新订阅和系统授权状态待接口 |
| [U09｜通用设置](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=77-8183) | 已验收 · 375×812 点模拟器对照分组、实际缓存 4 KB 和本机开关状态，确认清理弹窗可打开并取消。iOS 开启色为原生蓝，保留现有非 Wi-Fi 上传开关 |
| [U05｜邀请好友](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=77-8244) | 已验收 · 375×812 点模拟器复验海报、真实邀请码与二维码，实测邀请记录跳转及打开系统分享后取消；原稿下载入口与现有分享入口不同 |
| [X_ACCOUNT_KYC｜实名认证](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=77-8390) | 待补验 · 表单、提示 banner 与底部按钮按原稿调整，沿用实名校验 |
| [X_ACCOUNT_KYC_SUCCESS｜实名认证成功](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=77-8464) | 已验收 · 375×812 点模拟器从账号与安全进入真实已认证状态，对照渐变、对勾和脱敏账号，实测返回账号安全及回我的。直接调试入口返回首页；认证时间和本次提交后的资料待样本 |
| [U16｜博古架 · 复用 Page 1 藏馆](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=78-8261) | 待补验 · 375×812 点模拟器修复并复验纸纹遮挡，积分卡显示真实 10 文脉，展台接口返回 404，页面单独提示重试；展位网格待接口可用 |
| [U16｜博古架 · 增益弹窗](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=811-13285) | 待补验 · 增益与收益共用现有入口，按原稿调整实际返利/收益数据展示 |
| [U14｜任务中心](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=78-8578) | 待补验 · 已登录的 375×812 点模拟器核对签到卡、当月日历与真实连续签到状态；未执行签到。实测任务接口 404，前端显示任务列表暂不可用并去除与日历重复的签到行，本轮由侧栏打开复验修后提示及签到行去重，积分入口的纯任务模式仍显示签到入口；真实任务与月历史数据待接口 |
| [U14｜任务中心-奖励明细](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=821-14501) | 待补验 · 375×812 点模拟器从任务中心点入，复验任务接口 404 时白色卡片显示「奖励明细暂不可用」；有真实奖励时的列表、积分及奖励类型待数据 |
| [U15｜藏品图鉴](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=78-8695) | 待补验 · 375×812 点模拟器从我的打开，复验线上系列返回空数组、真实空态和返回；对照原稿修复并复验深色背景的白色状态栏。系列轴、点亮卡和详情入口待真实系列，缺编号与创作者字段 |
| [U17｜榜单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=78-8772) | 待补验 · 榜单领奖台、排名卡及分类按原稿调整；375×812 点模拟器从侧栏进入，核对真实藏品榜空态，并实测切换邀请、日消费、热度、作者四类；四类接口均返回 404，排名卡待真实数据 |
| [X_POINTS｜文脉积分记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=78-8907) | 待补验 · 375×812 点模拟器对照余额卡、分类栏和空态，显示真实余额 10 文脉；实测从我的进入、切换获取和消耗、打开及关闭规则、跳转专区和任务中心。明细接口返回 0 条，获取和消耗记录行待样本 |
| [X_RACK_SELECT｜选择放入此展位的藏品](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=78-8996) | 待补验 · 展位藏品选择已对照；候选资格需接口 |
| [X_UTIL_PROFILE_EDIT｜编辑昵称](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=87-8573) | 待补验 · 375×812 点模拟器从账户页打开，核到昵称回显、字符计数及取消返回；保存和新昵称校验待实测 |
| [X_LOGOUT_CONFIRM｜退出登录确认](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=87-8675) | 已验收 · 模拟器核对退出弹层的遮罩、文案、按钮及取消返回；未确认退出 |
| [P02｜我的 · 订单与动态](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=179-10628) | 待补验 · 375×812 点模拟器核对真实会员、资产和订单模块，复验「动态／藏品展示」切换。本人动态返回失败，列表有数据时待复验 |
| [P04｜我的 · 藏品展示](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=307-15757) | 已验收 · 375×812 点模拟器验证从「我的」切换藏品展示、排序菜单、真实分组及 6 个持有编号，可继续进入持有详情。账号仅有一个分组 |
| [U08｜我的藏品详情 · 优化版](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=348-11211) | 已验收 · 375×812 点模拟器对照柔光、粒子和真实持有信息，实测从编号列表打开详情并点「藏品故事」滚到真实正文。接口仅返回封面，原稿悬浮 3D 模型待资源 |
| [X_INVITE_RECORDS｜邀请记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=353-11226) | 待补验 · 375×812 点模拟器复验接口成功返回 0 人、真实空态，实测从邀请页进入并打开奖励明细；有邀请人的列表与奖励状态待样本，缺奖励状态细分和等级字段 |
| [X_RACK_INCOME｜展台收益说明](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=370-11283) | 待补验 · 收益卡已对照，实际收益与缺字段分开显示 |
| [X_RACK_UNLOCK｜解锁展台](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=370-11701) | 待补验 · 375×812 点模拟器实测打开居中弹层和无展台数据状态；展台接口为 404，解锁进度、精确比例和持有量待数据 |
| [X_RACK_RULES｜规则说明](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=370-12114) | 已验收 · 375×812 点模拟器修复并实测底部黑色确认按钮正常显示和关闭；分节编号、遮罩和弹层对照原稿，规则按现有数据和说明显示 |
| [U05-1｜邀请记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=875-13642) | 待补验 · 375×812 点模拟器直接打开「奖励明细」，同一邀请接口成功返回 0 条，三项计数、空态及筛选切换已复验；非空奖励状态待真实样本 |

## 权益与服务

| 画板 | 状态 |
| --- | --- |
| [U01｜权益兑换邮费支付](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=79-8339) | 待补验 · 邮费确认弹层已改用真实地址、费用与服务提示，待有效权益数据 |
| [X_UTIL_SELECT｜选择权益卡牌](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=79-8549) | 待补验 · 藏品名称与编号来自持有详情；两项服务入口为固定值，已将展示改为资格待确认并移除固定数量。375×812 点模拟器以真实持有 #154 打开，确认两张卡均显示资格待确认且无固定数量。原稿的真实可用数量、到期日与已使用状态仍待接口 |
| [X_UTIL_PASSWORD｜权益操作密码](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=79-8636) | 待补验 · 权益密码弹窗已按原稿单列实际藏品编号，沿用原验证流程 |
| [X_UTIL_ENTITLEMENT_PROGRESS｜权益兑换记录](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=79-8712) | 待补验 · 兑换结果布局已对照；履约状态、申请时间和支付方式待返回字段 |
| [X_UTIL_NFC｜NFC验真](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=79-8791) | 待补验 · NFC 验真界面已调整，成功图仅在服务端确认匹配时显示 |
| [X_UTIL_CUSTODY_ORDER｜寄回托管订单](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=79-8821) | 待补验 · 375×812 点模拟器以真实持有 #154 对照草稿页，局部修复顶部浅金渐变接缝，修后只复验顶部；iOS 构建通过。原稿已匹配标签、已上传实物图、寄回地址和提交状态待真实托管数据 |

## 消息

| 画板 | 状态 |
| --- | --- |
| [H11｜消息](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=46-1731) | 待补验 · 消息分组、未读和原稿图标已对照；模拟器线上分类接口返回 404，未能进入真实消息列表 |
| [X_MESSAGES_CHAT｜私信](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=61-3552) | 待补验 · 375×812 点模拟器从真实关注者主页打开，聊天记录接口返回 404，前端显示私信暂未开放并隐藏输入栏。头像、气泡、认证标识和藏品分享待真实样本 |
| [X_MESSAGES_CHAT_MORE｜私信 · 更多功能](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=710-13183) | 待补验 · 私信仅支持文本；原稿附件入口和藏品分享未接入 |

## 通用弹窗

| 画板 | 状态 |
| --- | --- |
| [X_UTIL_INFO｜操作说明](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=61-3621) | 待补验 · 通用操作说明已对照；暂无现有页面处于此状态 |
| [X_CONTEXT_INFO｜相关说明](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=61-3633) | 已验收 · iPhone 18 Pro 模拟器从文脉积分记录打开相关说明，核对布局、文字、遮罩和关闭按钮 |
| [X_ACTION_FEEDBACK｜操作提示](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=61-3647) | 待补验 · 通用完成状态已对照；暂无现有页面调用 |

## 通用密码输入

| 画板 | 状态 |
| --- | --- |
| [X_PASSWORD_PAY｜输入支付密码 · 未输入](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=699-12957) | 待补验 · 共用数字键盘弹层尺寸、金额、钱包区和空密码格已对照 |
| [X_PASSWORD_PAY_TYPING｜输入支付密码 · 输入中](https://www.figma.com/design/q6dv8UkvP9mgDDAsTZ1RWU/集市-中式?node-id=699-13327) | 待补验 · 输入点、当前格和删除键已按原稿调整，尚无可安全打开的待支付订单 |

