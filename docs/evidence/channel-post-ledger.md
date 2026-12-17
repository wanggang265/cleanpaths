# 渠道台账 · 帖级归因对照表（channel post ledger）

> 用途：GA4 日报（zhongshu cron 2b3f9dd8276f）做帖级归因时对照本表——哪个帖、哪天发、落在哪个页、发的哪个版。
> 维护：帖发布后由 lengqidong 记账（凭证=帖 URL 回传，免截图）；Codex 起草时必须在 outbox 稿里写明落地链接全链。

## 链接口径（2026-12-08 起生效，12-07 口径的加强版）

1. **落地链接必须挂对位工具页，不做裸链挂首页**（12-08 起取消"实在无对位页才挂首页"的豁免）。对位表：烂图清理/截图转切割 → `/jpg-to-dxf`；隐私本地处理 → 对应工具页；找不到对位页时先停手报 boss 裁决，不自行退回首页。
2. **UTM 必须带 utm_source=facebook + utm_content 做帖级标记**（这两项为硬下限，缺一打回）：
   `utm_source=facebook&utm_medium=post&utm_campaign=social_coldstart&utm_content={YYYYMMDD}-{主题slug}`
   例：`...&utm_content=20261210-dirty-image-cleanup`
3. 发布后必须把帖 URL 回传，记入本台账——URL 是帖级归因链的最后一环。
4. 不带 utm_content 的帖在 GA4 里只能看到"facebook / post"一团，尖峰来了对不上号——这是本台账要解决的问题。
5. **验收标准**：下次 FB 流量尖峰要能在 GA4 的 utm_content 维度对到具体某帖（借助本台账）；对不上即口径执行失败，倒查哪一环断了（链接没带全 / 帖 URL 未回传 / 台账未记账）。

## 台账

| 日期 | 平台/目标版 | 帖主题 | 落地链接（全链含 UTM） | 帖 URL（凭证） | 首周 GA4 | 备注 |
|---|---|---|---|---|---|---|
| 2026-12-06 | FB 公共主页 | 切片·浏览器本地处理/隐私（源自 dev.to 文章1） | https://cleanpaths.io/ （裸链，无 utm_content） | ✅ `permalink.php?story_fbid=pfbid07ZiXdTxQPsnWHU4FSJiMzmpJEsc4vEoe7fi4mnP4puWCHVucfhn7FcmhUncEyVYhl&id=61597141734724` | 与下行合计 8 sess / 6 engaged（75%） | 帖正文见下「存档」 |
| 2026-12-06 | FB 公共主页 | 切片·烂图清理/截图转切割文件（同上来源） | https://cleanpaths.io/ （裸链，无 utm_content） | ✅ `permalink.php?story_fbid=pfbid02x64T2zaP3dv7eGHbJRiJTytjmBoHaqvi2zg6T1gwCULggGA1YADDbUjxp7jvu2bGl&id=61597141734724` | 同上 | 按新口径此帖应挂 /jpg-to-dxf；两条中一条 UTM 丢失（GA4 呈 facebook.com/referral 4 sess） |
| 2026-12-09 | Hashnode 首篇 | 改写·截图转 Cricut 切割文件（源自 dev.to 文章1） | https://cleanpaths.io/?utm_source=hashnode&utm_medium=article&utm_campaign=geo_articles | ✅ `https://cleanpaths.hashnode.dev/screenshot-to-svg-for-cricut-a-reliable-custom-path` | 待首周 | HTML canonical=`https://cleanpaths.io/`（无 UTM，符合）；正文深链 ✅ **12-15 线上实证已生效**（curl 正文：深链含全 UTM `utm_content=20261209-screenshot-to-svg`，首页链接含 campaign 全串）——12-10 交付的替换串此前已应用，台账原记「生效待 boss 回传」为账本滞后（同 B1-pages 教训：销项前线上实证）；观测点=下次 hashnode sess 的 engaged%（此前 2 sess engaged=0） |
| 2026-12-12 | Medium 首篇（C7） | 改写·截图切割文件 QA 清单（同源自 dev.to 文章1，QA checklist 角度） | https://cleanpaths.io/?utm_source=medium&utm_medium=article&utm_campaign=geo_articles | ✅ `https://medium.com/@gw471210/cricut-svg-from-a-screenshot-a-practical-cut-file-qa-checklist-020f7b37f133` | 待首周 | RSS 核验通过：UTM=medium 无 hashnode 残留、无截图占位、无 frontmatter 泄漏、正文≈1187 词；✅ **12-15 RSS 复核：锚文本已生效**（`a local image-to-cut-file converter` → 全 UTM 链，正文裸 cleanpaths URL 清零）——「已请 boss 编辑修正」实际此前已完成，账本滞后（同 B1-pages/Hashnode 教训：销项前线上实证）；⚠ canonical ✅ **12-15 boss 编辑器目检确认已填 `https://cleanpaths.io/`**——Medium 文章全部收口，无余项 |
| 2026-12-15 | FB 公共主页 | 工单 12-15 帖A·烂图清理（"Just use our logo" phone photo/150px screenshot 角度） | https://cleanpaths.io/jpg-to-dxf/?utm_source=facebook&utm_medium=post&utm_campaign=social_coldstart&utm_content=20261215-dirty-image-cleanup | ✅ `https://www.facebook.com/permalink.php?story_fbid=pfbid0rG4UWYcBQgy9xxZ1AA7TfsNddoZyf9pnyVwUEbzbT8mz8bZRbK68NXZhP1sTyPY2l&id=61597141734724` | 待首周 | 发前修正：删除正文末尾中文「链接：」，保留 URL 单独一行；可选帖B已回传 |
| 2026-12-15 | FB 公共主页 | 工单 12-15 帖B·截图转切割文件（client sends "the logo" as a screenshot 角度） | https://cleanpaths.io/jpg-to-dxf/?utm_source=facebook&utm_medium=post&utm_campaign=social_coldstart&utm_content=20261215-screenshot-to-cutfile | ✅ `https://www.facebook.com/permalink.php?story_fbid=pfbid02uBmiV2vgpnDbpK7TAhAxwku1ioQ1oFg6grmxizd2RV8BVmCp9RAYjhX4nQgXNdXUl&id=61597141734724` | 待首周 | 发前修正：删除正文末尾中文「链接：」，保留 URL 单独一行 |

### 存档：2026-12-06 帖正文（boss 12-08 回传）

**帖① 隐私/本地处理**（链接 ...pfbid07ZiXdTxQP...）：
> Customer artwork can carry more than a logo... CleanPaths processes files locally in your browser. There is no upload to an account or server... Try it with one logo and check the paths before cutting.

**帖② 烂图清理**（链接 ...pfbid02x64T2zaP3...）：
> "Just use our logo" sounds simple until the file arrives as a screenshot... CleanPaths cleans up flat-color logo files, screenshots, and line drawings, then exports SVG or DXF for cutting. Run a small test cut before using customer material.

## 已确认数据快照

- 2026-12-07 GA4 日报（7d）：facebook/post 4 sess（engaged 3）+ facebook.com/referral 4 sess（engaged 3）= **8 sess，75% 参与率，全站最高质量来源**；全部落首页 `/`。
