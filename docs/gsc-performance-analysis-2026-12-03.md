# cleanpaths.io GSC 效果数据分析 + 扩页提案（2026-12-03）

- 数据源：boss 提供的 GSC 效果报告导出（过去 3 个月：~10-13 ~ 12-03）
- 总盘：查询 223 词 / 展示 1431 / 点击 16；网页 35 页有展示 / 点击 18；设备=桌面 17 点击 / 移动 0 点击（CNC/激光 ICP 全桌面，与画像一致）
- 一致性校验：shuffle 家族 5 页在网页表完全无记录 = 未收录结论互证 ✓

## 核心发现：站点排名呈三段分布（比「扩页」更重要的主线修正）

| 段位 | 页面 | 数据含义 |
|---|---|---|
| **A 段：排名 1-10（首页）** | terms 1.7 / jpg-to-dxf 2.8 / privacy 2.0 / screenshot-to-svg 4.5 / pricing 4.4 / refund 5.1 / vectorizer-ai-alt 5.7 / samples 3.6 / convertio-alt 7.7 / cloudconvert-alt 7.8 / embroidery 7.8 | **已有首页位但 CTR≈0**：alternatives 四页全在首页 0 点击、screenshot-to-svg 排名 4.5 也是 0 点击。title/meta 不接需求 → 廉价可摘的点击 |
| **B 段：排名 10-50（第 2-5 页）** | svg-to-dxf-converter 10.7 / vector-magic-alt 15.3 / cricut-sellers 20.3（CTR 7.7% 有点击！） / photo-to-dxf 25.1 / jpeg-to-dxf 30.6 / png-to-dxf-for-laser-cutting 33.1 / svg-to-jpg 48.7 / pt/jfif-para-png 29.1 | **一步之遥段**：内容/内链/title 小推就能进首页，是 ROI 最高的优化带 |
| **C 段：排名 60-80（第 6-8 页）** | jfif-to-jpg 69.8（566 展示）/ png-to-dxf 73.4（289）/ jfif-to-png 64.7 / gif-to-jpg 75.5 / webp-to-svg 56.2 / pt/jfif-para-jpg 46.6（CTR 6.12% PT 星星页） | **需求最大但权重不够段**：jfif+png→dxf 两簇合计 ~800 展示占全站一半，卡在深度排名=权威差距，需内容深度+外链慢功夫 |

**关键反直觉信号：用例变体排名反超母页**——png-to-dxf-for-laser-cutting（33.1）远好于 png-to-dxf（73.4）。谷歌用排名投票再次确认「差异化用例页 > 通用薄工具页」，与收录投票结论一致。

## 扩页候选（按双维度筛选：GSC 查询信号 × 收录投票页型）

### 建议做（进派工评审，先过 content-gap-audit）
1. **/logo-to-dxf/**（用例页型）：查询 convert logo to dxf（6 展示，排名 94）+ image to dxf（6，86）簇——真实用例需求，DXF 用例页已被谷歌验证收录友好。展示量小但属空白点，与 laser-cutting 页同型可复用内容框架。**优先级 P2**（量小，排在 B 段优化之后）。
2. **/png-to-dxf/ 母页内容深化**（不是新页，是 B/C 段优化）：全站最大需求簇（png to dxf 132 + convert png to dxf 91 + converter 68 + 变体 ≈ 309 展示）卡排名 73，而用例变体 33.1。给母页加用例分层（laser/embroidery/logo 各节）+ 从 laser 页内链回母页。**P1**。

### 明确不做（防止拍脑袋加页）
- **/jfif-to-jpeg/ 新页**：查询 jfif to jpeg + convert jfif to jpeg 合计 113 展示是最大「缺口」，但 jpeg=jpg 同格式，新页与 /jfif-to-jpg/ 近重复=薄内容红线。改为 **on-page 捕获**：jfif-to-jpg 的 title/H1/正文覆盖 "JPEG" 措辞（title 加 JPG/JPEG 双写法）。
- **FR 法语站（convertir png en dxf，11 展示，排名 52.9）**：零法语页却有排名=市场空白信号，但量太小 + PT 经验证明 locale 工程重（lang 坑）。**进观察池**，展示量 ×5 再立项。

### 不扩（谷歌双重投票否决）
- 薄互转 shuffle 页：0 展示 0 收录双重确认。

## B 段优化清单（比扩页更优先的 ROI 带）
1. **BOFU 四兄弟 title/meta 重写**：alternatives ×4（cloudconvert/convertio/vectorizer-ai/vector-magic）排名 7.7-15.3 全 0 点击。title 加差异化硬钩子（Free / in-browser / R2000 DXF / no signup），meta description 对准「换工具」意图。纯文案批，走 truth-seal 双写+audit 流程。
2. **screenshot-to-svg**：排名 4.5、36 展示、0 点击——首页位 0 点击必有 title/意图错位，单独诊断 title 与 SERP 实际查询的匹配。
3. **cricut-sellers / embroidery 人群页**：cricut 页 CTR 7.7% 证明人群页转化力，两页各加内容深度推 B→A 段。
4. **svg-to-jpg / jpeg-to-dxf / photo-to-dxf**：B 段三页加内容深度+从首页/相关页加内容区入链。

## PT 线
- pt/jfif-para-jpg CTR 6.12%（EN 同功能页 0.88%）= PT 竞争弱、lang 修复后弹性大。12-05 起跟踪收录恢复曲线，PT 不需新动作。

## 执行顺序建议（P1 主线内排序）
1. BOFU title/meta 重写批（最便宜、首页位现成点击）
2. png-to-dxf 母页深化 + 内链回填
3. B 段三页内容深化（svg-to-jpg / jpeg-to-dxf / photo-to-dxf）
4. /logo-to-dxf/ 用例页（content-gap-audit 后派工）
5. 扩页节奏闸门照指令：收录率 2 周 ≥80% 才提节奏

## 埋坑记录
- 查询表合计展示 1431 < 网页表 1988：差额=匿名化长尾查询（GSC 常态），网页表更接近真实暴露面。
- 产品摘要（schema）已产生 3 展示——富结果通道在工作，量级忽略不计。
