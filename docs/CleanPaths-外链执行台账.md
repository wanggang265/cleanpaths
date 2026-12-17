---
title: "CleanPaths 外链执行台账"
类型: 执行台账
状态: 使用中
创建日期: 2026-12-12
关联站点: https://cleanpaths.io/
上游文档: "[[cleanpaths-backlink-plan-20261211]]"
---

# CleanPaths 外链执行台账

> [!info] 怎么用
> 本台账对应 [[cleanpaths-backlink-plan-20261211]] 的 §1.4、§3、§4、§5。规则只有三条：
> 1. **先填 A/B/C 分层，再发第一条链**（分层未完成前，锚文本表的「已发」列保持 0）。
> 2. 每条外链上线后 7 天内补「是否索引」，30 天内补「引荐访问」；超过 30 天仍空的行标灰作废。
> 3. 周报只抄本文件底部「周报汇总」的数，不另开表。

---

## A · 存量引用域分层（40 个 · 12-14 DFS 全量实测）

> 判据见方案 §1.4（§1.4 原文不在本仓，12-14 分层按以下重构口径执行：**A=dofollow+rank≥400+内容/目录渠道+主题可接受；B=真实存在但 nofollow 或评论线遗产；C=未挂链/未过审/不可见**。§1.4 找回后须复核一遍。rank 为 DataForSEO 0-1000 制，越高越强。）

| # | 域名 | 来源类型 | 有无流量 | 已索引 | 主题相关 | 档位 | 处理备注 |
|---|---|---|---|---|---|---|---|
| 1 | dev.to | 文章平台 | — | 是 | 是 | A | rank625 dofollow；2 篇文章 3 链；唯一有权重引用域 |
| 2 | sideprojectors.com | 目录站 | — | 是 | — | B | rank429 nofollow；已收录挂UTM ✓；衍生 comingup.io 聚合 9 链 |
| 3 | saashub.com | 目录站 | — | — | — | C | 12-14 DFS 全量未见挂链；CF 拦截 curl 不可自查→待人工浏览器复核 |
| 4 | alternativeto.net | 目录站 | — | — | — | C | DFS 未见挂链；审核慢属正常，不再等待 |
| 5 | loker.qzz.io | 文章镜像 | — | 待核 | 是 | B | rank179 dofollow；dev.to 两篇镜像页均见链（12-05/12-08 first_seen，原 404 页已复活） |
| 6 | viesearch.com | 目录站 | — | — | — | C | DFS 未见；50+ 天未过审，按 C 单纪律不再等待 |
| 7 | openupvote.com | 目录站 | — | — | — | C | DFS 未见；同 10-21~26 批次 |
| 8 | listoffreeware.com | 目录站 | — | — | — | C | DFS 未见；同批次 |
| 9 | sideprojects.net | 目录站 | — | — | — | C | DFS 未见；同批次 |
| 10 | tooltrove.com | 目录站 | — | — | — | C | DFS 未见；同批次 |
| 11 | aifindy.com | 目录站 | — | — | — | C | DFS 未见；同批次 |
| 12 | admin.phacility.com | CMS评论 | — | 待核 | 否 | B | rank622 dofollow 但=评论线 BBCode 发坏残留（锚文本带 [/url] 乱码）；预计被站长清理，不当资产指望 |
| 13 | blogs.oregonstate.edu | CMS评论 | — | 待核 | 否 | B | rank553 nofollow；评论线产物 |
| 14 | vam.ac.uk | CMS评论 | — | 待核 | 否 | B | rank495 dofollow 但=评论线关键词堆砌锚（'PNG to DXF SVG to DXF…'）；博物馆博客随时可能被删，权重不被 Google 计入的风险高 |
| 15 | largeassmovieblogs.com | CMS评论 | — | 待核 | 否 | B | rank467 nofollow；评论线产物 |
| 16 | sites.williams.edu | CMS评论 | — | 待核 | 否 | B | rank446 nofollow；评论线产物 |
| 17 | bakerella.com | CMS评论 | — | 待核 | 否 | B | rank443 nofollow；C 表#6/#14 审计无链，DFS 见第三页（easter-treats）有链 |
| 18 | mckinley.k12.hi.us | CMS评论 | — | 待核 | 否 | B | rank437 dofollow；评论线产物（学校博客，被清概率高） |
| 19 | spectral.ro | CMS评论 | — | 待核 | 否 | B | rank422 dofollow；评论线产物 |
| 20 | elperiodicodelaenergia.com | CMS评论 | — | 待核 | 否 | B | rank373 nofollow+ugc；12-14 新发现 |
| 21 | theinterfaithintrepid.blog | CMS评论 | — | 待核 | 否 | B | rank372 nofollow |
| 22 | dinnerwithjulie.com | CMS评论 | — | 待核 | 否 | B | rank346 nofollow |
| 23 | craftberrybush.com | CMS评论 | — | 待核 | 否 | B | rank341 nofollow |
| 24 | bytecellar.com | CMS评论 | — | 待核 | 否 | B | rank320 nofollow；37 链/多页评论，评论线最大残留域 |
| 25 | bevcooks.com | CMS评论 | — | 待核 | 否 | B | rank302 nofollow |
| 26 | visitrichmond.co.uk | CMS评论 | — | 待核 | 否 | B | rank298 nofollow |
| 27 | iwanori.info | CMS评论 | — | 待核 | 否 | B | rank258 dofollow；HPB 日式评论页 |
| 28 | nymi.com | CMS评论 | — | 待核 | 否 | B | rank250 dofollow；Wix 评论页 |
| 29 | ornithology.com | CMS评论 | — | 待核 | 否 | B | rank244 nofollow；47 链/多页 |
| 30 | certifiedpastryaficionado.com | CMS评论 | — | 待核 | 否 | B | rank238 nofollow |
| 31 | yukmakan.com | CMS评论 | — | 待核 | 否 | B | rank233 dofollow；Wix 评论页 |
| 32 | ficoedc.com | CMS评论 | — | 待核 | 否 | B | rank230 nofollow；comment-page-32 |
| 33 | yourkoalaa.com | CMS评论 | — | 待核 | 否 | B | rank229 dofollow；Wix 评论页 |
| 34 | takeda-seika.com | CMS评论 | — | 待核 | 否 | B | rank220 dofollow；HPB 日式评论页 |
| 35 | rockleyfamilyfoundation.org | CMS评论 | — | 待核 | 否 | B | rank213 nofollow |
| 36 | oliverfps.com | CMS评论 | — | 待核 | 否 | B | rank179 nofollow |
| 37 | comingup.io | 聚合站 | — | 待核 | 是 | B | rank89 nofollow；sideprojectors 聚合自动分发 9 链（被动获得，免费二次分发渠道） |
| 38 | babybumphotography.com | CMS评论 | — | 待核 | 否 | B | C 表#15 挂链✓(12-12)；DFS 未及，7 天内复核是否仍挂 |
| 39 | cocoristorante.it | CMS评论 | — | 待核 | 否 | B | C 表#4 挂链✓(11-18)；DFS 未见，可能已掉 |
| 40 | ashiya-purin.com | CMS评论 | — | 待核 | 否 | B | C 表#5 挂链✓(11-21)；DFS 未见，可能已掉 |

