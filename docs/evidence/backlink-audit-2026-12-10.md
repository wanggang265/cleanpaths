# 外链真实损耗率审计（工单 2026-12-10-C · P0①）

日期：2026-12-10 ｜ 执行：王多鱼 ｜ 方法：DataForSEO Backlinks API（全量 118 条）+ 抽样 20 条三层核验（curl 存活/挂链 + DFS site: 索引）

## 账本总貌（Google 实际认的外链）

- 外链 118 条 / 引用域 25 个 / dofollow 仅 11 条 (9%)
- 域名权重：最高 rank 9（dev.to），rank≥10 的域 **0 个**，其余 24/25 域 rank=0
- 有效票（权重>0 引用域）= **1 个（dev.to）**，占引用域总量 4%

## 抽样 20 条核验结果

- 存活且挂 cleanpaths 链接：13/20（65%）
- 页面活但无链接：3（yukmakan / mckinley.k12 / nymi）
- 死链/拒绝访问：4（403×3 / 429×1）
- 索引：已索引 4 / 未索引 14 / 未知 2（site: 全 URL 语法在 Google 侧有变体解析，低权重域此项参考意义有限）

## 分线路真实产出

| 线路 | 投入 | 账本可见产出 | 产出率 |
|---|---|---|---|
| 目录站提交（10-21~10-26） | 9 站 | sideprojectors（rank0）✓；SaaSHub 未入账本（listing 页 CF 拦截无法自查，待人工复核） | 1-2/9 ≈ 11-22% |
| GEO 文章（dev.to/Hashnode/qzz.io） | 4 篇 | dev.to rank9 dofollow 已索引 ✓（唯一有权重的引用域）；qzz.io rank0；Hashnode 12-09 刚发未入账本（正常延迟） | 1/4 有效 |
| 批量链（杂域 20+ 个） | 来源非 Ubuntu 侧记录（评论分页/无关博客/SEO farm 特征域） | 全部 rank0，dofollow 率低 | ≈0 有效票 |

## 结论

1. 全部历史外链投入换来的"有权重引用域"= **1 个**。25 个引用域里 24 个 rank0，Google 投票价值≈0。
2. 目录站线 50+ 天仍大面积"审核中"，未过审即零产出；过审的 2 家里 1 家（SaaSHub）是否真挂链待人工复核。
3. 杂域批量链线无有效票——与 competitor-backlink-recon skill 中"小站外链 profile 90% 垃圾"的结论一致，只是这次发生在我们自己身上。
4. 对 zhongshu KPI 的基线意义："每周新增引用域 ≥8"不能靠续投同类渠道；唯一实证有效的源是 dev.to（rank9）型高权重内容平台。A 级目录站清单（743→top10 尚未投）是本周最近的弹药。

## 事实源差异提示

zhongshu 工单口径"既有约 300 条"：Ubuntu 侧事实源（01-directory-submission-pack §D + published-anchors-tracker）仅记录 ~12 项提交/发布。约 300 条的出处疑在 Win 侧 D:\codex\promo-skill\engine\backlinks\（codex 批量提交记录），本机无法访问，建议 zhongshu 核对该口径来源。

## 附：抽样明细

详见执行记录 /tmp/cp-backlink-audit-2026-12-10.json（audit 字段：20 条含 http/has_link/status）+ /tmp/cp-backlink-audit-idx.json（索引核验）。
