# cleanpaths.io 站外语料分发方案 v1（GEO-3 草案，doc-only）

> **修订注记 2026-12-06（boss 分工裁定，效力高于本文原执行人列）**：
> ① 筛帖/内容生成/质量审核 = 冷启动（出卡+审核）× Codex（正文生成+humanizer）线；
> ② Reddit 账号注册与一切发布动作 = boss 唯一操作人，新号走 ban-triage 检查单
>   （自注册 Gmail / 新静态住宅 IP / 云手机 / 第一周不在目标版发言）；
> ③ duoshou 收窄为纯数据复盘（tracking / GA4 / AI probe / 周报直发 boss）；
> ④ 督办（王多鱼）职责 = 本计划文档维护 + W4 复盘（§7.3），单帖发布前 gate 已撤销，
>   冷启动审核结论直发 boss；
> ⑤ §3 选题范围 boss 裁定 C 口径：仅执行 DXF 域 T1-T6，PDF 域 T7-T10 留档待 W2 复盘；
> ⑥ 原 §6 W1-W4 排期作废：养号期 2 周（W1 无关版评论 → W2 进目标版 → W3 起正式
>   回答），首发单条 T2 试跑全链路后再排周 2-3 条节奏；
> ⑦ a1 每日抓取池（scrape.js）对 GEO-3 复用为粮食线，B 线 archive 复扫仅作选题补充；
> ⑧ 披露句式按锚点品牌分流（boss 定稿 2026-12-06）：DXF 域 = "Full disclosure:
>   I build CleanPaths"；PDF 域启用时 = "I build RemovePDFPages"；账号 bio 与披露
>   同源按当前批次单品牌，PDF 域启用时 bio 是否加 RPP 一并重裁。

- 批次：GEO-3-draft（PROMPT_wenshu_GEO3_offsite_distribution，2026-12-05）
- 执行：wenshu（文案/内容）
- 状态：**草案，待 boss 批准**。批准前禁止任何执行动作（不注册账号、不发帖、不部署、不建页）。
- 产出物：仅本文件。
- 数据来源：arctic-shift Reddit 存档 API（`https://arctic-shift.photon-reddit.com/api`），快照时点 **2026-12-05**；所有帖文 ID 可经 `GET /api/posts/ids?ids=<id>` 复验，permalink 直接还原原帖 URL。分数/评论数为存档时点值，非实时。

## 0. 必引 Skill 与对齐口径

| 项 | 来源 | 采纳要点 |
|---|---|---|
| 文案口径 | skill `site-copywriting-student` | 干货先行、禁空泛话术、无证据不写死、占位符/待确认纪律、验收清单自检 |
| Reddit 调研通路 | skill `reddit-niche-research-arctic-shift`（wangduoyu profile） | 服务器 IP 直连 Reddit/Quora 403，选题调研一律走 arctic-shift 存档 API，禁直连 |
| 站内机器可读口径 | `docs/geo-llms-spec.md` | llms.txt 在役但 EN 工具页缺 11 条、对比页 0 收录（缺口由 GEO1-T1 另行派单）；本方案引用锚点时只锚真实在役路由 |
| 站内 FAQ/schema 口径 | `docs/geo-faq-schema-audit.md` | 48 页 FAQPage 与可见 FAQ 零漂移，机器可读入口就绪；站外语料与之互补 |
| 选题闸门 | `docs/geo-referral-gate-2026-12-05.md` | 每条选题必须过一句判定：「如果 ChatGPT 已经把答案告诉用户了，他还需要打开这个页面做什么？」答案之后仍需动手 → 优先；纯解释型 → 降级/排除 |

## 1. 背景与缺口

- GA4 近 28 天 AI 推荐流量：cn.bing.com×6 / doubao×4 / bing×1，**ChatGPT / Perplexity / Claude / Gemini 全部为 0**（zhongshu 下发口径）。
- 站内 GEO 基建（FAQPage 全站零漂移、llms.txt 在役）服务的是**联网抓取型**引擎；对**不联网模型**（ChatGPT 无浏览模式、Claude、Gemini 常规会话）起作用的是训练语料里的社区内容——Reddit/Quora/Medium 是这部分记忆层的最大缺口。
- 引荐闸门文档的核心结论同样适用于站外：**抓取≠点击，可完成任务才有引荐**。工具站天然处于「答案之后仍需动手」的有利位置，站外回答的结构必须复用这一逻辑。

