# Wave2 报告 — OI-9 P0 内容批 T4/T5（2026-12-04，落位+gate：chilun；copy：wenshu）

## 落位（extract 双写）
- wenshu C1-C4 封链（design-source 6 文件在树，seal @23:00:56 authorized_drift=5 zip 8a62804e）经 `npm run extract` 落入 src 侧，48 页确定性重生成。
- 逐字验证（禁改写）：C4 home laser 句 / C2 laser LB 深化段+CTA2 H2 / C1 FAQ15+16 / C3 svg 深化段 全部命中且 sentinel 注释在位。

## Gate
`npm run gate` 全绿（TRUTH MANIFEST PASS 51 files、design source in sync、48 routes、frozen copy audit、sentinel audit 双卫、placeholder 零、wenshu +13 audit pins 全过）。

## 上线
`bash deploy.sh`（build 内含 gate）→ wrangler pages deploy 直传 → **Deployment 4245f4d1**（145 files uploaded, 2026-12-04）。

## 生产探针（原文见 probes-raw.txt；raw ×2 = cache-buster 双拉）
1. **首页 → laser**：href="/png-to-dxf-for-laser-cutting/" ×1，HOME_LASER_LINK_P sentinel 在（main 正文 contextual 非 footer/nav）。摘录："…If the next stop is the laser, the PNG to DXF for laser cutting guide covers the LightBurn import, the physical-size check and the R12 decision — before you burn any material…"
2. **laser 重复 H2 归一**：`<h2>` 总数 6，重复 H2 组=0；旧串 "Convert your PNG to DXF now" H2 计数=**1**（原 ×2）；新串 "Turn your PNG into a laser-ready DXF" ×1。
3. **svg-to-jpg 入链**：svg-to-png + screenshot-to-svg 双来源页正文锚链 `SVG to JPG converter → /svg-to-jpg/` 命中 2/2（≥1 处正文 contextual 满足）。
4. **C1-C4 冻结串 raw ×2**：6/6 PASS（C4 home / C2 LB H2 / C2 CTA H2 / C1 FAQ15 / C1 FAQ16 / C3 svg 深化段）。
5. **sitemap 零变化**：URL 数=48；未知路由=0（零新页）；sitemap.ts/robots.ts/route-mapping.json git diff 空。
6. **/png-to-dxf/ FAQPage JSON-LD Question 数**：生产 raw ×2 = **17**（部署直连 4245f4d1 亦 17）。

## ⚠ NEEDS_REVIEW（督办重锚）：探针6 书面预期 15 与实测 17 不符
- 工单口径 "13→15" 为 **12-03 png2dxf-deepen 批的过期增量**（该批 FAQ13/14 laser 两问 13→15，且已上线）。
- 实测事实链：改前 HEAD 源=15、改前生产=15（已验证）、本批 C1 +2 → **17**。逐字落位零改写、audit pins 全绿，17 是封链真源的正确投影。
- 佐证：`git show HEAD:src/content/pages/png-to-dxf.ts` FAQ_RE 匹配=15；生产 bare URL 现值=15。

## 边缘缓存滞后项（非内容缺失，红线内不处理）
- 裸 URL /png-to-dxf/ 短暂命中旧缓存（15 题/无 FAQ15/16）；cache-buster、部署直连、本地构建三方一致=新内容。
- CF 缓存 purge 属 zone 级操作=本批红线（HSTS/BFM/WAF/缓存零接触），未触碰，等待自然过期；如需立即刷新由督办决策。

## 边界自检
零新页 ✓｜sitemap/_routes.json/lang 零变化 ✓｜所有 title 零改动 ✓｜上线=显式 deploy.sh ✓｜未碰兄弟仓库 ✓｜zone 级配置零接触 ✓｜批内单 commit（wenshu 封链+src 落位+证据）✓

## 视觉回归交接（wenshu 预期）
p2d+laser 重锚（新增内容段落），svg-to-jpg 应绿（C3 为段落级文字替换，布局结构未动）。
