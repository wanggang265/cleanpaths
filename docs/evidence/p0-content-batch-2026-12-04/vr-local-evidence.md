# Wave2 本地 VR diff-mode 取证（2026-12-04，chilun，@commit 3f0cb7e 工作树）
# CI visual-regression job failure 归因证据 — node scripts/visual-regression.cjs（默认 diff 模式）
# 基线锚 949473f；阈值 CH_TOL=24 / RATIO_TOL=0.004（未调改）

## 结构闸（全部干净）
- A overflow: 9/9 PASS — scrollWidth==clientWidth @360/768/1024 × home/p2d/laser（零横向溢出）
- B grid-squeeze: 3/3 PASS — 768 档网格 min(width)>=160px（零挤压）

## C 像素闸: 9/9 FAIL — 全部为 dimensions differ（页面增高，无横向位移/挤压/溢出伴随）
- home-360: 9624→9764 (+140) | home-768: 7621→7715 (+94) | home-1024: 6005→6071 (+66)   ← C4 新段落
- p2d-360: 10120→10334 (+214) | p2d-768: 7970→8100 (+130) | p2d-1024: 6580→6710 (+130)  ← C1 FAQ+2
- laser-360: 7662→9117 (+1455) | laser-768: 5378→6265 (+887) | laser-1024: 4874→5723 (+849) ← C2 深化段

## 结论
- 9 张 FAIL 均为冻结内容新增导致的纯纵向增长 = 督办预告的「重锚」预期形态（工单写 p2d+laser，实测 home 因 C4 同增，3 路由 9 张全需重锚）。
- 无意外布局破坏（A/B 12/12 PASS）；重锚动作 = `node scripts/visual-regression.cjs --update-baseline`，
  按脚本规约须「工作树净 + HEAD 已核销」人工执行 → 留待督办核销后执行（本批不擅自重锚）。
- svg-to-jpg 不在 3×3 截图矩阵内（矩阵=home/p2d/laser，禁扩）。