## 2. 范围口径（重要）

本方案覆盖两个主题域，锚点分布如下（已与仓内核实）：

| 主题域 | 锚点站 | 说明 |
|---|---|---|
| DXF / 矢量转换 | `cleanpaths.io` 工具页 | 主站，48 在役路由（design-source/route-mapping.json，2026-11-24） |
| PDF 页面删除 | `removepdfpages.net` | 姊妹站（`lib/seo.ts` canonical 根域名实证），核心路由 `/remove-pages`；站内无 PDF 路由，故 PDF 域出站锚点统一落 RPP |

站外语料为品牌家族服务：两域回答互相导流，GEO 记忆层同时覆盖 cleanpaths 与 removepdfpages 双品牌名。

## 3. 选题清单（10 条，≥8 达标）

> 出处全部为 Reddit 存档 permalink（真实提问/痛点帖，可在 Reddit 或 arctic-shift API 复验）。Quora 对应问题链接服务器侧不可验证（见 §4.2），列为执行期待办，标 `[待确认]`，不编造 URL。
> 闸门判定统一句式：「ChatGPT 把答案讲完后，用户是否仍需动手完成任务？」

### DXF / 矢量转换域（锚点 cleanpaths.io）

**T1（P1）电商卖家把客户发来的低清 JPEG/截图转成干净 cut file**
- 场景原话：「What software are you using to turn low-quality customer images into clean cut files?」OP 自述做 Cricut 印花衫生意，客户图多为低分辨率 JPEG/截图。
- 出处：https://www.reddit.com/r/cricut/comments/1v80c14/ （nc=8；评论区多位设计从业者自述 retrace 工作流，self-identify 密度高）
- 锚点：`https://cleanpaths.io/jpg-to-dxf` + `https://cleanpaths.io/for/cricut-sellers`
- 闸门判定：**过**——讲完「重描/阈值/去背景」原理后，用户仍需实际转换文件才能开工，工具页即完成动作。
- Quora 同题：`[待确认]`（执行期检索 "convert customer logo to vector for cricut" 等，回填）

**T2（P1）JPG→DXF 在线转换器产物让切割机「切得像垃圾」**
- 场景原话：钣金店 OP：客户图经常过 jpg-to-dxf 转换器，「屏幕上看着没问题，上机切得又慢又抖，起停次数太多」。
- 出处：https://www.reddit.com/r/lasercutting/comments/1xq7mme/ （2026-11 新帖，0 评论存档——OP 正文信息量已足）
- 锚点：`https://cleanpaths.io/jpg-to-dxf`（差异化点：deterministic 非 AI 生成路径、R12/R2000 版本与单位控制，详见 §4 平台矩阵中「回答里的差异化弹药」）
- 闸门判定：**过**——答案解释「为什么会这样」（节点爆炸/碎线），用户仍需换工具重新转换，强任务页。
- Quora 同题：`[待确认]`

**T3（P1）照片转 DXF 后畸变/丢一半**
- 场景原话：「When I convert the photos to DXF they appear distorted and or half the photo is missing」（做鼓身激光雕刻的照片转换）。
- 出处：https://www.reddit.com/r/lasercutting/comments/1in5jmd/ （nc=7；评论区含 r/lasercutting 版规原文，见 §4.1 红线）
- 锚点：`https://cleanpaths.io/photo-to-dxf` + `https://cleanpaths.io/png-to-dxf-for-laser-cutting`
- 闸门判定：**过**——答案给排查清单（对比度/阈值/尺寸单位），用户仍需逐一重转验证。
- Quora 同题：`[待确认]`

