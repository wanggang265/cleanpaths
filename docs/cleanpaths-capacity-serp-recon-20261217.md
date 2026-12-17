---
title: "cleanpaths 容量核算 × SERP 竞争池 × 竞品 RD 成色 复测报告"
日期: 2026-12-17
执行: 王多鱼
数据源: DataForSEO API（Google Ads search_volume + SERP organic live advanced depth=100 + Backlinks summary/referring_domains 全量）
用途: 回应外部审计的三个可证伪检查，修正 6 周计划的容量与竞争假设
关联: "[[cleanpaths-backlink-brief-20261217]]" · "[[cleanpaths-backlink-plan-20261211]]"
---

# 复测报告：容量、竞争池、竞品成色（2026-12-17）

> 背景：外部审计指出 brief v1 三处"诊断过度"（排名归因跳步 / 测量 depth 无存证 / PBN 归因未验证）。本报告用一轮 DFS API 实测把三个问题全部做实，结果**推翻了双方（v1 brief 和外部审计）各一半的假设**。

---

## 一、词系真实容量（Google Ads 口径，US/en，12-17 实测）

| 关键词 | 月搜量 | 竞争度 | CPC |
|---|---|---|---|
| png to dxf | **1,900** | LOW | $5.15 |
| svg to dxf | **1,900** | LOW | $2.54 |
| jpg to dxf | 1,000 | LOW | $2.37 |
| jpeg to dxf | 1,000 | LOW | $2.37 |
| dxf converter | 720 | LOW | $3.86 |
| png to dxf converter | 590 | LOW | $2.76 |
| svg to dxf converter | 590 | LOW | $2.21 |
| image to dxf | 480 | LOW | $5.18 |
| dxf file converter | 210 | LOW | $3.95 |
| photo to dxf | 170 | MEDIUM | $3.92 |
| cricut dxf | 10 | LOW | — |
| png to dxf for laser cutting / dxf wrong size / dxf too many nodes | 无足够数据（<10） | — | — |

**词系合计 ≈ 8,560 次/月（仅美国）**。

- 外部审计"头词几百到千级"**低估 2-4 倍**（png to dxf 实测 1900）；"第一名 450 访问/月"口径同样偏低。
- CPC $2.2-5.2 是商业价值的市价证明（广告主愿意为一次点击付 $5）。
- 容量结论（保守口径）：词系全胜 ≈ 2,500-3,400 访问/月（30-40% 份额），$59 客单按工具站 1-3% 免费→付费转化 ≈ **月收入 $1.5k-6k 量级**——比审计的"几百美元"高一个台阶，但仍非大生意。**6 周投入（≈人力成本）的判决线依然成立，且现在有真数字可算。**
- AI Overview 在四个头词全部占位 → 头词自然 CTR 被系统性稀释，判决预期需再打折。

---

## 二、SERP 复测（口径存证：depth=100 显式，location 2840，en）

| 关键词 | Google 结果池 | organic 返回 | cleanpaths | svgcreator | svgmaker |
|---|---|---|---|---|---|
| png to dxf | 112（波动 66-112） | 27-32 | **不在** | **#2**（波动 #2-13） | 不在 |
| dxf converter | 80 | 29 | **不在** | 不在 | 不在 |
| svg to dxf | 77 | 29 | **不在** | 不在 | 不在 |
| image to dxf | 53 | 28 | **不在** | 不在 | 不在 |

**三个硬结论**：
1. **不是"进不了前 50"——是整个 SERP 池子里根本没有我们**。池子才 53-119 条，完整扫描无命中。结合收录面（切割核心页已收录），这是 Google 对本域名在 DXF 主题上**信任分配≈0** 的签名。
2. **svgmaker 四词全无**——它不是 DXF 词系的 SERP 对手（它是 AI SVG 生成器，主战场在 SVG 词系）。v1 brief 把它列为 DXF 竞品是错位。
3. **svgcreator 用极薄的档案占住 png to dxf #2**（见下节 RD 过滤）——证明这个池子**不需要大权重**就能进前 3。

