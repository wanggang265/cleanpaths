# 品牌词 SERP 核查（2026-12-08，DFS API，响应 12-08 日报工单②/⑤）

- 查询：`cleanpaths` 与 `cleanpaths.io`，google+bing，US（location 2840），depth 20
- 数据源：DataForSEO SERP API（禁直连 Google 纪律保持） organic/live/advanced

## 结果：品牌词被同名站彻底稀释

- google「cleanpaths」：前 20 无 cleanpaths.io；前 10 全部为 ClearPath/Clearpath 同名异站（recovery/junk removal/energy/utilities）
- google「cleanpaths.io」（精确域名词）：**前 20 仍无我们**；2-20 名为 Play 商店/LinkedIn/clearpathos.ai 等同名站堆
- bing「cleanpaths」：返回 microsoft.com 系列垃圾（bing 将词解析为域路径），无品牌识别

## 定性

1. **结构性短板，非单日异常**：与 ⑤（google referral 单日归零）无关——referral 用户搜的是目标词（jpg to dxf 等，GSC 12-03：jpg-to-dxf 排名 2.8 首页位），不是品牌词。⑤ 维持噪音定性，按日报口径观察 2-3 天。
2. **AI 推荐链路的折损点**：豆包/bing AI 引用本站后，用户去 google 验证「cleanpaths」时第一屏无我们 → 推荐流量中途流失。②工单（boss 手动搜豆包/cn.bing AI 答案）结果出来后，此折损是否实际发生即可验证。
3. 零外链 3 个月新站的品牌词稀释属正常态，短期不解；中期对策候选（不立即执行，留 W2 复盘）：BOFU 页 title 强化「CleanPaths」品牌词密度、homepage title 加 brand tail、外链锚点自然带品牌词。

## 复核口径

DFS organic item 的 domain/url 为 goto 壳（skill 实证坑），本次以 title+website_name+domain 三字段交叉判定；第 1 名三字段全空无法解析，但 2-20 名全有值且确认无 cleanpaths，结论稳固。

---

## 12-08 晚回填：豆包 AI 答案实测（boss 手机实测回传）

boss 在豆包 App 搜「cleanpaths」，豆包答案**已引用 cleanpaths.io**，描述：「在线图片转换工具，可将 PNG、JPG、SVG 转成适合切割的 DXF/SVG，主要面向 Cricut、激光切割和 CNC 用户，页面称转换在浏览器本地完成」。

判读：

1. **GEO 语料通路确证**：三条要素（切割场景词 DXF/SVG、Cricut/激光/CNC 人群定位、浏览器本地处理卖点）与站内 llms.txt/GEO 语料一致——语料占位已被豆包答案层消化，不只是 referral 层活跃。
2. **AI 层同名稀释实证**：豆包同答案并列 cleanpaths.org（科罗拉多戒毒康复所）与代码语境 CleanPath，还反问「把完整网址贴出来帮我判断」——与上方 google 稀释互相印证：**AI 答案里我们的品牌辨识度不足以独占词面**，用户追问/二次确认成本高。对策同第 3 条（llms.txt 品牌绑定语强化候选，W2 复盘一起裁）。
3. **direct engaged=0 的 AI-paste 假设进一步获证**：豆包直接给出域名 cleanpaths.io，用户复制粘贴进站行为链完整成立；观测口径不变（3 天内 direct 与 doubao/cn.bing referral 是否同步）。
