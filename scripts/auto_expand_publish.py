# -*- coding: utf-8 -*-
"""自动扩词与发布：从产品/文章内容库挑选未发布项，生成扩词表并写入 data/auto_content.json。

生成规则参考 GitHub 上的以下 Skill：
- inhouseseo/superseo-skills: keyword-deep-dive / topic-cluster-planning / content-brief /
  write-content / featured-snippet-optimizer
- zubair-trabzada/geo-seo-claude: geo-content / geo-schema
核心口径：先意图分类，再按产品电压组合或专题簇承接；文章给直接回答、参数/步骤表、
FAQ、内链与 TechArticle/FAQPage 结构化数据；产品页补齐直接回答与选型参数。

用法：
  python3 scripts/auto_expand_publish.py                  # 默认新增 24 个产品、4 篇中文、2 篇英文
  python3 scripts/auto_expand_publish.py --products 8 --zh-articles 1 --en-articles 1
"""
import argparse
import base64
import csv
import gzip
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "scripts"))
from site_core import all_combos  # noqa
from dcdc_extra_products import PAIRS  # noqa

AUTO = ROOT / "data" / "auto_content.json"
STATE = ROOT / "data" / "auto_expand_state.json"
KW_OUT = ROOT / "data" / "auto_expanded_keywords.csv"
KBANK = ROOT / "content" / "auto_article_bank.json"
PBANK = ROOT / "content" / "auto_product_bank.json"
ORIG_KW = ROOT.parent / "keywords.csv"


def load(path, default):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def kw_rows_for_product(vin, vout, lang, idx):
    up = vout > vin
    direction = "升压" if up else "降压"
    dir_en = "step-up" if up else "step-down"
    prefix = "/en/products/" if lang == "英文" else "/products/"
    target = f"{prefix}dc{vin}v-to-dc{vout}v-{dir_en}/"
    if lang == "中文":
        kws = [
            f"DC{vin}V转DC{vout}V", f"DC{vin}V转DC{vout}V电源", f"{vin}V转{vout}V电源模块",
            f"{vin}V转{vout}V直流变换器", f"{vin}v转{vout}v转换器", f"{vin}V转{vout}V开关电源",
            f"{vin}V转{vout}V{direction}模块", f"{vin}V转{vout}V电源选型", f"{vin}V转{vout}V接线图",
            f"{vin}V转{vout}V电源厂家", f"{vin}V转{vout}V直流电源定制", f"{vin}V转{vout}V电源价格",
        ]
        meta = ("电压转换词", "规格组合词", "产品选型", "高")
    else:
        kws = [
            f"{vin}V to {vout}V DC-DC converter", f"{vin}V to {vout}V {dir_en} converter",
            f"{vin}V to {vout}V power supply", f"{vin}V to {vout}V {'boost' if up else 'buck'} converter",
            f"{vin}V to {vout}V DC converter module", f"{vin}V to {vout}V converter manufacturer",
            f"{vin}V to {vout}V converter selection", f"{vin}V to {vout}V DC power supply",
        ]
        meta = ("电压转换词", "规格组合词", "产品选型", "高")
    out = []
    for i, kw in enumerate(kws):
        out.append({"关键词": kw, "语言": lang, "关键词分类": meta[0], "主题/产品线": f"{vin}V转{vout}V{dir_en}",
                    "关键词类型": meta[1], "搜索意图": meta[2], "来源": "自动扩词（产品电压组合）", "出现次数": 1,
                    "触发种子词": f"{vin}V转{vout}V", "建议承接页": target, "站点已有精准页": "是",
                    "相关度": meta[3], "分类结果": "新增产品页", "状态": "已发布"})
    return out