**top10 域名构成（png to dxf）**：convertio.co #1 · svgcreator #2 · reaconverter #3 · vectorizer.ai #4 · **meshy.ai #6** · imagetostl #7 · coolutils #10（SERP 有波动，其余采样位：facebook 帖、8 年老 YouTube、俄语镜像页）。dxf converter 的 #1 是一个 **streamlit 小工具站**；image to dxf #1 是 vectosolve 小站。
→ **头词池是弱竞争池**：小站、单页应用、社交帖大量占位。"利基被灰帽定价"（审计原话）**不成立**——真正被 PBN 撑起来的 svgcreator 也只是薄档案+自建壳站。

**AI Overview**：四词全部出现（占位实锤）。png to dxf 的 AI 概览含引用链接，站内语料修正后是可竞争对象（AI 可见度线继续）。

---

## 三、竞品 RD 成色（referring_domains 全量过滤，12-17）

| 指标 | svgcreator.com | svgmaker.io |
|---|---|---|
| RD 总数 | 302 | 1,187 |
| 农场 TLD 占比（.site/.shop/.click/.online…） | 14.6% | 16.7% |
| 赌博词域占比 | 3.3% | 1.1% |
| **同模式 web.app 壳站（自建 PBN 实锤）** | **4 个**（arit-svgcut / cuviw-svgcut / tah-svgcut / fonts-ufc） | 0 |
| legit 域占比 | 82.8% | 82.7% |
| **legit 且 rank>0 的域** | **11 个（3.6%）** | **155 个（13.1%）** |
| legit 且 rank>30 | 6 | 107 |
| legit 高权重代表 | riovistatech.blogspot(84)、probedex.ai(79)、vietnamta.vn(60) | **toolify.ai(216)、showmebest.ai(305)**、amigowebservices(239) |

**裁决**：
- 外部审计"两竞品共用同一批农场"**只在 svgcreator 部分成立**（14.6% 农场 TLD + 4 个同模式自建壳站）；**svgmaker 的 RD 基本干净**（农场 16.7% 但 rank>0 的 155 个 legit 域是真投票，含 toolify.ai 等 AI 导航站）。
- **svgcreator 的真面目**：RD 318 里真实有效投票只有 ~11 个域 + 自建 web.app 壳站群——它用薄档案占住了 #2。**这反证：10-20 个真实有效域 + 对的正确页面，就够在这个池子争前 10。**
- **svgmaker 的真面目**：155 个有效域几乎全部来自 **AI 工具导航/评测生态**（toolify.ai、showmebest.ai……）。它的起家路径 = AI 工具目录生态。

---

## 四、对 6 周计划的三处修正（战略级）

1. **"AI 工具目录线：不做"需要重新裁决**。v0.2.1 判它不做的依据是"价值低"，但 svgmaker 的 155 个有效域实证了这条路的成色（AI 导航站是它权重的主力来源）。修正：**alternatives 聚合类（AlternativeTo / SaaSHub / Toolify / There's An AI For This）回归 W2-W3 清单**，仍按三条款（登录墙/互链/nofollow）逐站验，但优先级提到通用目录之前。
2. **外链目标口径修正**：不需要对标 svgmaker 的 155 域（那是多年积累），**W1-W3 的现实锚点是 svgcreator 的 ~11 个有效域**。过程观察指标"GSC 链接网站新增域"的合格线从"周增 ≥1.5"改为"**8 周内累计 ≥10 个真实引用域**"（对齐 svgcreator 的全部门槛）。
3. **判决预期修正**：容量实数（词系 8.5k/月美国）+ AI Overview 点击稀释 + 弱竞争池三件事合并 → 结果判决（3 月中）合理预期是 **DXF 词系进入结果池（前 32）而非前 10**；前 10 需要 10-20 个有效域落地后才可议。

## 五、执行待办（本轮复测产出）

- [ ] PT 同义页收口裁决（6 条并存，建议 EN 同构 301，等 boss GO）
- [ ] sitemap 稀释页处置（18 条通用格式页：noindex / 收口 / 保留，需专项裁决，牵动 hreflang 对位）
- [x] ~~GSC Query 导出~~（12-17 boss 已导出，归因终答见 §六）
- [x] ~~alternatives 聚合清单回填 W2-W3~~（已采纳进 brief v3，三条款预验后提交）
- [ ] 五快赢页独特性增强（jpg-to-dxf / svg-to-dxf-converter / photo-to-dxf / jpeg-to-dxf / for-laser-cutting，见 §六）

