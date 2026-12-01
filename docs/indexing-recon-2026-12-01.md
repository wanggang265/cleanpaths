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
