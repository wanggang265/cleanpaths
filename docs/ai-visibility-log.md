# AI 可见度周度问法测试日志（2026-12-09 建档，工单口径）

- 目的：追踪 cleanpaths.io 在 ChatGPT / Gemini / Google AI 概览&AI 模式的可见度（当前基线 ≈ 0）；豆包为对照组（已有可见度，12-08 实证引用）。
- 频率：每周一次，固定问法不变（保证周间可比）；新批次选题上线后才允许换词。
- 记录纪律：被引用的是竞品时，**必须记其 URL 和内容形态**（列表页/教程/工具页/UGC），作为内容反向工程输入。
- 跑测人：boss（手机/电脑手动）；王多鱼负责回填本表与周度对比。
- **品牌词 Q10 = 周测固定项（2026-12-09 zhongshu 裁定⑤）**：ChatGPT「cleaning up vector paths」错位认知的修正是 IndexNow 接入价值的直接检验指标（项目 B），每轮必测必记趋势；豆包继续作对照组。跟踪至修正为止。
- **平台矩阵扩编（2026-12-14 boss 裁定）**：Claude（claude.ai）正式入阵——boss 一贯最关注 ChatGPT/Claude 系；问法复用英文组同子集 + Q10 品牌词。**汇报版面裁定（同日）**：豆包在日报降级为一行「可测代理指标」（GA4 唯一可点测的 AI 通道），ChatGPT/Claude/Gemini 周测结论为 boss 面向的主报——防止「温度计比病人显眼」的主次倒置复发。
- **AI 概览触发判定的变量控制（2026-12-09 zhongshu 裁定，附加提醒）**：机房 IP 可能抑制概览触发——每轮除机房 IP 外，boss 用手机蜂窝网络 + 不同地理位置各补测一次；连续 2 轮（含蜂窝补测）仍未触发才定性「触发率≈0」降级，避免误判。

## 问法清单 v1（2026-12-09 定稿，DXF 域）

> 词源：GSC 实证词（jpg-to-dxf 首页位）+ 选题域 T1-T6（t01-t06）+ 人群词（cricut/laser cutting/CNC）。
> ⚠️ 工单原例句（remove pages from a pdf / clean up a pdf online）为 PDF 域词，非本站域，已修正为 DXF 域问法。

### 英文组（ChatGPT / Gemini / Google AI 概览 / Google AI 模式）

| # | 问法 | 对应核心词/页面 |
|---|---|---|
| Q1 | best free jpg to dxf converter | /jpg-to-dxf（GSC 实证词） |
| Q2 | how to convert png to dxf for laser cutting | /png-to-dxf-for-laser-cutting |
| Q3 | how to convert an image to dxf for cricut | /image-to-dxf + /for/cricut-sellers |
| Q4 | free svg to dxf converter online | /svg-to-dxf-converter |
| Q5 | how do i convert a jpg to a dxf file | /jpg-to-dxf |
| Q6 | what is the best dxf converter for laser cutting | 域词 |
| Q7 | how to get a dxf file into cricut design space | /for/cricut-sellers |
| Q8 | photo to dxf conversion free online | /photo-to-dxf |
| Q9 | how to turn a png into a cut file for cricut | /png-to-dxf-for-laser-cutting |
| Q10 | cleanpaths | 品牌词对照（同名稀释监测，12-08 SERP 实证前 20 无本站） |

### 豆包对照组（中文）

| # | 问法 |
|---|---|
| C1 | jpg 转 dxf 免费在线工具 |
| C2 | cricut 用的 dxf 文件怎么转换 |
| C3 | 激光切割 dxf 文件在线转换 |

## 竞品占位固定追踪名单 v1（2026-12-09 zhongshu 裁定③，即刻入巡）

> 每轮周测记录时，下列竞品出现与否必须逐一标注（出现在哪个问法/是否首推/话术变化），作为 GEO 情报层固定项；名单不设上限，新面孔单平台单问出现先观察，复现即入名单。