## 六、GSC 导出归因终答（12-17 boss 导出，窗口 10-14→12-15，Q0 销账）

> 口径：3 个月全站展示 2,513 / 点击 21（点击级结论受小样本限制）；排名=平均位置；无 query→page 映射。基线已归档 `11-ops/gsc-baseline-2026-12-17/`，对照日 +4 周。

**决定性事实：同一域名、同一 DXF 词系，页面排名从 1.6 分布到 75.3**——域名没有被整体压权。

| 页面 | GSC 平均排名 | 3 个月展示 |
|---|---|---|
| /pt/svg-para-dxf/ | **1.6（第 1 位）** | 7 |
| /jpg-to-dxf/ | **7.4** | 9 |
| /screenshot-to-svg/ | 4.7 | 37 |
| /for/embroidery/ | 7.9 | 17 |
| /pt/imagem-para-dxf/ | 9.1 | 12 |
| /vectorizer-ai-alternative/ | 11.1 | 17 |
| /vector-magic-alternative/ | 14.6 | 11 |
| /convertio-alternative/ | 15.7 | 27 |
| /svg-to-dxf-converter/ | 16.0 | 20 |
| /photo-to-dxf/ | 24.2 | 17 |
| /jpeg-to-dxf/ | 30.6 | 12 |
| /png-to-dxf-for-laser-cutting/ | 32.9 | **127** |
| /image-to-dxf/ | 55.6 | 44 |
| /png-to-dxf/（主 landing） | **75.3** | **394** |

**Q0 归因终答（权重占比排序改写）**：
1. **页面级竞争力 = 主因（内部可控）**：弱竞争词已进第 1-3 页（jpg-to-dxf 7.4 / svg-to-dxf-converter 16 / photo-to-dxf 24 / jpeg-to-dxf 30.6 / laser-cutting 场景页 32.9），最强头词 png-to-dxf 卡 75。竞争强度分层清晰 = 不是信任墙，是每页各自的独特性/意图匹配差异。
2. **域名权重层 = 次因**（外链线继续，帮 7-35 区间页破前 10）。
3. **站龄滞后 = 基本排除**（10 月中上线，3 个月内 6+ 页已进前 35、PT 页进第 1 位）。
4. v1/v2/recon 报告前节的"信任分配≈0"结论**被本数据证伪并更正**：DFS depth=100 只能看 rank≤32，而 GSC 证明我们在多个词的 1-35 区间——**当时四词复测看不到我们，是因为被测四词恰好是竞争最强的头词**，不是全站缺席。

**展示趋势**：周展示 95（10 月中）→ 535（11 月底峰值）→ 338-403（12 月），整体 3-4 倍增长后平台期。全站 21 点击集中在 pt/jfif-para-jpg（6）+ 零星。

**PT 捎带政策 ex-post 再验证（不重开裁决）**：/pt/svg-para-dxf/ 第 1 位、/pt/jfif-para-jpg/ 排名 49 但 CTR 3.97%（EN 同位页 0.75%）、/pt/jfif-para-png/ 32.5 名——**葡语区弱竞争假设连续第三次被数据确认**。
**PT 词系容量反证（12-17 补测，巴西/Google Ads 口径）**：svg/png/jpg/jpeg/imagem/foto para dxf + converter 变体共 10 词，**搜量全部低于 Google Ads 可报告门槛（items 空）**——第 1 位 × 零搜索量 = 零点击。pt/svg-para-dxf 的"第 1 位"是弱竞争证据，不是流量资产；PT 收口时保留/收掉均无流量损失，裁决只需看策略价值。

