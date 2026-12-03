# PROMPT_chuangkou_2026-12-03_png2dxf 母页深化批

仓库：`/home/ubuntu/projects/cleanpaths`（同仓单批，显式 pathspec commit）
目标文件：
- `design-source/pages/png-to-dxf/code.html`（repo 侧 + 外部真源镜像，见写链）
- `design-source/pages/png-to-dxf-for-laser-cutting/code.html`（同上，仅 +1 条正文链接）
- `src/content/pages/png-to-dxf.ts` + `png-to-dxf-for-laser-cutting.ts`（GENERATED，npm run extract 重生成）

## 依据与口径对账（差值具名）
- 依据：boss 12-03 GO 提案执行顺序 #2「png-to-dxf 母页深化」= 用例分层 + 内链回填（docs/gsc-performance-analysis-2026-12-03.md）
- 口径对账：提案「从 laser 页内链回母页」**已大部分存在**（实测 laser 页链母页 ×6：FAQ 答案 ×3 + CTA band 按钮 + 其余；embroidery 页 ×3）——本批仅补 1 条**正文区 contextual link**（OD-8 结论：内容区入链 1-2 条是弱项），不重复堆 FAQ/CTA 链接
- 本批核心 = 母页用例分层（现状：13.5KB、仅 1 条内容区出链、零用例分区，309 展示/月需求卡排名 73）

