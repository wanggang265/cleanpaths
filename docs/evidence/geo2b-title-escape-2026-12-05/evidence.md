# GEO-2b 落位证据 — 2026-12-05

工单：GEO-2b jpeg-to-dxf title 双重转义修复 + 全站同类扫描
执行：chilun · 仓库 /home/ubuntu/projects/cleanpaths · Commit d256526

## 具名清单（全站扫描结果）
缺陷类（&amp;amp; 双重转义）：
- /jpeg-to-dxf × <title> 字段 — 全站唯一命中（31 页 title 扫描 + 全仓 &amp;amp; 零命中）
- meta description 含 &amp; 命中：全站 0
- 步骤4「其余命中页一并修复」= 空集

合法命中（未动）：
- 正文 mainHtml / JSX 组件内单层 &amp;（React HTML 语境正确渲染 &）
- src/lib/schema.ts、src/lib/svg-flatten-core.ts 解码逻辑、state-templates esc() 工具函数

## 修复链
- 病源: design-source/pages/jpeg-to-dxf/code.html L6 title 含 HTML 实体 &amp;
  （extract-pages.mjs 原样搬 → Next <title> 再转义 → 生产 &amp;amp;）
- 真源修复: title 字段 &amp; → &（仅剥转义层，词句零变动）
- 真源预检: 仓库==canonical (ac93c2e1) → 修复后同步 canonical 双验 (3fbaf9f8)，444 复原
- truth-manifest 重锚: 51 行仅 jpeg-to-dxf 一行变化，防夹带已验
- src/content/pages/jpeg-to-dxf.ts: extract 确定性再生（gate step2）
- public/llms.txt jpeg-to-dxf 行: 从新 out/ 重新机械提取同步（html.unescape → &），恰 1+/1-

## Gate（build 全绿）
TRUTH MANIFEST PASS (51 files anchored) / design source in sync / extraction deterministic
/ 48 route files / frozen copy audit PASS / sentinel audit PASS / placeholder zero / legal backfilled

## 线上探针原文（verbatim, cache-buster）
```
=== 1) 生产 /jpeg-to-dxf/ title ===
HTTP 200
<title>JPEG to DXF Converter — Cut-Ready &amp; Free | CleanPaths</title>
double-escape count in page: 0
=== 2) 线上 llms.txt jpeg-to-dxf 行 ===
HTTP 200, 9534B
- [JPEG to DXF Converter — Cut-Ready & Free | CleanPaths](https://cleanpaths.io/jpeg-to-dxf/): Convert JPEG to DXF with closed paths, color-separated layers and units embedded — in your browser. No upload, no account.
llms.txt residual &amp; count: 0
=== 3) 回归 200 抽验 ===
/ -> 200
/jpeg-to-dxf/ -> 200
/png-to-dxf/ -> 200
/vector-magic-alternative/ -> 200
```
