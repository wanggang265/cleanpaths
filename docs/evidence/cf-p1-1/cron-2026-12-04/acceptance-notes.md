# 12-04 静态缓存 T+7 验收取证（督办 cron，只读，零规则改动）

**工单**：cleanpaths.io 12-04 静态缓存 T+7 验收（OD-14）
**口径真源**：docs/cache-rules-spec.md §6（zone 级 `httpRequestsAdaptiveGroups` cacheStatus：`hit+revalidated+expired` 占比 ≥80%；基线 28% = §1.2）
**窗口**：2026-12-01T00:00:00Z ~ 2026-12-04T02:02Z（R2 上线 11-27 起算 T+7）
**红线遵守**：全部请求 = GET /zones + GraphQL 查询 + curl HEAD 探针，零规则改动；token 零回显零落盘。

## 判定：FAIL（29.1% vs ≥80%）

| cacheStatus | count（CF 采样量化值） | 占比 |
|---|---|---|
| hit | 1,140 | 15.0% |
| expired | 711 | 9.4% |
| revalidated | 354 | 4.7% |
| **good 合计** | **2,205 / 7,577** | **29.1%** |
| dynamic | 3,155 | 41.6% |
| miss | 1,770 | 23.4% |
| none | 282 | 3.7% |
| bypass | 165 | 2.2% |

Daily（good 占比）：12-01 24.5% → 12-02 34.4% → 12-03 33.1% → 12-04(至02Z) 53.2%。

## 深钻归因（四桶分解）

1. **扫描器 404 噪音 ≈2,248（占 zone 流量 ~30%，dynamic 桶的 71%）**：/.env 系列、/.git/config、wp-login.php 等，OD-10 追记同源生态。结构性不可缓存，且不是本规则域。
2. **index.txt 家族（Next.js RSC payload）620 次，100% DYNAMIC（占 zone ~8%）**：`/cookies/index.txt` live 探针 200 text/plain max-age=0 DYNAMIC 实证。真实覆盖缺口：R1 实现表达式 `ends_with("/")`（W1 语法改 contains→ends_with）盖不住带点路径，R2/R4 均不匹配 → 落回 Pages 默认。11-24 草稿 R1 的 `contains(path,".")` 排除项语义即"带点路径不归 HTML 规则"，index.txt 是该排除的最大附带受害者。
3. **HTML 尾斜杠桶 2,426 次，good=46.5%**（hit 481 / expired 691 / miss 1,094 / none 212 / bypass 32 / dynamic 8）：R1 生效正面实证——HTML 从全 DYNAMIC（基线 55%）降到 proxy 桶内 dynamic 仅 8 次（0.3%）；miss/expired 主导 = 低流量 × 多 colo × 300s TTL 的结构性结果（每 colo 独立缓存，单页相邻请求间隔 > TTL 即 MISS/EXPIRED）。cf-ray 佐证：6 连探 /pricing/ 命中 LAX/PDX/BOS 三个 colo，各 colo fill 后 HIT+age≤TTL 行为正常。
4. **static（/_next/static）961 次，good=65.2%**（hit 627 / miss 333 / revalidated 0）：R2 生效实证——基线 revalidated 26% → 0（immutable 转化达成，26%→hit 迁移如 spec §3-R2 预期）；miss 主因 = 窗口内 6 次部署（7d1831fa/17fe7e3e/25e191d8/c5851326/b91cfa9e/164fad08）触发 Pages 部署资产清缓存 → 全量冷填充（shared chunk 3017/1419 各 18-19 次 miss + 长尾 page-*.js 每次 1-3 次）。

## 探针口径（spec §6 HTML 三页 ×3）

| 页面 | 探针序列 | 严格 HIT≥2/3 |
|---|---|---|
| `/` | EXPIRED / EXPIRED / HIT(age 4) | 1/3 未过 |
| `/pricing/` | MISS / EXPIRED / HIT(age 4)；复测 6 连发 4 HIT+1 MISS+1(age 30 HIT) | 1/3 未过 |
| `/pt/jfif-para-jpg/` | MISS / EXPIRED / MISS | 0/3 未过 |

注：EXPIRED = 边缘 stale-while-revalidate（缓存过资格但过 TTL），非 DYNAMIC——缓存管道在工作，是 300s TTL vs 请求间隔的错配。

## 附带发现（移交 OD-10 线，本单不裁）

trailing-slash 504 簇 427 次（12-01 186 / 12-02 28 / 12-03 208 / 12-04 5），路径为真实内容页（/svg-to-jpg/ ×26、/pt/* 族 ×40+）——与 12-03 三连部署传播窗口重合，疑似部署期 origin 抖动而非 OD-10 已封 UA 段；建议 OD-10 12-04 新口径验收时交叉核对此簇。

## 口径修订提案（归 boss/督办裁决，本单不改口径不改规则）

zone-wide ≥80% 在「扫描器 404 占 30% + 多 colo 低流量 HTML」结构下不可达。可选项：
- A：剔除 404/扫描器流量后复算（404 桶独立于缓存资格，且为 OD-10 封禁域）
- B：静态桶（_next/static）单列 ≥80% + HTML 探针口径为主（spec §6 HTML 行已有探针先例）
- C：修 index.txt 覆盖缺口（新增规则或扩 R1 表达式，预计 zone +8pp；属规则改动需另单）

## 证据文件清单（本目录）

- step-a-acceptance.py + q1~q6 JSON：主口径 + 桶分解 + MISS/dynamic TOP
- step-b-followup.py + q3fix/q7/q8/q9 JSON：index.txt 家族定性 + HTML proxy
- step-c-drill.py + q10~q13 JSON：dynamic 404 归因 + static miss 冷填充 + 504 簇
- 已知 schema 记录：`clientRequestPath_nlike` 为非法 filter arg（q3 首版报错留证）；GraphQL count 为 CF 采样量化值（q9 全 100 倍数），占比口径不受影响（与 spec 基线同 dataset 同口径）

## token 事实记档

`/home/ubuntu/.cloudflare/api-token.pages`（ID 944f32f6）为 7 月旧 token，无 zone scope（/zones 列表空）；实际使用 `/home/ubuntu/.cloudflare/api-token`（ID 9775632c）= spec 前置校验同一把 ✓（verify 端点双验，README.md L73 一致）。
