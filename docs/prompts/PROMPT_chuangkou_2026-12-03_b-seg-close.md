# 派工单：B 段收尾批（sts-title 钩子 + jpeg/photo 深化）

发给：chuangkou
日期：2026-12-03
仓库：/home/ubuntu/projects/cleanpaths（生产真源，禁碰 /home/ubuntu/work/cleanpaths 陈旧副本与兄弟仓库）
部署：deploy.sh（token 源=api-token.pages 项目惯例，env -u 防旧 token）

## 背景与证据（督办 12-03 诊断，数据在案）

1. **screenshot-to-svg**：排名 4.53 / 36 展示 / 0 点击（GSC pages.csv 实数）。DFS SERP 实测（12-03）："screenshot to svg" top10 **全部为通用 image-to-SVG vectorizer**（idea.ai/Vecify/EZ Utils/Picsart…），无一做 UI 截图细分；竞品 title 全打 Free/Online/AI 钩子，我页 title 无 Free 字样（free 只在 desc）→ 推断 CTR 劣势主因=title 钩子缺失 + AI Overview 顶部挤压。
2. **jpeg-to-dxf（排名 30.6）/ photo-to-dxf（25.1）**：B 段一步之遥页，OD-13 已做四向内链但页面自身未深化（对照 svg-to-jpg OD-13 模板：Use cases grid-3 + FAQ 5→7 + audit pin +6 后排名与内链画像显著改善）。

## 必引 skill 清单（§0 对照表）

- frontend-site-automation（文案落站+部署+生产断言全流程）
- cleanpaths-truth-seal-protocol（冻结串双写链，unlock→precheck→seal→lock）
- zhongshu-stage-work-order-dispatch §0（本栏）
- pdf-tool-copywriting-package（若需文案模板参考）

## 任务 A：screenshot-to-svg title 修订（走 truth-seal 冻结串流程）

- 旧 title（生产实测）：`Screenshot to SVG Converter — Clean Vectors | CleanPaths`
- 新 title（冻结串）：`Screenshot to SVG Converter — Free, In-Browser | CleanPaths`
- desc 不动（现 desc 已含 "free, no upload, no account" 实测在场）
- 同步：audit.py 该页 title pin 旧值→新值（含旧值归零断言，OD-11 先例）；design-source 真源与 repo 镜像双写；llms.txt/ PT 区零触碰
- H1 不动；` | CleanPaths` 后缀保留（品牌后缀规范）

## 任务 B：jpeg-to-dxf 内容深化（OD-13 bseg3-deepen 同模板）

- Use cases grid-3（三卡：具体用例场景，冻结串从现有页面语境生成，禁编造数据/竞品事实）
- FAQ +2 条（5→7，FAQPage schema 自动跟随，与页面可见文案逐字一致）
- audit pin +6（同 OD-13 授权额度）
- 禁改：title/meta/路由/内链（L1-L4 已在位零动）

## 任务 C：photo-to-dxf 内容深化（同任务 B 模板）

- 同款 grid-3 + FAQ +2 + pin +6；禁改项同上
- 差异化语境：photo（照片）与 jpeg（格式）两页用例卡内容不得互相复制（jpg-to-dxf/jpeg-to-dxf 近重复红线，参照 OD-13 对 svg2jpg/Docs 邮件卡的差异化处理）

## PT 债登记（不阻塞本批）

- 三页（screenshot-to-svg/jpeg-to-dxf/photo-to-dxf）深化与 title 变更**不跟随 PT**（无对应 PT 页或 PT 页不动），随批在账本登记 PT 债状态即可；svg-to-jpg 既有 PT 债（OD-13 登记）继续挂，触发条件不变

## 验收（督办核销口径）

1. 任务 A：生产 raw HTML 新 title 逐字命中 + 旧 title 全站归零 + PT 零波及
2. 任务 B/C：两页 grid H2/h3×3 + FAQ 计数与 schema 逐字一致 + 既有 H2/FAQ 抽样幸存（正文零改动）
3. npm run gate 全绿（新 pin AUDIT PASS）；路由/sitemap 零变化；visual 基线若红按 [BLOCKED] 上报勿自行重锚（P1-5 先例：价格条外区域红=异常）
4. truth-seal receipt + 生产断言证据落 docs/evidence/b-seg-close-2026-12-04/
5. 回报格式 [WORKING/DONE/NEEDS_REVIEW/BLOCKED] + 线上实证

## 红线

- 禁触碰：/admin/feedback、pricing schema、BOFU 四页已冻结 title（OD-11 已核销）、PT 全部页面
- 文案红线：无来源数字零填入（OD-2 先例）；禁夸张/不实措辞（jfif 先例）
- GSC 导出目录 docs/gsc-baseline-2026-12-03/ untracked 禁碰禁 commit