分层小计（12-14 填）：**A 类 1 个 · B 类 31 个 · C 类 8 个**（dofollow 域共 11 个，其中 10 个为评论线遗产不计 A）

> 并轨注（12-14）：DFS Backlogs API 全量拉取完成——DFS 可见 29 域（123 条活链）+ 已知但 DFS 未见 11 域，合计 40 行（原预估 25 系低估）。评论线 346 条发帖在 DFS 的最终映像=约 20 个可访问域、绝大多数 nofollow 或 ugc，坐实 12-11「评论线无效」裁决。A 类增长只能来自：dev.to 文章2（W1）、目录批量收录（W2）、outreach（W3）——6 周计划主线不变。

---

## B · 锚文本 × 目标页配额

| 目标页 | 占比 | 目标条数（按 40 条新链计） | 已发 | 差额 |
|---|---|---|---|---|
| `/png-to-dxf/` | 60% | 24 | 0 | 24 |
| `/for/cricut-sellers/` | 20% | 8 | 0 | 8 |
| 首页（品牌向） | 20% | 8 | 0 | 8 |

> [!warning] 硬约束
> 首页不得承接关键词锚文本；品牌锚文本合计不低于 30%；301 收口未完成前本表「已发」列必须保持 0。

---

## C · 外链登记（每条一行）

