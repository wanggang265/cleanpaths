# Wave1 报告 — OI-9 P0 内容批 T2+T3（2026-12-03/04，执行：chilun）

## 范围与结果
- **T2 svg-to-jpg 正文 contextual 入链 ×2**（工单候选页内择优，≤2 处，未转 wenshu）：
  1. `svg-to-png` — "Why convert SVG to PNG?" 区 ALPHA_P 段尾追加（紧邻既有 JPG 权衡讨论，语义最强）：
     > When you do want a flattened JPG for a marketplace listing or email newsletter, the <a href="../svg-to-jpg/code.html">SVG to JPG converter</a> renders it in your browser.（24 词）
  2. `screenshot-to-svg` — "Editable everywhere." 卡片段尾追加（延续 SVG→编辑器/DXF 下游格式流向）：
     > And when a client or marketplace wants a flat image instead, the <a href="../svg-to-jpg/code.html">SVG to JPG converter</a> exports your traced artwork as a shareable JPG.（24 词）
  - 锚文本逐字 `SVG to JPG converter` → `/svg-to-jpg/`；冻结句子字节零改动（纯段尾追加）。
  - `svg-to-dxf-converter` 未用：全页无 JPG 语境，硬塞违反"语义最自然"要求。
- **T3 改前基线**：`links-baseline.txt`（pre-change @ commit fec4080，双层扫描 code.html+生成 .ts）。
  - 三页+首页 href 计数：laser=7(main)/54(full)、png-to-dxf=11/56、svg-to-jpg=14/59、home=18/63
  - 首页对 laser=0（grep -c 双侧 0/0）✓ 工单要求证据
  - /svg-to-jpg/ 改前入链全貌：EN 正文 contextual=1（for-cricut-sellers，绝对路径形态）+ svg-to-png 裸卡片 1 + pt-svg-para-jpg main×2 + 全站 footer×33

## Truth-seal 写链回执（truth-receipts.log，gitignored 故录原文）
```
2026-12-03T22:56:14+08:00 | actor=chilun | note=OI-9 Wave1 T2: svg-to-jpg body-contextual inlinks x2 — svg-to-png ALPHA_P append +1 sentence, screenshot-to-svg editable-card append +1 sentence; anchor 'SVG to JPG converter' -> /svg-to-jpg/; 24 words each (<=25 per dispatch); frozen sentence bytes untouched; baseline evidence docs/evidence/p0-content-batch-2026-12-04/links-baseline.txt (pre-change @ fec4080); src side resync via npm run extract after seal. | authorized_drift=2 | changed_files=2 | zip_sha256=0f24aa336c489b9f11af73d963cae6ed7ba56a2f5fc6b6fce4915ebf0c54a9c5
```

## Gate（改后本地终扫， Wave2 T5 将再跑）
```
TRUTH MANIFEST PASS (51 files anchored)
✓ GATE: truth manifest anchored (anti-rollback)
✓ GATE: design source in sync with truth (/home/ubuntu/demand-signals/2026-09-22-format-friction/design-handoff-v1)
✓ GATE: content extraction re-ran (deterministic from design source)
✓ GATE: 48 route files present (data-driven from route-mapping.json)
copy audit: PASS / schema-name pin: PASS / copy.ts sentinel: PASS
✓ GATE: frozen copy audit PASS / design-source sentinel audit PASS
✓ GATE: placeholder marks zero / legal .fill zero
✅ GATE: all checks passed
```

## 本批踩坑记录（已回写 skill）
- truth_manifest.py check 的 DEFAULT_TRUTH=规范真源目录（demand-signals/design-handoff-v1），非仓库 design-source；gate step1 同时逐页 diff 两者。**仓库侧 code.html 改动必须 sudo 同步 canonical 副本（444，先 cp 后 chmod）**，否则 check/gate 双红。canonical 近批文件 mtime（12-03 21:44/18:31）与 b-seg-close/bseg3 seal 时间吻合，确证此为历批必做步骤。

## 边界自检（工单红线）
- 零新页 ✓（48 routes 不变）；sitemap/_routes.json/lang 零变化 ✓（未触碰）；所有 title 不动 ✓（零 title 变更）
- 上线未发生 ✓（本批未跑 deploy.sh；push≠上线）；禁碰兄弟仓库 ✓；zone 级配置零接触 ✓
- Wave2（T4/T5/T6）等 wenshu [DONE] 冻结通知后执行
