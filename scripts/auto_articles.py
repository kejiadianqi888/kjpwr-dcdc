# -*- coding: utf-8 -*-
"""渲染 data/auto_content.json 中的自动扩词专题文章，并重建技术资料列表页、补充 llms.txt。"""
import base64
import gzip
import json
from pathlib import Path
from site_core import D, BASE, OUT, PAGES, esc, layout, banner_block, reg, slug_of, name_zh
from dcdc_seo_zh import ZH_ARTICLES
from dcdc_seo_en import EN_ARTICLES
from build_seo_content import article_zh, article_en

_ROOT = Path(__file__).resolve().parent.parent


def _load_auto():
    p = _ROOT / "data" / "auto_content.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    p = _ROOT / "data" / "auto_content.json.gz.b64"
    if p.exists():
        return json.loads(gzip.decompress(base64.b64decode(p.read_text(encoding="ascii").strip())).decode("utf-8"))
    return {}


_AUTO = _load_auto()
AUTO_ZH = list(_AUTO.get("zh_articles", []))
AUTO_EN = dict(_AUTO.get("en_articles", {}))
EN_ALL = dict(EN_ARTICLES); EN_ALL.update(AUTO_EN)


def rebuild_zh():
    p = "/tech/"
    PAGES[:] = [x for x in PAGES if x["loc"] != BASE + p]
    cards = "".join(f'<a class="card" href="/tech/{a["slug"]}/"><span class="tag">{esc(a["cat"])}</span><h3>{esc(a["title"])}</h3><p>{esc(a["desc"])}</p></a>' for a in list(D.TECH) + list(ZH_ARTICLES) + AUTO_ZH)
    body = banner_block(p, "DC/DC 技术资料", "选型、拓扑、散热、接线验收与安规，写给现场工程师的直流变换知识库。", [("首页", "/"), ("技术资料", None)], "banner-news.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("zh", p, "DC/DC技术资料_直流变换器选型_拓扑_散热_接线验收_科嘉电气", "DC/DC直流变换电源技术资料：选型七步法、Boost与Buck对比、隔离与非隔离、效率与散热降额、接线验收、高压安规与纹波测量。", body)
    reg("zh", p, "技术资料", "hub", "0.8")


def rebuild_en():
    p = "/en/tech/"
    PAGES[:] = [x for x in PAGES if x["loc"] != BASE + p]
    cards = "".join(f'<a class="card" href="/en/tech/{a["slug"]}/"><span class="tag">{esc(a["cat"])}</span><h3>{esc(a["en_title"])}</h3><p>{esc(a["en_desc"])}</p></a>' for a in D.TECH)
    cards += "".join(f'<a class="card" href="/en/tech/{slug}/"><span class="tag">{esc(a["cat"])}</span><h3>{esc(a["title"])}</h3><p>{esc(a["desc"])}</p></a>' for slug, a in EN_ALL.items())
    body = banner_block(p, "Technical Library", "Selection, topology, thermal design, wiring, acceptance and safety for DC-DC converters.", [("Home", "/en/"), ("Tech", None)], "banner-news.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("en", p, "DC-DC Converter Technical Library_Selection, Topology, Thermal, Wiring_Kejia Electric", "Technical articles on DC-DC converter selection, boost vs buck, isolation, efficiency and thermal derating, wiring and acceptance, high-voltage safety and ripple measurement.", body)
    reg("en", p, "Tech", "hub", "0.7")


def run_zh():
    for a in AUTO_ZH:
        article_zh(a, a["slug"] in EN_ALL)
    rebuild_zh()


def run_en():
    for slug, a in AUTO_EN.items():
        article_en(a, slug)
    rebuild_en()


def post_seo():
    f = OUT / "llms.txt"
    if not f.exists():
        return
    text = f.read_text(encoding="utf-8")
    add = "\n## 自动扩词产品（新电压组合）\n" + "\n".join(
        f"- [DC{int(p['vin'])}V转DC{int(p['vout'])}V]({BASE}/products/{slug_of(int(p['vin']), int(p['vout']))}/)"
        for p in _AUTO.get("products", []))
    add += "\n\n## 自动扩词技术文章\n" + "\n".join(
        f"- [{a['title']}]({BASE}/tech/{a['slug']}/)" for a in AUTO_ZH)
    if AUTO_EN:
        add += "\n\n## Auto-expanded English articles\n" + "\n".join(
            f"- [{a['title']}]({BASE}/en/tech/{slug}/)" for slug, a in AUTO_EN.items())
    if "自动扩词产品" not in text:
        f.write_text(text + add + "\n", encoding="utf-8")
