# 借势周巡日志（patrol log）

每周一灯塔扫描后追加本文件；裁决由王多鱼周一 10:45 cron 读取。
格式规范与命中三标准见同目录 `weekly-patrol-sop-v1.md`。

验证期：2026-12-14 首巡 ~ 2026-01-09（达标口径：月命中 ≥2 且借势动作产生流量/互动）。

---

### 2026-12-14 周巡

> 备注：cron 10:00 首跑 120s 超时被杀（根因：Reddit 段 sleep 15s×14 词 + 300s 预算，脚本整体需 ~6min）；灯塔手动补跑完成。④ r/privacy 整段及 r/cricut 4 关键词（update/offline/svg/crushsvg）arctic-shift 持续 422 限流，按 SOP 记 FETCH-ERROR 跳过，手动补扫 3 词仍 422。

1. **Cricut "Design help" admitting design space is bad (and other criticism)**
   - 来源：Reddit r/cricut（arctic-shift）
   - 日期：2026-12-13（1 天，窗口内）
   - 对位页建议：`/for/cricut-sellers`（A 路增强候选）
   - 一句话桥：Cricut 官方「设计助手」都在帖里承认 Design Space 难用 → 用户想绕开 Design Space，需要本地把 PNG/JPG 转成干净 SVG/DXF 再导入切割的工具。
   - 链接：reddit.com/r/cricut/comments/1yjx84o/

2. **Frustrated with cancelation policy**
   - 来源：Reddit r/cricut（arctic-shift）
   - 日期：2026-12-08（6 天，窗口内）
   - 对位页建议：`/for/cricut-sellers` + pricing 免费额度口径（A 路增强候选）
   - 一句话桥：用户被 Cricut Access 退订政策惹恼、退订订阅 → 需要不依赖订阅、本地运行的 SVG/DXF 转换工具继续出切割文件。
   - 链接：reddit.com/r/cricut/comments/1yg38j4/

（其余 13 源本周无满足三标准的命中项；③ Chrome/web.dev 源最新条目均为 9-10 月，超窗。）

---

## 执行备注（2026-12-14，王多鱼 · 预检后台复核）

- **arctic-shift 422 = 速率型限流，非源死亡**。实证：同轮 r/cricut 中 policy/update/svg 词成功返回（含新帖 Cricut Update Glitch 12-07），design space/subscription/price/offline 词 422。结论：关键词间隔太密被掐。
- 下周巡检建议：Reddit 段 sleep 15s → 25-30s，或把 14 词拆两批错峰跑；422 重试等待从 30s 提到 60s。
- cron script 超时已在灯塔 profile config.yaml 加 script_timeout_seconds: 480（2026-12-14 修复，仅灯塔生效），下周一巡检不会再撞 120s 上限。
- 若加大间隔后 422 仍持续 ≥2 周 → 上报 boss 裁决是否降频/换源。
