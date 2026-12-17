#!/usr/bin/env python3
"""
gsc-weekly-baseline.py — cleanpaths.io GSC API 周基线（教练锚文本收拢裁决的观察工具）

用途：
  每周拉一次 GSC searchanalytics，产出 query / page / query×page 三层基线，
  重点核对教练裁决的锚文本词组 → 目标页归属（jpg/svg→正确页、jpeg/image/photo→jpg 承接、
  logo→png+jpg 借力、PT 组→/pt/* 页），验证 301 收口 + 锚文本收拢的 2-4 周观察窗。

凭据：service account JSON at ~/.cleanpaths/gsc-sa.json（Search Console 添加 SA 为 Full 用户）
输出：/home/ubuntu/demand-signals/cleanpaths-gsc/baseline-<YYYY>-W<NN>.{json,csv,md}
退出码：0=成功 2=凭据缺失（等待配置，cron 下周自动重试）

用法：
  python3 scripts/gsc-weekly-baseline.py            # 正常跑
  python3 scripts/gsc-weekly-baseline.py --dry-run  # 无凭据干跑，打印查询计划
"""
import json, csv, sys, os, datetime, argparse

SITE = "https://cleanpaths.io/"  # URL 前缀属性：SA 已在 2026-12-17 获 siteFullUser（sc-domain 属性未授权给 SA；站点 canonical 单一 host，数据等价）
# 复用 12-05 GA4 日报的 SA 密钥（GSC/GA4 共用服务账号机制，boss 无需重复建号/下载）
KEY_PATH = "/home/ubuntu/.ga4/cleanpaths-ga4-readonly.json"  # 绝对路径：Hermes 里 ~ 展开为 profile home（skill §6 坑）
OUT_DIR = "/home/ubuntu/demand-signals/cleanpaths-gsc"

# 教练裁决锚文本词组 → 期望承接页（词→页归属核对表）
ANCHOR_TARGETS = {
    "en": {
        "jpg to dxf": "/jpg-to-dxf/",
        "jpg to dxf converter": "/jpg-to-dxf/",
        "svg to dxf": "/svg-to-dxf-converter/",
        "svg to dxf converter": "/svg-to-dxf-converter/",
        "jpeg to dxf": "/jpg-to-dxf/",          # 301 承接（旧 /jpeg-to-dxf/ 已收口）
        "image to dxf": "/jpg-to-dxf/",         # 同上
        "photo to dxf": "/jpg-to-dxf/",         # 同上
        "logo to dxf": "/png-to-dxf/",          # 借力 png 页 logo 段 + jpg 页 FAQ（不加新页）
        "png to dxf": "/png-to-dxf/",
        "png to dxf converter": "/png-to-dxf/",
        "png to dxf for laser cutting": "/png-to-dxf-for-laser-cutting/",
    },
    "pt": {
        "jpg para dxf": "/pt/jpg-para-dxf/",
        "svg para dxf": "/pt/svg-para-dxf/",
        "jpeg para dxf": "/pt/jpg-para-dxf/",   # PT 同义页收口裁决落地后核对
        "imagem para dxf": "/pt/jpg-para-dxf/",
        "foto para dxf": "/pt/jpg-para-dxf/",
        "png para dxf": "/pt/png-para-dxf/",
    },
}


def week_stamp(d):
    iso = d.isocalendar()
    return f"{iso[0]}-W{iso[1]:02d}"


def dry_run(end, start):
    print(f"[DRY-RUN] 凭据: {KEY_PATH} ({'存在' if os.path.exists(KEY_PATH) else '缺失—boss 配置后生效'})")
    print(f"[DRY-RUN] 站点: {SITE}  窗口: {start} ~ {end} (28d)")
    for dim in ("query", "page", "query,page"):
        print(f"  - dims={dim} rowLimit=25000")
    print(f"输出目录: {OUT_DIR}/baseline-{week_stamp(datetime.date.fromisoformat(end))}.json|csv|md")
    print("核对表词组:", sum(len(v) for v in ANCHOR_TARGETS.values()), "组")
    return 2 if not os.path.exists(KEY_PATH) else 0


