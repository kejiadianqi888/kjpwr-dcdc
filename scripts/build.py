# -*- coding: utf-8 -*-
"""kjpwr.com 静态站构建入口：python3 scripts/build.py"""
import shutil
import subprocess
import sys
from site_core import OUT, ROOT, PAGES, V
from site_core import all_combos
import build_zh as Z
import build_en as E
import build_seo as S
import build_seo_content as X
import auto_articles as A
import mass_articles as MR


def main():
    subprocess.run([sys.executable, str(ROOT / "scripts" / "optimize_images.py"), "--only-missing"], check=False)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    PAGES.clear()
    Z.build_home()
    Z.build_products()
    Z.build_direction_hub(True)
    Z.build_direction_hub(False)
    Z.build_power_tiers()
    for a, b in all_combos():
        Z.combo_zh(a, b)
    Z.build_matrix()
    Z.build_selector()
    Z.build_apps()
    Z.build_tech()
    X.build_zh()
    A.run_zh()
    MR.run_mass_zh(int(__import__("os").environ.get("MASS_TOTAL", "10000")))
    Z.build_news()
    Z.build_cases()
    Z.build_faq()
    Z.build_about()
    Z.build_contact()
    Z.build_download()
    Z.build_privacy()
    Z.build_sitemap_html()
    E.build_en()
    E.build_en_products()
    E.build_en_directions()
    E.build_en_power()
    for a, b in all_combos():
        E.combo_en(a, b)
    E.build_en_apps()
    E.build_en_tech()
    X.build_en()
    A.run_en()
    E.build_en_misc()
    S.build_seo()
    A.post_seo()
    MR.post_llms()
    for name in ("img", "assets"):
        src = ROOT / name
        if src.exists():
            shutil.copytree(src, OUT / name, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".urls.json"))
    if (ROOT / "CNAME").exists():
        shutil.copy(ROOT / "CNAME", OUT / "CNAME")
    (OUT / "build_stamp.txt").write_text(__import__("datetime").date.today().isoformat() + " " + str(len(PAGES)), encoding="utf-8")
    print("built pages:", len(PAGES))


if __name__ == "__main__":
    main()