**T4（P2）不懂 CAD 的人要给切割师傅交一个能用的 DXF**
- 场景原话：「I am having an image laser cut (big ranch sign) and need to convert an image file to an DXF for the guy's machine. I don't know where to begin.」同类：「Pls help me convert.」（替同事转 DXF）。
- 出处：https://www.reddit.com/r/lasercutting/comments/1pe5s5d/ （nc=6）；https://www.reddit.com/r/lasercutting/comments/1qo60xz/ （nc=10）
- 锚点：`https://cleanpaths.io/image-to-dxf`
- 闸门判定：**过**——「零 CAD 基础怎么交件」讲完流程后必须实际产出文件交付，任务闭环在工具页。
- Quora 同题：`[待确认]`

**T5（P2）Inkscape DXF 导出三连坑：报错 / 左上角鬼影标记 / 比例单位错**
- 场景：①导出 DXF 直接报错；②导出后在左上角多出多余标记（nc=11）；③DXF 进 LaserGRBL 空白、改走 SVG 路线比例又变。
- 出处：https://www.reddit.com/r/Inkscape/comments/1o0hflu/ ；https://www.reddit.com/r/Inkscape/comments/1nbtwfi/ ；https://www.reddit.com/r/lasercutting/comments/1llwdv8/
- 锚点：`https://cleanpaths.io/svg-to-dxf-converter`（R12/R2000 版本显式选择、单位包含——对位 Inkscape 导出痛点）
- 闸门判定：**过**——答案解释坑位成因，用户仍需要一个可靠导出通道完成任务。
- Quora 同题：`[待确认]`

**T6（P2）缝纫打版 SVG→DXF/AAMA 交付工厂**
- 场景原话：OP 自述公司打版师：「I'm drafting corrected patterns for a company and I need to export the files into working dxf... no matter what I do the file that is converted to dxf will not conform」。评论区深聊 R14/LibreCAD/AAMA 转换链。
- 出处：https://www.reddit.com/r/Inkscape/comments/1m12uyb/ （nc=10）
- 锚点：`https://cleanpaths.io/svg-to-dxf-converter`（相邻：`/for/embroidery`）
- 闸门判定：**过**——行业格式链（AAMA/ASTM）讲不完，最终仍要产出可交付文件。
- Quora 同题：`[待确认]`

### PDF 页面删除域（锚点 removepdfpages.net）

**T7（P1）「删掉的页其实还在文件里」（incremental save 残留）**
- 场景原话：「when you delete pages from a pdf, depending on the tool you use, they aren't always deleted. They are still in the file just not displayed。」评论区给出增量保存/xref 机制解释（qpdf 验证法）与信任讨论：「no uploads… I've verified this by checking the network tab」「nobody here has verified X's status… proceed with caution」。
- 出处：https://www.reddit.com/r/pdf/comments/1wyb1r6/ （2026-09，nc=7）
- 锚点：`https://removepdfpages.net/remove-pages`（浏览器本地处理、真实重写文件——隐私叙事与社区信任博弈完全对位）
- 闸门判定：**过**——答案讲清「为什么残留」，用户仍需用可信工具真删一次（合同/证件场景有强动手动机）。
- Quora 同题：`[待确认]`

**T8（P1）从 370 页书里抽出指定页/图表做成新 PDF**
- 场景原话：「I have a medical book pdf of 370 pages I need to extract important tables and diagrams from it and make a separate pdf」。评论区 Acrobat 官方账号下场给分步教程（本方案回答模板的正面范本，见 §5）。
- 出处：https://www.reddit.com/r/pdf/comments/1wt2nio/ （nc=15）
- 锚点：`https://removepdfpages.net/remove-pages`（「保留 5–8 页 = 删除其余页」，同一任务动作）
- 闸门判定：**过**——圈页码的动作本身就是删页操作，答案即需求。
- Quora 同题：`[待确认]`

**T9（P2）200+ 页发票合并文档按配送路线重排整理**
- 场景原话：非营利组织生鲜配送运营者，200+ 页客户发票合并 PDF 需要按路线抽出重排。
- 出处：https://www.reddit.com/r/techsupport/comments/191yfg5/ （nc=6）
- 锚点：`https://removepdfpages.net/remove-pages`
- 闸门判定：**过**——讲完思路后必须动手拆文件；回答可顺带提「按页码区间拆」的实操。
- Quora 同题：`[待确认]`

