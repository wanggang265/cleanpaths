# SSR 断点诊断报告（OD-11 搭车项）— 2026-12-03 chuangkou

## 结论：无代码断点 —— 「0 开标签」系压缩字节上 grep 的计量假象

**修复闸门判定：既非局部缺失、亦非架构级问题 → 零代码改动，仅交本诊断。**

## 实测证据（部署前 before，生产域名 cleanpaths.io，curl 默认不送 Accept-Encoding → identity）

| 页面 | 真实 `<script type="application/ld+json">` 开标签 |
|---|---|
| `/` | 2（SoftwareApplication + global Organization/WebSite） |
| `/pricing/` | 3（Product+FAQ、Breadcrumb、global） |
| `/svg-to-jpg/` | 3（SoftwareApplication、Breadcrumb、global） |
| 四 BOFU 页 | 各 3 |

开标签内容为**真实 JSON-LD 全文**（`{"@context":"https://schema.org","@type":"SoftwareApplication",...}`），
非 RSC flight 引用（证据：`ssr-diagnosis-blocks.txt`，抽取首页两个块的首 120 字节）。

## 根因复现（OD-11 「0/0/1」从何而来）

```
curl -s -H 'Accept-Encoding: br' https://cleanpaths.io/ | grep -o '<script type="application/ld+json">' | wc -l
→ 0          # 服务器按 br 压缩返回字节流，grep 在压缩字节上当然零命中
curl -s --compressed -H 'Accept-Encoding: br' https://cleanpaths.io/ | grep -o ... | wc -l
→ 2          # 同一请求加 --compressed（libcurl 解压）即见真实计数
curl -s -A 'Googlebot' https://cleanpaths.io/ | grep -o ... | wc -l
→ 2          # UA 不影响
```

Cloudflare Pages 在客户端声明 `Accept-Encoding: br/gzip` 时返回压缩字节；
计量脚本若送 Accept-Encoding 却不解压（Node fetch 早期用法 / curl 漏 `--compressed`），
grep 结果即为 0。svg-to-jpg=1 的「仅 RSC flight 引用」同属该口径下的串扰读数。

## 「从未生效 vs 后续回归」判定

两者皆非。PageShell.tsx L41-43 的 SSR 注入自 12-01 SEO 批起一直生效：
12-01 核销记录「首页 ldjson=2 块 / pricing=3 块」与今实测真实开标签计数
**逐页一致**（2/3）——该批核销的实际计数是对的，SSR 从未断过。
OD-11 记档的「0/0/1」是本次侦察环节的压缩计量假象（与 12-01 核销无关，
12-01 口径缺陷记档本身也需修正：其 2/3 恰为真实值，非 flight 引用数）。

## 口径固化（防复踩）

生产 schema 计数一律：`curl -s <url>`（不送 Accept-Encoding）或 `curl -s --compressed`，
禁「送 br/gzip 但不解压」的中间形态。raw=可见块数，flight 引用另计。
