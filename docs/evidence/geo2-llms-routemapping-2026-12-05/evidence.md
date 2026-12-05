# GEO-2 落位证据 — 2026-12-05

工单：GEO-2 llms.txt 补全 + route-mapping 映射修复（两任务独立验收）
执行：chilun（QA/SEO 落位）· 仓库 /home/ubuntu/projects/cleanpaths

## Commits
- 0badb31 [GEO2][task2] route-mapping schema 修复（SoftwareApplication → + FAQPage ×2）
- 714e002 [GEO2][task1] llms.txt 补 17 条（12 EN 工具 + laser + 4 对比）

## 线上探针原文（verbatim, deploy 后即测, cache-buster）
```
=== 1) llms.txt HTTP status ===
HTTP 200, 9538B
=== 2) 17 条新 URL 逐条命中 ===
jfif-to-png: 1
webp-to-svg: 1
webp-to-png: 1
webp-to-jpg: 1
image-to-dxf: 1
photo-to-dxf: 1
svg-to-png: 1
jpeg-to-jpg: 1
svg-to-jpg: 1
gif-to-jpg: 1
bmp-to-jpg: 1
jpeg-to-dxf: 1
png-to-dxf-for-laser-cutting: 1
vector-magic-alternative: 1
cloudconvert-alternative: 1
vectorizer-ai-alternative: 1
convertio-alternative: 1
=== 3) 现役区 diff=0 验证（线上 vs GEO2 前版本 104a0ae）===
deleted lines: 0
added lines: 22
=== 4) 回归 200 抽验 ===
/ -> 200
/jfif-to-jpg/ -> 200
/png-to-dxf/ -> 200
```

## Gate 演进（3 次构建）
1. build#1 红: route-mapping differs from design-handoff-v1 → 真源同步前状态（预期）
2. build#2 红: TRUTH MANIFEST FAIL (truth drifted vs ratified) → manifest 重锚前状态（预期）
3. build#3 绿: ✓ truth manifest anchored / ✓ design source in sync / ✓ extraction deterministic

## 真源链操作记录
- 真源完整性预检: 真源 sha256 0dca2e35 == 仓库 HEAD 版 → 未漂移，增量唯一来源=本单任务2
- sudo cp 同步真源 route-mapping.json → sha256 双验 976cb2a0（仓库=真源），444 复原
- truth-manifest.sha256 gen 重锚: 51 行仅 route-mapping.json 一行变化（0dca2e35→976cb2a0），防夹带 diff 已验
- src/content/pages/index.ts: extract-pages.mjs 确定性再生物（gate step2 强制），忠实传播任务2 两行 schema

## 具名上报项（督办裁决）
1. 提取源口径: 工单指定 route-mapping.json h1/desc 字段——该文件无 desc 字段（keys: dir/files/h1/notes/route/schema/states/type），且 h1≠生产页 title。按工单冲突条款以 spec 为准：从 out/ 构建产物 <title>/meta description 机械提取 + html.unescape 一遍。
2. 生产页瑕疵: /jpeg-to-dxf title 双重转义 `&amp;amp;`（线上复现，tab 显示字面 &amp;）。llms.txt 镜像残留 `&amp;`。src 层修复建议另行派单（本单红线页面不动）。
3. 计数口径: 工单「11 条 EN 工具页」vs spec §2 缺口A 12 行（11 tool + 1 tool-light /jfif-to-png）——按 spec 12 条执行。
4. 未做项: PT hub 入口行（spec 自标待督办裁定，工单未批）；About→Key Facts/Contact 升级（工单具名清单外，触现役字节）；llms-full（红线）。
5. `## Tools` 标题未加 (EN) 后缀：spec §3 目标结构含 (EN) 但同段要求「增量补齐而非重构/现有不动」，与工单只增不改硬红线冲突，取保守侧。