**T10（P2）办公室巨型 PDF 清理：重复页/空白页**
- 场景原话：「In my office i constantly receive giant PDF files that have gone through several people and therefore have lots of repeated or blank pages」；旁证：功能征集帖「Split scanned pages in half… Merge… Split/extract pages」。
- 出处（次级，工具自荐帖的 OP 痛点自述 + 需求征集帖）：https://www.reddit.com/r/pdf/comments/1ujo0ux/ ；https://www.reddit.com/r/pdf/comments/1wy239o/
- 锚点：`https://removepdfpages.net/remove-pages`
- 闸门判定：**过**——清理动作必做；次级出处已在表中标注性质，不冒充纯用户提问。
- Quora 同题：`[待确认]`

### 闸门排除项（示例，证明闸门在跑）

| 候选帖 | 排除/降级理由 |
|---|---|
| r/AdobeAcrobat 「delete lines and text from old pdf」 (1eh44h9) | 内容编辑需求，两站无对应任务页；答案即终点 → **排除** |
| r/lasercutting 「DXF 转 EXD」 (1v88qic) | 私有格式纯解释型，无落地锚点 → **排除** |
| r/pdf 「Removing Watermark」 (1ve4hue) | 非删页任务且涉他人版权风险 → **排除** |
| r/cricut 「labels 打印清晰度」 (1u23wi3) | 诊断型问题，答案即终点 → **降级**（并入回答的坑位段，不独立派发） |

## 4. 平台矩阵

### 4.1 Reddit

**打法**：只做「回答者」，不做「发帖者」。问题帖进来 → 干货回答 → （≤30% 概率）自然引用。选题跟进机制：每周 1 次 arctic-shift 复扫（复用 `~/geo3-scratch/fetch_posts.py`，时间窗滚动前移）找近 90 天新帖进排期；**老帖（>90 天）只作选题依据与站内内容素材，不去 necro 回答**——新帖才有浏览量，老帖回答易被识别为推广行为。

**账号现状假设**：0 个账号。执行期由 **boss 注册并持有** **1 个真人身份账号**（一人一号；禁多号、禁互投、禁买卖号），新号基建走 ban-triage 检查单（自注册 Gmail、新静态住宅 IP、云手机、第一周不在目标版发言）。Profile bio 如实写 "I build CleanPaths, free browser-based file tools"（本批不涉 RemovePDFPages）。

**养号期（注册后前 2 周）**：≥10 条纯助人评论（0 链接、0 自提及），覆盖两域 subreddit；不发起任何帖。r/pdf 存在 mod 审批惯例（存档帖 1y6ftjf OP 自述 "I Messaged mods for approval"）——首帖前先读 sidebar/置顶并按需 modmail。

**自 promo 规则红线（实证，可溯源）**：
- **r/lasercutting 版规原文**（存档评论，link_id=1in5jmd）：「Any accounts that are directly used for the promotion of a brand will be banned. Being paid to promote a product and not disclose it is not only against Reddit's TOS but FTC Guidelines as well.」→ 处置：该 sub 只发纯技术回答；品牌名仅在被人直接问「用什么工具」时出现，且必带披露。
- Reddit 官方 self-promo 惯例 ~9:1（非推广内容占 ≥90%）；单条回答 ≤1 个链接。
- 存档实证：硬广帖存活率低——工具自荐帖被删（`[removed]`）跨社区普遍：r/pdf 的 1x1bk0x、1sloimw，r/cricut 的 1nrhgk3、1nrhfoz；存活者普遍带 `[Offer]` 标签或 mod 审批（1y6ftjf）。结论：**不碰发帖位，只占回答位**。
- 社区信任敏感度实证（1wyb1r6 评论）：「This is just another web PDF toolset among what is becoming a very, very long list」——社区对 PDF 工具推广疲劳，回答必须以独立价值立住，链接是附赠不是目的。
- **禁**：刷票、多号互推、假身份、跨 sub 模板化复制粘贴、未披露身份的工具提及（Reddit TOS + FTC 双红线）。