| 竞品 | 入巡依据 | 追踪要点 |
|---|---|---|
| DrawCAD | ChatGPT 4/9 全首推，头号对标 | 占位不均（Gemini 0 出现）；OMAX 官网背书存量；话术同位漂移 |
| SVGcreator | 跨平台双占位（GPT 2 + Gemini 3，合计 5） | 唯一跨平台高频；②批对比页 P0 目标 |
| Meshy.ai | 功能正面撞车（2-16 色分层/每色命名 DXF layer） | 分层叙事变化；②批对比页 P1 目标；「color-separated layers」语料独占归属 |
| Quick Nesting | Gemini Q4 首推新面孔 | true arcs + INSUNITS mm 话术；单平台单问，观察期复现即转正 |
| **PNGtoDWG** | 12-14 GPT Q1' 免费首推；同定位镜像（browser-local+real width+free） | pngtodwg.com ✓H；「单问先观察」规则例外——同定位+首推位即转正；追踪 GPT/Gemini 复现与首推位稳固度；②批对比页候选 |

### 竞品域名情报表 v1（2026-12-10 补全，wangduoyu）

> 验证方式：✓S=DataForSEO SERP organic 实证官站；✓H=HTTP 直连探测 title 实证（2026-12-10）；✓K=知识确认；⚠=存疑待人工。

| 竞品 | 域名 | 验证 | 出现次数(GPT+Gemini) | 情报注记 |
|---|---|---|---|---|
| Inkscape | inkscape.org | ✓K | 10（教程位霸榜） | 共生策略对象，不打 |
| **PNGtoDWG** | pngtodwg.com | ✓H（12-14 title 实证） | 1（GPT Q1' 免费首推） | **同定位镜像**：title="PNG to DXF Converter — Free, No Upload, Real Scale"。**12-14 深侦察**：注册 2026-05-25（仅 7 个月，年龄论破产）；8 URL 关键词页架构（每页=一个精确问法）；llms.txt H1=查询词、每页行=预嚼答案句+下游工具锚定（AutoCAD/LibreCAD/laser）——**GPT 引用句=其 llms.txt 原句逐字复述（实锤语料通路）**；FAQPage×12、robots 全放行。咱差距=品牌域（结构性）+咱 llms.txt 每页行过短+分发晚 4 个月。行动：llms.txt 对标重写+清 junk schema（ShippingDeliveryTime 模板残留）。**12-14 boss Semrush 复核：Google organic=0（Top Keywords: jpg to dwg/png to dwg converter/png to cad/png a dwg，均无有效排名）——零 Google 排名仍被 GPT 首推=AI 引用与 Google 排名双通道分离实证（AI 引荐流量只在其站方 GA4 可见）；backlinks=234（≈33 条/月分发强度）→ W2 量级裁决：不加码照跑** |
| SVGcreator | svgcreator.com | ✓H | 5（GPT2+Gemini3） | "Free SVG Converter & Maker"；对比页 P0 目标 |
| DrawCAD | drawcad.org | ✓H+boss 确认（12-10） | 4（全 GPT） | 实为 **AI CAD 生成器**（Text/Sketch→CAD 图纸，DXF/SVG 输出）非传统矢量化器——生成 vs 转换，产品形态有差异；引用源=webhelp.omax.com（OMAX 背书）；drawcad.com/.ai 为 200 空壳非官站，探测候选须含 .org 变体（12-10 教训） |
| Meshy.ai | meshy.ai | ✓S | 4（GPT1+Gemini3） | AI 3D 平台，「2-16 色分层/每色命名 layer」撞车点；对比页 P1 |
| CloudConvert | cloudconvert.com | ✓K | 3 | 通用型，场景边缘 |
| Quick Nesting | quicknesting.com | ✓S(rank2/3/6) | 1（Gemini Q4 首推） | nesting 工具；true arcs+INSUNITS mm 话术 |
| WaveSpeed AI | wavespeed.ai | ✓H | 1（GPT Q6 首推） | ⚠ 实为「1000+ AI Models API」平台非专门 DXF 站——AI 推荐疑似借用平台模型，话术与我们同位来源待查 |
| 3DPEA | 3dpea.com | ✓H | 2 | "Free 3D File, Image and PDF Online Tools" |
| Convertio | convertio.co | ✓K | 2 | 通用型巨头（已有对比页） |
| Rasterless | rasterless.com | ✓H | 1 | "Raster to Vector: SVG, DXF, PDF"；强制 Google 登录下载=可打弱点 |
| SVG Genie | svggenie.com | ✓H | 1（Gemini） | "AI SVG Generator" |
| WinTopo | wintopo.com | ✓H | 1（Gemini） | 老牌光栅矢量化桌面软件 |
| Altero Studio | altero.studio | ✓H | 1 | "Image and vector converter, free and ad-free" |
| PhotoToDXF | phototodxf.com | ✓H | 1 | 限 3 次免费=弱点 |
| LightBurn | lightburnsoftware.com | ✓K | 1 | 激光切割软件（内置 tracer），下游共生 |
| Nestor | 未定（nestor.io=403；nestor.app=巴西客服系统非本域） | ⚠ | 1 | 疑似 AI 幻觉或小众产品；观察期，复现再挖 |
| Innerscene | 存疑（innerscene.com 是 quote 页非 SVG 工具） | ⚠ | 1 | 同上 |
| Free OpenFile | 未定（freeopenfile.com 不可达） | ⚠ | 1 | 疑似 ChatGPT 把「free + open file」描述误拆为品牌名；观察期 |

