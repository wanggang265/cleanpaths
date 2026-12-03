# PROMPT_chuangkou_2026-12-03_BOFU-title-meta + OD-11 搭车批

仓库：`/home/ubuntu/projects/cleanpaths`（同仓单批，显式 pathspec commit）
目标文件：
- `design-source/pages/{cloudconvert,convertio,vectorizer-ai,vector-magic}-alternative/code.html`（repo 侧 + 外部真源镜像，见任务 A）
- `src/content/pages/*-alternative.ts`（**GENERATED 禁手改**，由 npm run extract 重生成）
- `src/lib/schema.ts`（任务 B）
- `public/apple-touch-icon.png` + `public/site.webmanifest`（任务 C，若 public/ 不存在则创建）

## 依据与状态
- boss 12-03 GO：扩页提案执行顺序 #1（docs/gsc-performance-analysis-2026-12-03.md，commit eb270af）= BOFU 四兄弟 title/meta 重写
- boss 12-03 同意搭车：OD-11 结构化数据补齐 + SSR 断点诊断（docs/open-items.md OD-11 节，commit b4b68d6）
- boss 12-01 OD-10 追记搭车：apple-touch-icon.png + site.webmanifest 补文件
- 前置校验：`git log --oneline main | grep b4b68d6` 在 main 历史即可（勿 pin HEAD==<sha>）；工作区开工前须 clean

## 必引 skill 清单（§0 对照表机械填空）
| 工单含有 | skill | 状态 |
|---|---|---|
| 文案批次（title/meta） | site-copywriting-student | chuangkou profile 已有 ✓ |
| 涉及 schema/结构化数据 | seo-claude-seo-schema | 已同步到 chuangkou skills/seo/ ✓ |
| 真源写操作 | cleanpaths-truth-seal-protocol | 已同步到 chuangkou skills/devops/ ✓ |
| 部署/CF | cloudflare-deployment-manifest | chuangkou profile 已有 ✓ |
| 新页面/内链/视觉 QA/上线复核 | 无命中 + 理由：本批零新页、零内链结构改动、零视觉元素变更（title/meta 为非渲染文案） |

## 任务 A：BOFU 四兄弟 title/meta 重写（冻结串，逐字执行）
只改两处字符串：`<title>` 与 meta description（code.html 载体）。H1/正文/H2/FAQ/footer 一律禁碰（audit.py L290/308/322/335 四行 H1 pin 必须原样幸存）。

冻结新串（2026-12-03 boss 裁决稿）：

1. cloudconvert-alternative
   - title: `Free CloudConvert Alternative — Cut-Ready DXF, No Upload`
   - description: `Switching from CloudConvert? CleanPaths turns images into cut-ready DXF in your browser — free tier, no upload, no account. R2000 + R12 DXF.`
2. convertio-alternative
   - title: `Free Convertio Alternative — Cut-Ready DXF, No Upload`
   - description: `Convertio converts 300+ formats on its servers. CleanPaths makes cut-ready DXF from your images right in the browser — free to start, nothing uploaded.`
3. vectorizer-ai-alternative
   - title: `Vectorizer.ai Alternative With Cut-Ready DXF Export — Free`
   - description: `Vectorizer.ai outputs vectors; CleanPaths outputs cut files: R2000 + R12 DXF, color-separated paths, bad-image cleanup. In-browser, free to start.`
4. vector-magic-alternative
   - title: `Vector Magic Alternative — Free DXF Exports, No Signup`
   - description: `Vector Magic needs desktop installs. CleanPaths runs in your browser and exports cut-ready DXF (R2000/R12) — free tier, no upload, no signup.`

