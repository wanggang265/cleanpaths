# Content-Gap Audit · E2 工单闸门1（2026-12-11）

工单：2026-12-11-E2（B1 两新页：jpg-to-svg / image-to-svg）
方法：DataForSEO SERP organic/live/advanced，location_code=2840，language_code=en，depth=10，9 词全量
红线：仅触 api.dataforseo.com，零直连 Google；凭据仅内存使用（dengta/.env）
解析仲裁：DFS url/domain/breadcrumb 三字段全为 goto 壳且 breadcrumb 单字符拆分（新坑，比 12-08 更彻底）→ 字符 join 还原真实 URL 后取域名，9/9 词恢复成功

## 一、6 个新词 SERP 构成（top9-10 organic）

| 词 | 主导形态 | 代表域名 |
|---|---|---|
| jpg to svg | 格式转换器+AI矢量化混合 | recraft.ai/blog#1, norde.io, imgtweak, xtools.im, adobe, freeconvert |
| jpeg to svg | 同上（UGC/FB答案占3席） | reaconverter#1, svggenie×2, imgvector, myrafy |
| convert jpg to svg | 转换器 | amoyshare#1, koaris/image-to-svg#2, wizlogo, raugen, joshwp |
| jpg to svg converter | 转换器 | rabbitloader#1, wizlogo#2, raugen#3, amoyshare#4, png.to, fabconvert |
| convert image to svg | 转换器 | convertroapp#1, vecify, koaris#4, a2z.tools, ginifab |
| picture to svg converter | 转换器 | wizlogo/jpg-to-svg#1, miconv, anyconv, trysvg, a2z.tools |

## 二、闸门问题1：与存量三页（image-to-dxf / webp-to-svg / svg-to-png）的 SERP 重叠度

**结论：零重叠，独立意图确认 ✓**

- 6 个新词 SERP 共 ~57 条 organic 结果中，**0 条**是 DXF/WebP/PNG 方向特化页（image to dxf 的结果全是 DXF/CAD 工具，webp to svg 全是 webp 专用页，svg to png 全是 png 方向页）
- 9 个 SERP（含 3 个存量页对照词）**全部无 cleanpaths.io** → 新页不与自有页面竞争任何现有排名
- 判定：Google 将 jpg-to-svg / image-to-svg 视为与存量三页**互斥的独立意图簇**

## 三、闸门问题2：新词组内部聚合度（决定建页边界）

- **A 组 4 变体（jpg to svg / jpeg to svg / convert jpg to svg / jpg to svg converter）**：共享排名域名 wizlogo、raugen、amoyshare、joshwp 均以单页同时进 2+ 变体 top10 → Google 判定同意图 ✓ 可合 1 页
- **B 组 2 变体（convert image to svg / picture to svg converter）**：a2z.tools 双进、koaris image-to-svg 进 convert image to svg#4 → 同意图 ✓ 可合 1 页
- **⚠️ A/B 组间交叉度偏高（新发现，闸门2须防御）**：
  - wizlogo 的 jpg-to-svg 页同时排 picture to svg converter **#1**
  - koaris 的 image-to-svg 页同时排 convert jpg to svg **#2**
  - iconably 的 image-to-svg 页排 convert jpg to svg #10
  - 含义：竞品普遍单页通吃两组词，Google 对两组词的结果集重叠 ~30%。两页分开建**不构成否定立项**（jpg 系词量 14.8K×4 足够独立撑页），但 Route Contract 必须做蚕食防御

## 四、裁决

**闸门1：GO** ——独立意图实证成立，A/B 各自组内聚合成立。
**附带条件（带入闸门2）**：两页词布局须锚定各自主词（jpg 页 title/H1 锁 JPG/JPEG 变体；image 页锁 image/picture 泛词），内链互指但关键词零交叠，防单词自我蚕食。

## 五、旁注

- jpeg to svg SERP 中 facebook.com/fb-answers 占 3 席 + "40+ answers" 聚合页出现 → 该 SERP 有 UGC/AI 重构迹象，长尾词建页内容需含明确可直接回答的 FAQ 段
- vectorizer.ai 系（recraft/svggenie/trysvg/vecify）在多词 top10 常驻 → 这批词的 SERP 是"格式转换+AI矢量化"混合战场，cleanpaths 浏览器端定位与 webp-to-svg 页打法一致，无新风险

原始数据：/tmp/e2-gate1-serp-raw.json（9 词全 items）
