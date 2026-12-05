# GEO1-T2 · FAQ Schema 全站核查报告（只读）

- 批次：GEO1（PROMPT_chilun_GEO1_geo_readiness，2026-12-05）
- 执行：chilun；48 页生产 curl 实测 + Python json 逐块解析；未改任何页面/文件
- 路由来源：design-source/route-mapping.json（design-handoff-v1.10，48 routes）
- 校验口径（seo-claude-seo-schema）：JSON-LD 合法性；FAQPage 实体存在性 vs route-mapping 预期；mainEntity 与可见 FAQ（details/summary + div.a）逐字一致（含答案全文，HTML 注释/标签剥离、实体解码、空白折叠后的逐字节比对）；title/H1 提取与 SWA.name 一致性观察

## 总览

- HTTP：48/48 全 200，零失败
- JSON-LD：48 页全部合法解析，0 个解析失败；页面级 ld+json 块均含 Organization + WebSite 全局块
- 判定：**PASS 46 / FAIL 2**（FAIL=与 route-mapping 预期漂移，非页面自身错误）
- FAQPage 覆盖：43 页含 FAQPage 实体；schema mainEntity 总题数 264，与可见 FAQ 逐字一致率 **100%**（count mismatch=0，verbatim diff=0）
- H1：48 页全部唯一 H1（count=1），无多 H1 页
- laser 页映射约束「NO SoftwareApplication」实测遵守（页面无 SWA 实体）

## FAIL 页（2 页，均为 route-mapping 预期漂移）

| 路由 | 现象 | 定性 |
|---|---|---|
| /jfif-to-jpg | 线上含 FAQPage（sq=4=vis=4 逐字一致），route-mapping schema 字段仅写 SoftwareApplication | 映射文件预期过时（线上实现自洽、无自相矛盾）；修复=更新 route-mapping，另派单 |
| /pt/jfif-para-jpg | 线上含 FAQPage（sq=7=vis=7 逐字一致），同上 | 同上 |

## NOTE 观察项（5 页，记录不判 FAIL）

SoftwareApplication.name 与 H1 不一致（实体命名 vs 营销句 H1，属设计取舍；首页 CleanPaths 命名=P1-4③ 既裁事项，实测已落位）：

| 路由 | SWA.name | H1 |
|---|---|---|
| / | CleanPaths | Convert PNG, JPG, SVG to Cut-Ready DXF — Free, in Your Brows |
| /jfif-to-jpg | JFIF to JPG Converter — Free, No Upload | JFIF to JPG (JPEG) Converter — Free, No Upload |
| /pt/png-para-dxf | PNG para DXF — Conversor Grátis, sem Upload | PNG para DXF — Arquivo Pronto para Corte |
| /pt/jpg-para-dxf | JPG para DXF — Conversor Grátis, sem Upload | JPG para DXF — Transforme Fotos de Logos em Arquivos de Cort |
| /pt/svg-para-dxf | SVG para DXF — R12 e R2000, Unidades Incluídas | Conversor de SVG para DXF — R12 e R2000, Unidades Incluídas |

## 逐页明细（48 页一行一判定）

