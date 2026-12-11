# Route Contract · E2 工单闸门2 草案（2026-12-11，待总控批）

依据：闸门1 GO（docs/evidence/content-gap-audit-2026-12-11.md）+ 工单 2026-12-11-E2
真源对齐：design-source/route-mapping.json v1.10（48 路由）· 命名规范 `{source}-to-{target}`

## 1. 路由与 canonical

| 页面 | URL | canonical | hreflang |
|---|---|---|---|
| 页A | /jpg-to-svg/ | 自指 | 暂无 PT 对（PT 扩页另批，本工单不含） |
| 页B | /image-to-svg/ | 自指 | 同上 |

- 与现有路由零冲突（src/app/ 下无 jpg-to-svg、无 image-to-svg）✓
- sitemap.ts +2 条
- 模板：沿用 DXF 全家桶页面模板与组件（工单硬条款），不重新设计版式

## 2. 主词锚定与蚕食防御（闸门1附带条件落地）

| | 页A /jpg-to-svg/ | 页B /image-to-svg/ |
|---|---|---|
| title | JPG to SVG Converter — Free, No Upload \| CleanPaths | Image to SVG Converter — Vectorize Pictures Online Free |
| H1 | JPG to SVG Converter | Image to SVG Converter |
| 主词集 | jpg to svg / jpeg to svg / convert jpg to svg / jpg to svg converter | convert image to svg / picture to svg converter / image to svg |
| 禁用词 | 全文 heading/FAQ 不得做 "image to svg" 主词（JPG 仅作支持格式陈述） | heading/FAQ 不得做 "jpg to svg" 主词 |

- 互链锚文本：页A→页B 锚 "image to SVG"；页B→页A 锚 "JPG to SVG converter"（各喂对方主词，零自竞争）
- 两页对存量页互链：→ image-to-dxf（姊妹泛意图页）、webp-to-svg、svg-to-png；存量页反向链接由内链接入批处理（闸4执行）

## 3. 内链出入口（48 路由现状核对）

- 入口：首页工具矩阵 +2 卡片；footer Tools 组 +2
- 出口（页A/页B 均含）：webp-to-svg、svg-to-jpg、svg-to-png、image-to-dxf、jpg-to-dxf、photo-to-dxf、vectorizer-ai-alternative、首页
- 不挂：DXF 场景页（png-to-dxf-for-laser-cutting）、for/* 受众页、法律页

## 4. 与 B2 段落词边界（工单硬条款）

- B2 组词随 A 组走（挂存量页做段落），不单排页
- 本两页 heading/FAQ/锚文本**不复用任何 B2 组词**，防存量页段落与新页同词竞争
- B2 具体词表以 p0b-wordlist 产出为准，届时双向核对

## 5. FAQ schema

- 两页各 5-6 条 FAQ + FAQPage JSON-LD（沿用现有页 schema 生成模式）
- 闸门1旁注：jpeg to svg SERP 有 UGC/聚合答案占位迹象 → FAQ 首条直答"How do I convert JPG to SVG?"类问法，正文可提取

## 6. 上线标配预告（闸4 执行项）

- IndexNow 即时推送（key：docs/indexnow.env）
- GSC 收录确认（site: DFS 预检 + GSC URL Inspection 由 boss 执行）
- 首周曝光数据进日报

## 变更清单（对真源的影响）

- route-mapping.json v1.11：48→50 路由（EN +2）
- 页面模板：DXF 全家桶组件复用，零新版式
- 影响文件：src/app/jpg-to-svg/page.tsx、src/app/image-to-svg/page.tsx、sitemap.ts、首页工具矩阵、footer、DESIGN.md route 段

**状态：草案完毕，待总控批 GO → 进常流水（文案→设计→前端）**