**对 6 周计划的最终修正（快赢锚定）**：
- **外链 outreach 落地页从"全指向 /png-to-dxf/"改为分散锚定 7-35 区间五页**（jpg-to-dxf / svg-to-dxf-converter / photo-to-dxf / jpeg-to-dxf / for-laser-cutting）——帮准前 10 页先破 10，头词由内链+页面翻新跟涨。jpg-to-dxf（搜量 1000/月、现排 7.4）是第一个破前 5 候选。
- 页面翻新优先级：五快赢页的独特性增强（真实案例/场景数据/工具差异段）排在头词 landing 翻新之前。
- 判决预期再修正：3 月中"进前 32"对头词仍成立，但**五快赢页的前 10 突破应作为 W4-W6 的领先指标单独跟踪**。
- [ ] PT 同义页收口裁决（6 条并存，建议 EN 同构 301，等 boss GO）
- [ ] sitemap 稀释页处置（18 条通用格式页：noindex / 收口 / 保留，需专项裁决，牵动 hreflang 对位）
- [ ] AI 概览语料盯盘（四词 AI Overview 引用域提取脚本可复用 cp-final-recon.py）

## 成本记录

本轮 DFS API 消耗：search_volume 1 次 + SERP 6 次（debug×2 + 复测×4）+ backlinks summary 2 次 + referring_domains 全量约 34 页。教训存证：referring_domains 端点不接受 limit 参数（40501），分页用 offset。

## 七、教练审计交叉验证（12-17 深夜，逐条实证后的裁决）

> 背景：boss 转发教练对本总结的逐条审计，要求辩证裁决。按 external-audit-report-triage 流程：不整收不整驳，全部实测仲裁。

### 7.1 教练命中（实证成立，我方修正）

**① 平均位置陷阱——全部命中，比教练说的更极端**（页面均值 vs 已知 query 加权均值交叉验证）：

| 页面 | GSC 页面均值 | 已知 query 加权均值 | 缺口 | 判定 |
|---|---|---|---|---|
| /jpg-to-dxf/ | **7.4** | **77.9** | 70 位 | **幻象**：主词 jpg to dxf 真实排名 76.4；"第 1 页边缘"叙事撤回 |
| /svg-to-dxf-converter/ | 16.0 | 78.3 | 62 位 | 存疑 |
| /image-to-dxf/ | 55.6 | 90.2 | 35 位 | 存疑 |
| /jpeg-to-dxf/ | 30.6 | 52.8 | 22 位 | 存疑 |
| /png-to-dxf/ | 75.3 | 70.7 | 5 位 | **真实**（头词差排名无幻象） |
| /png-to-dxf-for-laser-cutting/ | 32.9 | （query 无 Ads 数据） | — | **127 展示大样本，唯一量级扎实的自有排名资产** |

机制：GSC 导出 27% 展示来自匿名 query；小样本页（9-20 展示）的均值可被极低量高排名匿名词（品牌组合词类）完全拉低。**W4 领先指标必须用 query 级明细重锚**（需 boss 页面级导出复核 jpg/svg-converter/jpeg/image 四页）。

**② 门槛"11 个有效域"——教练怀疑成立，且对照组拉完后结论反转得更彻底**：

| png to dxf 前排 | DFS rank | RD |
|---|---|---|
| svgcreator #2 | 173 | 302（有效域 ~11） |
| reaconverter #3 | 505 | 1,871 |
| vectorizer.ai #4 | 494 | 3,673 |
| imagetostl #7 | 285 | 2,268 |
| filestar（svg to dxf #5） | 292 | 1,086 |

svgcreator 是前排**异常值**（薄档案挤进重装阵列）——把孤例当门槛是教练警告的错误，成立。但真正结论是**分层门槛**：头词前排=重装站阵列（正统门槛 ~1000-3700 RD）；长尾/场景变体前排=小站可进（dxf converter #1 是 streamlit 单页应用、image to dxf #1 vectosolve 小站）。**策略含义不变：打长尾变体+场景页，绕开头词重装区；但外链目标回到工作量口径（8 周 ≥10 真实引用域），不再承诺"11 域=门票"。**

**③ 21 点击不可称"平台期"、季节性保留**——采纳。周波动 535→400 在 n=21 下是噪声；11-12 月 Etsy 旺季未排除。

