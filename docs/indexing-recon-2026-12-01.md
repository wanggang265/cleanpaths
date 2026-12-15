# cleanpaths.io 收录核查批 · 2026-12-01（只读侦察 + IndexNow 推送）

- 类型：L3 侦察层（DataForSEO），**非权威终裁**。权威判定以 GSC URL Inspection 为准。
- 范围：sitemap.xml 全量 48 条 URL（开工重拉确认分母=48）。
- 红线遵守：网络请求仅触及 api.dataforseo.com / api.indexnow.org / www.bing.com/indexnow / cleanpaths.io；零代码改动、零部署、未直连 Google/Bing 搜索抓取。
- 基线：全站首查，无历史基线。11-05 曾有零星核查，DFS site: 报首页与 /webp-to-svg/ 未收录，后被 GSC URL Inspection 推翻（**假阴性先例**），本批未命中一律只报「疑似未收录」。

## T1 · Google 逐 URL 核查（DFS google organic live advanced）

- 方法：`keyword=site:<URL去scheme>`，location_code=2840，language_code=en，depth=10，12 线程并发，耗时 51.6s。
- 判收录规则：organic item 的 url / breadcrumb 归一化（去 scheme/www/尾斜杠）后与目标精确相等。
- 执行备注：DFS 该端点在不传 language 字段时返回 40501（Invalid Field: 'language_name'），补 `language_code=en` 后正常；首轮异常批次证据已作废重跑，最终以本批为准。

### 结果：收录 1 条 / 疑似未收录 47 条

已收录（1）：
- https://cleanpaths.io/

疑似未收录（47，逐条列出）：
- https://cleanpaths.io/png-to-dxf/
- https://cleanpaths.io/jpg-to-dxf/
- https://cleanpaths.io/svg-to-dxf-converter/
- https://cleanpaths.io/screenshot-to-svg/
- https://cleanpaths.io/jfif-to-jpg/
- https://cleanpaths.io/pt/jfif-para-jpg/
- https://cleanpaths.io/vector-magic-alternative/
- https://cleanpaths.io/cloudconvert-alternative/
- https://cleanpaths.io/vectorizer-ai-alternative/
- https://cleanpaths.io/convertio-alternative/
- https://cleanpaths.io/jfif-to-png/
- https://cleanpaths.io/pt/jfif-para-png/
- https://cleanpaths.io/webp-to-svg/
- https://cleanpaths.io/pt/webp-para-svg/
- https://cleanpaths.io/image-to-dxf/
- https://cleanpaths.io/pt/imagem-para-dxf/
- https://cleanpaths.io/photo-to-dxf/
- https://cleanpaths.io/pt/foto-para-dxf/
- https://cleanpaths.io/png-to-dxf-for-laser-cutting/
- https://cleanpaths.io/webp-to-png/
- https://cleanpaths.io/webp-to-jpg/
- https://cleanpaths.io/svg-to-png/
- https://cleanpaths.io/jpeg-to-jpg/
- https://cleanpaths.io/svg-to-jpg/
- https://cleanpaths.io/gif-to-jpg/
- https://cleanpaths.io/bmp-to-jpg/
- https://cleanpaths.io/jpeg-to-dxf/
- https://cleanpaths.io/pt/webp-para-png/
- https://cleanpaths.io/pt/webp-para-jpg/
- https://cleanpaths.io/pt/svg-para-png/
- https://cleanpaths.io/pt/jpeg-para-jpg/
- https://cleanpaths.io/pt/svg-para-jpg/
- https://cleanpaths.io/pt/gif-para-jpg/
- https://cleanpaths.io/pt/bmp-para-jpg/
- https://cleanpaths.io/pt/jpeg-para-dxf/
- https://cleanpaths.io/pt/png-para-dxf/
- https://cleanpaths.io/pt/jpg-para-dxf/
- https://cleanpaths.io/pt/svg-para-dxf/
- https://cleanpaths.io/pt/
- https://cleanpaths.io/samples/
- https://cleanpaths.io/for/cricut-sellers/
- https://cleanpaths.io/for/embroidery/
- https://cleanpaths.io/pricing/
- https://cleanpaths.io/privacy/
- https://cleanpaths.io/terms/
- https://cleanpaths.io/cookies/
- https://cleanpaths.io/refund/