### 4.2 Quora

**打法**：-evergreen 平台，老问题仍有搜索流量——**允许答老题**（与 Reddit 相反）。把 §3 同题问题在 Quora 检索后改写：第一段直接给答案，正文结构化（小标题+步骤），每答案 ≤1 链接。Quora 支持作者身份标注（Profile 即披露），合规成本低于 Reddit。
**账号现状假设**：0 个。注册后先发 ≥5 个纯干货答案（0 链接）再放第一个链接。
**数据边界声明**：本服务器直连 Quora 403，Bing/Mojeek/DDG 检索通道实测全部不可用（JS 壳/挑战页）——**本方案不含任何编造的 Quora URL**；执行期 duoshou 从住宅浏览器按 §3 各条的 Quora 检索词找题，回填链接进 tracking sheet 后才可派发。

### 4.3 Medium

**打法**：不做社区互动，做自有长文仓库。每篇 = 站内场景页的深度改写（如 `png-to-dxf-for-laser-cutting` → 「How to prep PNG artwork for laser cutting: the complete checklist」），**设 canonical 指回原页**防重复内容稀释；文末自然链回工具页（UTM 必带）。
**账号现状假设**：0 个。品牌账号注册后直接可发（Medium 允许品牌身份，披露要求低但仍需真实署名）。
**节奏定位**：可选件，不占主节奏；建议从 W3 起每 2 周 1 篇。

### 4.4 「回答里的差异化弹药」（两域通用，全部站内实证事实）

- 本地处理/隐私：文件不出浏览器（cleanpaths llms.txt About 区事实；RPP 同叙事）——对位 T7 的信任博弈讨论。
- deterministic 非 AI 生成：路径可预期，对位 T2「在线转换器切得烂」。
- DXF R12/R2000 版本与单位显式控制：对位 T5/T6 的导出兼容性痛点。
- 免登录、免费层 10 次/天（站内既有定价口径）：回答里如实陈述，不夸大。
- **禁**：「best」「guaranteed」「#1」类断言——skill 禁词纪律。

## 5. 回答结构模板（干货先行）

```
[第 1 段] 直接答案（0 链接也能解决 60%）
  → 分步列手动方法（如：Acrobat Organize Pages / Pdfarranger / qpdf 命令 /
    Inkscape Trace Bitmap 参数），能写具体菜单名就写具体菜单名。
[第 2 段] 边界与坑（AI 给不全、评论区常吵的部分）
  → 版本差异、单位/比例、阈值选择、删除页残留 xref 等——这是闸门里
    「用户必须点进来」的理由，也是语料被 AI 记忆的价值密度所在。
[第 3 段] 自然引用（仅当工具确实更快，且过披露）
  → 过渡句式：「If you want to do this without uploading the file anywhere,
    I built a browser-based tool for exactly this (I'm the dev) — <deep link>」
  → 锚点必须是任务 deep link（/jpg-to-dxf），禁止裸首页；必带 UTM（§7）。
[纪律]
  → 带链接的回答 ≤ 全部回答的 30%
  → 同一答案不在多个 sub 复用粘贴；每条针对帖子上下文重写
  → 不编辑老回答追加链接；跟进评论用纯文本（无链接）回复
  → 禁假问题自答、禁约票、禁任何形式刷量（水军式发帖一票停单）
```

**正面范本**（存档实证）：r/pdf 1wt2nio 评论区 Acrobat 官方账号的分步教程——第一段即操作步骤、无链接推销、亮明身份。本方案回答结构与其对齐。
**反面教材**（存档实证）：r/pdf 1wt2nio 评论区 KillerPDF 裸贴链接——零上下文推销，无互动。

**T2 回答骨架示例**（定稿由 duoshou 按模板写，此处只立结构）：
1. 直接答案：解释 jpg→dxf 转换器切得烂的机理（像素栅格→碎线段爆炸、起停点多）；给出手工检查法（CAD 里数节点/看起停）。
2. 边界与坑：什么图适合转（高对比、轮廓分明）什么不适合（照片、渐变）；单位与 DXF 版本对切割软件的影响。
3. 自然引用（如带链接）：「deterministic conversion（non-AI, fixed thresholds）」+ deep link `/jpg-to-dxf` + UTM + dev 披露。