| # | 来源 URL | 来源类型 | 目标页 | 锚文本 | 链接属性 | 上线日期 | 已索引 | 引荐访问 | 备注 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | https://dev.to/gang_wang_cb7af8b5be517ea/i-built-an-image-to-dxf-conve | 内容平台 | cleanpaths.io/?utm_source=devto… | this browser-based converter | dofollow rank9 | 2026-11-20 | ✓ | - | HTTP200 挂链+UTM ✓ 唯一有权重源 |
| 2 | https://loker.qzz.io/gang_wang_cb7af8b5be517ea/free-image-tracer-vs-cu | GEO文章 | 未记录 | 未记录 | ? | 2026-11-xx | 待GSC | - | HTTP404 文章页已消失→确认重发或弃 |
| 3 | https://www.sideprojectors.com/project/104494/cleanpaths | 目录 | cleanpaths.io/ | 品牌锚 | ? | 2026-11-xx | 待GSC | - | HTTP200 挂链+UTM ✓ |
| 4 | https://www.cocoristorante.it/new-series-of-beverages/ | CMS评论 | 未记录 | 未记录 | ? | 2026-11.18 | 待GSC | - | W0 200 挂链✓ |
| 5 | https://ashiya-purin.com/hpgen/HPB/entries/3.html | CMS评论 | 未记录 | 未记录 | ? | 2026-11.21 | 待GSC | - | W5 200 挂链✓ |
| 6 | https://www.bakerella.com/yummy-mummy-snack-cakes/ | CMS评论 | 未记录 | 未记录 | ? | 2026-11.21 | 待GSC | - | W7 200 无链(WP) |
| 7 | https://germanistika.unizd.hr/fotogalerija/emodule/25811/eitem/5012/us | CMS评论 | 未记录 | 未记录 | ? | 2026-11.7 | 待GSC | - | W8 000 连接失败 |
| 8 | https://www.westutter.org/post/neurogenic-vs-developmental-stuttering | CMS评论 | 未记录 | 未记录 | ? | 2026-11.7 | 待GSC | - | W6 200 无链(Wix JS) |
| 9 | https://www.dinoseries.com/post/getting-to-know-your-sponsors-dco-indu | CMS评论 | 未记录 | 未记录 | ? | 2026-11.10 | 待GSC | - | W4 200 无链(Wix JS) |
| 10 | https://www.houseonwilshire.com/post/garage-floor-makeover-with-hello- | CMS评论 | 未记录 | 未记录 | ? | 2026-11.15 | 待GSC | - | W0 200 无链(Wix JS) |
| 11 | https://www.10000donors.com/post/sorry-not-sorry | CMS评论 | 未记录 | 未记录 | ? | 2026-11.15 | 待GSC | - | W0 200 无链(Wix JS) |
| 12 | https://www.undoubtstudio.com/post/how-to-rebrand-your-business-step-b | CMS评论 | 未记录 | 未记录 | ? | 2026-11.16 | 待GSC | - | W0 404 死页 |
| 13 | https://www.petc4.smilebasic.com/post/%E7%A7%8B%E3%81%AE%E5%A4%9C%E9%9 | CMS评论 | 未记录 | 未记录 | ? | 2026-11.17 | 待GSC | - | W5 200 无链(JS) |
| 14 | https://www.bakerella.com/summer-time-sweets/ | CMS评论 | 未记录 | 未记录 | ? | 2026-11.25 | 待GSC | - | W42 200 无链(WP) |
| 15 | https://www.babybumphotography.com/unique-maternity-photoshoot-poses-w | CMS评论 | 未记录 | 未记录 | ? | 2026-11.26 | 待GSC | - | W3 200 挂链✓ |
| 16 | https://www.hq.vevo.com/press/vevo-launches-24-7-music-video-channels- | CMS评论 | 未记录 | 未记录 | ? | 2026-11.30 | 待GSC | - | W12 200 无链(JS) |
| 17 | https://smt-maskiner.dk/flotte-brugte-maskiner | CMS评论 | 未记录 | 未记录 | ? | 2026-12.6 | 待GSC | - | W3 456 反爬不可测 |
| 18 | https://www.saashub.com/cleanpaths-alternatives | 目录 | cleanpaths.io/ | 品牌锚 | ? | 2026-11-xx | 待GSC | - | CF拦截 curl 不可自查→人工浏览器复核 |
| 19 | https://www.viesearch.com/ | 目录 | cleanpaths.io/ | 品牌锚 | ? | 2026-10-xx | 待GSC | - | 50+天审核中 listing 无URL |
| 20 |  |  |  |  |  |  |  |  |  |

---