前置校验：
- `git log --oneline main | grep 6171d45` 在 main 历史即可（勿 pin HEAD）；开工时 `git status` 必须 clean
- 出单前已验：audit.py 现有 pin 只增不删（本批纯新增，H1/既有串零改动 → 既有 pin 全数幸存）
- 出单前已验：无任何 build/*.py 将 png-to-dxf 列为再生成对象（batch2_build.py 名单不含）——若实施时 grep 发现新的写入方，改生成器而非 code.html，并报备

## 必引 skill 清单（§0 对照表机械填空）
| 工单含有 | skill | 状态 |
|---|---|---|
| 文案批次 | site-copywriting-student | chuangkou 已有 ✓ |
| 内链改动 | seo-internal-link-audit | chuangkou skills/seo/ 已有 ✓ |
| 视觉验证（新增渲染区块） | headless-vision-responsive-qa | chuangkou skills/quality-assurance/ 已有 ✓ |
| 真源写链 | cleanpaths-truth-seal-protocol | chuangkou skills/devops/ 已有 ✓（12-03 OD-11 批已同步） |
| 部署/CF | cloudflare-deployment-manifest | chuangkou 已有 ✓ |
| 新页内链/Schema 手改 | 无命中 + 理由：零新路由；FAQPage schema 由 faqPageFromHtml 从页面标记自动生成，无 schema.ts 手改 |

## 任务 A：母页 /png-to-dxf/ 用例分层（冻结 HTML，逐字落盘）
插入位置：紧贴 FAQ section（`<span class="spec">FAQ</span>` 所在 section）之前，新增一个 `<section class="section section--alt">`，结构沿用站内 grid-3 卡片模式。冻结串：

section 骨架 + H2：
```html
<section class="section section--alt"><div class="wrap"><span class="spec">Use cases</span><!-- PNG2DXF_USECASE_H2 --><h2 style="margin-top:12px">What are people actually cutting with a PNG to DXF converter?</h2><div class="grid-3">
```

卡 1（laser）：
```html
<div class="card"><!-- PNG2DXF_USE1_H3 --><h3>Laser cutting and CNC: artwork to a test cut</h3><!-- PNG2DXF_USE1_P --><p style="margin-top:8px">Flat-color logos and artwork are the classic input: clean the PNG, convert to a color-separated DXF, import to LightBurn or your CNC CAM, run a test cut on scrap first. Sizing to the bed, the R12-versus-R2000 decision and material quirks all have their own page — the <a href="/png-to-dxf-for-laser-cutting/">PNG to DXF for laser cutting guide</a>.</p></div>
```

卡 2（logo/vinyl）：
```html
<div class="card"><!-- PNG2DXF_USE2_H3 --><h3>Logo cutting: vinyl, stencils and sign work</h3><!-- PNG2DXF_USE2_P --><p style="margin-top:8px">A logo PNG is one clean job: convert once and the closed paths feed vinyl cutters and stencil lasers that refuse raster files. Check the layer preview first — the logo's colors should separate into cut-order layers. If your logo only exists as a JPG, the same converter accepts it on the <a href="/jpg-to-dxf/">JPG to DXF page</a>.</p></div>
```

卡 3（embroidery 诚实分流）：
```html
<div class="card"><!-- PNG2DXF_USE3_H3 --><h3>Embroidery? You probably want SVG, not DXF</h3><!-- PNG2DXF_USE3_P --><p style="margin-top:8px">Embroidery digitizing software speaks stitch formats — DST, PES — and takes SVG as its vector input. DXF has no stitch data, so converting a PNG to DXF for embroidery is usually the wrong turn. Cutting patch outlines or stencil frames? DXF is right. Prepping art for the digitizer? Start at our <a href="/for/embroidery/">embroidery prep guide</a> instead.</p></div>
```

section 收尾：`</div></div></section>`

FAQ 追加 ×2（插在 FAQ div 内末尾、`</details>` 最后一条之后，格式与既有 12 条逐字同构，自动进 FAQPage schema）：
```html
<details><summary><!-- PNG2DXF_FAQ13_Q -->Can I convert a PNG logo to DXF for laser cutting?</summary><div class='a'><!-- PNG2DXF_FAQ13_A -->Yes — it's the most common use. Give the converter a clean logo (solid colors, hard edges), then check the layer preview: each logo color becomes a separate DXF layer you can cut in order. The laser workflow — bed sizing, R12 versus R2000, test cuts — is covered step by step on the <a href="/png-to-dxf-for-laser-cutting/">PNG to DXF for laser cutting page</a>.</div></details>
<details><summary><!-- PNG2DXF_FAQ14_Q -->Is a DXF useful for embroidery?</summary><div class='a'><!-- PNG2DXF_FAQ14_A -->Only at the edges of the job. Embroidery digitizers read stitch files (DST, PES) or SVG — DXF carries no stitch data, so it can't be the digitizer's input. Where DXF does help: cutting patch outlines, backing templates or stencil frames on a laser or vinyl cutter. For digitizing prep, use the <a href="/for/embroidery/">embroidery guide</a>.</div></details>
```

红线：既有 12 条 FAQ 一字不动；title/H1/meta/hero/工具区/steps 区零改动；**禁链 /logo-to-dxf/**（页面不存在，OD-8 断头路红线）。

## 任务 B：laser 页正文区 +1 条 contextual 回链
在 `png-to-dxf-for-laser-cutting/code.html` 的 FLOW 正文区（`<!-- LASER_FLOW_S1 -->`～`S5` 占位段中**首个含 "converter" 的段落**）插入 `<a href="/png-to-dxf/">PNG to DXF converter</a>`（锚文本逐字）。既有 FAQ/CTA 链接一律不动。

## 写链（三方真源，缺一必吃 deploy gate 红）
1. 改 repo `design-source/pages/{png-to-dxf,png-to-dxf-for-laser-cutting}/code.html`
2. 字节级镜像同步外部真源 `/home/ubuntu/demand-signals/2026-09-22-format-friction/design-handoff-v1/pages/<同名>/code.html`
3. `npm run extract` 重生成（diff 只允许 png-to-dxf.ts 与 png-to-dxf-for-laser-cutting.ts 两个文件变化）
4. truth-seal 全流程（unlock → precheck → 写 → seal → lock，receipt 归档）
5. audit pin 授权 +6：PNG2DXF_USECASE_H2、USE1_H3、USE2_H3、USE3_H3、FAQ13_Q、FAQ14_Q 的冻结串进 audit.py（新值在场断言；既有 pin 逐一幸存）

## 部署与验收
- deploy：`deploy.sh`，token 绝对路径 `/home/ubuntu/.cloudflare/api-token.pages`（env -u 旧 token 防 9109 复踩）
- 生产断言（逐条留证 docs/evidence/png2dxf-deepen-2026-12-03/，大页测量一律 curl -o 落盘后 grep -o|wc -l，禁 stdout 直读）：
  1. 母页：新增 H2 ×1 + 3×h3 + 2×新 FAQ summary 在场（出现次数口径）；既有 12 条 FAQ summary 原串全幸存
  2. 母页 FAQPage schema：Question 计数 12→14，新增两条 Question 文案在场
  3. 母页新增内容区出链 ×3（laser 指南/jpg-to-dxf/embroidery）raw 在场；laser 页正文区新回链锚文本 `PNG to DXF converter` 在场且位于 FLOW 区（非 FAQ/CTA）
  4. PT 页抽 1 页零波及；`/logo-to-dxf/` 全页零引用（断头路负向断言）
  5. 视觉 QA（headless-vision-responsive-qa）：桌面 1280 + 移动 390，docOverflow=0，grid-3 三列/单列换行正常，截图落证据
  6. `npm run gate` 全绿（新 pin AUDIT PASS）；commit 显式 pathspec；push ≠ 上线，报 deployment ID
  7. visual-regression job 预期红（页面高度变化）——不修图不重锚，留督办核销后执行 visual:update-baseline（P1-5 先例）

## 禁止节
- 禁碰：title/H1/meta、既有 FAQ 12 条、hero/工具/steps 区、PT 全部页面、其他任何页、PageShell、兄弟仓库
- 禁止惯性扩写（冻结串之外一个词都不加）；禁止链不存在的路由；禁止动 FAQ 现有排序
- 输出格式：`[WORKING]` 开工报 → `[DONE]`（证据清单+deployment ID）或 `[BLOCKED]`（阻塞点+已试路径）
