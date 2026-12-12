# 存量外链抽查 · 2026-12-12（工单 2026-12-12-A 线 0）

执行：wangduoyu · 数据源：boss 外链素材库1.xlsx（870 条，已发 346）+ DFS 账本缓存 + curl 实测

## 抽样口径

- 母体 = boss 库「已发」346 条（提交时间 26.11.1x~12.8x，全部博客 CMS 评论线；目录站已发 0 条）
- 分层抽 15 条 CMS（覆盖权重 0-42 均值 6.5、dofollow 91%、四段时间分布）+ 文章/目录线 4 条实核 + 2 条无法自查标注 = 20 条口径
- 对照基线：12-10 审计（118 链/25 域/有效票 1）+ 12-11 裁决（346 发→16 域 rank0）

## 第一层：存活 + 挂链（curl Chrome UA 实测，硬证据）

**挂链 OK 5（26.3% of 19 实核）**

| 来源 | 权重 | 属性 | 验证 |
|---|---|---|---|
| dev.to 文章1 | rank9 | dofollow | HTTP200 + href✓ + UTM✓（唯一有权重源） |
| sideprojectors.com/project/104494 | rank0 | - | HTTP200 + 25 处提及 + UTM✓ |
| babybumphotography.com | 0 | ? | HTTP200 + href✓ |
| cocoristorante.com | 0 | ? | HTTP200 + href✓ |
| ashiya-purin.com | 0 | ? | HTTP200 + href✓ |

**死亡/异常 4（21.1%）**：undoubtstudio.com（404）、loker.qzz.io 文章（404，发文页已消失）、smt-maskiner.com（456 反爬）、germanistika.com（000 连接失败）

**静态不可见 10（52.6%）**：houseonwilshire / 10000donors / westutter / dinoseries / westvirginiamarijuanacard / hq.vevo / bakerella / peace.mcu.ac.th / petc4.smilebasic —— 特征：9/10 为 Wix 博客（评论区 JS 动态加载），SSR HTML 全文零 cleanpaths 痕迹（含 JSON payload），且 DFS 账本零过账佐证。定性：评论被删 / 未过审 / 纯 JS 加载三者之一。**口径注记（12-12 QA 修正）：静态 curl 不可见 ≠ Google 不可见（Googlebot 渲染 JS），本批 10 条暂记零票，待 GSC 真源复核后再定终性，不据此永久判死。**

**无法自查 2**：saashub.com（CF 拦截，待人工）、viesearch.com（listing 无 URL，50+ 天审核中）

## 第二层：索引（本轮 DFS 数据整体作废）

按 gsc-coverage-noise-triage skill 12-12 仲裁纪律跑对照组校验，**对照组失败**：

| 查询 | 结果 | 判读 |
|---|---|---|
| site:cleanpaths.io/svg-to-dxf-converter/ | 1（垃圾结果：google webmasters 页） | 无效命中 |
| site:cleanpaths.io/png-to-dxf/ | 0 | **已知 12-01 收录老页 → 假阴性实锤** |
| site:cleanpaths.io/webp-to-svg/ | 0 | 同日早轮还有 hit，本轮归零 → 波动 |
| site:cleanpaths.io/（域根） | 0 | 异常 |
| site:dev.to/<author>/ | 0 | 已索引作者页 → 假阴性 |
| site:cleanpaths.io + site:cleanpaths.io/svg-converter/ 等 | 0 | 全部作废 |
| site:dev.to gang_wang clean vector（宽查询） | 10 | ✓ 有效（正例） |
| site:sideprojectors.com | 15500 | ✓ 有效（对照正常） |

判决：**本轮全部 site: 阴性作废，不得据此下「未收录/掉索引」结论**（skill 12-12 实证一致）。索引真源 = GSC（boss 12-12 报告，收录持续增长；另一会话 baseline review 处理中）。

唯一保持可信的索引判定：dev.to 文章1 已索引 ✓（DFS 宽查询 10 结果 + 12-10 审计 GSC 双证）。其余 4 条挂链页索引态标「待 GSC 复核」。

## 真实损耗率结论（第一层硬口径 + 抽样方法声明）

**抽样方法（12-12 QA 修正，如实申报）**：15 条 CMS = boss 库已发 346 条池内随机抽取（`random.sample`，无显式分层权重/时间段），4 条 = 文章/目录线已发实核（该线已发量小，接近全查），2 条无法自查。**非显式分层随机 + n=15 小样本 → 挂链率不外推到全量 346 条，降级为「评论线局部结论」。**

- 实核 19 条：挂链 26.3% / 死亡异常 21.1% / 静态不可见 52.6%（均含口径注记：不可见=暂记，待 GSC）
- **评论线单独算：挂链 3/15 = 20%（n=15，Wilson 95% CI ≈ 9%–46%，区间宽，仅作局部结论）**；文章/目录线挂链 2/4（50%，dev.to+sideprojectors 双双完好）
- 与 12-11 裁决互证方向一致（346 发→16 域 rank0 零票，域级全量口径）+ 本轮 URL 级抽查局部印证评论线损耗高；**停发裁决不依赖本轮小样本，依赖 12-11 DFS 全量账本**
- 有效票现实：挂链 5 条中仅 dev.to 权重 9 有票，其余 rank0。12-10 基线结论不变：唯一实证有效源 = 高权重内容平台

## IndexNow

12-09 已全 sitemap 48 URL 推送（status 200，证据 indexnow-push-2026-12-09.json），3 天内无需重复。

## 行动项

1. ~~抽查 20 条~~ ✓ 本文档
2. 台账 C 表补登 20 条（同日完成）
3. 未收录喂 IndexNow：12-09 已覆盖，不重复
4. 4 条挂链页索引态：等 boss GSC 真源复核（不烧 DFS）
5. loker.qzz.io 文章 404：属 GEO3 vault 侧资产（qzz.io 平台），确认是否重发或放弃——留 lengqidong 升级 patch 时一并处理