## D · 目录提交登记（第 2 周批量）

| 平台 | 提交 URL | 提交日期 | 审核状态 | 收录日期 | 链接属性 | 备注 |
|---|---|---|---|---|---|---|
| Betalist |  |  |  |  |  | 方案 W2 批量，未开始 |
| Indie Hackers |  |  |  |  |  | 方案 W2 批量，未开始 |
| tinylaunch.com |  |  |  |  |  | 线1 待执行（执行：冷启动 lengqidong） |
| toolhunt.io | /submit/ 表单直提 | 2026-12-12 | 已提交待审（editorial review） |  | 待收录后查 | Agent 直提成功：CleanPaths+UTM+A4简介+定价备注；分类 Graphic Design+Productivity；联系人 Wang Gang / support@cleanpaths.io（CF 转发已核）；预案按 zhongshu 预设规则执行不阻塞 |
| buildornot.io |  |  |  |  |  | 线1 待执行（执行：冷启动 lengqidong） |
| allsvgicons.com |  |  |  |  |  | 线2 待执行；素材用 svg-icon-to-png 流程出 logo PNG |
| svglab.app |  |  |  |  |  | 线2 待执行 |
| uicomet.com |  |  |  |  |  | 线2 待执行 |
| Product Hunt |  |  | 待执行 |  |  | 需素材：截图/tagline/首评；账号动作 boss；v0.2.1 后移第 4 周 |
| dev.to（文章） |  |  | 文章2 已过审待发 |  | dofollow | 新文锚文本先查 published-anchors-tracker.md 禁复用；正文 Codex 写+humanizer |
| 通用目录（Design/Image） |  |  |  |  |  |  |
| findly.tools |  |  | ⛔ 登录墙（12-16 pilot：/submit→sign-in） |  |  | w81；转账号型——注册方式待查（邮箱可注册则王多鱼自助，Google-only 则任务卡） |
| launchpadly.co |  |  | ⛔ 登录墙（12-16 pilot：/submit→login） |  |  | w68；同上账号型待注册 |
| aitop10.tools |  |  | ❌ 弃（12-17 boss 拍板） |  | — | $6.9 Pro（12条永久dofollow+免互链+48h收录）pilot 全场性价比最高，但 boss 12-17 明确不付费。互链裁决项关闭；若日后重启外链付费，此站列首位候选 |
| saastool.site |  |  | ⛔ 登录墙（12-16 pilot：Sign In） |  |  | w57；账号型待注册 |
| submito.net |  |  | ❌ 免费档建议弃（12-16 pilot） |  |  | w48；免费=nofollow（明确不给dofollow）+强制badge+仅周四UTC+8开窗+DR>2+审核60-90天，SEO≈0；$19.9 付费档低优先级 |
| tinyshelf.co |  |  | ⛔ Google OAuth 硬墙（12-16 pilot：/submit→accounts.google.com） |  |  | w46；boss 任务卡（真人 Google 登录纪律），非阻塞 |
| smollist.com |  |  | ⛔ badge互链（12-17 boss 实测） |  | — | boss Gmail 注册成功（gw471210@，hello@ 验证信丢失系 smollist 发信问题，CF链路正常）。提交流程实测到 badge 验证页：免费档强制挂徽章互链（dofollow图片链接）+DR>10+随时验证/撤销——与 firstlook 同构，按互链红线弃免费档。账号保留，观测无互链活动 |
| postyourstartup.co |  |  | ⛔ 登录墙（12-17 二探） |  |  | w71；/submit→login?tab=register 强制注册，归账号型待注册队列 |
| launchbuck.com |  |  | ⛔ 登录墙（12-17 二探） |  |  | w51；/submit→/login 强制登录，归账号型待注册队列 |
| firstlook.tools | https://firstlook.tools/submit |  | ❌ 整站弃（12-17 实测纠正） |  | — | 12-17 早 cron 抢提「已提交-审核中」系误报（regex 假阳性），实际未提交。实测三重墙：①免费档需登录（卡片展开后 User not authenticated）②强制徽章互链（挂badge才有dofollow+每周稽查+撤badge降nofollow）③每日3名额全站90秒内抢光；付费$15.99 boss 12-16 已明确不付费 → 出局。教训：三条款预验须钻到 plan 卡片展开层；cron 自动判定禁写台账，只回传截图+原文人审 |
| hubfortools / toolverto / bestaito / opentoolsai / listedai |  |  | listedai✅已提交-审核中（12-17）｜其余四站已判 |  | 12/20 查上架+链属性 | 12-17 实测：hubfortools=⛔登录墙(/submit→auth/login)；toolverto=❌死站(502)；bestaito=❌死站(连接失败)；opentoolsai=❌/submit 打不开；**listedai=✅ boss 手动提交成功（Google 登录），邮件确认 Review Process Started，2-3 工作日上架**；上架后核查：是否 dofollow/有无强制互链（12-16 纪律三条款收尾验） |
| 通用目录（补位 1） |  |  |  |  |  |  |
| 通用目录（补位 2） |  |  |  |  |  |  |

