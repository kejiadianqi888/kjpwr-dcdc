# -*- coding: utf-8 -*-
"""每日自动发文：按电压组合循环生成中英文新闻，写入 data/news_auto.json（幂等去重）"""
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "content"))
import dcdc as D  # noqa

NEWS = ROOT / "data" / "news_auto.json"
STATE = ROOT / "data" / "news_state.json"
V = D.VOLTAGES
TIER_W = {t: w for t, w in D.POWER_TIERS}


def metrics(vin, vout):
    up = vout > vin
    ratio = vout / vin
    eff = 90 if (ratio > 6 or ratio < 1 / 6) else 92 if (ratio > 4 or ratio < 0.25) else 93 if (ratio > 2.5 or ratio < 0.4) else 94
    duty = (1 - vin / vout) * 100 if up else vout / vin * 100
    iso = (up and ratio > 4) or ((not up) and ratio < 0.25)
    return up, ratio, eff, duty, iso


def fmt(i):
    return f"{i:.0f}" if i >= 100 else (f"{i:.1f}" if i >= 10 else f"{i:.2f}")


def build_article(vin, vout, cyc):
    up, ratio, eff, duty, iso = metrics(vin, vout)
    tiers = D.tiers_for(vout)
    p0, p1 = tiers[0], tiers[-1]
    wmax = TIER_W[p1]
    i_in = wmax / (vin * eff / 100)
    i_out = wmax / vout
    i_out_min = TIER_W[p0] / vout
    in_lo, in_hi = round(vin * 0.75), round(vin * 1.25)
    loss = wmax * (1 - eff / 100)
    sc = D.scenario(vout)
    vmeta_in, vmeta_out = D.VMETA[vin], D.VMETA[vout]
    kinds = ["选型", "应用", "接线验收", "误区"]
    kind = kinds[cyc % 4]
    heading = {"选型": f"DC{vin}V转DC{vout}V电源怎么选型", "应用": f"DC{vin}V转DC{vout}V在{sc[:12]}中的应用要点",
               "接线验收": f"DC{vin}V转DC{vout}V电源现场接线与验收", "误区": f"DC{vin}V转DC{vout}V电源选型常见误区"}[kind]
    title = f"{heading}：功率{p0}～{p1}、效率≥{eff}%的设计要点"
    title_en = f"DC{vin}V to DC{vout}V {('Step-up' if up else 'Step-down')} Converter: Selection Notes for {p0}-{p1}, {eff}% Efficiency"
    excerpt = f"本文以DC{vin}V转DC{vout}V为例，说明{'升压' if up else '降压'}比{ratio:.2f}下的电流核算、功率档位选择、散热降额与保护配置。"
    excerpt_en = f"A practical look at DC{vin}V to DC{vout}V conversion: current on both sides, power ratings, thermal derating and protection at a ratio of {ratio:.2f}."
    p1_zh = (f"DC{vin}V转DC{vout}V直流{'升压' if up else '降压'}电源，输入侧常见于{vmeta_in[0]}，输出侧服务于{vmeta_out[0]}，在{sc[:16]}等现场都能见到。"
             f"它的变换比是{ratio:.2f}，理想占空比约{duty:.1f}%，属于{'升压' if up else '降压'}工况。")
    p2_zh = (f"按满载{p1}核算：输出电流约{fmt(i_out)} A（{p0}档时约{fmt(i_out_min)} A），输入电流最大约{fmt(i_in)} A，效率按不低于{eff}%计。"
             f"额定{vin}V 输入允许跌到DC{in_lo}V，此时输入电流会升到约{fmt(wmax / (in_lo * eff / 100))} A，输入侧熔断器与线径必须按这一电流选取。")
    p3_zh = (f"拓扑上，这一组合{'建议采用隔离型方案（升压比已超出常规Boost的舒适区）' if (up and iso) else '采用隔离型全桥或LLC方案（压差过大，单级Buck占空比难以保证）' if iso else '可采用' + ('非隔离Boost' if up else '非隔离同步Buck') + '拓扑，效率高、体积小；系统要求输入输出隔离时再改选隔离机型'}。"
             f"满载损耗约{loss:.0f} W，机柜内必须留出风道，45℃以上按1%～2%/℃降额使用，密闭空间建议加大风量或改液冷。")
    p4_zh = (f"现场接线先接PE再接输入输出，上电前确认输入在DC{in_lo}V～DC{in_hi}V范围内；空载输出电压应为DC{vout}V±1%，"
             f"带载后按30%、50%、80%、100%逐点记录电压、纹波与温升。保护建议设置输出过压{round(vout * 1.1)}V±2%、过流1.2倍额定（约{fmt(i_out * 1.2)} A）以及短路与过温保护。")
    p5_zh = (f"总结：DC{vin}V转DC{vout}V电源选型的关键在三点——按输出电流反推输入电流选线径与保险丝、按现场最高温度降额选功率档、按系统接地方案决定是否隔离。"
             f"本组合可选功率档为{' / '.join(tiers)}，详细参数表、功率电流对照、接线步骤与验收清单已整理在官网产品页。需要选型支持可通过官网联系表单或邮箱与我们联系。")
    body = [p1_zh + p2_zh, p3_zh, p4_zh, p5_zh]
    topo_en = ("isolated push-pull/full-bridge boost" if up and iso else "isolated full-bridge/LLC or two-stage buck" if iso else ("non-isolated boost" if up else "non-isolated synchronous buck"))
    body_en = [
        f"A DC{vin}V to DC{vout}V {'step-up' if up else 'step-down'} converter takes its input from {vmeta_in[1]} and feeds {vmeta_out[1]}. The conversion ratio is {ratio:.2f} with an ideal duty cycle of about {duty:.1f}%.",
        f"At the {p1} rating, output current is about {fmt(i_out)} A and maximum input current about {fmt(i_in)} A at {eff}% efficiency. At the low line of DC{in_lo}V, input current rises to about {fmt(wmax / (in_lo * eff / 100))} A, which sets fuse and cable sizing on the input side.",
        f"The recommended topology is {topo_en}. Full-load loss is about {loss:.0f} W, so keep an airflow path and derate 1%-2% per degree above 45C. Accept with no-load output at DC{vout}V +/-1%, then load at 30/50/80/100% and record ripple and temperature rise; set output OVP near {round(vout * 1.1)}V and OCP at 1.2x rated current.",
        f"Power ratings for this combination are {' / '.join(tiers)}. Full ratings, current tables, wiring steps and acceptance checklists are on the product page; contact us through the website form or by email for selection support.",
    ]
    return dict(title=title, title_en=title_en, excerpt=excerpt, excerpt_en=excerpt_en, body=body, body_en=body_en)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    combos = [(a, b) for a in V for b in V if a != b]
    news = json.loads(NEWS.read_text(encoding="utf-8")) if NEWS.exists() else []
    st = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"ptr": 0, "cycle": 0}
    have = {x.get("title") for x in news}
    added = 0
    guard = 0
    while added < n and guard < n * 20:
        guard += 1
        total = st["ptr"]
        idx = total % len(combos)
        cyc = (total // len(combos)) + st["cycle"]
        a, b = combos[idx]
        st["ptr"] = total + 1
        art = build_article(a, b, cyc)
        if art["title"] in have:
            continue
        art["date"] = date.today().isoformat()
        news.insert(0, art)
        have.add(art["title"])
        added += 1
    news.sort(key=lambda x: x.get("date", ""), reverse=True)
    NEWS.parent.mkdir(parents=True, exist_ok=True)
    NEWS.write_text(json.dumps(news, ensure_ascii=False, indent=1), encoding="utf-8")
    STATE.write_text(json.dumps(st, ensure_ascii=False), encoding="utf-8")
    print(f"added {added}, total {len(news)}")


if __name__ == "__main__":
    main()