def fetch(client, dims, start, end):
    rows, token = [], None
    while True:
        body = {
            "startDate": start, "endDate": end,
            "dimensions": dims.split(","), "rowLimit": 25000,
            "dataState": "final",
        }
        if token:
            body["startRow"] = token
        r = client.searchanalytics().query(siteUrl=SITE, body=body).execute()
        got = r.get("rows", [])
        rows.extend(got)
        if len(got) < 25000:
            break
        token = len(rows)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    end = (datetime.date.today() - datetime.timedelta(days=2)).isoformat()   # GSC 延迟 2-3 天
    start = (datetime.date.today() - datetime.timedelta(days=30)).isoformat()

    if args.dry_run:
        sys.exit(dry_run(end, start))

    if not os.path.exists(KEY_PATH):
        print(f"[WAIT] GSC service account key 未就绪: {KEY_PATH}")
        print("[WAIT] boss 任务卡 5 步完成后自动生效（cron 周一重试）")
        sys.exit(2)

    from google.oauth2 import service_account
    from googleapiclient.discovery import build

    creds = service_account.Credentials.from_service_account_file(
        KEY_PATH, scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
    client = build("searchconsole", "v1", credentials=creds, cache_discovery=False)

    os.makedirs(OUT_DIR, exist_ok=True)
    stamp = week_stamp(datetime.date.fromisoformat(end))
    data = {"site": SITE, "window": [start, end], "stamp": stamp}

    for name, dims in (("queries", "query"), ("pages", "page"), ("query_page", "query,page")):
        rows = fetch(client, dims, start, end)
        data[name] = [
            {"keys": r["keys"], "clicks": r.get("clicks", 0), "impressions": r.get("impressions", 0),
             "ctr": r.get("ctr", 0), "position": r.get("position", 0)} for r in rows]
        print(f"  {name}: {len(rows)} rows")

    # 锚文本归属核对
    audit = []
    ql = {tuple(r["keys"])[0].lower(): r for r in data["queries"]}
    for lang, table in ANCHOR_TARGETS.items():
        for q, expect in table.items():
            hits = {k: v for k, v in ql.items() if q in k}
            audit.append({"lang": lang, "target_query": q, "expect_page": expect,
                          "variants_found": len(hits),
                          "total_clicks": sum(h["clicks"] for h in hits.values()),
                          "total_impressions": sum(h["impressions"] for h in hits.values()),
                          "detail": [{"variant": k, "clicks": h["clicks"], "impressions": h["impressions"],
                                      "position": round(h["position"], 1)} for k, h in
                                     sorted(hits.items(), key=lambda x: -x[1]["impressions"])[:8]]})
    data["anchor_audit"] = audit

    base = os.path.join(OUT_DIR, f"baseline-{stamp}")
    with open(base + ".json", "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    with open(base + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["type", "key1", "key2", "clicks", "impressions", "ctr", "position"])
        for typ in ("queries", "pages", "query_page"):
            for r in data[typ]:
                k = r["keys"] + [""] * (2 - len(r["keys"]))
                w.writerow([typ, k[0], k[1], r["clicks"], r["impressions"], round(r["ctr"], 4), round(r["position"], 1)])

    # markdown 汇总（含锚文本审计表）
    lines = [f"# GSC 周基线 {stamp}（{start}~{end}）", "",
             f"- queries {len(data['queries'])} / pages {len(data['pages'])} / q×p {len(data['query_page'])}",
             "", "## 锚文本归属核对", "", "| 词组 | 期望页 | 变体数 | 点击 | 展示 |", "|---|---|---|---|---|"]
    for a in audit:
        lines.append(f"| {a['target_query']} ({a['lang']}) | {a['expect_page']} | {a['variants_found']} | {a['total_clicks']} | {a['total_impressions']} |")
    top = sorted(data["queries"], key=lambda r: -r["impressions"])[:25]
    lines += ["", "## Top 25 展示词", "", "| 词 | 点击 | 展示 | 位次 |", "|---|---|---|---|"]
    for r in top:
        lines.append(f"| {r['keys'][0]} | {r['clicks']} | {r['impressions']} | {round(r['position'],1)} |")
    with open(base + ".md", "w") as f:
        f.write("\n".join(lines))

    print(f"DONE → {base}.md")
    bad = [a for a in audit if a["total_impressions"] > 50 and a["variants_found"] == 0]
    if bad:
        print("⚠ 目标词展示>50 但零变体命中（可能词表拼写需核对）:", [b["target_query"] for b in bad])


if __name__ == "__main__":
    main()
