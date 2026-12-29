#!/usr/bin/env python3
"""站点 SEO / GEO 自检：canonical、hreflang、JSON-LD、标题描述长度、内链断链、sitemap 覆盖、重复标题。"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
BASE = "https://dcdc.kjpwr.com"


def main():
    if not DIST.exists():
        print("dist 不存在，先运行 python3 scripts/build.py")
        return 1
    pages = sorted(p for p in DIST.rglob("*.html"))
    errors, warns = [], []
    titles = Counter()
    ids = set()
    sm_txt = ""
    sm = DIST / "sitemap.xml"
    for sf in sorted(DIST.glob("sitemap*.xml")):
        ids |= set(re.findall(r"<loc>([^<]+)</loc>", sf.read_text(encoding="utf-8")))
    for f in pages:
        rel = f.relative_to(DIST).as_posix()
        base = rel[:-10].rstrip("/")
        url = BASE + "/" + (base + "/" if base else "")
        if rel != "index.html" and url not in ids and not rel.startswith("en/"):
            warns.append(f"sitemap 未收录: {rel}")
        h = f.read_text(encoding="utf-8", errors="ignore")
        if 'rel="canonical"' not in h:
            errors.append(f"缺 canonical: {rel}")
        if 'hreflang="en"' not in h and 'hreflang="zh' not in h:
            warns.append(f"缺 hreflang: {rel}")
        if "application/ld+json" not in h:
            errors.append(f"缺 JSON-LD: {rel}")
        if "localhost" in h or "__CONTENT_PLACEHOLDER__" in h:
            errors.append(f"占位内容: {rel}")
        t = re.search(r"<title>([^<]*)</title>", h)
        if t:
            n = len(t.group(1))
            titles[t.group(1)] += 1
            if n < 10:
                warns.append(f"标题过短({n}): {rel}")
            if n > 70:
                warns.append(f"标题过长({n}): {rel}")
        else:
            errors.append(f"缺 title: {rel}")
        d = re.search(r'<meta name="description" content="([^"]*)"', h)
        if d:
            n = len(d.group(1))
            if n < 50 or n > 200:
                warns.append(f"描述长度异常({n}): {rel}")
        else:
            errors.append(f"缺 description: {rel}")
        for link in re.findall(r'href="([^"#?]+\.html|[^"#?]+/)"', h):
            if link.startswith(("http", "//", "mailto:", "tel:")):
                continue
            tgt = (DIST / link.lstrip("/")).resolve() if link.startswith("/") else (f.parent / link).resolve()
            if link.endswith("/"):
                tgt = (tgt / "index.html").resolve()
            if not tgt.exists() and not (tgt.parent / "index.html").exists():
                warns.append(f"疑似断链 {link} ← {rel}")

    dup = [(t, c) for t, c in titles.items() if c > 1]
    print(f"pages={len(pages)} sitemap={len(ids)} errors={len(errors)} warns={len(warns)} dup_titles={len(dup)}")
    for e in errors[:30]:
        print("ERR ", e)
    for w in warns[:20]:
        print("WARN", w)
    for t, c in dup[:10]:
        print(f"DUP  x{c} {t[:60]}")
    out = ROOT / "data" / "seo_audit.json"
    out.write_text(json.dumps({"pages": len(pages), "sitemap": len(ids), "errors": errors, "warns": warns,
                               "dup_titles": [{"title": t, "n": c} for t, c in dup]}, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