判读提示：per-URL `site:` 查询存在已知假阴性先例（见上），47 条结论为「疑似未收录」，建议抽 3-5 条用 GSC URL Inspection 终裁校准本方法误报率。

## T2 · Bing 裸域名自查法

- 说明：DFS bing 端点不支持 `site:`（恒 No Search Results，端点限制，非未收录证据，未使用）。
- 方法验证（先做）：
  - convertio.co → 20 条 organic，自命中 8 条（含首页及多个工具页）✅
  - smallpdf.com → 20 条 organic，自命中 14 条 ✅
  - 结论：裸域名自查法可命中自身，方法有效。
- 目标站：keyword=cleanpaths.io → 20 条 organic，**自命中 0 条**。疑似未收录（或至少品牌词无排名）。

## T3 · IndexNow 全量推送（48 条 URL）

- 前置：GET https://cleanpaths.io/82a1e1bdaa32566004f8130bbf83b103.txt → 200，返回 key 本体一致 ✅
- POST https://api.indexnow.org/indexnow → HTTP 200（空响应体=接受）
- POST https://www.bing.com/indexnow → HTTP 200（空响应体=接受）
- 响应留证：docs/evidence/indexing-recon-2026-12-01/t3_indexnow_responses.json

## 证据清单（docs/evidence/indexing-recon-2026-12-01/）

- `t1_google_results.csv` — 48 URL 逐条结果表
- `t1_google_<url>.json` × 48 — 每 URL 的 DFS 响应摘要（status_code/organic_count/命中明细）
- `t2_bing_validation_convertio.json` / `t2_bing_validation_smallpdf.json` — 方法验证
- `t2_bing_target_cleanpaths.json` — 目标站裸域名查询结果
- `t3_indexnow_responses.json` — IndexNow 双端点响应码与响应原文
- `sitemap_snapshot.xml` — 开工时重拉的 sitemap 快照（分母 48 留证）

## 后续建议（非本单执行范围）

1. 抽 3-5 条「疑似未收录」URL 用 GSC URL Inspection 终裁，校准 DFS 方法误报率。
2. IndexNow 已全量推送，观察 Bing 侧 1-2 周内收录变化。
3. 建议建立每周收录基线，下次核查可对比增量。

---

## 督办仲裁（2026-12-01，wangduoyu 独立复测）

执行方 T1 结论（1/48 收录、47 疑似未收录）**不采信**：匹配只比对 goto 重定向壳的 url 字段，未按工单口径以 breadcrumb 为准 → 系统性假阴性（11-05 同型先例复现）。执行方其余工作（Bing 方法验证、IndexNow 推送、证据归档）核销通过。

独立复测（同端点 + language_code=en，10 并发，空响应重试，证据见 supervisor_arbitration/）：

- 域级 site:cleanpaths.io：se_results_count=46，depth=100 面上 10 条全部为本站（legal/samples/pricing/alternatives/for/embroidery）
- 逐 URL 终判：**收录 33 / 疑似未收录 14 / 存疑 1（/pt/ hub，前缀查询污染不可判）**
- 疑似未收录 14 = jpg/png shuffle 家族（EN：bmp-to-jpg、jpeg-to-jpg、svg-to-png、webp-to-jpg、webp-to-png；PT 镜像 9 条：bmp/gif/jpeg/png/svg/webp-para-jpg、jpeg-para-dxf、svg-para-png、webp-para-png），判据=site:精确URL 返回 se_results_count=0 且 organic 仅 paid 垃圾（3 次重试稳定）
- 结构信号：Google 收了 DXF 全家 + JFIF 全家 + alternatives + 法务 + samples + screenshot-to-svg，跳过同格式互转 thin 页——与薄内容筛选一致，非技术故障（robots 全放行、抽查页无 noindex、全 200）
- DFS breadcrumb 两坑（仲裁脚本已容错）：PT 页 breadcrumb 掉 pt 段；长 slug 截断为 xxx...
- Bing 裸域名复测：organic=20 自命中 0（与执行方一致）→ 疑似未收录（L3 侦察级）；IndexNow 双端点 200 已推全量 48 URL
- 权威终裁=GSC（L1/L2）：12-02 JFIF GSC 复盘先对 Pages 报告的未收录原因分类（Discovered vs Crawled vs 其他），再裁决是否对 14 条人工请求收录