写链（三方真源，缺一必吃 deploy gate 红）：
1. 改 repo `design-source/pages/<slug>/code.html` 的 `<title>` + meta description
2. 字节级镜像同步外部真源 `/home/ubuntu/demand-signals/2026-09-22-format-friction/design-handoff-v1/pages/<slug>/code.html`（OD-2 镜像先例）
3. `grep -rn '旧title串' design-source/build/*.py` ——若生成器内嵌旧串则同改（改前 grep 实证，不凭记忆）
4. `npm run extract` 重生成 src/content/pages/*.ts（diff 只允许 title/description 两行变化）
5. truth-seal 全流程（unlock → precheck → 写 → seal → lock，receipt 归档）
6. 实施时 grep 双 audit 文件复核 title/desc 无 pin（出单时点实measured：audit.py 四 hit 全为 H1、audit-copy.mjs 零命中）；若发现新 pin 命中旧串，先报再动

## 任务 B：OD-11 结构化数据补齐（spec 冻结于 open-items OD-11）
1. `src/lib/schema.ts` softwareApplication() offers（$0 免费层）追加：
   - `hasMerchantReturnPolicy: { '@type': 'MerchantReturnPolicy', applicableCountry: 'US', returnPolicyCategory: 'https://schema.org/MerchantReturnNotPermitted' }`
   - `shippingDetails: { '@type': 'OfferShippingDetails', shippingRate: { '@type': 'MonetaryAmount', value: '0', currency: 'USD' } }`
2. pricingProduct() offer() 付费 offers 追加（per-offer 不同政策）：
   - $59/$29/$29 三条：`returnPolicyCategory: 'https://schema.org/MerchantReturnFiniteReturnWindow'` + `merchantReturnDays: 30`（依据 /refund/ 30 天全退条款）
   - Monthly Pass $10：`MerchantReturnNotPermitted`（当月不可退条款）
   - 四条均加同上 shippingDetails（0 USD 数字交付）
3. **改写文件头 L6-7 注释**：2026-11 旧裁定「Offers carry NO hasMerchantReturnPolicy/shippingDetails」已被 boss 12-03 裁决推翻（OD-11），注释必须同步新裁定——防未来 agent 按旧注释纠正回去
4. SSR 断点诊断（boss 同意搭车）：实测 raw HTML 真实 `<script type="application/ld+json">` 开标签：首页=0、pricing=0、svg-to-jpg=1（仅 RSC flight 引用）。定位根因（「从未生效」vs「后续回归」都要查：12-01 SEO 批核销计数口径缺陷见 OD-11 记档）。**修复闸门**：根因若为局部缺失（个别页面/布局漏渲染）→ 本批直接修；若需动 PageShell/hydration 架构 → 本批只交诊断+修复提案，禁改壳
5. schema 验证：build 后四页 + pricing 渲染态 schema 逐字段自检（含 returnPolicyCategory 值与 /refund/ 条款对齐）

## 任务 C：静态资源补齐（OD-10 追记）
- `public/apple-touch-icon.png`：180×180，从既有品牌资产（logo.svg/samples）派生，非空 + PNG MIME
- `public/site.webmanifest`：name/icons/theme color 与现役 favicon 配置一致
- 不加 shell link 标签（浏览器对根路径自动请求，落文件即消 404；避免动壳）

## 部署与验收
- deploy：`deploy.sh`，token 绝对路径 `/home/ubuntu/.cloudflare/api-token.pages`（env -u 旧 token 防 9109 复踩）
- 生产断言（逐条留证 docs/evidence/bofu-od11-2026-12-03/）：
  1. 四页 curl `<title>` + meta description = 冻结串逐字（raw 计数用 `grep -o | wc -l` 口径）
  2. 四页 H1 原串在场（pin 幸存）；PT 页抽 1 页零波及
  3. pricing + 任一工具页渲染态 schema：新字段在场、值与 spec 一致；GSC 富结果消账留数据面观察（不属本批验收）
  4. SSR 断点：`/`、`/pricing/`、`/svg-to-jpg/` 三页 raw 开标签计数 before/after（若判定架构级只交诊断，before 记录必交）
  5. `/apple-touch-icon.png` 与 `/site.webmanifest` 200 + 正确 MIME
  6. `npm run gate` 全绿；commit 显式 pathspec；push ≠ 上线，上线以 deploy.sh deployment ID 为准

## 禁止节
- 禁碰：PT 全部页面、四页 H1/正文/FAQ、PageShell（除非任务 B.4 闸门判定局部且必要）、兄弟仓库
- 禁词：`subscription` 全局零命中（新串已避开）
- 禁止把 extract 产物手改；禁止只改仓库侧真源漏外部镜像；禁止 CTA/copy 惯性扩写
- 输出格式：`[WORKING]` 开工报 → `[DONE]`（附证据清单+deployment ID）或 `[BLOCKED]`（阻塞点+已试路径）