提交 ___ 个 · 收录 ___ 个 · 收录率 ___%

> 并轨注（12-12）：线1/线2 执行状态与 boss 库高权重核验结果（2026-12-11 只读探测 10 站）已入表；候选≠可提交，逐站提交前须 codex pilot 实测入口/免费性/是否要求互链。
>
> **12-16 pilot 结论（7 家候选全测）**：0 家可「无账号+无互链+dofollow」干净直提——5 家登录墙（其中 smollist 支持邮箱注册可自助）、1 家互链型免费（aitop10，付费 $6.9 解锁 12 条 dofollow）、1 家 nofollow+互链+周四窗（submito，建议弃免费档）。教训：12-11「入口已核验」只验了入口存在，未验条款；此后所有候选（含待二探 3 家 + rank108-247 组 5 家）执行前一律先验「登录/互链/nofollow」三条款再进队列。账号型注册分两条腿：邮箱注册型王多鱼走 hello@ 自助；Google OAuth 独占型归 boss 任务卡（真人登录纪律）。

---

## E · SERP 合作页候选池

> 构建方法见方案 §4「第 3–6 周」。排除竞品官网；只登记前两页里仍在排名的视频、论坛/UGC、评测、教程页。

| # | 命中关键词 | 页面 URL | 目前排名 | 最近更新 | 已放产品链接数 | 作者 | 联系方式 | 状态 |
|---|---|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |  |  |
| 4 |  |  |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |  |  |
| 6 |  |  |  |  |  |  |  |  |
| 7 |  |  |  |  |  |  |  |  |
| 8 |  |  |  |  |  |  |  |  |
| 9 |  |  |  |  |  |  |  |  |
| 10 |  |  |  |  |  |  |  |  |
| 11 |  |  |  |  |  |  |  |  |
| 12 |  |  |  |  |  |  |  |  |
| 13 |  |  |  |  |  |  |  |  |
| 14 |  |  |  |  |  |  |  |  |
| 15 |  |  |  |  |  |  |  |  |
| 16 |  |  |  |  |  |  |  |  |
| 17 |  |  |  |  |  |  |  |  |
| 18 |  |  |  |  |  |  |  |  |
| 19 |  |  |  |  |  |  |  |  |
| 20 |  |  |  |  |  |  |  |  |

状态取值建议：`待联系` / `已发信` / `已回复` / `已上线` / `拒绝` / `无回应`

---

## F · Outreach 发送记录

| # | 目标对象 | 对应文章 | 发送日期 | 是否打开 | 是否回复 | 结果 | 引荐访问 | 备注 |
|---|---|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |  |  |
| 4 |  |  |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |  |  |
| 6 |  |  |  |  |  |  |  |  |
| 7 |  |  |  |  |  |  |  |  |
| 8 |  |  |  |  |  |  |  |  |
| 9 |  |  |  |  |  |  |  |  |
| 10 |  |  |  |  |  |  |  |  |
| 11 |  |  |  |  |  |  |  |  |
| 12 |  |  |  |  |  |  |  |  |
| 13 |  |  |  |  |  |  |  |  |
| 14 |  |  |  |  |  |  |  |  |
| 15 |  |  |  |  |  |  |  |  |
| 16 |  |  |  |  |  |  |  |  |
| 17 |  |  |  |  |  |  |  |  |
| 18 |  |  |  |  |  |  |  |  |
| 19 |  |  |  |  |  |  |  |  |
| 20 |  |  |  |  |  |  |  |  |
| 21 |  |  |  |  |  |  |  |  |
| 22 |  |  |  |  |  |  |  |  |
| 23 |  |  |  |  |  |  |  |  |
| 24 |  |  |  |  |  |  |  |  |
| 25 |  |  |  |  |  |  |  |  |
| 26 |  |  |  |  |  |  |  |  |
| 27 |  |  |  |  |  |  |  |  |
| 28 |  |  |  |  |  |  |  |  |
| 29 |  |  |  |  |  |  |  |  |
| 30 |  |  |  |  |  |  |  |  |
| 31 |  |  |  |  |  |  |  |  |
| 32 |  |  |  |  |  |  |  |  |
| 33 |  |  |  |  |  |  |  |  |
| 34 |  |  |  |  |  |  |  |  |
| 35 |  |  |  |  |  |  |  |  |
| 36 |  |  |  |  |  |  |  |  |
| 37 |  |  |  |  |  |  |  |  |
| 38 |  |  |  |  |  |  |  |  |
| 39 |  |  |  |  |  |  |  |  |
| 40 |  |  |  |  |  |  |  |  |