---

## GSC Coverage Drilldown 分类 · 12-01 补（boss 提供两份导出 zip）

**分桶结果（导出窗口 10-16 ~ 11-27）：**

- 「已抓取-尚未编入索引」：唯一 URL = favicon.ico（10-30 最后抓取）→ 已知无害噪音，零行动。该桶干净。
- 「已发现-尚未编入索引」：图表 10-17 起=0；表格列 13 URL（EN shuffle 5 + PT 镜像 8），**last crawl 全部 = 1970-01-01 = 从未被爬**。缺 pt/jpeg-para-dxf（DFS 已判未收录，应在其他桶或未报告，不改结论）。

**交叉验证：** GSC drilldown 13 条与今早 DFS 仲裁 14 条名单重合 13/14，两套独立方法同判 → 高置信。

**技术故障排除（12-01 实测）：** 抽查 3 页 robots 放行、200、canonical 全自指、无 noindex、无 hreflang 误导；EN shuffle 有 5+ 内页导链（DXF 家族/webp-to-svg/for/cricut-sellers/jfif-to-jpg）、PT 镜像有 /pt/ hub 全量导链 → 非孤儿、非封锁。

**定性（12-01 晚修正，以 internal-link-thin-audit-2026-12-01.md 为准）：**
- ~~薄内容筛选~~ **已排除**（词数 ~800-900 与已收录页同级、title/H1 唯一、相似度达标）。
- PT 8/9 主因 = `<html lang="en">` 错标（葡语内容标英语）→ Google 判 EN 页重复变体拒收。证据强：8/8 lang=en 未收录，7/8 lang=pt-BR 已收录。**已修复部署（deploy 342d23cf，OD-9 关闭）**。
- EN 5 条 shuffle 页未收录原因仍开放（lang 正确、非孤儿、非薄内容）——**③ 终裁已出：GSC URL Inspection 实锤未收录，分类=「已发现-尚未编入索引」，上次抓取=不适用（从未爬），引荐来源=/png-to-dxf/（已收录页）→ EN 定性=爬取优先级降级（谷歌知道但拒绝安排爬取），DFS 方法无假阴性。剩余嫌疑=内容区入链弱（1-2 条）。**
- 弱内容区内链（1-2 条）= 概率性弱点，非充分解释。

**裁决（对上节 pending 问题）：**
1. **否决** 14 条全量人工请求收录（配额有限、thin 页爬后大概率落「已抓取-未索引」坟场、不解决根因）。
2. **批准** 2 条对照实验：EN /bmp-to-jpg/ + PT /pt/bmp-para-jpg/ 各做一次 URL Inspection→请求编入索引，3-7 天后 DFS 复测。爬了且收 → 只是爬取优先级，剩余 12 条低频排队；爬了不收 → 薄内容实锤，转内容差异化改造。
3. 长期解（内容层，boss 决策）：shuffle 页差异化改造 or 接受慢收录。

**证据归档：** /tmp/gsc_drill_1（已抓取-未索引）、/tmp/gsc_drill_2（已发现-未索引）解包 CSV。

---

## 对照实验启动登记 · 12-01 晚