| # | 路由 | HTTP | 判定 | FAQ 预期/实有 | schema题数/可见题数 | 类型集 | 失败原因 / 备注 |
|---|---|---|---|---|---|---|---|
| 1 | / | 200 | PASS | True/True | 8/8 | FAQPage, Organization, SoftwareApplication, WebSite | NOTE: SWA.name[CleanPaths] != H1[Convert PNG, JPG, SVG to Cut-Ready DXF — Free, in Your Brows] |
| 2 | /png-to-dxf | 200 | PASS | True/True | 17/17 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 3 | /jpg-to-dxf | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 4 | /svg-to-dxf-converter | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 5 | /jfif-to-jpg | 200 | FAIL | False/True | 4/4 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | FAQPage present but NOT expected per route-mapping (drift) |
| 6 | /pt/jfif-para-jpg | 200 | FAIL | False/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | FAQPage present but NOT expected per route-mapping (drift) |
| 7 | /screenshot-to-svg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 8 | /samples | 200 | PASS | False/False | -/- | BreadcrumbList, ImageGallery, ItemList, Organization, WebSite | - |
| 9 | /for/cricut-sellers | 200 | PASS | True/True | 2/2 | BreadcrumbList, FAQPage, Organization, WebPage, WebSite | - |
| 10 | /for/embroidery | 200 | PASS | True/True | 6/6 | BreadcrumbList, FAQPage, Organization, WebPage, WebSite | - |
| 11 | /pricing | 200 | PASS | True/True | 9/9 | BreadcrumbList, FAQPage, Organization, Product, WebSite | - |
| 12 | /privacy | 200 | PASS | False/False | -/- | Organization, WebSite | - |
| 13 | /terms | 200 | PASS | False/False | -/- | Organization, WebSite | - |
| 14 | /cookies | 200 | PASS | False/False | -/- | Organization, WebSite | - |
| 15 | /refund | 200 | PASS | False/False | -/- | Organization, WebSite | - |
| 16 | /vector-magic-alternative | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 17 | /cloudconvert-alternative | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 18 | /vectorizer-ai-alternative | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 19 | /convertio-alternative | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 20 | /jfif-to-png | 200 | PASS | True/True | 4/4 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 21 | /pt/jfif-para-png | 200 | PASS | True/True | 9/9 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 22 | /webp-to-svg | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 23 | /pt/webp-para-svg | 200 | PASS | True/True | 6/6 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 24 | /image-to-dxf | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 25 | /pt/imagem-para-dxf | 200 | PASS | True/True | 4/4 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 26 | /photo-to-dxf | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 27 | /pt/foto-para-dxf | 200 | PASS | True/True | 4/4 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 28 | /png-to-dxf-for-laser-cutting | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, WebSite | - |
| 29 | /webp-to-png | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 30 | /pt/webp-para-png | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 31 | /webp-to-jpg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 32 | /pt/webp-para-jpg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 33 | /svg-to-png | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 34 | /pt/svg-para-png | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 35 | /jpeg-to-jpg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 36 | /pt/jpeg-para-jpg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 37 | /svg-to-jpg | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 38 | /pt/svg-para-jpg | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 39 | /gif-to-jpg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 40 | /pt/gif-para-jpg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 41 | /bmp-to-jpg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 42 | /pt/bmp-para-jpg | 200 | PASS | True/True | 5/5 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 43 | /jpeg-to-dxf | 200 | PASS | True/True | 8/8 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 44 | /pt/jpeg-para-dxf | 200 | PASS | True/True | 4/4 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | - |
| 45 | /pt/png-para-dxf | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | NOTE: SWA.name[PNG para DXF — Conversor Grátis, sem Upload] != H1[PNG para DXF — Arquivo Pronto para Corte] |
| 46 | /pt/jpg-para-dxf | 200 | PASS | True/True | 7/7 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | NOTE: SWA.name[JPG para DXF — Conversor Grátis, sem Upload] != H1[JPG para DXF — Transforme Fotos de Logos em Arquivos de Cort] |
| 47 | /pt/svg-para-dxf | 200 | PASS | True/True | 8/8 | BreadcrumbList, FAQPage, Organization, SoftwareApplication, WebSite | NOTE: SWA.name[SVG para DXF — R12 e R2000, Unidades Incluídas] != H1[Conversor de SVG para DXF — R12 e R2000, Unidades Incluídas] |
| 48 | /pt | 200 | PASS | True/True | 5/5 | FAQPage, Organization, WebSite | - |

## 结论与交接

1. FAQ schema 基础设施健康：全站 FAQPage 与可见 FAQ 零漂移，JSON-LD 全合法——GEO 语料入口的机器可读结构就绪。
2. 2 页 FAIL 为 route-mapping.json 预期字段漂移（jfif 双子页 FAQ 上线未回写映射），页面自身无错；建议修复单=更新 route-mapping schema 字段，随下批落位。
3. 按 skill 记录：FAQPage 自 2026-05-07 起 Google 无 rich result（Info 级，非 Critical）；对 AI 引擎（ChatGPT/Perplexity/豆包）的 Q&A 抽取仍有直接价值，保留不动。
4. 本报告只读产出，未修任何页面；派单范围外发现（SWA.name NOTE 5 页）不返工。

— chilun，GEO1-T2，2026-12-05