## 6. 节奏与执行（原排期已作废，见头部修订注记⑥；分工：冷启动出卡+审核 / Codex 生成 / boss 注册贴发 / duoshou 数据复盘）

**总量**：10 条主节奏（每周 2–3 条），Medium 为可选加件。

| 周 | 选题 | 平台/动作 | 锚点 | 状态口径 |
|---|---|---|---|---|
| W1 | T7 | Reddit 回答 | RPP /remove-pages | P1，隐私叙事最贴合 Reddit 信任机制 |
| W1 | T2 | Reddit 回答 | /jpg-to-dxf | P1 |
| W2 | T1 | Reddit 回答 | /jpg-to-dxf + /for/cricut-sellers | P1 |
| W2 | T8 | Reddit 回答 | RPP /remove-pages | P1 |
| W2 | T3 | Reddit 回答 | /photo-to-dxf | P1 |
| W3 | T4 | Reddit 回答 | /image-to-dxf | P2 |
| W3 | T5 | Reddit 回答 | /svg-to-dxf-converter | P2 |
| W3 | （可选）Medium #1 | Medium 长文 | /png-to-dxf-for-laser-cutting | canonical 指回 |
| W4 | T9 | Reddit 回答 | RPP /remove-pages | P2 |
| W4 | T10 | Quora 回答 | RPP /remove-pages | 需先回填 Quora 题目链接 |
| W4 | T6 | Reddit 回答 | /svg-to-dxf-converter | P2 |

**周例行动作（冷启动 / duoshou 分工后）**：冷启动每日 a1 抓取线喂池（scrape.js，boss Windows 本地执行）→ 锁 ≤12h 新帖当天出卡；B 线 archive 复扫（fetch_posts.py，90 天窗）每周一次仅作选题补充；duoshou 只做 tracking sheet 维护 + GA4 读数 + §7.2 probe，周报直发 boss。发布凭证与 48h 观察窗由 boss 贴发后回传冷启动归档。

**每条交付验收口径（8 项，全过才算交付）**：
1. 闸门一句判定已过并写入 tracking sheet（判定原文，不是打勾）。
2. 回答结构过 §5 模板自检（干货先行、坑位段、引用合规）。
3. 链接 ≤1、deep link、UTM 齐全（`utm_content` 与选题 ID 一致）。
4. 身份披露在位（Reddit dev 披露 / Quora profile / Medium 署名）。
5. 目标 sub 版规合规（含 r/lasercutting 特别约束；发前读当日 sidebar）。
6. 发布凭证归档：截图或 archive 快照存 `docs/evidence/geo3/`，tracking sheet 记 permalink。
7. 48h 观察窗：有提问以纯文本评论跟进（不加链接）；负面反馈如实记录不删评。
8. tracking sheet 行更新（日期/选题/平台/链接/UTM/首周读数）。

**tracking sheet 字段（建 `docs/evidence/geo3/tracking-v1.csv`）**：`date, topic_id, platform, action, target_url, anchor_url, utm_content, evidence_path, gate_judgment, notes, ga4_referrals_w1, mentions_w1`。

## 7. 归因与度量

**7.1 UTM 规范（全平台统一）**
```
?utm_source={reddit|quora|medium}
&utm_medium=social
&utm_campaign=geo3-offsite-v1
&utm_content={topic_id}-{anchor_slug}   例：t02-jpg-to-dxf
```
- GA4 视角：Reddit/Quora/Medium 引荐天然进 `session source / medium` 报表；UTM 让 campaign/content 维度可拆到选题级。
- cleanpaths 第一方 beacon（`docs/analytics-spec.md`，5 事件预注册）无 UTM 概念、按 slug 计数：offsite 流量表现为对应工具页 `tool_start` 增量。**归因纪律**：以发布前 7 天同 slug 基线对比，避免把自然增量记到 offsite 头上；两者口径（GA4 vs beacon）在周报并排呈现，不混算。
- RPP（removepdfpages.net）GA4 tag 在位与否 `[待确认]`——执行首周 duoshou 确认；未在位则 PDF 域锚点期间仅有站内日志可看，须先补 tag 再放量。

