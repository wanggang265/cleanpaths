# PROMPT_chuangkou_2026-12-03_bseg3-deepen 批（提案执行序 #3）

仓库：`/home/ubuntu/projects/cleanpaths`（同仓单批，显式 pathspec commit）
目标文件：
- `design-source/pages/svg-to-jpg/code.html`（任务A 深化 + L1 内链宿主页修改共 2 处？否——L1 宿主是 cricut 页，本页只做任务A）
- `design-source/pages/for-cricut-sellers/code.html`（L1）
- `design-source/pages/jpg-to-dxf/code.html`（L2）
- `design-source/pages/jpeg-to-dxf/code.html`（L3）
- `design-source/pages/photo-to-dxf/code.html`（L4）
- `src/content/pages/*.ts`（GENERATED，npm run extract 重生成）

## 依据与口径对账（差值具名，boss 已过目）
- 依据：docs/gsc-performance-analysis-2026-12-03.md 执行序 #3「B 段三页内容深化（svg-to-jpg / jpeg-to-dxf / photo-to-dxf）」= 提案 L34 原句「加内容深度+从首页/相关页加内容区入链」
- 差值①：实测 svg-to-jpg 8.5KB（三页最薄、排名 48.7 三页最差）→ 深化只落此页；jpeg-to-dxf 12.8KB/8 H2/用途段齐、photo-to-dxf 12.1KB/改进段齐——深度已达标，再加=注水，两页正文零改动（提案「三页深化」收窄为「一页深化」的实测依据）
- 差值②：入链实测 jpeg-to-dxf=**0**、svg-to-jpg=1、photo-to-dxf=1（全站内容区口径，首页均未链）→ 本批 4 条内容区回填
- 差值③：提案「从首页加链」驳回——首页工具矩阵是产品决策面（卡片排序），不入文案批；理由留档