**④ 归因降级为 H1 + 证伪条件**——采纳：
- H1（当前主假设）：页面级竞争力+词级竞争度分层是主因，权重层次因
- 证伪条件：对 2 个经 query 级验证的快赢页 + 1 个头词页做翻新，4-6 周内若快赢页进 top10 而头词仍 >70 → H1 成立；若都不动 → H1 否，回外链/权重假设
- "站龄=排除"改写为"站龄不是唯一障碍（强形式已证伪），残余影响待检验"
- 自省：v3"页面级是主因"与"svgcreator 靠 11 域占 #2"存在内在张力——对照组数据（重装站阵列）支持"头词排名仍主要由域权重驱动、长尾由页面驱动"的分层叙事，比单一主因更准确

**⑤ noindex 优先于 301 + hreflang 纪律**——采纳：不相关页 301 到主 landing=soft-404 信号；noindex,follow+移出 sitemap+移出 hreflang 对（Google 要求 hreflang 双方 200 可索引）。通用页逐页三分按数据执行（svg-to-jpg 276 展示/jfif-to-jpg 665 展示——"稀释页"里有真资产，一刀切 noindex 会误伤；pt/webp-para-svg 排名 2.9 同理）。

**⑥ 容量口径改写**——采纳：8,560 定性为"query 家族求和上限（Ads 口径）"，家族变体间存在用户重复搜索；AIO 占位折减显式化，三档：悲观 400-800 / 中性 1200-1800 / 乐观 2500-3400 访问/月；**判决门槛用悲观档**（400-800 × 1-3% × $59 ≈ $236-944/月，对照业务目标决定 3 月中继续/收缩）。

**⑦ 翻新表规格**——采纳：逐页补"top10 对手 → 对手有我没有（词数/FAQ/schema/内链/案例/更新日期）→ 具体改 3 项 → 日期"，否则"页面级竞争力=主因"落不了地。

### 7.2 教练失准（数据反驳）

**① flatcad/meshshift 对照组**：两域名虽存在（HTTP 200），但**六次 SERP 实测（4 词×depth=100）零命中**——它们不在我们的竞争池。真对照组用实测邻居（§7.1②表）。此建议不符合"锚=同池对手"原则，疑似记忆混入。

**② 一致性检验算错口径**："535 展示/周 ≈ 2300/月 ÷ 8560 = 27% 份额自洽"——535 是**全站**周展示（jfif 系占大头：jfif-to-jpg 665+jfif-to-png 267+gif-to-jpg 163…），DXF 词系 3 个月仅 ~530 展示 ≈ 177/月 → **DXF 份额 ~2%**。用全站展示对词系容量做自洽检验是口径错位；正确读法是 DXF 词系展示率极低（排名压制），与"容量真实但未捕获"并存。

**③ PT 收口方案自相矛盾**：原则说"不要 301 榜首页"，方案却把 pt/foto-para-dxf（排名 2.7）和 pt/imagem-para-dxf（9.1）301 掉——这两个同样是榜首页。且"imagem/foto→png"与 EN 侧结构冲突（EN 有独立 image-to-dxf/photo-to-dxf 页）。修正方案见 §7.4。

**④ "8,560 高估"定性过重**：家族求和是行业惯例口径，1900 档位精度 ±10%，非"被抬到顶"；真正缺陷是命名（"容量"→"求和上限"）与 AIO 折减未显式化——已按 §7.1⑥ 修正，但数字本身合法。

### 7.3 壳站取证升级（教练给标准，取证结果反超其怀疑）

按教练标准（模板相同/互相链/同 GA/同注册，两项即立）逐项取证：
- **模板指纹**：arit-svgcut 与 cuviw-svgcut **title 逐字相同**、CSS 类名结构逐项一致（g-adalah×4/g-airplane×2/g-animation×31…）；tah-svgcut 同族变体；fonts-ufc 同框架异主题（站群其他成员）
- **互链**：arit 与 cuviw 的 HTML 各含 **2 处 svgcreator 链接**
- 两项达标 → **arit/cuviw = 自建站群实锤**（比教练要求的"疑似"更强）；tah 疑似（同模板，互链 0 在首页）、fonts-ufc 疑似（同框架异主题）
- svgcreator 主站带 AdSense（ca-pub-6793884604597091）

### 7.4 修正后的 PT 收口方案（意图三分 + 数据保全）