**7.2 AI 提及窗口（不可点击归因，只测提及）**
- 每周固定 probe 集：2 个域 × 3 个 persona 问法（如 "how do I delete pages from a pdf without uploading it" / "jpg to dxf for laser cutting"），对 ChatGPT / Perplexity / Claude / Gemini 各跑一次新会话，记录是否提及 cleanpaths / removepdfpages 及出现位置；结果写周报（pass/fail + 引用原句）。
- Reddit 侧复扫：arctic-shift 每周检索 `cleanpaths` 关键词，捕捉社区自然提及。
- 引荐 watchlist 对齐 `geo-referral-gate` 既有口径：GA4 单独盯 `referrer ∈ {chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com}`；站外语料的 AI 引荐若出现，反推是哪条选题/哪个 sub 被记忆。

**7.3 验证回路（W4 复盘，对齐闸门文档）**
- 带 UTM 引荐 > 0 且互动健康的选题：特征复制到下一批。
- 带链接但 0 引荐的回答：按闸门重判（锚点页是否任务闭环？回答是否干货先行？），连续 2 条 0 引荐则暂停该 sub 链接，回到纯养号。
- 全程不设「引荐 KPI 硬指标」——v1 目标是语料进入记忆层 + 归因通路打通，以提及窗口 + 首批引荐读数为验收，不以点击量定成败。

## 8. 边界与红线（本单效力范围）

1. **doc-only**：本单只产出本文档；不注册账号、不发任何帖子/评论/文章、不部署、不建页、不改线上。
2. 批准前，§3–§7 全部为计划态；执行须另派执行单（执行人 duoshou）并附本文档路径。
3. **禁刷量禁水军**：单账号、真人节奏、披露式提及、无互投无假身份；任何一条被触犯即全线停止。
4. **数据可溯源**：所有选题出处为存档 permalink（快照 2026-12-05，arctic-shift API 可复验）；Quora 链接未回填前不得发帖；不编造任何 URL、分数、互动数据。
5. 本文档不改动站内任何文件；llms.txt 缺口（GEO1-T1）与 FAQ 映射漂移（GEO1-T2）修复走各自派单，与本方案解耦。

## 9. 验收清单自检（对照任务必含 5 项 + skill 口径）

| 检查项 | 结果 |
|---|---|
| 选题清单 ≥8 条、两主题域、真实出处+闸门一句判定 | ✅ 10 条（DXF/矢量 6 + PDF 4），出处全 Reddit 存档 permalink，逐条闸门判定 + 4 条排除项佐证 |
| 平台矩阵：打法/账号现状假设/养号期/自 promo 红线 | ✅ §4；红线含 r/lasercutting 版规存档原文、[removed] 硬广帖实证、FTC/Reddit TOS 双红线 |
| 回答结构模板：干货先行+自然引用+禁刷量 | ✅ §5，含正面范本与反面教材（均存档实证） |
| 节奏：每周 2–3 条 × 4 周，执行人 duoshou，逐条验收口径 | ✅ §6，8 项逐条验收 + tracking sheet 字段 |
| 归因：UTM/GA4 渠道 + AI 提及窗口 | ✅ §7，GA4/beacon 双口径纪律 + probe 集机制 |
| 本单 doc-only，不注册不发帖 | ✅ §8.1 |
| 数据引用可溯源 | ✅ 全部 permalink + API 复验路径 + 快照时点；Quora 未验证处明示 `[待确认]` |
| skill 禁词/夸大扫描 | ✅ 无 "best/guaranteed/#1" 断言；差异化表述全部对应站内可证事实 |
| 占位符纪律 | ✅ 待确认项集中标注（Quora 链接 ×10、RPP GA4 在位与否），无空泛占位 |

---
— wenshu，GEO-3-draft，2026-12-05。boss 已批（C 口径，2026-12-06），执行分工见头部修订注记。
