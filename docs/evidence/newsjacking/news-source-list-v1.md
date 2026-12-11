# cleanpaths 可借势新闻源清单 v1

- **派工单**：借势触发器选源（第一阶段调研，只盘点不建系统）
- **执行人**：灯塔（dengta）· 信号源盘点
- **日期**：2026-12-07
- **范围声明**：本清单不验证关键词、不分级机会、不含任何监控代码/脚本，仅产出监控源及触发频率依据。

## 验证方法与口径

- RSS 源：逐一 `curl` 实测，验收口径 = HTTP 200 且含 `<item>`；并解析 feed 内条目时间戳计算历史发帖频率（非拍脑袋）。
- 检索式：实测返回结果并统计近 30/90 天命中量。
- 社区：Reddit 官网 JSON 对机房 IP 返回 403，改用 PullPush 公开镜像统计历史发帖频率（镜像数据截至 2026-10-13，仅作频率证据，不影响社区本身仍活跃的判断）。
- **偏差声明**：派工单必引 skill `manual-market-research-channels` 未安装（skill_view 返回 not found），社区源部分按 `keyword-research-agent` 的「社区信号挖掘 check」标准执行。

---

## ① AI 矢量化 / 图像模型更新（3 源）

### 1. Creative Bloq（设计软件行业媒体）
- **类型**：RSS
- **地址**：`https://www.creativebloq.com/rss`
- **实测**：HTTP 200，25 个 `<item>` ✓
- **预计触发频率**：**高**（近 25 篇仅覆盖 3 天，约 58 篇/周全站量；Adobe Firefly / 矢量工具类需人工筛，有效命中预估周 1+）

### 2. Hacker News 检索式 · vectorize/vectorizer（Algolia 官方 API，免登录）
- **类型**：关键词检索式
- **检索式**：`https://hn.algolia.com/api/v1/search_by_date?query=vectorize`（网页版：`https://hn.algolia.com/?query=vectorize&type=story`；变体词 `vectorizer` 同查）
- **实测**：API 200；近 30 天 `vectorize` 命中 51 条、`vectorizer` 命中 39 条，最新命中 2026-12-07 ✓
- **预计触发频率**：**高**（合计约 3 条/天；含噪音，扫标题即可过滤）

### 3. Hacker News 检索式 · Recraft（图像模型厂商动态代理信号）
- **类型**：关键词检索式
- **检索式**：`https://hn.algolia.com/api/v1/search_by_date?query=recraft`（网页版：`https://hn.algolia.com/?query=recraft`）
- **实测**：API 200；近 90 天命中 ≥100 条，最新 2026-12-07 ✓
- **预计触发频率**：**高**（约 1+ 条/天社区讨论；厂商大版本发布时会出现峰值）
- 备注：Recraft 官网博客无公开 RSS（`/blog/rss.xml`、`/rss.xml` 均实测 404），故用 HN 检索式做代理信号；Vectorizer.AI 同样无公开博客/RSS。

## ② Cricut / 激光雕刻硬件与软件（4 源）

### 4. Cricut 官方 Inspiration 博客
- **类型**：RSS
- **地址**：`https://inspiration.cricut.com/feed/`
- **实测**：HTTP 200，10 个 `<item>` ✓
- **预计触发频率**：**中**（近 30 天 6 篇 ≈ 1.4 篇/周；多为灵感内容，产品/政策类有效命中约月 1-2，Design Space 政策变动会在此首发）

### 5. Glowforge 官方社区论坛（Discourse）
- **类型**：RSS
- **地址**：`https://community.glowforge.com/latest.rss`
- **实测**：HTTP 200，30 个 `<item>` ✓
- **预计触发频率**：**高**（近 30 帖覆盖 21 天，约 10 帖/周；硬件故障、软件更新、政策吐槽集中地）

### 6. LightBurn 官方论坛（Discourse）
- **类型**：RSS
- **地址**：`https://forum.lightburnsoftware.com/latest.rss`
- **实测**：HTTP 200，30 个 `<item>` ✓
- **预计触发频率**：**高**（近 30 帖仅覆盖 2 天，论坛极活跃；版本发布、授权政策、兼容问题实时可见）

### 7. r/cricut
- **类型**：社区
- **入口**：`https://www.reddit.com/r/cricut/new/`
- **扫什么关键词**：`Design Space`、`update`、`subscription`、`policy`、`price increase`、`offline`
- **实测**：官网 JSON 对机房 IP 403；PullPush 镜像统计近 100 帖覆盖 15.4 天 ≈ 45 帖/周 ✓
- **预计触发频率**：**高**（约 45 帖/周；政策/订阅争议帖是 Design Space 借势页的最佳早期信号）

## ③ 浏览器本地处理能力（3 源）

### 8. Chrome for Developers 博客
- **类型**：RSS
- **地址**：`https://developer.chrome.com/blog/feed.xml`（`/blog/rss.xml` 与 `/feeds/blog.xml` 实测 404，正确地址为 feed.xml）
- **实测**：HTTP 200，10 个 `<item>` ✓
- **预计触发频率**：**中**（feed 内 10 篇覆盖 2026-09-16~10-07，活跃期约 3.3 篇/周）⚠️ **lastBuildDate=2026-10-07，近 2 个月无更新**，需与源 10 互备；WebGPU / File System Access / WASM 动态均在此首发
- **类型**：RSS