| 页 | GSC 排名 | 处置 |
|---|---|---|
| pt/svg-para-dxf | 1.6 | **保留不动**（榜首） |
| pt/foto-para-dxf | 2.7 | **保留**（榜首，教练方案错杀） |
| pt/imagem-para-dxf | 9.1 | **保留**（前页，教练方案错杀） |
| pt/jpg-para-dxf | 22.2 | 保留观察（前 3 页） |
| pt/png-para-dxf | 56.4 | 候选收口：301 → pt/jpg-para-dxf（同为"位图转 dxf"意图） |
| pt/jpeg-para-dxf | 37.7 | 保留观察一轮（37 名边缘，与 jpg 同意图可二选一收口，3 月判决后定） |

原则改写：**按查询意图收口、按 GSC 排名保全**——榜首页一律不动，收口只动 40 名后无展示冗余。PT 收口优先级整体下调（各页展示量 7-12，收益有限，不占用 W2 主线）。

### 7.5 修订后 GSC 快赢页重排（替换 12-17 早版快赢表）

1. **png-to-dxf-for-laser-cutting**（127 展示/32.9）——唯一大样本自有资产，翻新第一优先
2. **png-to-dxf**（394 展示/75.3 真实）——外链主战场（头词，页面翻新+外链双管）
3. svg-to-jpg / jfif 系（276-665 展示）——"稀释页"中的真资产，翻新队列而非 noindex
4. jpg-to-dxf / svg-to-dxf-converter / jpeg / image——**排名数据待 query 级复核，翻新顺位冻结**（复核后按真排名重排）
5. PT 登顶组（svg 1.6/foto 2.7/webp-para-svg 2.9/imagem 9.1）——方向信号保留，不单独投入

### 7.6 Query 级复核（12-17 深夜第二轮导出，逐页裁决）

**第一页 `/png-to-dxf-for-laser-cutting/`（boss 导出，已裁决）**：

| query | 展示 | 排名 |
|---|---|---|
| convert png to dxf | 39 | 37.2 |
| **png to dxf（主词）** | 39 | **42.4** |
| png to dxf converter | 5 | 57.6 |
| dxf cleaner | 2 | 75.5 |
| png into dxf / png dxf | 2 | 22-25 |
| 匿名/未报（差额） | 40 | ≈14.6（倒推） |

裁决：
1. **页面均值 32.9 大体可信**（大样本+已知 41.3 与匿名 ~15 混合自洽），无幻象
2. **页面分工实锤**：主词 png to dxf 经场景页承接时排名 **42.4**，经主 landing 承接时 **69.25**——同一域名内场景页比通用模板页好 **27 位**，Google 展示偏好可直接测量。这是 H1（页面级差异化驱动）目前最强的单条证据
3. **H1 证伪实验首选锚定此页**：翻新（场景数据/真实案例/工具差异段）+ 3-6 周，观察 png to dxf 在本页排名 42 → 前 20 → 前 10 的位移
4. 40 次匿名展示倒推排名 ~15——存在一批未报告的场景长尾词已进前 20，翻新后可能先从这批词收获点击

**第二页 `/jpg-to-dxf/`（boss 导出，已裁决）**：
- 页面表：9 展示 / 均值 7.44；query 级：已知仅 1 条（jpg to dxf，1 展示，**排名 46**）；匿名 8 次，**倒推排名 ≈2.6**——数学完全自洽（1×46+8×2.6 ≈ 9×7.44）
- 裁决：
  1. **"第 1 页边缘/破前 5 首候选"叙事正式死亡**：7.44 由 8 次排名 ~2.6 的匿名 query 主导（极低量长尾/品牌组合词，月展示 2-3 次=零流量价值，与 pt/svg-para-dxf 同类）
  2. 主词 jpg to dxf 在本页真实承接排名 **46**（上一轮"76.4"是 query 全站均值——它的 8 次展示分散在多个 URL，7 次落在更差页面拉高均值）
  3. **新发现——主词承接被 Google 分散**：同一 query 的展示散布多 URL（本页 1 次@46 + 其他页 7 次@~80）= Google 尚未决定谁承接此词，内聚信号不清晰的典型表现
  4. 行动项：jpg-to-dxf 页主词承接收拢——内链锚文本统一指向本页、站内其他页不再用"jpg to dxf"作锚文字外链到别处；46→前 20 的路径与 laser-cutting 页同策略（翻新+内链收拢）
  5. 快赢表顺位：**从"破前 5 首候选"降级为"待翻新验证组"**——真实承接 46 名，量级 1000/月的词，翻新收益仍高，但门槛叙事修正

