# CleanPaths 内链与薄内容诊断批（2026-12-01）·只读侦察报告

- 执行：只读侦察（零代码改动、零部署）；全站 48 页 live HTML 抓取（浏览器 UA，WAF 合规）
- 上游事实：`docs/indexing-recon-2026-12-01.md` 督办仲裁节 —— 33/48 已收录，14 条疑似未收录
- 证据目录：`docs/evidence/internal-link-thin-audit-2026-12-01/`（`html/` 48 份原始 HTML、`link-matrix.csv` 48×48 出/入链矩阵、`inlink-table.csv` 全量入链表、`lang-audit.csv` lang 属性核查、`pages-data.json` 结构化中间数据）

---

## 1. TL;DR（结论先行）

**14 条疑似未收录的最可能原因排序：**

1. **PT 族 9 条中的 8 条：`<html lang>` 属性错误（标成 `en`，应为 `pt-BR`）——技术/i18n 缺陷，非内链问题、非薄内容。** 全站 16 个 PT 页中，8 个 lang 错误的页面 100% 落在疑似未收录清单内；7 个 lang 正确的 PT 页全部已收录（唯一例外 `/pt/png-para-dxf/` lang 正确但未收录，见 §5）。Google 极可能把这些"英文标记的葡语页"判为 EN 对应页的重复/低质量变体而拒绝收录。
2. **弱内容区内链（全家族性弱点，概率性而非决定性）：** EN 工具族每个页面仅 1–2 条内容区入链（"More converters" 卡片模块），其余 ~30 条全部是 nav/footer 模板链接。对照组中内容区入链最多的 `/png-to-dxf/`（13 条）、`/jfif-to-jpg/`（7 条）均已收录；但仅 1 条内容入链的 `/gif-to-jpg/`、`/svg-to-jpg/` 也已收录 → 弱内链提高不收录概率，但不构成充分解释。
3. **orphan：排除。** 14 条全部非 orphan（最少也有 2 条内容区入链 + `/pt/` 中枢链接）。
4. **薄内容/近似重复：排除。** 词数、相似度、title/H1 唯一性全部达标（见 §4）。
5. **其他残余因素（EN 5 条 + `/pt/png-para-dxf/`）：** 页面级权重低 + 抓取/索引排队时滞。该 6 条在现有站点信号下与已收录同族页无显著差异，12-01 已做 IndexNow 全量推送，需观察 1–2 周。

---

## 2. T1 内链矩阵（48×48）

- 产物：`evidence/internal-link-thin-audit-2026-12-01/link-matrix.csv`（行=来源页，列=目标页，1=有链接；已去 query/hash、归一化尾斜杠、仅 cleanpaths.io 域、去自链）
- 全量入链表：`inlink-table.csv`（每页 inlinks_total / inlinks_content / inlinks_template / 来源页清单 / 词数 / title / H1）
- 结构发现：
  - 31 个 EN/通用页面共享同一套 nav+footer 模板块，各携带 ~30 条模板出链 → EN 工具页"入链总数 31"几乎全部来自模板。
  - **PT 页面不共享该模板块**：PT 页模板出链仅 4 条（自身小 footer），因此 PT 页入链总数只有 2–3，且 0 条模板入链——PT 子图与 EN 主图之间只有"EN 对应页 ↔ PT 页"和 `/pt/` 中枢两类边。
  - 首页 `/` 内容区仅链接 4 个工具页（jfif-to-jpg、jpg-to-dxf、png-to-dxf、screenshot-to-svg）；`/samples/` 内容区同样只链这 4 个。
  - `/pt/` 中枢内容区链接全部 16 个 PT 页（含 9 条疑似未收录页）——PT 页无 orphan。

## 3. T2 入链画像（14 条疑似未收录 vs 4 条对照）

分类口径：**orphan**=0 内链；**仅模板**=有内链但全部来自 nav/footer；**有内容链接**=≥1 条内容区（非 nav/footer/header）入链。

### 3.1 疑似未收录 14 条