发出 ___ 封 · 回复 ___ 封 · 回复率 ___% · 上线 ___ 条

### F2 · Outreach 候选池（未发送）

| 对象 | 类型 | 权重 | 来源 | 备注 |
|---|---|---|---|---|
| aimadesimple0.substack.com | Substack · AI 图像测评作者 | 42 | boss 库转线3 | 待背景调查后入发送序列 |
| crepal.ai blog | AI 工具博客 · 可投稿 | 38 | boss 库转线3 | 待确认投稿入口与调性 |
| cedec.intef.es | 西班牙教育部 · 免费图库列表页 | 46 | boss 库转线3 | 列表页联系路径待查 |

---

## H · 历史口径存档（2026-12-12 并轨自 backlink-progress.md，只读不改）

- boss 外链库：实际 870 条（原口径约 1000）；已发 346 条（2026-11-07~12-08，节奏 50-70 条/周）；类型 = 860 博客CMS + 10 目录站；权重均值 5.1（≥10 仅 122 条，≥30 仅 33 条）
- 过账核对：已发 346 → DFS 账本仅 16 域（过账率 4.6%），16 域全部 rank0、有效票 0
- **boss 12-11 裁决：博客评论路线实测无效，剩余 ~520 条未发同类条目停发**
- 去重核对：线1/线2 七平台 + C 单五站均不在库中，新提交零重复 ✓
- 待办：库内权重≥30 的 33 条已筛（王多鱼），boss 过目后决定是否转 outreach 用
- 安全备注：xlsx 内混入 1 条 Creem test webhook secret 脏数据，boss 12-11 裁定不轮换，后续审计不再报

---

## G · 周报汇总（周五填一行）

| 周次 | 日期 | 新增 A 类域 | 新增 B 类域 | 目录收录率 | Outreach 回复率 | GSC 周展示 | 红灯 | 一句话结论 |
|---|---|---|---|---|---|---|---|---|
| W1 | 12/14–12/20 |  |  | — | — |  |  |  |
| W2 | 12/21–12/27 |  |  |  | — |  |  |  |
| W3 | 12/28–1/3 |  |  |  |  |  |  |  |
| W4 | 1/4–1/10 |  |  |  |  |  |  |  |
| W5 | 1/11–1/17 |  |  |  |  |  |  |  |
| W6 | 1/18–1/24 |  |  |  |  |  |  |  |
| W7 | 1/25–1/31 |  |  |  |  |  |  |  |
| W8 | 2/1–2/7 |  |  |  |  |  |  |  |
| W9 | 2/8–2/14 |  |  |  |  |  |  |  |

### 判决线（抄自方案 §2.2）

- **过程判决（1 月上旬）**：A 类域周增 ≥1.5（v0.2.1 定稿，原 ≥2 作废）· 目录收录率 ≥40% · 回复率 ≥5%
- **结果判决（2 月中）**：DXF 系 KD 0 词 ≥3 个进前 50 · GSC 展示连续 4 周上升 · AI 问法出现 cleanpaths
- 四条达两条 → 继续投；一条不达 → 复盘善后

---

## 关联笔记

- [[cleanpaths-backlink-plan-20261211]] — 方案本体（本台账的上游）
- [[外链平台注册清单]] — 平台提交方式与账号信息
- [[外链建设SOP]] — 发布平台、导航站、竞品复制、PR 与 SERP 路径
- [[新站外链做不起来，可能因为第一步就找错了地方]] — SERP 合作页方法来源
- [[Reddit起号SOP]] — 社区纪律
- [[CleanPaths-定位与30天执行顺序]] — 排期与 301 收口