## ⛔ 生成器禁令（先读再动手）
- svg-to-jpg 在 batch2_build.py EXPECT 名单（SVG2JPG_）。**严禁整跑任何 build/*.py**：该页 code.html 承载 071ea59（v1.17 互链+hreflang）/2c46638（CTA 统一）/949473f（footer）三层历史 patch，重生成=回滚生产内容（多克隆回滚同型事故）。
- 合法机制=手工 patch code.html（OD-12 laser 页先例：laser_batch_build.py:511 写入方在册但整跑 FileNotFoundError，手工 patch 为既定合法路径）。
- jpeg-to-dxf / photo-to-dxf / for-cricut-sellers 无活跃生成器写入方（grep 实证）。

## 必引 skill 清单（§0 对照表）
| 工单含有 | skill | 状态 |
|---|---|---|
| 文案批次 | site-copywriting-student | ✓ |
| 内链改动 | seo-internal-link-audit | ✓ |
| 视觉验证 | headless-vision-responsive-qa | ✓ |
| 真源写链 | cleanpaths-truth-seal-protocol | ✓ |
| 部署 | cloudflare-deployment-manifest（**docs/deployment-manifest.md 已首建，部署前朗读**） | ✓ |
| 新页内链/Schema 手改 | 无命中+理由：零新路由；FAQPage 由 faqPageFromHtml 自动跟随 |

## 任务A：svg-to-jpg 用例分层（冻结 HTML，逐字落盘）
插入位置：Workflow section 之后、FAQ section（`<span class="spec">FAQ</span>`）之前，新增 `<section class="section section--alt">`，沿用站内 grid-3 卡片模式：

```html
<section class="section section--alt"><div class="wrap"><span class="spec">Use cases</span><!-- SVG2JPG_USECASE_H2 --><h2 style="margin-top:12px">What do people actually use SVG to JPG for?</h2><div class="grid-3">
<div class="card"><!-- SVG2JPG_USE1_H3 --><h3>Marketplace listing photos and Print Then Cut sheets</h3><!-- SVG2JPG_USE1_P --><p style="margin-top:8px">Upload platforms take JPG far more reliably than SVG — SVG files bounce from listing forms and cutter apps more often than they import. Export with the white background, preview the JPG, then upload. The seller-side workflow has its own page: <a href="/for/cricut-sellers/">Cricut sellers' guide</a>.</p></div>
<div class="card"><!-- SVG2JPG_USE2_H3 --><h3>Printable templates and hand-cut stencils</h3><!-- SVG2JPG_USE2_P --><p style="margin-top:8px">A JPG prints from any machine — no plugin, no design app, no export step on the other end. Scale it, print it, cut by hand. If the physical dimensions matter, keep the exported size at 1:1 and let the printer's dialog do the fitting.</p></div>
<div class="card"><!-- SVG2JPG_USE3_H3 --><h3>Docs, email and slides</h3><!-- SVG2JPG_USE3_P --><p style="margin-top:8px">SVG breaks in Outlook, Google Docs and slide decks more often than it works. A JPG drops in anywhere and stays put — the receiving side never needs a converter or a plugin to see your graphic.</p></div>
</div></div></section>
```

FAQ 追加 ×2（插在 FAQ div 内末尾，格式与既有 5 条逐字同构）：
```html
<details><summary><!-- SVG2JPG_FAQ6_Q -->Will the JPG work for Cricut Print Then Cut?</summary><div class='a'><!-- SVG2JPG_FAQ6_A -->Yes — Design Space accepts JPG for Print Then Cut uploads. Export with the white background (JPG has no transparency), keep the design inside the printable area, and do a test print before committing a full sheet. The listing and cutting workflow is on the <a href="/for/cricut-sellers/">Cricut sellers' guide</a>.</div></details>
<details><summary><!-- SVG2JPG_FAQ7_Q -->Can I turn the JPG back into SVG or DXF?</summary><div class='a'><!-- SVG2JPG_FAQ7_A -->Not on this page — SVG to JPG is one-way, and tracing a JPG back into paths loses fidelity. If you still have the original SVG, the <a href="/svg-to-dxf-converter/">SVG to DXF converter</a> turns it into machine-ready geometry directly. If the JPG is all you have, the <a href="/jpg-to-dxf/">JPG to DXF converter</a> traces it from scratch.</div></details>
```

红线：既有 5 条 FAQ / title / H1 / meta / hero / 工具区 / ALPHA 透明背景卡零改动（FAQ 撞车已查：透明背景/尺寸/JPGvsPNG 三主题已被现役内容覆盖，新 FAQ 均绕开）。

## 任务B：内容区入链回填 ×4（查重已全零，锚文本逐字）
定位规则（每条给机械定位锚点；插段末，不改既有句子）：
- **L1** `for-cricut-sellers/code.html`：H2「The images clients actually send」段落末追加独立句：
  `<p style="margin-top:8px">Need those client SVGs as listing photos or Print Then Cut uploads? The <a href="/svg-to-jpg/">SVG to JPG converter</a> renders them on-device — no upload, white background included.</p>`（若该段是 div 结构，按同级段元素落，不嵌错层级）
- **L2** `jpg-to-dxf/code.html`：H2「The blurry JPG is not the problem…」段落之后、FAQ section 之前插独立 p：
  `<p style="margin-top:8px">Working from a <code>.jpeg</code> file? Same flow, same on-device processing — the <a href="/jpeg-to-dxf/">JPEG to DXF converter</a> accepts the extension natively.</p>`（该页 dropzone 已声明 ACCEPTS .JPEG，事实一致；若 `<code>` 样式与页面不符改用纯文本 `.jpeg`）
- **L3** `jpeg-to-dxf/code.html`：H2「If your JPEG is a photograph, read this first」段落末追加独立句：
  `<p style="margin-top:8px">Full photo workflow — lighting, contrast, what traces clean — lives on the <a href="/photo-to-dxf/">Photo to DXF converter</a> page.</p>`
- **L4** `photo-to-dxf/code.html`：H2「Is your photo actually a graphic?」段落末追加独立句：
  `<p style="margin-top:8px">A graphic saved as .jpeg still traces the same way — the <a href="/jpeg-to-dxf/">JPEG to DXF converter</a> runs the identical cleanup on that extension.</p>`（与 jpeg 页 photograph 段「A logo saved as JPEG…」口径互证）

## 写链与 pin
1. 五页 code.html 改毕 → 外部真源 `/home/ubuntu/demand-signals/2026-09-22-format-friction/design-handoff-v1/pages/<同名>/code.html` 字节级镜像（for-cricut-sellers 目录名先 `ls` 核实，若外部真源缺此目录按 truth-seal 协议登记）→ `npm run extract`（diff 只允许 5 个 ts）→ truth-seal 全链（unlock→precheck→写→seal→lock，receipt 归档）
2. audit pin 授权 +6：SVG2JPG_USECASE_H2 / USE1_H3 / USE2_H3 / USE3_H3 / FAQ6_Q / FAQ7_Q（入 svg-to-jpg 对应 pin 列表，列名以 audit.py 现状对齐；既有 pin 逐一幸存）
3. 内链 4 条不 pin，以生产 grep -o 断言验证

## 部署与验收
- deploy.sh（env -u 防旧 token 9109）；**部署前朗读 docs/deployment-manifest.md**
- 生产断言（curl -o 落盘后 grep -o|wc -l，禁 stdout 直读）落 docs/evidence/bseg3-deepen-2026-12-03/：
  1. svg-to-jpg：新 H2 ×1+3 h3 在场；FAQ summary 5→7；FAQPage schema Question 5→7 且两新问句在场
  2. 四锚生产在场：cricut→svg-to-jpg、jpg→jpeg、jpeg→photo、photo→jpeg（href+锚文本 byte 口径）；四页既有出链零删除（extract diff 外的 href 集合对照）
  3. PT 抽 1 页零波及（本批禁碰全部 PT 页；**PT 跟随批记债**：svg-to-jpg PT 对应页若存在，登记 open-items 防债回归，不在本批扩权）
  4. 视觉 QA：svg-to-jpg 1280/390 docOverflow=0 三列/单列（版面变化页）；其余四页抽 1 张桌面截图
  5. `npm run gate` 全绿；commit 显式 pathspec（6 files：5 code.html+audit.py+5 ts+evidence，以实际为准）；deployment ID 回报
  6. visual-regression 预期红（svg-to-jpg 高度变化）——不修图，留核销后 visual:update-baseline

## 禁止节
- 禁碰：三页中 jpeg/photo 正文、svg-to-jpg 既有 FAQ/ALPHA 卡/title/meta、首页、PT 全部、生成器整跑、PageShell、兄弟仓库
- 禁止惯性扩写（冻结串外零加词）；禁止链不存在路由；`<code>` 标签如页面样式不符改纯文本，保锚文本与 href 逐字
- 输出格式：`[WORKING]` → `[DONE]`（证据清单+deployment ID）或 `[BLOCKED]`（阻塞点+已试路径）