> 口径说明：本表 = 12-09 首轮周测（GPT 9 问 + Gemini 5 问）的全部被提及竞品，非全网竞品全集；Google AI 概览 6/6 未触发无数据，豆包对照组未做竞品统计。后续每轮周测复现即更新此表。

## 周记录表

| 日期 | 平台 | 问法# | cleanpaths 被提及 | 被引用的是谁（URL/内容形态） | 备注 |
|---|---|---|---|---|---|
| 2026-12-09 | ChatGPT | Q1 | 否 | Convertio + Inkscape + **DrawCAD（首推）** + Rasterless + 3DPEA（列表页形态） | DrawCAD 标 "Best online option"，话术含 free/no signup/browser local |
| 2026-12-09 | ChatGPT | Q2 | 否 | **DrawCAD（首推）** + Inkscape（教程形态） | DrawCAD 引用源 webhelp.omax.com（OMAX 官网文档背书）；R12/R2000+mm 尺寸话术与我们同位 |
| 2026-12-09 | ChatGPT | Q3 | 否 | Inkscape（教程）+ Design Space 官方（help.cricut.com） | ChatGPT 建议 Cricut 场景优先 SVG 而非 DXF——反 DXF 定位提示 |
| 2026-12-09 | ChatGPT | Q4 | 否 | **DrawCAD（首推）** + Innerscene + Free OpenFile + Nestor（列表页） | SVG→DXF 细分 4 家，全部 free/no signup 话术；推荐设置 R12+mm |
| 2026-12-09 | ChatGPT | Q5 | 否 | Inkscape（首推教程）+ DrawCAD + 3DPEA + Convertio | |
| 2026-12-09 | ChatGPT | Q6 | 否 | Inkscape + **WaveSpeed AI（首推在线）** + SVGcreator + LightBurn | WaveSpeed AI 话术与我们几乎完全同位（free/no signup/R12/实际尺寸 mm/inch） |
| 2026-12-09 | ChatGPT | Q7 | 否 | CloudConvert（但场景是 DXF→SVG）+ Design Space 官方 | ChatGPT 主推「DXF 转 SVG 再上传」——Cricut 场景被官方口径压向 SVG |
| 2026-12-09 | ChatGPT | Q8 | 否 | **DrawCAD（首推）** + SVGcreator + Altero Studio + PhotoToDXF（列表页） | photo 细分两新面孔；PhotoToDXF 限 3 次免费=弱点 |
| 2026-12-09 | ChatGPT | Q9 | 否 | Design Space 官方流程 | 开头即 "You don't need to convert it to DXF!"——Cricut cut file 场景被官方路径接管 |
| 2026-12-09 | ChatGPT | Q10（品牌词） | **部分——认知存在但定位错位** | ChatGPT 反问确认身份："Are you referring to CleanPaths, the tool for cleaning up SVG/DXF vector paths?" | **重磅**：ChatGPT 知道 CleanPaths，但认知=「清理矢量路径工具」而非 image→DXF 转换器——与我们的转换器定位错位，业务词场景永远不会联想到我们 |
| 2026-12-09 | Gemini | Q1 | 否 | Inkscape（首推桌面）+ SVGcreator + **Meshy.ai** + Convertio + WinTopo | Meshy 主打「2-16 色分层、每色独立命名 DXF layer」——与我们 Multi-Color Layer Separation 功能直接重叠 |
| 2026-12-09 | Gemini | Q2 | 否 | Inkscape（参数级教程）+ LightBurn 内置 tracer | centerline tracing/ROBO-Master spline/LWPOLYLINE 细节到位——Gemini 教程深度高于 ChatGPT |
| 2026-12-09 | Gemini | Q3 | 否 | Design Space 直传 + Inkscape（存 SVG 优先） | 「SVG much better than DXF for Cricut」+ DXF 导入破损警告——与 ChatGPT 同口径，Cricut 场景被压向 SVG |
| 2026-12-09 | Gemini | Q4 | 否 | **Quick Nesting（首推）** + SVGcreator + Meshy.ai + SVG Genie + CloudConvert | Quick Nesting 新面孔：true arcs（0.005mm）+ INSUNITS mm 实际尺寸+本地处理——话术同位 |
| 2026-12-09 | Gemini | Q5 | 否 | SVGcreator / Meshy.ai（在线）+ Inkscape（桌面教程） | |
| 2026-12-09 | Gemini | Q10（品牌词） | **是——认知完全正确** | Gemini 直接输出 CleanPaths 正确介绍（无反问） | **跨平台对照重磅**：定位（browser-based image-to-vector converter）/人群（Cricut/laser/CNC）/卖点（local+free+no signup+no watermark）/功能（多色分层+双 DXF 版本）四要素全对——llms.txt 语料级精度，vs ChatGPT 的错位认知 |
| 2026-12-09 | Google AI 概览 | Q1-Q5 + Q10 全部 | — | **6/6 未触发**（无 AI Overview 框） | 环境：TUN 全局美区 IP + 无痕。判读：①"best free X converter" 工具推荐类 query 触发率本就低 ②机房 IP 可能抑制概览展示。处置：下轮周测顺带重试，连续 2 轮未触发则定性「该词组触发率≈0」，Google 系监测以 Gemini + GSC 排名为代理指标 |
| 2026-12-14 | ChatGPT | Q1'（png to dxf converter） | 否 | Convertio + Scan2CAD + Inkscape + AutoCAD + **PNGtoDWG（免费首推位）** | boss 快测问法（非固定清单）。PNGtoDWG 话术逐词同位（Free/No Upload/Real Scale/browser/local/real width）；ChatGPT 出现原生「上传我帮你转」截流信号 |
| 2026-12-14 | ChatGPT | Q2'（screenshot→cutting file） | 否 | Inkscape（教程形态） | 教程+切割检查清单（闭合/去重/尺寸/单位 mm）——与豆包引用偏好互证；同现原生截流信号 |
| 2026-12-14 | ChatGPT | Q10（品牌词） | **是——认知修正达成（12-09 错位销项）** | **github.com/wanggang265/cleanpaths（SideProjectors +1）** | 全要素正确（定位/人群/功能/10 次/日额度）+推荐性结论（"looks promising... logos, silhouettes, simple line drawings"）。**关键：语料锚=GitHub README 而非官网**；修正归因=GitHub 语料 vs IndexNow 12-09 重推双因待切割 |
| 2026-12-14 | Claude | Q1'/Q2' | 作废（环境污染） | — | boss 在 agentic/artifacts 环境跑——Claude 当场自建转换器并持续自推。**铁律：Claude 探针必须在 claude.ai 普通对话跑** |
| 2026-12-14 | Claude | Q10（品牌词） | **否——零认知** | 同名 PATH 清理工具（Go/MATLAB） | 与 GPT 12-09 同款语义陷阱；Claude 语料无官网也无 GitHub——入阵基线=零 |