| 页面 | 入链总数 | 模板入链 | 内容区入链 | 内容区来源 | 归类 |
|---|---|---|---|---|---|
| /bmp-to-jpg/ | 31 | 31 | 1 | /gif-to-jpg/ | 有内容链接（弱） |
| /jpeg-to-jpg/ | 31 | 31 | 2 | /bmp-to-jpg/, /jfif-to-jpg/ | 有内容链接（弱） |
| /svg-to-png/ | 31 | 31 | 1 | /svg-to-jpg/ | 有内容链接（弱） |
| /webp-to-jpg/ | 31 | 31 | 1 | /webp-to-png/ | 有内容链接（弱） |
| /webp-to-png/ | 31 | 31 | 2 | /jfif-to-png/, /webp-to-jpg/ | 有内容链接（弱） |
| /pt/bmp-para-jpg/ | 2 | 0 | 2 | /bmp-to-jpg/, /pt/ | 有内容链接（极弱） |
| /pt/gif-para-jpg/ | 2 | 0 | 2 | /gif-to-jpg/, /pt/ | 有内容链接（极弱） |
| /pt/jpeg-para-dxf/ | 3 | 0 | 3 | /jpeg-to-dxf/, /pt/, /pt/jpg-para-dxf/ | 有内容链接（极弱） |
| /pt/jpeg-para-jpg/ | 2 | 0 | 2 | /jpeg-to-jpg/, /pt/ | 有内容链接（极弱） |
| /pt/png-para-dxf/ | 3 | 0 | 3 | /png-to-dxf/, /pt/, /pt/svg-para-dxf/ | 有内容链接（极弱） |
| /pt/svg-para-jpg/ | 2 | 0 | 2 | /svg-to-jpg/, /pt/ | 有内容链接（极弱） |
| /pt/svg-para-png/ | 3 | 0 | 3 | /svg-to-png/, /pt/, /pt/svg-para-jpg/ | 有内容链接（极弱） |
| /pt/webp-para-jpg/ | 3 | 0 | 3 | /webp-to-jpg/, /pt/, /pt/webp-para-png/ | 有内容链接（极弱） |
| /pt/webp-para-png/ | 3 | 0 | 3 | /webp-to-png/, /pt/, /pt/webp-para-jpg/ | 有内容链接（极弱） |

**三档归类汇总：orphan 0 条；仅模板 0 条；有内容链接 14 条（但 EN 族仅 1–2 条、PT 族仅 2–3 条，均属"弱"）。**

### 3.2 对照组（已收录）

| 页面 | 入链总数 | 内容区入链 | 内容区来源 |
|---|---|---|---|
| /gif-to-jpg/ | 31 | 1 | /bmp-to-jpg/ |
| /svg-to-jpg/ | 31 | 1 | /svg-to-png/ |
| /jfif-to-jpg/ | 31 | 7 | /, /cloudconvert-alternative/, /for/cricut-sellers/, /jfif-to-png/, /jpeg-to-jpg/, /png-to-dxf/, /samples/ |
| /png-to-dxf/ | 31 | 13 | /, /cloudconvert-alternative/, /convertio-alternative/, /for/cricut-sellers/, /for/embroidery/, /image-to-dxf/, /jpeg-to-dxf/, /png-to-dxf-for-laser-cutting/, /samples/, /svg-to-dxf-converter/, /vector-magic-alternative/, /vectorizer-ai-alternative/, /webp-to-svg/ |

### 3.3 PT 已收录页画像（关键参照）

7 个已收录 PT 页（jfif-para-jpg、jfif-para-png、webp-para-svg、imagem-para-dxf、foto-para-dxf、jpg-para-dxf、svg-para-dxf）的入链画像与疑似未收录 PT 页**几乎相同**：2–4 条内容区入链、0 模板入链、词数 498–794。**→ 内链强弱无法区分 PT 收录/未收录；真正完美相关的是 lang 属性（§4.4）。**

## 4. T3 薄内容对照

### 4.1 词数（剥离 nav/footer/header/script/style 后）

| 样本 | body 词数 | main 词数 | 对照 | body 词数 | main 词数 |
|---|---|---|---|---|---|
| /bmp-to-jpg/ | 877 | 813 | /gif-to-jpg/ | 870 | 806 |
| /webp-to-png/ | 854 | 790 | /svg-to-jpg/ | 911 | 847 |
| /pt/svg-para-png/ | 830 | 769 | /svg-to-jpg/（EN 参照） | 911 | 847 |

三对样本词数差异均 <7%，疑似未收录页与已收录对照页**同为 ~800–900 词量级，薄内容假设不成立**。

### 4.2 title / H1 唯一性

- 全站 48 页 title 零重复、H1 零重复。
- 样本 title/H1 示例：`/bmp-to-jpg/` = "BMP to JPG Converter — Free, No Upload"，`/pt/svg-para-png/` = "SVG para PNG — Conversor Grátis, sem Upload"（葡语文案、唯一）。唯一小瑕疵：`/gif-to-jpg/`（已收录对照）title 与 H1 措辞略有差异（"First Frame" 仅出现在 title），不影响唯一性。

### 4.3 正文重复度（8-gram shingle）

- 疑似页 vs 对照页 Jaccard/containment：bmp-to-jpg↔gif-to-jpg 序列相似度 0.241；webp-to-png↔svg-to-jpg 0.227；**与对照页之间的交叉相似度（gif↔svg = 0.259）处于同一水平** → 不存在"疑似页互相复制模板而对照页不复制"的模式。
- EN 工具族最大单向 containment：疑似页 0.19–0.25，已收录页 0.21–0.28——同族页面共享"Free/No Upload"等样板段落属家族常态，收录组同样如此。
- PT 族唯一较高对：`/pt/jpeg-para-dxf/`(未收录) vs `/pt/imagem-para-dxf/`(已收录) Jaccard 0.407——反向案例，进一步说明重复度不是收录区分变量。

### 4.4 意外主发现：PT 页 `<html lang>` 错误

证据：`lang-audit.csv`（48 页全量）。