**待导（三页，同操作）**：`/svg-to-dxf-converter/`、`/jpeg-to-dxf/`、`/image-to-dxf/`。

**第三页 `/svg-to-dxf-converter/`（boss 导出，已裁决）**：
- 页面表：20 展示 / 1 点击（CTR 5%）/ 均值 16.0；query 级已知仅 2 条：dxf r12（1@43，DXF R12 文件版本词，激光场景高频）、"glowforge"（1@65，带引号=精确短语匹配）；匿名 18 次，倒推排名 ≈11.8
- 裁决：
  1. **16.0 真实非幻象**——18/20 展示来自平均排名 ~11.8（第 2 页中部）的匿名长尾群，**全站最强长尾面**
  2. 已知 query 佐证内容匹配方向正确（R12 版本词 + Glowforge 机型词都是激光切割场景词）
  3. **主词 svg to dxf 承接未证实**——若主词在本页有多次展示应出现在已知表；未出现说明主词展示极低或被归入匿名，无法确认主词排名。真实点击大概率来自匿名长尾（CTR 5% 有 1 次点击，是四页中唯一有点击的待裁决页）
  4. 顺位：维持"待翻新验证"，标注升级——**长尾面已进前 20 区**，翻新收益路径 = 长尾点击先收获；行动项与 jpg-to-dxf 同：主词锚文本收拢（"svg to dxf" 统一链到本页）

**剩两页待导**：`/jpeg-to-dxf/`、`/image-to-dxf/`。

**第四页 `/jpeg-to-dxf/`（boss 导出，已裁决）**：
- 页面表：12 展示 / 0 点击 / 均值 30.58；query 级已知：jpeg to dxf（**7 展示，排名 43.29**）、jpeg to dxf converter（1@60）；匿名 4 次，倒推排名 ≈1.0
- 裁决：
  1. **主词承接干净**——jpeg to dxf 的 7 次展示集中在本页（与 jpg to dxf 的多 URL 分散相反），Google 已决定由本页承接
  2. 均值 30.58 含幻象成分：4 次第 1 位匿名拉低了均值（数学自洽：(8×45.4+4×1)/12=30.6 ✓）；剔除后真实加权 ~45.4
  3. 匿名第 1 位词 = 品牌组合词/site:类，零流量价值（pt/svg-para-dxf 同类）
  4. 顺位：待翻新验证组**低优先**——主词量小（周期 7 展示），承接虽干净但盘子小；若翻新 jpg/svg 页时顺带即可
  5. 模式确认：承接干净但排名 43 = 内容弱而非信号弱，翻新动作对这类页最直接有效

