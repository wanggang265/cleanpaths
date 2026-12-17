# Bing WMT 侦察 + API 接管实录（2026-12-16）

## 触发
OD-16 终判升级策略（boss BWT 验证+提交）落地当日；日报工单①。

## 关键事实（全部 API/线上实证，无猜测）

1. **boss 老 BWT 账号本就存在**：GetUserSites 返回 aitoolpeek.com / netlify 旧站 / cleanpaths.io 三站全 IsVerified=true——「官方入口缺失」诊断（geo-bing-wmt-guide.md 前提）**作废**。boss 12-16 生成 API key 并提供（已落盘 ~/.cleanpaths/bing-wmt.env，权限600；聊天中暴露过，可后台 regenerate 轮换）。
2. **曾入索引后被剔除**：GetQueryStats（68 天窗口）实证 10-30 起有展现（'png to dxf converter free' 等），**11-06 单日 ~25 次展现（'png to dxf' 9 次）后归零至今**——与 12-01/12-10/12-15 三点 DFS site:=0 吻合。真问题=收录后 drop，非入口缺失。
3. **根病证据**：GetLinkCounts = `{"Links":[],"TotalPages":0}`——Bing 视角零入链。与 cleanpaths SEO 主诊断（外链权重缺口）同源；W2 目录批量+外链计划即对症治疗（Bing 对目录站抓取频率高于 Google，OD-16 备选路径）。
4. **47 vs 50 口径修正**：线上 sitemap.xml 实际 **47 条**（curl 计数），含 B1 两页 jpg-to-svg / image-to-svg（grep 实证在列）。Bing「已发现 47」分毫不差。此前「sitemap 48→50」为路由数≠sitemap 数的口径误记。
5. **boss 的手动提交属重复动作**：GetFeeds Submitted 时间戳=12-16 深夜，但 boss 目检「提交前已有数据」——GSC 导入自动搬移 sitemap 所致。重复提交无害（幂等）。
6. **无 CF 拦截**：robots.txt 全放行；bingbot/googlebot/浏览器三 UA curl 首页全 200。
7. **配额实况**：GetUrlSubmissionQuota = 100/天、1600/月（guide 写「10/天」为估算，实际宽裕 10 倍）。

## 已执行动作（服务器侧，零 boss UI）

- **SubmitUrlBatch 深度提交 5 条**（响应 `{"d":null}`=受理）：`/`、`/png-to-dxf/`、`/jpg-to-dxf/`、`/svg-to-dxf-converter/`、`/screenshot-to-svg/`（严格取自 sitemap 实际清单，不猜 slug；jpeg-to-dxf 不在 sitemap 未提交）
- BWT API key 落盘 `~/.cleanpaths/bing-wmt.env`；Bing 侧后续操作全部 API 化，boss 免 UI

## T+7 复查口径（12-23，接进日报 cron 或手动）

三源对照：① GetQueryStats（展现是否恢复）② DFS site:（收录计数）③ GetFeeds/GetCrawlStats（抓取量）。判读：展现恢复=深度提交见效；仍零=等 W2 外链信号积累，不追加动作（Bing 冷启动本就数周级）。