- 8 个 PT 页 `<html lang="en">`（应为 `pt-BR`）：bmp-para-jpg、gif-para-jpg、jpeg-para-dxf、jpeg-para-jpg、svg-para-jpg、svg-para-png、webp-para-jpg、webp-para-png → **全部在疑似未收录清单内（9 条中的 8 条）**。
- 8 个 lang 正确（`pt-BR`）的 PT 页中 7 个已收录；唯一例外 `/pt/png-para-dxf/`（lang 正确、lastmod 2026-11-30 有更新、入链 3 条与已收录 PT 页持平）。
- 全站 0 个页面有 hreflang 标注（EN↔PT 仅靠内容区互链）——不阻塞收录，但与 lang 错误叠加会削弱语言/重复判定信号。
- 其余技术性排除项：14 条全部 HTTP 200、self-canonical 正确、无 meta robots noindex、响应头无 x-robots-tag。

## 5. T4 原因排序与修复建议（建议仅记录于此，未动任何源文件）

### 5.1 原因排序

| 排名 | 原因 | 适用页面 | 证据强度 |
|---|---|---|---|
| 1 | **lang 属性错误（i18n 技术缺陷）** | PT 9 条中的 8 条 | 强：8/8 lang=en 的 PT 页全部未收录，7/8 lang=pt-BR 的 PT 页已收录 |
| 2 | **内容区弱内链（概率性因子）** | EN 5 条 + PT 全部 | 中：内容入链 ≥7 的页面 100% 收录；但 1 条内容入链的 gif-to-jpg/svg-to-jpg 也收录，非充分条件 |
| 3 | **抓取/索引时滞 + 页面级低权重** | /pt/png-para-dxf/、EN 5 条残余解释 | 弱-中：与已收录同族页无可测差异；12-01 IndexNow 已推送，待观察 |
| 4 | ~~orphan~~ | 无 | 排除：最少 2 条内容入链 |
| 5 | ~~薄内容/近似重复~~ | 无 | 排除：词数/相似度/唯一性全部达标 |

### 5.2 修复选项与注入位建议（按优先级）

**P0 — PT lang 修复（预期收益最大）**
- 将 8 个 PT 页 `<html lang="en">` 改为 `lang="pt-BR"`（模板级一行修复，覆盖全部 8 页）。
- 顺手可加：EN↔PT 互指 hreflang（`en` / `pt-BR` / `x-default`），消掉"英文重复页"判定残余风险。

**P1 — 内容区内链注入（具体注入位）**
1. **首页 `/` "热门转换器"网格（现有工具卡片区）**：当前仅链 4 个工具页，扩到 8–10 个，新增 `/bmp-to-jpg/`、`/webp-to-jpg/`、`/webp-to-png/`、`/svg-to-png/`、`/jpeg-to-jpg/`。
2. **`/samples/` 内容区**：当前仅链 4 个工具页，按样例格式补充"用 XX 转换器生成此样例"链接，优先挂 5 条 EN 疑似页。
3. **竞品对比页（/vector-magic-alternative/、/cloudconvert-alternative/、/convertio-alternative/、/vectorizer-ai-alternative/，均已收录、出链 67+）**：在"格式支持"或 CTA 段落加指向 5 条 EN 疑似页的上下文链接——对照组显示这类来源（jfif-to-jpg 的 7 条、png-to-dxf 的 13 条中含 4 条竞品页来源）与收录强相关。
4. **EN 工具页 "More converters" 卡片模块（`<section class="section">…<span class="spec">More converters</span>` 区块）**：当前每页仅 2 张卡片且成对互链（bmp↔gif、webp-to-jpg↔webp-to-png、svg-to-png→svg-to-jpg），扩到 3–4 张并打破简单互链对，把 5 条疑似页接入更大的轮转环。
5. **PT 族**：给 PT 页接入与 EN 相同的 footer 工具列表（当前 PT 模板出链仅 4 条），或在 `/pt/` 中枢之外增加 PT 页之间的"Outros conversores"卡片模块（当前仅部分 PT 页有兄弟互链）。
6. **`/for/cricut-sellers/`、`/for/embroidery/`（已收录、内容区出链多）**：在使用场景段落自然挂 `/png-to-dxf/` 之外的转换器链接（如 webp-to-png、svg-to-png）。

**P2 — 观察项**
- `/pt/png-para-dxf/`：lang 正确、内链达标，属残余个案；P0/P1 落地后随整批重抓观察 1–2 周，仍不收录再单独立项。
- EN 5 条：P1 注入后重新 IndexNow 推送并观察 GSC。

## 6. 复现方式

```bash
# 抓取+矩阵+入链表（只读，浏览器 UA）
python3 /tmp/audit_fetch.py     # 本单临时脚本；产物已固化在证据目录
```

证据清单：
- `link-matrix.csv` — 48×48 出/入链 0/1 矩阵
- `inlink-table.csv` — 48 页入链/出链/词数/title/H1/来源页全量表
- `lang-audit.csv` — 48 页 lang 属性 vs 期望值 vs 收录状态
- `pages-data.json` — 结构化中间数据（含 content/template 入链来源明细）
- `html/*.html` — 48 页原始 HTML 快照（2026-12-01 抓取）