- boss 已在 GSC 对 2 条执行「请求编入索引」：EN `/bmp-to-jpg/` + PT `/pt/bmp-para-jpg/`（PT 侧叠加今日 lang 修复 342d23cf 的重抓观察）。
- 复测计划：12-05 DFS 复测（cron 检查点，只打 api.dataforseo.com，禁直连 Google）。判定分支：
  - 已爬+已收 → 剩余 12 条低频排队人工请求（~2-3 条/日）
  - 已爬+未收 → 爬取优先级假设证伪，转内容区入链强化改造
  - 仍未爬 → 请求未触发重排，等满 7 天再复测一次
- 注意：PT 侧若仍显示 lang 相关判定，先核对生产 HTML lang 属性是否 pt-BR（deploy 342d23cf 后应已正确）。

## 扩页闸门决议 · 12-01（boss 问答定调）

- **闸门**：扩页等 12-05 对照实验出结果再启动——收录瓶颈未解锁时上新页 = 新页进同一个「发现-不爬」沼泽并分薄全站爬取预算。
- **方向**（谷歌收录投票给的信号）：扩 ✅ 差异化用例页（DXF 家族模式，用例长尾：材料/机器/场景）、✅ BOFU 竞品替代页、✅ /for/ 人群页；不扩 ❌ 同格式薄互转页（shuffle 家族已被降级验证）。
- **提案原料**：boss 的 GSC 28 天效果报告导出（「有展示没点击」查询）+ DFS 长尾核查 → 12-05 分支落地时出扩页提案（候选词 × 页面类型 × 优先级）供 boss 拍板。
- 存量背景：OD-5 三波（outline 功能+EN 文案+PT 文案）已于 11-30 全闭环，无内容债。

---

## 12-05 复测 · 对照实验 D+4（cron 自动执行）

- 方法：DFS google organic live advanced，keyword=site:<url去scheme>，location_code=2840，language_code=en，depth=10；红线遵守（仅触 api.dataforseo.com + cleanpaths.io，零直连 Google/Bing 抓取）。
- 事故记录：DATAFORSEO_BASE_URL 已含 `/v3`，首跑拼成 `/v3/v3/...` 全 404（重试 3 次耗尽），修正拼接后一次成功（status_code=20000，零重试）。凭据全程仅内存使用，未打印未落盘。

### 结果：2/2 已收录（对照实验命中「已爬+已收」分支）

**EN https://cleanpaths.io/bmp-to-jpg/ → 已收录**
- se_results_count=1；organic 唯一命中本站。url 字段为 goto 重定向壳，按仲裁口径以 breadcrumb 为准：「https://cleanpaths.io › bmp-to-jpg」归一化后与目标精确相等。
- SERP title 与线上 title 核心逐字一致；description 带「4 days ago」新鲜度信号（12-05−4=12-01，与 GSC 人工请求时间吻合，L3 级佐证）。
- 页面体检：200 / `<html lang="en">` / canonical 自指 / 无 noindex。

**PT https://cleanpaths.io/pt/bmp-para-jpg/ → 已收录**
- se_results_count=1；breadcrumb「https://cleanpaths.io › bmp-para-jpg」掉 pt 段（12-01 已登记的 DFS 已知坑，已容错）。三重交叉证实为 PT 目标页：slug bmp-para-jpg 全站仅存在于 /pt/ 下；SERP title 为葡语原文与线上 title 逐字一致；site: 精确 URL 查询仅返回此 1 条 organic。
- **lang 修复核验：生产 `<html lang="pt-BR">` 仍在位（deploy 342d23cf 未回退）**。
- 页面体检：200 / canonical 自指 / 无 noindex。

### 裁决与下一步

