# 504 分诊批证据速览（2026-12-01，wangduoyu 督办独立复测）

## 1. 7d 复现（11-24T00Z→12-01T01:33Z，GraphQL httpRequestsAdaptiveGroups）
1189/29883 = 3.98%（齿轮检查点 1189/29882，边界差 1 请求）

## 2. 日级分布
日        504   总量   %
11-24    196   6244  3.1
11-25    196   3035  6.5
11-26     89   6171  1.4   ← major 事件日反而最低
11-27    133   6647  2.0   ← 近无事件日仍 2%
11-28     88   1048  8.4
11-29    140   1796  7.8
11-30    316   4188  7.5
12-01     31    754  4.1

## 3. UA 分布（决定性证据）
504:  nginx-ssl early hints 1169 + fl2 early hints 20 = 1189（全覆盖）
全量: nginx-ssl 1818（1686+早期边界）、浏览器族 2.4 万+、curl 8.x（自用脚本）约 1000
浏览器 UA 504 = 0；nginx-ssl 200 仅 517 → 504 率 ~69%

## 4. 504 路径 TOP（/api/* 合计 16、/admin/* 合计 16、内容页 604+）
/ 85、/pricing/ 39、/png-to-dxf/ 34、/jpg-to-dxf/ 25、/jfif-to-jpg/ 25、/pt/ 24 …（全部真实内容页）

## 5. CF 事件核验（cloudflarestatus.com incidents.json）
报告引用 4 起全部属实：11-25 03Z FRA 5xx、11-28 04:45Z Workers Subrequests、11-30 12:30Z+14:08Z R2 500、11-30 23:31Z Workers API
同窗另有 6 起未列：11-24 Durable Objects SEA / R2 South America / Magic Transit major、11-25 R2 APAC / R2 latency、11-26 Dashboard/API major、11-28 Bangkok 5xx / R2 subset

## 6. WAF 拦截上线实测（boss GO 后）
前置基线：nginx-ssl → 200，fl2 → 200
规则后：nginx-ssl → 403，fl2 → 403，浏览器 UA 首页 200、/pricing/ 200
规则集 636949db4e41（http_request_firewall_custom entrypoint），2 条规则：BFM payment-skip（原有，未动）+ Block scanner UAs（新增，enabled）

## 7. 12-04 验收口径
浏览器 UA 504 率 <0.5%（7d）；全量占比转监控指标