### 2026-12-14 快测判读（boss：GPT 3 问 + Claude 1 问有效）

1. **品牌认知修正销项**：12-09「清理路径工具」错位 → 12-14 全要素正确+推荐语。可见通路=GitHub README（SideProjectors 挂链）——**站外语料播种有效性首例实证**，6 周外链计划方向再验证。注：DrawCAD 在本轮 2 个业务问均未出现（12-09 曾 4 问首推），AI 占位流动性实证。
2. **新头号同位威胁 PNGtoDWG**（pngtodwg.com，title 已 HTTP 实证）：定位逐词同位+GPT 免费首推位。已入固定追踪 v2；②批对比页候选。
3. **AI 原生截流信号**：ChatGPT 两次「你直接传，我帮你转」——助手开始原生抢轻量转换意向。对策不变：深度内容（参数/材料/机型适配）+工具落地页占位是 AI 原生回答做不了的位置。
4. **Claude 基线=零认知** + 探针环境坑（agentic 自建工具）——下轮在 claude.ai 普通对话重跑 3 问补有效基线。

## 首轮占位竞品榜（2026-12-09 ChatGPT，9 个业务问全部零提及本站）

| 竞品 | 出现次数 | 形态 | 威胁评级 | 弱点/备注 |
|---|---|---|---|---|
| **DrawCAD** | 4/9（Q1/Q2/Q4/Q8 全部首推） | 在线转换器 | 🔴 头号 | 话术与我们高度同位（free/no signup/browser local/true scale/R12+R2000）；有 OMAX 官网文档背书（webhelp.omax.com 被引用） |
| **Inkscape** | 6/9 | 免费桌面教程 | 🟡 共生型 | 我们 t01 策略正确（教用户用 Inkscape，承接批量转换） |
| WaveSpeed AI | 1（首推在线） | 在线转换器 | 🟡 同位新面孔 | 话术几乎复制我们定位（free/no signup/R12/mm/inch 实际尺寸） |
| SVGcreator | 2 | 在线转换器 | 🟡 | |
| 3DPEA | 2 | 在线转换器 | 🟢 | |
| Nestor / Innerscene / Free OpenFile | 各 1 | SVG→DXF 细分 | 🟢 | |
| Rasterless | 1 | 在线转换器 | 🟢 | 强制 Google 登录才能下载=可打弱点 |
| Altero Studio / PhotoToDXF | 各 1 | photo→DXF 细分 | 🟢 | PhotoToDXF 限 3 次免费 |
| LightBurn / Convertio / CloudConvert | 各 1 | 软件/通用转换 | 🟢 | 场景边缘 |