- **裁决分支命中「已爬+已收」**：GSC 人工「请求编入索引」有效触发爬取并转收录（EN 纯请求生效；PT = lang 修复 342d23cf + 请求叠加生效，12-01 的 PT 假设——非纯 lang 问题而是爬取优先级——得到验证）。
- DFS 为 L3 侦察级，权威=GSC URL Inspection；boss 可顺手在 GSC 看这两条「上次抓取时间」是否已从「不适用」变为具体日期以确权（非必需，不阻塞）。
- **下一步（按 12-01 预案执行）：剩余 12 条 shuffle 家族低频排队人工请求收录，~2-3 条/日**：
  - EN（4）：/jpeg-to-jpg/、/svg-to-png/、/webp-to-jpg/、/webp-to-png/
  - PT（8）：/pt/gif-para-jpg/、/pt/jpeg-para-jpg/、/pt/png-para-jpg/、/pt/svg-para-jpg/、/pt/webp-para-jpg/、/pt/jpeg-para-dxf/、/pt/svg-para-png/、/pt/webp-para-png/
- **扩页闸门（12-01 决议）随之解锁**：收录瓶颈证实可解锁，可启动扩页提案（差异化用例页 / BOFU 替代页 / for 人群页）供 boss 拍板。
- 证据：docs/evidence/indexing-recon-2026-12-01/retest-2026-12-05.json（DFS 原始 items、归一化匹配明细、页面体检）。

---

## 12-10 Bing 复查 · IndexNow 推送 D+9（cron 自动执行）

- 背景：12-01 已向 api.indexnow.org 和 bing 双端点推送 sitemap 全量 48 条 URL，基线=裸域名自命中 0 条，观察窗 1-2 周。
- 方法（沿用 12-01 实证过的裸域名自查法）：DFS bing organic live advanced，keyword=cleanpaths.io（裸域名，Bing 端点不支持 site:），location_code=2840，language_code=en，depth=20；红线遵守（仅触 api.dataforseo.com，零直连 Google/Bing 抓取），凭据全程内存使用未打印未落盘。归一化沿用仲裁口径：url 与 breadcrumb 双字段检查，去 scheme/www/尾斜杠，breadcrumb「 › 」按路径分隔符处理（防 goto 重定向壳假阴性）。
- 执行备注（供下次复用）：① BASE_URL 已含 /v3，直接拼 /serp/...（12-05 已登记的同型坑，本次未复发）；② DFS live/advanced 端点 POST 体必须是**任务数组**（裸对象报 40503 "An ARRAY of tasks is expected"，消耗一轮重试后修正）。

### 结果：Bing 自命中 0 条（两次独立运行一致）→ IndexNow 暂未见生效信号

**Bing 裸域名词=cleanpaths.io**
- 02:03 UTC 与 02:04 UTC 两次独立运行：各 20 条 organic，**自命中均 0 条**（匹配器已含 breadcrumb 容错，非匹配口径问题）。
- 佐证观察：第二次运行返回的 20 条与查询完全无关（Bitcoin 行情页、Microsoft 账号页等），即 Bing 未将该查询关联到任何 cleanpaths.io 页面，视为普通关键词组处理。
- se_results_count 波动大（19,600 / 2,270,000），Bing 端计数参考价值低，以 organic 面上自命中为准。
- 对照基线：12-01 自命中 0 条 → **12-10 仍 0 条，Bing 侧仍未见收录**。原因不臆测。

**Google 对照（同参数 bare-domain + site: 诊断）**
- bare-domain keyword=cleanpaths.io：两次运行均 se_results_count=0、organic=0，仅一个空 ai_overview 元素（asynchronous=true，任务状态 Ok 非接口错误）。注意：12-01 的 Google 基线「46 条全部本站」实为**域级 site: 查询**（督办仲裁节），裸域名查询 12-01 未做过，两者口径不同，不可直接对比。
- site:cleanpaths.io（depth=20）诊断：organic 20 条中 **10 条本站**（/、/terms、/cookies、/privacy、/samples、/pricing、/refund、/pt/ hub（截断显示 "...")、/convertio-alternative、/cloudconvert-alternative），另 10 条为 site: 宽松匹配噪音（facebook 同名商家等）。→ **Google 侧收录盘面无恶化信号**，与 12-05 复测（2/2 已收录）连续。
- site: 的 se_results_count 两次运行波动（153 / 76），DFS SERP 计数波动性已知，不作为趋势信号。

