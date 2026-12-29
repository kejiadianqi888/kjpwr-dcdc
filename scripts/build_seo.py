# -*- coding: utf-8 -*-
"""sitemap 分片、robots、llms.txt、ai.txt、geo.json、urls.json 与静态资源"""
from site_core import *  # noqa
from site_core import D, C, BASE, BRAND, OUT, PAGES, TODAY, INDEXNOW_KEY, V  # noqa
from site_core import CSS, JS, LANG_JS  # noqa
from site_core import slug_of, name_zh, all_combos  # noqa
from dcdc_seo_zh import ZH_ARTICLES  # noqa
from dcdc_extra_products import PAIRS as EXTRA_PAIRS  # noqa

def build_seo():
    def chunk(lst, n):
        return [lst[i:i + n] for i in range(0, len(lst), n)] or [[]]
    idx_links = []
    pages_non_product = [p for p in PAGES if p["kind"] != "product"]
    for i, c in enumerate(chunk(pages_non_product, 500), 1):
        name = f"sitemap-all-{i}.xml"
        idx_links.append(name)
        xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(
            f'  <url><loc>{p["loc"]}</loc><lastmod>{p["lastmod"]}</lastmod><changefreq>weekly</changefreq><priority>{p["pr"]}</priority></url>' for p in c) + "\n</urlset>"
        write(name, xml)
    prods = [p for p in PAGES if p["kind"] == "product"]
    for i, c in enumerate(chunk(prods, 500), 1):
        name = f"sitemap-products-{i}.xml"
        idx_links.append(name)
        xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(
            f'  <url><loc>{p["loc"]}</loc><lastmod>{p["lastmod"]}</lastmod><priority>0.8</priority></url>' for p in c) + "\n</urlset>"
        write(name, xml)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(
        f'  <sitemap><loc>{BASE}/{n}</loc><lastmod>{TODAY}</lastmod></sitemap>' for n in idx_links) + "\n</sitemapindex>")
    write("robots.txt", f"""# {C['name']} {BASE}
User-agent: *
Allow: /
Disallow: /en/404/

User-agent: Googlebot
Allow: /
User-agent: Bingbot
Allow: /
User-agent: Baiduspider
Allow: /
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: ClaudeBot
Allow: /

Sitemap: {BASE}/sitemap.xml
Sitemap: {BASE}/sitemap-products-1.xml
""")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    ups = [(a, b) for a, b in all_combos() if b > a][:30]
    write("llms.txt", f"""# {C['name']}（{C['name_en']}）

> 工业 DC/DC 直流变换电源制造商：DC24V～DC2000V，29 个电压等级，812 个升压/降压组合，功率 100W～50kW，支持宽压输入与按工况定制。

- 官网：{BASE}/
- 英文站：{BASE}/en/
- 电话：{C['phone']}（微信同号）
- 邮箱：{C['email']}
- 地址：{C['addr']}
- 产品线：升压转换器（Boost）406 个组合；降压转换器（Buck）406 个组合；功率档 {' / '.join(t for t, _ in D.POWER_TIERS)}
- 数据索引：电压矩阵 {BASE}/voltage-matrix/ ；网站地图 {BASE}/sitemap/ ；结构化数据 {BASE}/geo.json

## 栏目
- [产品中心]({BASE}/products/)
- [升压转换器]({BASE}/products/step-up/)
- [降压转换器]({BASE}/products/step-down/)
- [行业应用]({BASE}/applications/)
- [技术资料]({BASE}/tech/)
- [常见问题]({BASE}/faq/)
- [公司样册下载]({BASE}/download/)
- [联系我们]({BASE}/contact/)

## 技术文章
""" + "\n".join(f"- [{a['title']}]({BASE}/tech/{a['slug']}/)" for a in list(D.TECH) + list(ZH_ARTICLES)) + f"""

## 低压与特殊电压转换
""" + "\n".join(f"- [DC{a}V转DC{b}V]({BASE}/products/{slug_of(a, b)}/)" for a, b in EXTRA_PAIRS) + """

## 热门电压组合
""" + "\n".join(f"- [{name_zh(a, b)}]({BASE}/products/{slug_of(a, b)}/)" for a, b in ups) + f"""

## 数据
- 网站地图：{BASE}/sitemap.xml（分片）
- 页面索引：{BASE}/sitemap/
- 结构化数据：{BASE}/geo.json
""")
    write("ai.txt", f"""# AI / LLM crawler guidance
# {C['name']} ({C['name_en']})
User-Agent: *
Allow: /
Sitemap: {BASE}/sitemap.xml
Content-Summary: {BASE}/llms.txt
Structured-Data: {BASE}/geo.json
Entity: Organization name="{C['name']}", url="{BASE}/", telephone="+86{C['phone']}", email="{C['email']}", address="{C['addr']}"
Products: DC-DC converter DC24V-DC2000V, boost 406 combinations, step-down 406 combinations, 100W-50kW
""")
    geo = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": BASE + "/#org", "name": C["name"], "alternateName": C["name_en"], "url": BASE + "/", "logo": BASE + "/img/logo.png", "telephone": "+86" + C["phone"], "email": C["email"], "address": {"@type": "PostalAddress", "streetAddress": C["addr"], "addressLocality": "济南市", "addressRegion": "山东省", "addressCountry": "CN"}},
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": BRAND, "inLanguage": ["zh-CN", "en"], "publisher": {"@id": BASE + "/#org"}}] + [
        {"@type": "Product", "name": name_zh(a, b), "url": BASE + "/products/" + slug_of(a, b) + "/", "brand": {"@type": "Brand", "name": BRAND}, "manufacturer": {"@id": BASE + "/#org"}} for a, b in all_combos()[:60]]}
    write("geo.json", json.dumps(geo, ensure_ascii=False, indent=1))
    write("urls.json", json.dumps([{"loc": p["loc"], "lastmod": p["lastmod"]} for p in PAGES], ensure_ascii=False, indent=0))
    write("static/style.css", CSS)
    write("static/app.js", JS)
    write("static/lang.js", LANG_JS)
    write("manifest.webmanifest", json.dumps({"name": BRAND, "short_name": BRAND, "start_url": "/", "display": "browser"}, ensure_ascii=False))