**第五页 `/image-to-dxf/`（boss 导出；**2026-12-17 深夜经教练审稿修正，原判多项降级/作废**）**：
- 数据不变：页面表 44 展示 / 0 点击 / 均值 55.61；已知 8 条共 24 展示（image to dxf 6@86、jpg to dxf 6@89.67、convert logo to dxf 6@94、jpeg to dxf 2@86、dxf cleaner 1@70、image to dxf converter 1@73、jpg to dxf converter 1@90、img to dxf 1@91）；匿名 20 次@≈16.6
- **生产现状修正（12-17 curl 实测）**：`/image-to-dxf/` 已 **301 → /jpg-to-dxf/**（photo/jpeg 同向 301，svg → svg-to-dxf-converter，logo-to-dxf 404）——本页已是历史快照，GSC 有 2-3 天延迟，此矩阵描述的是 301 收口前结构
- 裁决（审稿后口径）：
  1. ~~稀释实锤~~ → **H2（页间归属混乱）**：方向一致（Google 倾向把 jpg to dxf 展示给 image-to-dxf 旧页而非 jpg-to-dxf 页，6:1），但 **n=8 属噪声级**；且 46/89 量级不存在 cannibalization（经典定义=两页同进前 10 互抢点击位）。待 301 生效后 2-4 周复核
  2. "定位模糊是根因" → 降级为**假设**，非定论
  3. ~~上位总入口+内链枢纽重构~~ → **作废**：与 12-17 收口 301 冲突，且是同义页问题的复发
  4. 均值两极分化观察保留：已知 query 全在深水区（88.1），匿名 20 次在前 20 区（16.6）

**=== 页面矩阵总表（教练审稿修正版：现行 slug + 301 状态 + imp 列 + 截面标注） ===**

| 现行 URL | 12-17 生产 | 证据（imp@pos，截面） | 解读 | 动作 |
|---|---|---|---|---|
| /png-to-dxf-for-laser-cutting/ | 200 | png to dxf **39 imp@42.4**（页内 query×page）；匿名 40 imp@≈14.6（倒推） | 场景页比主 landing 承接好 27 位（42.4 vs 69.25），H1 最强单证 | **翻新首选**，先存 baseline |
| /png-to-dxf/ | 200 | png to dxf @69.25（页内 query×page） | 通用模板页弱承接 | 主词锚让位场景页 |
| /jpg-to-dxf/ | 200；**301 落点**（image/photo/jpeg→本页） | jpg to dxf 1 imp@46（页内）；匿名 8 imp@≈2.6（倒推，零量值） | 301 后将承接 image/photo/jpeg 展示 | **观察窗主体** |
| /svg-to-dxf-converter/ | 200（旧 slug /svg-to-dxf/ 已 301→本页） | 匿名 18 imp@≈11.8（倒推）；主词 svg to dxf 未见于已知表 | 长尾前 20 区、主词承接未证实 | 锚文本收拢，内链**禁指旧 slug** |
| /jpeg-to-dxf/ | **301→/jpg-to-dxf/** | jpeg to dxf 7 imp@43.29（旧页历史） | 历史快照 | 无独立动作 |
| /image-to-dxf/ | **301→/jpg-to-dxf/** | image 6@86、jpg 6@89.67、logo 6@94 等（旧页历史） | 历史快照；H2 假设载体 | 观察窗复核 |
| /logo-to-dxf/ | **404** | convert logo to dxf 6 imp@94（落在 image-to-dxf 旧页） | logo 词有展示无落地页 | **不加新页**；借 /png-to-dxf/（正文 logo 段）+/jpg-to-dxf/ 标题/FAQ 承接 |

> 截面说明（防混读）：42.4/46/43.29 均为**页内 query×page 位置**；75.3/69.25 类数字为 query 全站均值截面；≈11.8/≈14.6/≈2.6 为匿名倒推均值——三类不可放同一列当"真实排名"比较。

**跨页行动清单（教练逐条判定版）**：
1. ✅ **锚文本收拢**（当晚可做的内链活）："jpg to dxf"→/jpg-to-dxf/；"svg to dxf"→/svg-to-dxf-converter/（禁指已 301 的旧 slug）；"jpeg/image/photo to dxf"→/jpg-to-dxf/（301 承接页，不再造同义页）；logo 词不加新页，借 png/jpg 页现有正文与 FAQ 承接
2. ❌ ~~image-to-dxf 上位入口重构~~ **作废**（与 12-17 收口冲突；等观察窗数据回来再议）
3. ✅ **png-to-dxf 翻新先动**，前置闸：先固定 baseline（该页 query 级 imp/pos/CTR 存档），翻新后 4-6 周读取；H1 证伪实验锚点不变
4. 🆕 **GSC API 每周基线**：date/query/page/clicks/impressions/ctr/position 全字段存档，替代"逐页手动导出拼矩阵"
5. 🆕 **观察窗条目**（已同步 stage-summary）：12-19 起查 image/photo/jpeg→jpg-to-dxf 展示承接，预期 2-4 周；承接成立→H2 假设成立销案；不成立→重审锚文本与翻新方向

**元洞察（审稿修正）**：GSC UI **能**逐页看 query 明细（Performance→Pages→点页→Queries），拿不到的是**一次导出的全站 query×page 交叉矩阵**+隐私阈值以下 query——逐页手动导出是权宜，正解是 GSC API 固定基线全字段存档。"query 级明细是唯一真相"保留，但方法论表述改可复用版。