def kw_rows_for_article(a, lang):
    target = f"/en/tech/{a['slug']}/" if lang == "英文" else f"/tech/{a['slug']}/"
    out = []
    for kw in a.get("keywords", []):
        out.append({"关键词": kw, "语言": lang, "关键词分类": "技术选型词/行业应用词", "主题/产品线": a.get("cat", ""),
                    "关键词类型": "长尾词", "搜索意图": "技术/选型解答", "来源": "自动扩词（专题簇）", "出现次数": 1,
                    "触发种子词": a.get("primary", ""), "建议承接页": target, "站点已有精准页": "是",
                    "相关度": "高", "分类结果": "新增文章页", "状态": "已发布"})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--products", type=int, default=24)
    ap.add_argument("--zh-articles", type=int, default=4)
    ap.add_argument("--en-articles", type=int, default=2)
    args = ap.parse_args()

    auto = load(AUTO, None)
    if auto is None:
        _gz = ROOT / "data" / "auto_content.json.gz.b64"
        auto = json.loads(gzip.decompress(base64.b64decode(_gz.read_text(encoding="ascii").strip())).decode("utf-8")) if _gz.exists() else {"products": [], "zh_articles": [], "en_articles": {}}
    auto.setdefault("products", [])
    auto.setdefault("zh_articles", [])
    auto.setdefault("en_articles", {})
    state = load(STATE, {"published_products": [], "published_zh_articles": [], "published_en_articles": [], "runs": []})
    bank_products = load(PBANK, [])
    bank_articles = load(KBANK, {"zh": [], "en": {}})

    base = set(all_combos())
    have_pairs = base | set(PAIRS) | {(p["vin"], p["vout"]) for p in auto["products"]}
    added_products = []
    for p in bank_products:
        if len(added_products) >= args.products:
            break
        pair = (int(p["vin"]), int(p["vout"]))
        if pair in have_pairs or pair[0] == pair[1]:
            continue
        item = dict(p)
        item["published"] = date.today().isoformat()
        auto["products"].append(item)
        have_pairs.add(pair)
        state["published_products"].append({"vin": pair[0], "vout": pair[1], "date": item["published"]})
        added_products.append(pair)

    added_zh = []
    have_zh = {a["slug"] for a in auto["zh_articles"]}
    for a in bank_articles.get("zh", []):
        if len(added_zh) >= args.zh_articles:
            break
        if a["slug"] in have_zh:
            continue
        a = dict(a); a["date"] = date.today().isoformat()
        auto["zh_articles"].append(a); have_zh.add(a["slug"])
        state["published_zh_articles"].append({"slug": a["slug"], "date": a["date"]})
        added_zh.append(a["slug"])

    added_en = []
    have_en = set(auto["en_articles"].keys())
    for slug, a in bank_articles.get("en", {}).items():
        if len(added_en) >= args.en_articles:
            break
        if slug in have_en:
            continue
        a = dict(a); a["date"] = date.today().isoformat(); a["slug"] = slug
        auto["en_articles"][slug] = a; have_en.add(slug)
        state["published_en_articles"].append({"slug": slug, "date": a["date"]})
        added_en.append(slug)

    save(AUTO, auto)
    state["last_run"] = date.today().isoformat()
    state["runs"].append({"date": state["last_run"], "products": len(added_products), "zh": len(added_zh), "en": len(added_en)})
    save(STATE, state)

    # 扩词表：所有自动内容（含历史批次）重新生成，去重并排除原始关键词表已有词
    existing = set()
    if ORIG_KW.exists():
        with ORIG_KW.open(encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                if r.get("关键词"):
                    existing.add(r["关键词"].strip().lower())
    rows, seen = [], set()
    for p in auto["products"]:
        for lang, n in (("中文", 12), ("英文", 8)):
            for row in kw_rows_for_product(p["vin"], p["vout"], lang, 0):
                key = (row["关键词"].strip().lower(), row["语言"])
                if key in seen or row["关键词"].strip().lower() in existing:
                    continue
                seen.add(key); rows.append(row)
    for a in auto["zh_articles"]:
        for row in kw_rows_for_article(a, "中文"):
            key = (row["关键词"].strip().lower(), row["语言"])
            if key in seen or row["关键词"].strip().lower() in existing:
                continue
            seen.add(key); rows.append(row)
    for slug, a in auto["en_articles"].items():
        a.setdefault("slug", slug)
        for row in kw_rows_for_article(a, "英文"):
            key = (row["关键词"].strip().lower(), row["语言"])
            if key in seen or row["关键词"].strip().lower() in existing:
                continue
            seen.add(key); rows.append(row)
    cols = ["序号", "关键词", "语言", "关键词分类", "主题/产品线", "关键词类型", "搜索意图", "来源", "出现次数", "触发种子词", "建议承接页", "站点已有精准页", "相关度", "分类结果", "状态"]
    with KW_OUT.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for i, r in enumerate(rows, 1):
            r["序号"] = i; w.writerow(r)
    print(f"added products={len(added_products)} zh_articles={len(added_zh)} en_articles={len(added_en)}")
    print("total auto products=%d zh=%d en=%d keywords=%d" % (len(auto["products"]), len(auto["zh_articles"]), len(auto["en_articles"]), len(rows)))
    print("pairs:", added_products)
    print("zh:", added_zh)
    print("en:", added_en)


if __name__ == "__main__":
    main()
