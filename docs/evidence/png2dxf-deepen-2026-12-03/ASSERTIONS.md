# png2dxf-deepen production assertions (2026-12-03)

deploy: 17fe7e3e (https://17fe7e3e.cleanpaths.pages.dev), prod = cleanpaths.io
口径: prod raw 与部署产物 out/ 计数一致 + body-context 探针（免疫 nav/footer/RSC 副本）

- [PASS] P0 prod == deployed artifact (count-identical on 8 probes) — all probe counts equal
- [PASS] A1 H2 in body section — skeleton byte-present
- [PASS] A1 USE1 h3 body x1 — body <h3> count=1
- [PASS] A1 USE2 h3 body x1 — body <h3> count=1
- [PASS] A1 USE3 h3 body x1 — body <h3> count=1
- [PASS] A2 FAQ13 body summary x1 — body count=1 (placeholder comment renders verbatim)
- [PASS] A2 FAQ14 body summary x1 — body count=1
- [PASS] A2 schema Questions = 15 (13->15) — Question=15
- [PASS] A3 card1 -> laser guide — anchor+text byte-present
- [PASS] A3 card2 -> jpg-to-dxf — anchor+text byte-present
- [PASS] A3 card3/FAQ14 -> embroidery — both anchors byte-present
- [PASS] A4 mother zero logo-to-dxf — count=0
- [PASS] A4 laser zero logo-to-dxf — count=0
- [PASS] A4 PT zero batch strings — no leak
- [PASS] B laser FLOW S1 contextual anchor in <ol class=steps> — S1 anchor in steps ol