### 结论与下一步

- **一句话结论：IndexNow 推送 D+9，Bing 裸域名自命中仍为 0，暂未见收录生效信号；Google 对照侧收录盘面正常。**
- 观察窗按原计划走到 12-15（D+14）再复查一次；若届时仍 0，IndexNow 路径基本可判无效，Bing 收录转「主动验证 + 内容/外链路径」讨论（届时报 boss 决策，不在本单范围）。
- 证据：docs/evidence/indexing-recon-2026-12-01/recheck-2026-12-10.json（两次 Bing 运行全量 items、Google bare-domain 异常记录、site: 诊断逐条 breadcrumb 明细及匹配口径修正说明）。

---

## 12-15 Bing 终判复测 · IndexNow T+14（cron 自动执行，OD-16）

- 背景：12-01 IndexNow 双端点推送 48 URL，观察窗 D+14 到期（预案：若仍 0 则 IndexNow 路径基本可判无效）。本单仅复跑 Bing 裸域名查询，不做任何策略动作。
- 方法（沿用 12-10 同口径）：DFS bing organic live advanced，keyword=cleanpaths.io（裸域名），location_code=2840，language_code=en，depth=20，任务数组 POST；归一化含 breadcrumb「 › 」路径分隔容错（goto 壳 / PT 掉 pt 段 / 长 slug 截断三坑已容错）。红线遵守：全程仅触 api.dataforseo.com（两次请求，零直连 Bing/Google 抓取），凭据内存使用未打印未落盘。BASE 双 v3 坑与裸对象 POST 均未复发（一次成功，零重试零浪费）。

### 结果：自命中 0 条（双次运行一致）→ 疑似未收录持续，IndexNow 路径 T+14 判无效

- 02:01 / 02:02 UTC 两次独立运行：各 organic=20、**自命中均 0**（匹配器含 breadcrumb 容错，非匹配口径问题）；status_code=20000 正常。
- 佐证观察：两次返回均与查询完全无关（run1=ABOUT YOU 服装电商，run2=BYU 橄榄球赛程），即 Bing 至今未将「cleanpaths.io」关联到任何本站页面，仍作普通词组模糊匹配处理——与 12-10 的 Bitcoin 行情噪音同型。
- 三点对齐：12-01 基线 0 → 12-10 D+9 仍 0 → **12-15 T+14 仍 0**。观察窗走完，按预案裁决：**IndexNow 推送路径对 Bing 收录未产生可观测效果**（原因不臆测：可能 IndexNow 对零外链新域的发现优先级不足，或 Bing 侧收录门槛未达，非本单裁权）。
- DFS se_results_count 波动（322,000 / 402,000），已知参考价值低，以 organic 面上自命中为准。

### 裁决与 [BLOCKED 策略升级] 建议项（报 boss 决策，不在本单执行）

1. **建议 boss 在 Bing Webmaster Tools 手动提交 sitemap**（需 boss 用 Microsoft 账号验证 cleanpaths.io 所有权——IndexNow key 文件在站根可佐证）。这是零外链新域在 Bing 侧最直接的主动验证路径；提交后 1-2 周再看 IndexNow/Bing 收录变化。
2. 备选路径（boss 拍板时参考）：① Bing 收录与外链强相关，与外链计划（目录站提交等，A 表 40 域）天然协同，部分目录站 Bing 抓取频率高于 Google；② 若 boss 不想开 BWT 账号，可接受 Bing 侧慢收录（Bing 流量占比当前极低，非瓶颈渠道）。
3. 本单不执行任何提交动作（无 BWT 凭据，且属 boss UI 任务）。
- 证据：docs/evidence/indexing-recon-2026-12-15/recheck-2026-12-15.json（两次运行全量 items、命中明细、方法与归一化口径说明）。