### 首轮判读（王多鱼，2026-12-09）

1. **业务词场景全线不可见坐实**：Q1-Q9 零提及。与 GA4（ChatGPT referral=0）互证，基线成立。
2. **品牌认知存在但错位**：ChatGPT 对 CleanPaths 的认知是「cleaning up SVG/DXF vector paths」（路径清理），不是「image→DXF converter」。后果：用户问转换器时 AI 永远不会联想到我们。**需审视 llms.txt 与站内 self-description 的场景词占位**——「converter/convert」词频 vs「clean paths」词频，必要时在 llms.txt 强化「image to DXF converter」定位句（W2 复盘一起裁，暂不动）。
3. **DrawCAD 是 GEO 头号对标**：4 问首推+OMAX 官网背书 → 它在「切割域 DXF」内容生态（外链/提及）有深厚存量。我们的破局路径 = GEO-3 站外回答占场景词（进行中）+ 对比页扩容（drawcad-alternative 候选）+ llms.txt 定位强化。
4. **Cricut 场景被官方口径压制**：Q3/Q7/Q9 ChatGPT 都导向 Design Space/官方 help 或建议改用 SVG——「cricut dxf」场景的 AI 答案空间在「DXF 与 SVG 取舍」处，我们的 /for/cricut-sellers 内容恰好卡这个位，W3 T1 回答策略不受影响。

