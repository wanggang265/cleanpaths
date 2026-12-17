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
