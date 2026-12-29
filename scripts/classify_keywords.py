# -*- coding: utf-8 -*-
"""将关键词总表自动分类为：已有精准页 / 新增产品页 / 新增专题文章页。

用法：python3 scripts/classify_keywords.py /path/to/keywords.csv [out.json]
CSV 列为关键词总表原表头（A-M 列）。
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "scripts"))
from dcdc_extra_products import PAIRS  # noqa
from site_core import all_combos  # noqa

PAIR_SET = set(PAIRS)
BASE_PAIRS = set(all_combos())


def detect_pair(kw):
    s = kw.lower().replace("v", "")
    # 24v转12v / 24v to 12v / 24v-12v / 48-60v转12v
    m = re.search(r"(\d+)\s*(?:v)?\s*(?:转|降压到|降压至|升压到|升压至|to|-)\s*(?:dc)?\s*(\d+)\s*(?:v)?", s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if 3 <= a <= 3000 and 3 <= b <= 3000:
            return (a, b)
    return None


def article_for(kw):
    k = kw.lower()
    rules = [
        ("dc-dc-symbols-glossary", ["符号", "symbol", "又称为什么", "拓扑是什么意思", "what is a dc converter", "dc-dc topology", "dc dc topology", "dc dc converter topology", "dc-dc topology"]),
        ("ev-dcdc-fault-and-charging", ["新能源汽车", "电动汽车dcdc", "dcdc故障", "实训箱", "充电桩电源模块维修", "充电桩电源模块拆解"]),
        ("renewable-storage-charger-dcdc", ["光伏", "储能", "pcs", "电池簇", "直流仓", "充电桩", "充电模块", "充电机", "ev charger", "光储充", "电弧", "mppt"]),
        ("dc-panel-substation-rail-ship", ["直流屏", "变电站", "铁路", "船舶", "船用", "充放电板", "通信电源", "通信.*48", "负电压", "power substation", "substation"]),
        ("high-voltage-dcdc-safety", ["高压", "倍压", "1000v", "1500v", "1.5kv", "10kv", "10000v", "800v直流电源柜", "1000伏", "400v", "300升压", "绝缘", "安全距离", "12v升压到1000v", "12v转1000v", "10倍升压"]),
        ("dcdc-protection-circuits-demand", ["保护", "防反接", "防倒灌", "防雷", "浪涌", "短路", "过压", "过流", "保险丝", "protection", "over voltage"]),
        ("dcdc-parallel-current-sharing", ["并联", "均流", "环流", "n+1", "双备份", "备份", "环流"]),
        ("constant-voltage-current-source", ["恒流恒压", "恒压恒流", "恒流源", "恒压源", "可调降压", "可调直流电源模块", "直流可调"]),
        ("adjustable-dc-power-supply", ["可调", "调压", "调流", "改可调", "能充电", "充电吗", "充电器", "调电流", "稳压器", "稳压电源"]),
        ("dcdc-components-pcb-repair", ["电感", "电容", "芯片", "ic", "pcb", "emc", "待机关闭", "反馈", "发热", "维修", "故障", "虚焊", "吸收", "电路板", "驱动电阻", "lc", "磁性", "变压器设计", "电感量"]),
        ("dcdc-topology-selection-demand", ["拓扑", "反激", "正激", "半桥", "全桥", "llc", "移相", "交错并联", "三电平", "推挽", "ahb", "双向dcdc", "双向dc-dc", "全桥dc-dc", "flyback", "full bridge", "resonant", "topology"]),
        ("boost-buck-circuit-design-demand", ["升压", "降压", "斩波", "boost", "buck", "7812", "lm317", "三端", "转12v电路", "转24v电路", "转5v电路", "电流电路", "输出电容", "调压电路"]),
        ("dcdc-design-test-acceptance-demand", ["设计", "测试", "验收", "规范", "参数", "选型", "功率和电压", "电压跌落", "电源系统", "标准", "老化", "emc", "浪涌测试", "过压保护测试", "效率", "温升"]),
        ("dcdc-working-principle-demand", ["原理", "电路图", "工作", "什么是", "定义", "dc-dc", "dcdc", "直流变换", "直流转换", "电源模块", "开关电源", "整流", "斩波", "斩波电路"]),
        ("boost-buck-circuit-design-demand", ["制作", "最简单", "自制", "方法", "接线", "怎么接", "用吗", "可以"]),
    ]
    for slug, keys in rules:
        for key in keys:
            if key in k or re.search(key, k):
                return slug
    return "dcdc-working-principle-demand"


def classify(row):
    kw = (row.get("关键词") or "").strip()
    if not kw:
        return None
    lang = row.get("语言", "")
    cat = row.get("关键词分类", "")
    existing = row.get("站点已有精准页", "")
    suggest = row.get("建议承接页", "")
    if existing == "是":
        return dict(page_type="已有精准页", target=suggest, article="", status="已覆盖")
    pair = detect_pair(kw)
    if pair and pair in BASE_PAIRS:
        a, b = pair
        direction = "step-up" if b > a else "step-down"
        prefix = "/en/products/" if lang == "英文" else "/products/"
        return dict(page_type="已有精准页", target=f"{prefix}dc{a}v-to-dc{b}v-{direction}/", article="", status="已覆盖")
    if pair and pair in PAIR_SET:
        a, b = pair
        direction = "step-up" if b > a else "step-down"
        prefix = "/en/products/" if lang == "英文" else "/products/"
        return dict(page_type="新增产品页", target=f"{prefix}dc{a}v-to-dc{b}v-{direction}/", article="", status="已生成")
    if "24v转24v" in kw.lower() or "24v转24" in kw.lower():
        return dict(page_type="产品索引/选型", target="/en/voltage-matrix/" if lang == "英文" else "/products/", article="", status="已有页面承接")
    slug = article_for(kw)
    prefix = "/en/tech/" if lang == "英文" else "/tech/"
    # 英文文章只覆盖已存在的英文章节；其余回落到中文专题或产品页
    from dcdc_seo_en import EN_ARTICLES
    from dcdc_seo_zh import ZH_ARTICLES
    if prefix == "/en/tech/" and slug not in EN_ARTICLES:
        slug = "dcdc-working-principle-demand" if slug not in EN_ARTICLES else slug
    if slug not in EN_ARTICLES and not any(a["slug"] == slug for a in ZH_ARTICLES):
        slug = "dcdc-working-principle-demand"
    return dict(page_type="新增文章页", target=f"{prefix}{slug}/", article=slug, status="已生成")


def main():
    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "data" / "keyword_content_map.json"
    rows = []
    with src.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            res = classify(r)
            if res:
                rows.append({"关键词": r.get("关键词", ""), "语言": r.get("语言", ""), "关键词分类": r.get("关键词分类", ""),
                             "搜索意图": r.get("搜索意图", ""), **res})
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("total", len(rows))
    print(Counter(x["page_type"] for x in rows))
    print(Counter(x["status"] for x in rows))
    missing = [x for x in rows if x["status"] == "已覆盖"]
    print("existing", len(missing))


if __name__ == "__main__":
    main()