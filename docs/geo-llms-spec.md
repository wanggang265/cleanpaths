# GEO1-T1 · llms.txt 现状盘点与规格草案

- 批次：GEO1（PROMPT_chilun_GEO1_geo_readiness，2026-12-05）
- 执行：chilun（只读盘点 + 仓内文档写入，无线上操作）
- 数据来源：curl 实测 https://cleanpaths.io + 盘上 `design-source/route-mapping.json`（design-handoff-v1.10，generated 2026-11-24，48 routes）+ 仓内文件检索。所有计数实测取得，非记忆。

## 1. 现状盘点（2026-12-05 实测）

| 项 | 实测 | 结论 |
|---|---|---|
| `https://cleanpaths.io/llms.txt` | HTTP 200，5518 字节，50 行 | 在役 |
| `https://cleanpaths.io/llms-full.txt` | HTTP 404 | 不存在（llms-full 为 llms.txt 规范的可选扩展文件） |
| 源文件 | `public/llms.txt`（仓内，2026-11-27 22:04 落盘） | 静态文件，**无构建期生成器** |
| CF 缓存 | R4 规则覆盖 `/llms.txt`（300s Edge 短缓存，docs/cache-rules-spec.md） | 已有 |
| QA 冒烟 | `scripts/qa-smoke-v41.cjs` 已断言 llms.txt 200 | 已有 |

**现有分区结构（线上实测）：**

| 分区 | 条目数 | 内容 |
|---|---|---|
| `# CleanPaths` + 简介 blockquote | 1 | 站点一句话定位（privacy-first、cut-ready DXF/SVG、本地处理） |
| `## Tools` | 5 | 仅 EN：png-to-dxf / jpg-to-dxf / svg-to-dxf-converter / screenshot-to-svg / jfif-to-jpg |
| `## Portuguese / Português` | 16 | PT 工具页全量（title+desc 与生产页逐字节等同，2026-11-27 P2 批机械提取落盘） |
| `## Use-case guides` | 3 | for/cricut-sellers、for/embroidery、samples |
| `## Pricing & policies` | 5 | pricing、privacy、terms、cookies、refund |
| `## About` | 3 | privacy-first / free tier 10 per day / deterministic（非生成式 AI） |

历史沿革：2026-11-27 P2 卫生批将 PT 区 1→16 条（title+desc 从构建产物机械提取，逐页回验 ALL 16 EXACT）；hub `/pt/` 不入计数=督办既定裁定（llms 惯例仅收工具页，sitemap 17=hub+16 自洽）。

## 2. 与现役路由对账缺口（route-mapping.json 为准）

现役路由 48 = EN 31 + PT 17（16 工具页 + 1 hub）。对账结果：

**缺口 A — EN 工具页 16 条仅收录 5 条，缺 11 条：**

| # | 缺失路由 | route-mapping type |
|---|---|---|
| 1 | /jfif-to-png | tool-light |
| 2 | /webp-to-svg | tool |
| 3 | /webp-to-png | tool |
| 4 | /webp-to-jpg | tool |
| 5 | /image-to-dxf | tool |
| 6 | /photo-to-dxf | tool |
| 7 | /svg-to-png | tool |
| 8 | /jpeg-to-jpg | tool |
| 9 | /svg-to-jpg | tool |
| 10 | /gif-to-jpg | tool |
| 11 | /bmp-to-jpg | tool |
| 12 | /jpeg-to-dxf | tool |

（上表 12 行 = tool 类 11 + tool-light 1，即 EN 工具类 16 条中未入 llms.txt 的全部）

**缺口 B — 内容/对比页零收录：**

| 路由 | type | AI 引用价值 |
|---|---|---|
| /png-to-dxf-for-laser-cutting | content-scenario | 高（长文场景页，问题式 H2 密集，GEO 引用潜力最大） |
| /vector-magic-alternative | comparison | 高（品牌对比查询的直接引用对象） |
| /cloudconvert-alternative | comparison | 高 |
| /vectorizer-ai-alternative | comparison | 高 |
| /convertio-alternative | comparison | 高 |

**已覆盖（无需动作）：** PT 工具页 16/16；persona ×2、samples、pricing、policies ×4。

**hub 说明：** `/pt` hub 未列。既定裁定=hub 不入工具页计数，本草案不推翻；仅在规格中建议作为 PT 分组标题下的一行入口链接列出（是否采纳由督办裁定，不影响 16 计数口径）。

## 3. 规格草案（目标结构，不写代码）

遵循 seo-launch-workflow llms.txt 模板（# Brand / > 简介 / ## Key Pages 分组 / ## Key Facts / ## Contact），与现役结构兼容，属增量补齐而非重构：

```text
# CleanPaths

> CleanPaths is a free, privacy-first browser-based file conversion toolkit
> for makers. It converts PNG, JPG, SVG and screenshots into cut-ready DXF/SVG
> files for Cricut, laser cutters and CNC — all processing happens locally in
> your browser, files never leave your device.

## Tools (EN)
  ← 现有 5 条 + 缺口 A 的 12 条，共 17 条
  ← 每条格式沿用现役惯例：- [生产页 title](绝对 URL): 生产页 meta description

## Scenario guides
- [PNG to DXF for Laser Cutting](https://cleanpaths.io/png-to-dxf-for-laser-cutting/): 生产页 title: desc

## Comparisons
- [4 条 comparison 页]，格式同上

## Portuguese / Português
- [PT hub 入口（待督办裁定）](https://cleanpaths.io/pt/)
- 现有 16 条不动

## Use-case guides
  ← 现有 3 条不动

## Pricing & policies
  ← 现有 5 条不动

## Key Facts（由现 About 区升级命名）
  ← privacy-first / free tier / deterministic 三条事实保留，
     建议追加 Last updated 日期行（模板要求的新鲜度信号）

## Contact
- Website: https://cleanpaths.io
```

**字段来源纪律（沿用 2026-11-27 先例）：** 所有新增条目的 title 与 desc 一律从构建产物 `<title>` / meta description 机械提取，逐字节等同，禁止手打改写；落盘后逐页回验 EXACT。

**llms-full.txt：** 可选扩展（P2 建议）。现站单页正文体量不大、llms.txt 已含逐页 desc，短期收益有限；若做，生成器从 out/ 机械提取正文并随部署链路自动更新，避免第二份手工文件产生漂移。本草案不列为必做。

## 4. 维护机制建议（不写代码）

1. 保持 `public/llms.txt` 静态源文件模式（CF R4 短缓存已覆盖，改动经部署链路生效）。
2. 每次扩页批（新增工具页/对比页）的落位清单固定加入一项：llms.txt 对应分区补条目（机械提取 + EXACT 回验），防止再次出现 11 条缺口式漂移。
3. 冒烟建议（可选）：`qa-smoke-v41.cjs` 现断言 200，可加一条「llms.txt 工具页条目数 = sitemap 工具页条目数」的计数断言，作为防漂移闸（P2 建议，非本单范围）。

## 5. 交付边界

- 本文档为规格草案，不写代码、不改 `public/llms.txt`。
- 实施批（补 12+1+4 条目）须另行派单，落位前过 truth-seal / audit 既有链路。
