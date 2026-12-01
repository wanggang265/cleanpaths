# SEO 批线上验收实证 — EN hreflang 补全 + 全局 Schema（2026-12-01，chuangkou）

- commit: 96e8342 "seo: fix EN hreflang gaps + add global Organization/WebSite/BreadcrumbList schema"（14 files, +79/-17）
- push: e41170b..96e8342 main -> main（github.com/wanggang265/cleanpaths）
- deploy: wrangler pages deploy via deploy.sh（env -u 防 session token 遮蔽；token 源=api-token.pages，项目惯例）
- deployment preview: https://88b0a4d0.cleanpaths.pages.dev（production 同批生效）

## T5-1 hreflang — 11 目标页（线上 curl raw HTML，2026-12-01 UTC）

| 页面 | 标签数 | 集合 | 结果 |
|---|---|---|---|
| / | 3 | en, pt-BR, x-default | OK（en→/, pt-BR→/pt/, x-default→/） |
| /screenshot-to-svg/ | 2 | en, x-default | OK（无 PT 对应，按工单规则不自造 PT URL） |
| /vector-magic-alternative/ | 2 | en, x-default | OK |
| /cloudconvert-alternative/ | 2 | en, x-default | OK |
| /vectorizer-ai-alternative/ | 2 | en, x-default | OK |
| /convertio-alternative/ | 2 | en, x-default | OK |
| /png-to-dxf-for-laser-cutting/ | 2 | en, x-default | OK |
| /samples/ | 2 | en, x-default | OK |
| /for/cricut-sellers/ | 2 | en, x-default | OK |
| /for/embroidery/ | 2 | en, x-default | OK |
| /pricing/ | 2 | en, x-default | OK |

PT 对应映射依据：sitemap.xml 17 个 PT URL（hub + 16 工具页）逐一核对；10 页无 PT 版本 → 仅 en 自指 + x-default（工单 §7 T1 规则）。

注：Next.js 输出属性名为 `hrefLang`（驼峰），HTML 属性大小写不敏感，与 `grep -io` 语义等效。

## T5-2 全局 Schema（线上 raw HTML）

| 页面 | ld+json 块数 | Organization | WebSite | BreadcrumbList |
|---|---|---|---|---|
| / | 2（页级 + 全局） | ✓ | ✓ | 无（站点根，设计如此） |
| /pricing/ | 3 | ✓ | ✓ | ✓ |
| /pt/png-para-dxf/ | 3 | ✓ | ✓ | ✓ |
| /privacy/ | 1（全局） | ✓ | ✓ | 无（法律页不在工单清单，未动） |

首页裸 URL 稳定态复测（部署后 CF 边缘 HTML 缓存 300s 过渡窗结束后）：
`<link rel="alternate" hrefLang="en" href="https://cleanpaths.io/"/>` + `pt-BR→/pt/` + `x-default→/`；ld+json ×2；Organization ×1；WebSite ×1；cf-cache-status: HIT（新版条目）。

## T5-3 回归 — 原完好 EN 工具页（线上）

| 页面 | hreflang | breadcrumb | 全局 schema |
|---|---|---|---|
| /png-to-dxf/ | en→自身, pt-BR→/pt/png-para-dxf/, x-default→自身 | ✓ | ✓ |
| /jpg-to-dxf/ | en→自身, pt-BR→/pt/jpg-para-dxf/, x-default→自身 | ✓ | ✓ |
| /webp-to-jpg/ | en→自身, pt-BR→/pt/webp-para-jpg/, x-default→自身 | ✓ | ✓ |

另抽 /svg-to-dxf-converter/（本地产物）：3 标签 + PT slug 映射正确。PT slug 全部以 sitemap/实际路由为准，未做 EN slug 机械替换。

## T5-4 breadcrumb 内容完整性（线上，11 内页）

/pricing/ /samples/ /vector-magic-alternative/ /for/cricut-sellers/ /png-to-dxf-for-laser-cutting/ /for/embroidery/ /screenshot-to-svg/ /cloudconvert-alternative/ /vectorizer-ai-alternative/ /convertio-alternative/ /pt/png-para-dxf/ 全部：itemListElement=2、position=[1,2]、Home name=CleanPaths、URL 全部 https://cleanpaths.io 域内 → 11/11 OK。
正确缺席：/ /pt/ /privacy/ /terms/。

## T3 FAQ 一致性抽查（线上 raw HTML：可见条目 vs FAQPage schema Question）

| 页面 | 可见 | schema | 计数一致 | 文案逐条一致 |
|---|---|---|---|---|
| /jpg-to-dxf/ | 7 | 7 | ✓ | ✓ |
| /image-to-dxf/ | 5 | 5 | ✓ | ✓ |
| /pt/imagem-para-dxf/ | 4 | 4 | ✓ | ✓ |
| /samples/ | 0 | 0 | ✓（无 FAQ，正常） | ✓ |
| /for/cricut-sellers/ | 2 | 2 | ✓ | ✓ |

结论：5 页零不一致，未做任何修复（faqPageFromHtml 与可见 FAQ 同源同一 frozen markup，结构性一致）。

## 边界与偏差登记

1. 工单 T4 给出的 token 路径为 `/home/ubuntu/.cloudflare/api-token`；实际按项目 deploy.sh 惯例使用 `/home/ubuntu/.cloudflare/api-token.pages`（api-token 缺 Pages 权限，open-items OI-5 先例在案）。部署一次成功。
2. 首页裸 URL 在部署后 ~1 分钟内曾抓拍到旧缓存条目（CF R1 HTML 缓存 300s TTL 的预期过渡窗，非部署失败）；cache-bust 探针与稳定态复测均证实新版已生效。旧报告审计项未按误报执行（JSON-LD SSR 化、PT hreflang 全缺均未触碰）✓。
3. 可见文案/样式/组件结构零改动；全部改动限于 metadata 与 JSON-LD 层（14 files：11 page.tsx metadata + PageShell/ToolPage/schema.ts）。