### 9. WebKit 官方博客（Safari 侧）
- **类型**：RSS
- **地址**：`https://webkit.org/blog/feed/`
- **实测**：HTTP 200，10 个 `<item>` ✓
- **预计触发频率**：**高**（近 10 篇覆盖 30 天 ≈ 2.3 篇/周，最新 2026-11-18；Safari/WebKit 特性公告及时）

### 10. web.dev 博客
- **类型**：RSS
- **地址**：`https://web.dev/feed.xml`
- **实测**：HTTP 200，10 个 `<item>` ✓
- **预计触发频率**：**中**（近 10 篇覆盖 94 天 ≈ 3 篇/月；月度系列 "New to the web platform" 是 WebGPU/FS Access 落地的最佳借势触发）⚠️ lastBuildDate=2026-10-02，近 2 个月无更新，与源 8 互备
- 备选（未计入总数）：Mozilla Hacks `https://hacks.mozilla.org/feed/`（HTTP 200 ✓ 但最新一篇 2026-08-24，**低**活跃，Firefox 侧暂靠人工抽查）

## ④ 在线工具隐私 / 数据泄露事件（5 源）

### 11. The Hacker News
- **类型**：RSS
- **地址**：`https://feeds.feedburner.com/TheHackersNews`
- **实测**：HTTP 200，50 个 `<item>` ✓
- **预计触发频率**：**高**（近 50 篇仅覆盖 6 天 ≈ 58 篇/周，噪音大但泄露/恶意软件事件覆盖最全；需按 converter/PDF/tool 关键词过滤）

### 12. The Record（Recorded Future 旗下）
- **类型**：RSS
- **地址**：`https://therecord.media/feed`
- **实测**：HTTP 200，5 个 `<item>` ✓
- **预计触发频率**：**高**（近 5 篇覆盖 2 天 ≈ 17 篇/周；监管与企业安全事件报道质量高）

### 13. Troy Hunt 博客（Have I Been Pwned 作者）
- **类型**：RSS
- **地址**：`https://www.troyhunt.com/rss/`
- **实测**：HTTP 200，15 个 `<item>`（实测 13+）✓
- **预计触发频率**：**高**（近 15 篇覆盖 84 天 ≈ 1.3 篇/周；数据泄露专精，单篇精度极高，"weekly update" 系列固定汇总新泄露事件）

### 14. noyb.eu（欧洲 GDPR 执法动态）
- **类型**：RSS
- **地址**：`https://noyb.eu/en/rss`
- **实测**：HTTP 200，295 个 `<item>` ✓
- **预计触发频率**：**中**（自 2018 年累计 295 篇 ≈ 0.7 篇/周，近 30 天 1 篇；监管处罚/合规新闻，工具品类隐私监管风向标）

### 15. r/privacy
- **类型**：社区
- **入口**：`https://www.reddit.com/r/privacy/new/`
- **扫什么关键词**：`converter`、`pdf`、`upload`、`online tool`、`data leak`
- **实测**：官网 JSON 403；PullPush 镜像统计近 100 帖仅覆盖 5.2 天 ≈ 134 帖/周 ✓
- **预计触发频率**：**高**（超大流量社区，工具类隐私吐槽/爆料出现即高热，必须关键词过滤）

---

## 未入选候选与原因（同样实测）

| 候选 | 结果 |
|---|---|
| Adobe Newsroom RSS (`news.adobe.com/rss/news-releases.xml`) | 返回 HTML 页面而非 feed，无 `<item>`，Adobe 无公开 RSS → 由源 1/2 间接覆盖 |
| Recraft 博客 RSS（两个候选地址） | 均 404，无公开 RSS → 由源 3 代理 |
| hnrss.org（HN 第三方 RSS） | 持续 502 → 改用 Algolia 官方 API |
| xTool 官方博客 Atom | 403（Shopify 反爬） |
| BleepingComputer RSS | 403（Cloudflare 拦截机房 IP） |
| DuckDuckGo HTML 检索式验证 | 返回 0 结果（疑似反爬），故本版不收录 DDG 检索式源 |
| SecurityWeek RSS | HTTP 200 ✓ 可作 ④ 备选，未计入总数 |

## 验收自检

- [x] RSS 源逐一 curl 实测：11 个 RSS 源全部 HTTP 200 且含 `<item>`（含 2 个社区镜像证据）
- [x] 四类题材每类 ≥2 源：①3 ②4 ③3 ④5
- [x] 总数 15，在 10-15 区间内
- [x] 频率估计均有依据：feed 条目时间戳 / Algolia 命中计数 / PullPush 社区发帖统计
- [x] 未写监控代码、未注册外发工具、未用 Google 搜索直连、未碰兄弟仓库
- [x] 偏差已声明：`manual-market-research-channels` 未安装

[DONE]