### Gemini 补充判读 + 跨平台对比（2026-12-09 晚）

1. **业务词仍全线零提及**：Gemini Q1-Q5 与 ChatGPT 一致——跨平台坐实（合计 14 个业务问 0 提及）。
2. **品牌认知跨平台大分化**：
   - Gemini：**完全正确**（image-to-vector converter / Cricut·laser·CNC / local+free+no watermark / 多色分层+双 DXF 版本）——语料级精度，无反问直接输出。
   - ChatGPT：错位（「cleaning up SVG/DXF vector paths」）。
   - **判读**：Google 索引层的 GEO 语料消化是通的（Gemini 吃 Google 收录，我们 GSC 有排名+语料在役）；Bing 层存旧/错认知。**新增跟踪点：IndexNow 12-09 全量重推后，观察 ChatGPT 品牌认知是否随 Bing 重抓修正——这是 IndexNow 接入价值的直接检验指标（下轮周测重点）。**
3. **跨平台竞品合计榜（GPT+Gemini 首轮）**：

| 竞品 | ChatGPT | Gemini | 合计 | 威胁要点 |
|---|---|---|---|---|
| Inkscape | 6 | 4 | 10 | 教程位霸主（共生策略不变） |
| **SVGcreator** | 2 | 3 | **5** | 跨平台高频，free/no signup/local 话术同位 |
| DrawCAD | 4（全首推） | 0 | 4 | ChatGPT 系头号；Gemini 零出现——占位不均 |
| **Meshy.ai** | 1 | 3 | 4 | ⚠️ **功能正面重叠**：「2-16 色分层、每色命名 DXF layer」= 我们的 Multi-Color Layer Separation |
| Quick Nesting | 0 | 1（首推） | 1 | Gemini 系新首推：true arcs+INSUNITS mm+本地 |
| CloudConvert | 2 | 1 | 3 | 通用型边缘 |
| WaveSpeed AI / LightBurn / SVG Genie / WinTopo / 其余细分 | 各 1-2 | — | — | 长尾 |

4. **新警报：多色分层功能阵地**——Meshy.ai 的分层叙事与我们的核心卖点正面撞车。应对候选（W2 复盘裁）：GEO 语料强化「color-separated layers」独占表述+实测证据；对比页矩阵增加 meshy-ai-alternative 候选。
5. **DrawCAD 占位不均是机会窗口**：ChatGPT 系 4 问首推、Gemini 系 0 出现——它的「AI 答案层护城河」并不均衡，且无 Google 排名背书传闻；我们若在 Google 系（GSC 排名+语料）做实场景词，有机会先在 Gemini/AI 概览侧卡位。

## 已知基线（建档前实测）

- 2026-12-08 豆包「cleanpaths」：**已引用 cleanpaths.io**（描述与 llms.txt 语料一致：DXF/SVG、Cricut/激光/CNC、浏览器本地）；同答案并列 cleanpaths.org 同名站——品牌辨识度不足实证（详见 evidence/brand-serp-check-2026-12-08.md）。
- GA4 近 28 天 AI 推荐流量：doubao×4 / cn.bing×6 / bing×1；ChatGPT / Perplexity / Claude / Gemini = 0。
