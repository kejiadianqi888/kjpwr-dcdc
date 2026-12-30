# -*- coding: utf-8 -*-
"""按关键词缺口生成补充产品页与 SEO 专题文章（中英双语）。"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "content"))

from site_core import *  # noqa
from site_core import (all_combos, D, C, BASE, BRAND, BRAND_EN, PAGES, TIER_W, IMG_POOL, esc, reg,
                       metrics, slug_of, name_zh, name_en, layout, banner_block, inquiry_block,
                       combo_json, fmt_a, wire_mm2, all_combos, V)
from dcdc_extra_products import PAIRS, SCENES
from dcdc_seo_zh import ZH_ARTICLES
from dcdc_seo_en import EN_ARTICLES


def extra_tiers(vout):
    if vout >= 1000:
        return ["1kW", "2kW", "5kW", "10kW", "20kW"]
    if vout >= 100:
        return ["500W", "1kW", "2kW", "5kW", "10kW"]
    if vout >= 30:
        return ["300W", "500W", "1kW", "2kW", "5kW", "10kW"]
    return ["100W", "300W", "500W", "1kW", "2kW", "3kW", "5kW"]


def extra_metrics(vin, vout):
    m = metrics(vin, vout)
    tiers = extra_tiers(vout)
    m.update(tiers=tiers, pmin=TIER_W[tiers[0]], pmax=TIER_W[tiers[-1]])
    return m


def nearest_combos(vin, vout, n=3):
    def dist(pair):
        a, b = pair
        return abs((a - vin) / max(vin, 1)) + abs((b - vout) / max(vout, 1))
    return sorted(all_combos(), key=dist)[:n]


def scene_list(vin, vout):
    return [x.strip() for x in SCENES.get((vin, vout), "工业直流母线、设备控制电源").replace("，", "、").split("、") if x.strip()][:4]


def product_zh(vin, vout):
    m = extra_metrics(vin, vout)
    up = m["up"]
    ratio, eff, duty = m["ratio"], m["eff"], m["duty"]
    tiers, p0, p1 = m["tiers"], m["tiers"][0], m["tiers"][-1]
    i_in_max = m["pmax"] / (vin * eff / 100)
    i_out_max = m["pmax"] / vout
    in_lo, in_hi = round(vin * 0.75), round(vin * 1.25)
    loss = m["pmax"] * (1 - eff / 100)
    w_in, w_out = wire_mm2(i_in_max), wire_mm2(i_out_max)
    v_ovp = round(vout * 1.1)
    direction = "升压" if up else "降压"
    path = f"/products/{slug_of(vin, vout)}/"
    scene = SCENES.get((vin, vout), "工业直流母线、设备控制电源、通信与传感器供电")
    tier_rows = "".join(
        f"<tr><td>{t}</td><td>{fmt_a(TIER_W[t] / vout)} A</td><td>{fmt_a(TIER_W[t] / (vin * eff / 100))} A</td></tr>"
        for t in tiers)
    spec = f"""<table class="tbl spec">
<tr><td>额定输入</td><td>DC{vin}V</td><td>输入范围</td><td>DC{in_lo}V～DC{in_hi}V（-25%～+25%）</td></tr>
<tr><td>额定输出</td><td>DC{vout}V</td><td>输出电压调节</td><td>DC{round(vout * 0.9)}V～DC{round(vout * 1.1)}V（±10%）</td></tr>
<tr><td>变换比</td><td>{ratio:.2f}（{direction}）</td><td>理想占空比</td><td>{duty:.1f}%</td></tr>
<tr><td>功率档位</td><td>{' / '.join(tiers)}</td><td>输出电流范围</td><td>{fmt_a(TIER_W[p0] / vout)} A～{fmt_a(i_out_max)} A</td></tr>
<tr><td>最大输入电流</td><td>{fmt_a(i_in_max)} A（{p1} 满载）</td><td>效率</td><td>≥{eff}%（满载）</td></tr>
<tr><td>拓扑结构</td><td>{m['topo_zh']}</td><td>隔离方式</td><td>{'隔离型（输入输出不共地）' if m['iso'] else '非隔离型（可选隔离）'}</td></tr>
<tr><td>输入保护</td><td>保险丝、防反接（按需）、欠压/过压保护</td><td>输出保护</td><td>过压（{v_ovp}V±2%）、过流（1.2 倍额定）、短路、过温（85℃）</td></tr>
<tr><td>纹波与噪声</td><td>≤1% Vp-p 或 ≤100mV，取较大者</td><td>冷却方式</td><td>{'强制风冷' if m['pmax'] >= 2000 else '自然冷却或强制风冷'}</td></tr>
<tr><td>工作温度</td><td>-20℃～+55℃，45℃以上按 1%～2%/℃ 降额</td><td>安装方式</td><td>导轨/壁挂/机架（按机型）</td></tr>
</table>
<p class="note">表中为典型参数，用于选型初筛；具体数值以订货型号技术协议与出厂检验报告为准。输出电压、功率、接口与安装方式可按需求定制。</p>"""
    if up:
        topo = (f"输入 DC{vin}V 经输入滤波、软启动和保护后进入{m['topo_zh']}。电感在主开关管导通时储能，关断时电感电动势与输入叠加向输出释放，理想占空比 D = 1 − Vin/Vout = 1 − {vin}/{vout} ≈ {duty:.1f}%。"
                f"该组合变比为 {ratio:.2f}，{'已超出常规非隔离 Boost 的舒适区，建议采用隔离型变压器拓扑或两级升压，避免单级占空比过大导致纹波、器件应力和效率失控。' if m['iso'] else '落在非隔离 Boost 的常规区间，效率高、体积小；若系统要求输入输出隔离，请在询价时说明。'}"
                f"满载 {p1} 时输入电流约 {fmt_a(i_in_max)} A，输入端子、保险丝与线径均按这一电流选取；开关管和整流器件耐压按输出电压的 1.2 倍以上预留。")
    else:
        topo = (f"输入 DC{vin}V 经输入滤波、软启动和保护后进入{m['topo_zh']}。开关管斩波、电感与输出电容滤波得到稳定输出，理想占空比 D = Vout/Vin = {vout}/{vin} ≈ {duty:.1f}%。"
                f"该组合降压比为 {ratio:.2f}，{'压差较大，已超出单级同步 Buck 的舒适区，建议采用隔离型全桥/LLC 或两级降压拓扑。' if m['iso'] else '落在同步 Buck 的常规区间，采用同步整流降低续流损耗，效率可达 ' + str(eff) + '% 以上。'}"
                f"满载 {p1} 时输出电流约 {fmt_a(i_out_max)} A，输出端子、续流器件与线径都按这一侧选取；输入侧最大电流约 {fmt_a(i_in_max)} A。")
    why = (f"<p>不能只用电阻降压：按 24V 转 12V、5A 估算，串联电阻需要 (24−12)/5=2.4Ω，电阻上白白消耗 60W，而且负载电流一变输出电压就跟着变，空载时负载可能承受接近 24V。线性稳压同样把压差变成热量，12V 压差、1A 电流就有 12W 损耗。DC-DC 开关变换利用电感和电容储能传递能量，效率 90% 以上，带载能力、发热和保护都更适合实际设备。</p>"
           if (not up and vin >= 20 and vout <= 24) else
           (f"<p>升压电路不能用变压器直接实现：变压器只能传递变化的磁场，直流电压不会在绕组上产生持续感应电动势，必须先用开关管把直流斩成高频脉冲。升压比达到 {ratio:.1f} 倍时，单级 Boost 的占空比接近极限，建议采用隔离型拓扑或两级变换，并核算低压侧输入电流和电感饱和电流。</p>"
            if up and ratio > 4 else
            f"<p>选择升压方案时不要只看输出电压：输入 {vin}V 侧电流比输出侧大，满载 {p1} 时输入电流约 {fmt_a(i_in_max)} A，输入线径、保险丝和接插件都要按输入侧核算。若输入电压可能高于输出，普通 Boost 会通过二极管直通，应改用升降压或隔离拓扑。</p>" if up else
            f"<p>选择降压方案时不要只看输入电流：输出 {vout}V 侧电流比输入侧大，满载 {p1} 时输出电流约 {fmt_a(i_out_max)} A，输出端子、线径和回流路径都要按输出侧选取。压差较大时应核算最小占空比与开关管最小导通时间。</p>"))
    steps = ("<ol>"
             "<li>断电、验电、挂牌上锁，核对铭牌上的输入输出电压与极性。</li>"
             "<li>固定机箱并留出散热空间，多台并排时间距不小于 50mm。</li>"
             "<li>先接保护地 PE，再接输入正负极，最后接输出正负极，端子按力矩紧固。</li>"
             f"<li>确认输入在 DC{in_lo}V～DC{in_hi}V 范围，合闸观察自检和输出电压。</li>"
             f"<li>空载测量输出应为 DC{vout}V±1%，再按 30%、50%、80%、100% 逐级加载。</li>"
             "<li>记录电压、电流、纹波与温升，确认保护不误动作；关机先卸负载再断输入。</li></ol>")
    accept = (f"<ul><li><b>输出精度</b>：空载、半载、满载三点测量，误差 ±1% 以内。</li>"
              f"<li><b>效率</b>：额定输入、满载不低于 {eff}%；同时记录 30%、50%、80% 负载效率。</li>"
              f"<li><b>纹波</b>：20MHz 带宽限制、接地弹簧测量，峰峰值不大于 1% 输出电压或 100mV（取较大者）。</li>"
              f"<li><b>温升</b>：满载连续 30 分钟，关键器件不超过降额曲线；满载损耗约 {loss:.0f} W。</li>"
              f"<li><b>保护</b>：输出过压 {v_ovp}V±2%、过流 1.2 倍额定（{fmt_a(i_out_max * 1.2)} A）、短路与过温可靠动作。</li>"
              f"<li><b>绝缘</b>：隔离机型按 1500V AC/1min 测试，无击穿，漏电流在限值内。</li></ul>")
    pitfalls = [
        f"<b>按标称功率选型，忽略高温降额。</b>{p1} 是 25℃ 下的满载值，45℃ 以上每升高 1℃ 通常再降 1%～2%，应按现场最高温度折减。",
        (f"<b>按输出电流选输入线。</b>升压时输入电流大于输出电流：{vout}V 侧 {fmt_a(i_out_max)} A 时，{vin}V 侧约 {fmt_a(i_in_max)} A。" if up else
         f"<b>按输入电流选输出线。</b>降压时输出电流大于输入电流：{vout}V 侧 {fmt_a(i_out_max)} A，输入侧仅约 {fmt_a(i_in_max)} A。"),
        f"<b>忽略输入电压下限。</b>输入跌到 DC{in_lo}V 时输入电流升至约 {fmt_a(m['pmax'] / (in_lo * eff / 100))} A，保险丝和线径必须留出余量。",
        f"<b>散热空间不足。</b>满载损耗约 {loss:.0f} W，密闭机柜内会持续升温，需保证风道或降低负载。",
    ]
    if (not up and vin >= 20 and vout <= 24):
        pitfalls.append("<b>用电阻或线性稳压带大电流。</b>电阻压降随负载变化且发热大，线性稳压在 12V 压差下损耗同样很高，超过 0.5A 应使用开关降压。")
    if m["iso"]:
        pitfalls.append(f"<b>忽略高变比或高电压带来的安全要求。</b>该组合变比 {ratio:.2f}，需确认器件耐压、绝缘距离与隔离耐压，不能按普通低压模块处理。")
    faqs = [
        (f"DC{vin}V 转 DC{vout}V 电源的输入范围是多少？", f"额定 DC{vin}V，工作范围 DC{in_lo}V～DC{in_hi}V；最低输入时输入电流约 {fmt_a(m['pmax'] / (in_lo * eff / 100))} A。"),
        (f"这个电源的输出电压可以微调吗？", f"可以，DC{round(vout * 0.9)}V～DC{round(vout * 1.1)}V 范围内可调（±10%），稳压精度 ±1%。"),
        (f"{vin}V 转 {vout}V 效率是多少？", f"满载效率不低于 {eff}%，{p1} 满载损耗约 {loss:.0f} W，散热按此预留。"),
        (f"能带加热器、电机或容性负载吗？", "需要核算启动冲击电流，按峰值电流和过流点确认余量；建议选带软启动或过流余量充足的机型。"),
        ("可以并联扩容或定制吗？", "支持并机的机型可并联均流；输入输出电压、功率、通讯接口与安装方式可按工况定制，请联系厂家确认。"),
    ]
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    rels = []
    for a, b in nearest_combos(vin, vout):
        rels.append((f"DC{a}V转DC{b}V", f"/products/{slug_of(a, b)}/", name_zh(a, b)))
    rel_links = "".join(f'<a href="{u}">{esc(t)}</a>' for _, u, t in rels)
    rel_links += '<a href="/tech/24v-to-12v-conversion-guide/">24V转12V怎么选</a><a href="/tech/boost-buck-circuit-design-demand/">升压/降压电路图</a><a href="/products/step-up/">升压转换器</a><a href="/products/step-down/">降压转换器</a><a href="/voltage-matrix/">电压矩阵图</a>'
    pimg = IMG_POOL[(vin + vout) % len(IMG_POOL)]
    parts = [banner_block(path, f"DC{vin}V转DC{vout}V直流{direction}电源",
                          f"输入 DC{vin}V｜输出 DC{vout}V｜{p0}～{p1}｜效率 ≥{eff}%｜{m['topo_zh']}",
                          [("首页", "/"), ("产品中心", "/products/"), ("升压转换器" if up else "降压转换器", "/products/step-up/" if up else "/products/step-down/"), (f"DC{vin}V转DC{vout}V", None)],
                          "banner-step-up.jpg" if up else "banner-step-down.jpg")]
    parts.append(f'<section><div class="wrap"><div class="two"><div class="im"><img src="/img/{pimg}" alt="{esc(name_zh(vin, vout))}" width="520" height="420"></div><div class="doc"><div class="note"><b>直接回答：</b>DC{vin}V 转 DC{vout}V 直流{direction}电源，输入范围 DC{in_lo}V～DC{in_hi}V，输出 DC{vout}V，功率 {p0}～{p1}，满载效率 ≥{eff}%，采用{m["topo_zh"]}。满载输出电流约 {fmt_a(i_out_max)} A，最大输入电流约 {fmt_a(i_in_max)} A；按最高环境温度降额后留 20%～30% 余量。</div><p>DC{vin}V 转 DC{vout}V 直流{direction}电源用于把 {vin}V 直流电压变换成 {vout}V，适用于{esc(scene)}。'
                 f'按功率档 {p0}～{p1} 计算，输出电流约 {fmt_a(TIER_W[p0] / vout)}～{fmt_a(i_out_max)} A，输入电流最大约 {fmt_a(i_in_max)} A。</p>'
                 f'<p class="note">页面按“参数表 → 工作原理 → 典型应用 → 接线 → 验收 → 误区 → 问答”展开，现场选型和验收可直接对照。除标准功率档外，10W/20W/50W 等小功率也可按需定制。</p>'
                 f'<p><a class="btn" href="#inquiry">获取报价</a> <a class="btn dk" href="/contact/">技术咨询</a></p><div class="pills">{rel_links}</div></div></div></div></section>')
    parts.append(f'<section style="padding-top:0"><div class="wrap doc"><h2>一、技术参数</h2>{spec}<h2>功率档位与电流对照</h2><table class="tbl"><tr><th>功率档</th><th>额定输出电流（DC{vout}V）</th><th>输入电流（DC{vin}V，效率按 {eff}%）</th></tr>{tier_rows}</table></div></section>')
    parts.append(f'<section style="background:var(--bg)"><div class="wrap doc"><h2>二、工作原理与方案选择</h2><p>{esc(topo)}</p>{why}'
                 f'<h2>三、典型应用</h2><ul>' + "".join(f"<li>{esc(x)}：核算启动电流与线缆压降，避免大电流端子温升过高。</li>" for x in scene_list(vin, vout)) + '</ul>'
                 f'<h2>四、接线与上电步骤</h2><p>按最大电流估算：输入侧约 {fmt_a(i_in_max)} A，建议铜线截面不小于 {w_in} mm²；输出侧约 {fmt_a(i_out_max)} A，建议截面不小于 {w_out} mm²。直流低压大电流回路应控制线路压降。</p>{steps}</div></section>')
    parts.append(f'<section><div class="wrap doc"><h2>五、验收与测试</h2>{accept}<h2>六、常见误区</h2><ul>{"".join("<li>" + x + "</li>" for x in pitfalls)}</ul>'
                 f'<h2>七、选型建议</h2><ul><li>功率按持续负载计算，按最高环境温度降额后再留 20%～30% 余量；本组合可选 {" / ".join(tiers)}。</li>'
                 f'<li>需要输入输出隔离或接绝缘监测系统时，选隔离型并确认隔离耐压。</li>'
                 f'<li>需要恒流充电、并机均流或通讯接口时，在询价时说明。</li></ul></div></section>')
    parts.append(f'<section style="background:var(--bg)"><div class="wrap doc faq"><h2>八、常见问题</h2>{faq_html}</div></section>')
    parts.append(inquiry_block(f"DC{vin}V转DC{vout}V直流{direction}电源", path))
    title = f"DC{vin}V转DC{vout}V直流{direction}电源_{vin}V转{vout}V转换器_{p0}-{p1}_科嘉电气"
    desc = f"DC{vin}V转DC{vout}V直流{direction}电源，输入DC{in_lo}V～{in_hi}V，输出DC{vout}V±1%，功率{p0}～{p1}，效率≥{eff}%，{m['topo_zh']}；含参数表、应用、接线与验收。"
    layout("zh", path, title, desc, "".join(parts), jsonld=[combo_json(vin, vout, True), faq_ld])
    reg("zh", path, name_zh(vin, vout), "product", "0.8")


def product_en(vin, vout):
    m = extra_metrics(vin, vout)
    up = m["up"]
    ratio, eff, duty = m["ratio"], m["eff"], m["duty"]
    tiers, p0, p1 = m["tiers"], m["tiers"][0], m["tiers"][-1]
    i_in_max = m["pmax"] / (vin * eff / 100)
    i_out_max = m["pmax"] / vout
    in_lo, in_hi = round(vin * 0.75), round(vin * 1.25)
    loss = m["pmax"] * (1 - eff / 100)
    v_ovp = round(vout * 1.1)
    direction = "Step-up" if up else "Step-down"
    path = f"/en/products/{slug_of(vin, vout)}/"
    scene = SCENES.get((vin, vout), "industrial DC bus, control, communication and sensor supplies")
    tier_rows = "".join(
        f"<tr><td>{t}</td><td>{fmt_a(TIER_W[t] / vout)} A</td><td>{fmt_a(TIER_W[t] / (vin * eff / 100))} A</td></tr>"
        for t in tiers)
    spec = f"""<table class="tbl spec">
<tr><td>Rated input</td><td>DC{vin}V</td><td>Input range</td><td>DC{in_lo}V to DC{in_hi}V (-25% to +25%)</td></tr>
<tr><td>Rated output</td><td>DC{vout}V</td><td>Output adjustment</td><td>DC{round(vout * 0.9)}V to DC{round(vout * 1.1)}V (+/-10%)</td></tr>
<tr><td>Conversion ratio</td><td>{ratio:.2f} ({'step-up' if up else 'step-down'})</td><td>Ideal duty cycle</td><td>{duty:.1f}%</td></tr>
<tr><td>Power ratings</td><td>{' / '.join(tiers)}</td><td>Output current range</td><td>{fmt_a(TIER_W[p0] / vout)} A to {fmt_a(i_out_max)} A</td></tr>
<tr><td>Max input current</td><td>{fmt_a(i_in_max)} A at {p1}</td><td>Efficiency</td><td>&gt;= {eff}% at full load</td></tr>
<tr><td>Topology</td><td>{m['topo_en']}</td><td>Isolation</td><td>{'Isolated (separate grounds)' if m['iso'] else 'Non-isolated (isolated optional)'}</td></tr>
<tr><td>Input protection</td><td>Fuse, reverse polarity (optional), UVP/OVP</td><td>Output protection</td><td>OVP ({v_ovp}V +/-2%), OCP (1.2x rated), short circuit, OTP (85C)</td></tr>
<tr><td>Ripple and noise</td><td>&lt;= 1% Vp-p or 100mV, whichever is greater</td><td>Cooling</td><td>{'Forced air' if m['pmax'] >= 2000 else 'Natural convection or forced air'}</td></tr>
<tr><td>Ambient temperature</td><td>-20C to +55C, derate 1%-2%/C above 45C</td><td>Mounting</td><td>DIN rail / wall / rack (model dependent)</td></tr>
</table>
<p class="note">Typical values for first-pass selection. Final figures follow the order technical agreement and factory test report. Output voltage, power, interfaces and mounting can be customised.</p>"""
    if up:
        topo = (f"Input DC{vin}V passes EMI filtering, soft start and protection into a {m['topo_en']} stage. The inductor stores energy while the switch conducts and releases it with the input source when the switch opens; ideal duty is D = 1 - Vin/Vout = 1 - {vin}/{vout} = about {duty:.1f}%. "
                f"The ratio is {ratio:.2f}; " + ("this is beyond the comfortable non-isolated boost range, so an isolated transformer topology or two-stage boost is recommended. " if m["iso"] else "this sits in the normal non-isolated boost range, with high efficiency and small size; specify an isolated version if the system needs galvanic separation. ") +
                f"At {p1} output the input current reaches about {fmt_a(i_in_max)} A, which sets the input terminals, fuse and cable size.")
    else:
        topo = (f"Input DC{vin}V passes EMI filtering, soft start and protection into a {m['topo_en']} stage. The switch chops the input and the LC filter averages it to the output; ideal duty is D = Vout/Vin = {vout}/{vin} = about {duty:.1f}%. "
                f"The ratio is {ratio:.2f}; " + ("the step-down ratio is large, so an isolated full-bridge/LLC or two-stage buck is recommended. " if m["iso"] else f"this sits in the normal synchronous buck range; synchronous rectification keeps efficiency above {eff}%. ") +
                f"At {p1} output the current reaches about {fmt_a(i_out_max)} A, so output terminals, freewheeling devices and cables are sized on that side; maximum input current is about {fmt_a(i_in_max)} A.")
    if up:
        note = (f"<p>Do not size cables from output current. In boost mode the input current is higher than the output current: {fmt_a(i_out_max)} A at DC{vout}V corresponds to about {fmt_a(i_in_max)} A at DC{vin}V. Wire, fuse and connector ratings follow the input side.</p>"
                if ratio > 1.5 else
                f"<p>For a boost stage the input side carries more current than the output. At {p1} the input current is about {fmt_a(i_in_max)} A; choose cables and fuse for that current, and check inductor saturation at 1.3x peak.</p>")
    else:
        note = (f"<p>Do not size cables from input current. In buck mode the output current is higher: {fmt_a(i_out_max)} A at DC{vout}V versus about {fmt_a(i_in_max)} A at DC{vin}V. Output terminals, cables and return path follow the output current.</p>")
        if vin >= 20 and vout <= 24:
            note += "<p>A series resistor or linear regulator is not a practical 24V-to-12V solution at amps: a 2.4 ohm resistor at 5A wastes 60W and the output rises toward 24V at no load. A switching buck converter runs above 90% efficiency and includes protection.</p>"
    steps = ("<ol><li>Isolate, prove dead, lock out and check nameplate voltage and polarity.</li>"
             "<li>Mount the unit with clear airflow and at least 50mm between adjacent units.</li>"
             "<li>Connect PE first, then input, then output; tighten terminals to rated torque.</li>"
             f"<li>Confirm input is within DC{in_lo}V to DC{in_hi}V and close the input breaker; check self-test and output.</li>"
             f"<li>Measure no-load output at DC{vout}V +/-1%, then load at 30%, 50%, 80% and 100%.</li>"
             "<li>Record voltage, current, ripple and temperature rise; remove load before removing input.</li></ol>")
    accept = (f"<ul><li><b>Accuracy</b>: no-load, half-load and full-load within +/-1%.</li>"
              f"<li><b>Efficiency</b>: at least {eff}% at full load; record 30%, 50% and 80% points as well.</li>"
              f"<li><b>Ripple</b>: 20MHz bandwidth, ground spring; peak-to-peak within 1% of output or 100mV, whichever is greater.</li>"
              f"<li><b>Temperature rise</b>: 30 minutes at full load within derating limits; full-load loss is about {loss:.0f} W.</li>"
              f"<li><b>Protection</b>: OVP at {v_ovp}V +/-2%, OCP at 1.2x rated ({fmt_a(i_out_max * 1.2)} A), short circuit and OTP trip and recover.</li>"
              f"<li><b>Dielectric</b>: isolated models 1500V AC for 1 minute with no breakdown.</li></ul>")
    pitfalls = [
        f"<b>Sizing by nameplate power and ignoring derating.</b> {p1} is a 25C rating; derate 1%-2% per degree above 45C.",
        (f"<b>Sizing input wiring from output current.</b> Input current reaches about {fmt_a(i_in_max)} A at {p1}." if up else
         f"<b>Sizing output wiring from input current.</b> Output current reaches about {fmt_a(i_out_max)} A at {p1}."),
        f"<b>Ignoring the low-line current.</b> At DC{in_lo}V input current rises to about {fmt_a(m['pmax'] / (in_lo * eff / 100))} A.",
        f"<b>No airflow path.</b> About {loss:.0f} W of loss raises cabinet temperature; provide ventilation or reduce load.",
    ]
    if m["iso"]:
        pitfalls.append(f"<b>Ignoring high ratio or high voltage safety.</b> Ratio {ratio:.2f} requires device voltage margin, clearance and isolation testing; do not treat it as a low-voltage module.")
    faqs = [
        (f"What is the input range of the DC{vin}V to DC{vout}V converter?", f"Rated DC{vin}V, operating DC{in_lo}V to DC{in_hi}V; at low line input current reaches about {fmt_a(m['pmax'] / (in_lo * eff / 100))} A."),
        (f"Can the DC{vout}V output be trimmed?", f"Yes, DC{round(vout * 0.9)}V to DC{round(vout * 1.1)}V (+/-10%), with +/-1% regulation."),
        (f"What efficiency does the {vin}V to {vout}V converter achieve?", f"At least {eff}% at full load; loss at {p1} is about {loss:.0f} W."),
        ("Can it supply heaters, motors or capacitive loads?", "Check start-up inrush and over-current margin; choose a model with soft start or sufficient peak current capability."),
        ("Can units be paralleled or customised?", "Parallel-capable models share current; voltage, power, interfaces and mounting can be customised on request."),
    ]
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    rels = []
    for a, b in nearest_combos(vin, vout):
        rels.append((f"DC{a}V to DC{b}V", f"/en/products/{slug_of(a, b)}/", name_en(a, b)))
    rel_links = "".join(f'<a href="{u}">{esc(t)}</a>' for _, u, t in rels)
    rel_links += '<a href="/en/products/step-up/">Step-up converters</a><a href="/en/products/step-down/">Step-down converters</a><a href="/en/voltage-matrix/">Voltage matrix</a>'
    pimg = IMG_POOL[(vin + vout) % len(IMG_POOL)]
    parts = [banner_block(path, f"DC{vin}V to DC{vout}V {direction} Converter",
                          f"Input DC{vin}V | Output DC{vout}V | {p0}-{p1} | Efficiency >= {eff}% | {m['topo_en']}",
                          [("Home", "/en/"), ("Products", "/en/products/"), ("Step-up" if up else "Step-down", "/en/products/step-up/" if up else "/en/products/step-down/"), (f"{vin}V to {vout}V", None)],
                          "banner-step-up.jpg" if up else "banner-step-down.jpg")]
    parts.append(f'<section><div class="wrap"><div class="two"><div class="im"><img src="/img/{pimg}" alt="{esc(name_en(vin, vout))}" width="520" height="420"></div><div class="doc"><div class="note"><b>Direct answer:</b> The DC{vin}V to DC{vout}V {direction.lower()} converter accepts DC{in_lo}V to DC{in_hi}V, delivers DC{vout}V at {p0} to {p1}, and achieves at least {eff}% full-load efficiency using {m['topo_en']}. Full-load output current is about {fmt_a(i_out_max)} A and maximum input current about {fmt_a(i_in_max)} A; derate for ambient temperature and leave 20%-30% margin.</div><p>A DC{vin}V to DC{vout}V {direction.lower()} converter changes a {vin}V DC bus to {vout}V for {esc(scene)}. With ratings from {p0} to {p1}, output current is about {fmt_a(TIER_W[p0] / vout)}-{fmt_a(i_out_max)} A and maximum input current about {fmt_a(i_in_max)} A.</p>'
                 f'<p><a class="btn" href="#inquiry">Get a quote</a> <a class="btn dk" href="/en/contact/">Technical support</a></p><div class="pills">{rel_links}</div></div></div></div></section>')
    parts.append(f'<section style="padding-top:0"><div class="wrap doc"><h2>1. Technical Data</h2>{spec}<h2>Ratings and Current</h2><table class="tbl"><tr><th>Rating</th><th>Output current (DC{vout}V)</th><th>Input current (DC{vin}V, {eff}%)</th></tr>{tier_rows}</table></div></section>')
    parts.append(f'<section style="background:var(--bg)"><div class="wrap doc"><h2>2. Operation and Topology</h2><p>{esc(topo)}</p>{note}<h2>3. Typical Applications</h2><ul>' + "".join(f"<li>{esc(x)}</li>" for x in scene.split("、")[:4]) + f'</ul><h2>4. Wiring and Power-up</h2>{steps}</div></section>')
    parts.append(f'<section><div class="wrap doc"><h2>5. Acceptance and Testing</h2>{accept}<h2>6. Common Pitfalls</h2><ul>{"".join("<li>" + x + "</li>" for x in pitfalls)}</ul><h2>7. Selection Notes</h2><ul><li>Size power from continuous load, derate for maximum ambient and leave 20%-30% margin; ratings for this pair are {" / ".join(tiers)}.</li><li>Choose an isolated version if the system requires galvanic separation or insulation monitoring.</li><li>Constant-current charging, current sharing and communication interfaces are available on request.</li></ul></div></section>')
    parts.append(f'<section style="background:var(--bg)"><div class="wrap doc faq"><h2>8. FAQ</h2>{faq_html}</div></section>')
    parts.append(inquiry_block(f"DC{vin}V to DC{vout}V {direction.lower()} converter", path, "en"))
    title = f"DC{vin}V to DC{vout}V {direction} Converter_{p0}-{p1}_Kejia Electric"
    desc = f"DC{vin}V to DC{vout}V {direction.lower()} DC-DC converter: input DC{in_lo}V-{in_hi}V, output DC{vout}V +/-1%, {p0}-{p1}, efficiency >= {eff}%, {m['topo_en']}. Ratings, applications, wiring and acceptance."
    layout("en", path, title, desc, "".join(parts), jsonld=[combo_json(vin, vout, False), faq_ld])
    reg("en", path, name_en(vin, vout), "product", "0.7")


def render_sections(sections):
    out = []
    for s in sections:
        out.append(f"<h2>{esc(s['h'])}</h2>")
        for p in s.get("p", []):
            out.append(f"<p>{esc(p)}</p>")
        if s.get("list"):
            out.append("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in s["list"]) + "</ul>")
        if s.get("table"):
            tb = s["table"]
            out.append('<div style="overflow-x:auto"><table class="tbl"><tr>' + "".join(f"<th>{esc(h)}</th>" for h in tb["head"]) + "</tr>" +
                       "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>" for row in tb["rows"]) + "</table></div>")
    return "".join(out)


def article_zh(a, has_en):
    slug = a["slug"]
    path = f"/tech/{slug}/"
    sec_html = render_sections(a["sections"])
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a_)}</p></details>" for q, a_ in a["faq"])
    related = "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in a.get("related", []))
    body = [banner_block(path, a["title"], a["desc"], [("首页", "/"), ("技术资料", "/tech/"), (a["title"], None)], "banner-news.jpg")]
    body.append(f'<section><div class="wrap doc"><div class="note"><b>直接回答：</b>{esc(a["answer"])}</div>'
                f'<p class="note">发布日期：{a["date"]} · 作者：山东科嘉电气技术团队 · 覆盖关键词：{esc("、".join(a["keywords"][:6]))}</p>'
                f'{sec_html}<h2>常见问题</h2><div class="faq">{faq_html}</div>'
                f'<div class="pills">{related}</div>'
                f'<p><a class="btn" href="/contact/">咨询选型</a> <a class="btn dk" href="/selector/">在线选型工具</a></p></div></section>')
    body.append(inquiry_block(a["title"], path))
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": a["title"], "description": a["desc"],
           "inLanguage": "zh-CN", "datePublished": a["date"], "dateModified": a["date"],
           "mainEntityOfPage": BASE + path, "author": {"@id": BASE + "/#org"}, "publisher": {"@id": BASE + "/#org"},
           "keywords": "、".join(a["keywords"]), "articleSection": a["cat"]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in a["faq"]]}]
    layout("zh", path, f"{a['title']}_DC/DC技术资料_科嘉电气", a["desc"], "".join(body), jsonld=ld, has_alt=has_en)
    reg("zh", path, a["title"], "tech", "0.7", lastmod=a["date"])


def article_en(a, slug):
    path = f"/en/tech/{slug}/"
    sec_html = render_sections(a["sections"])
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(x)}</p></details>" for q, x in a["faq"])
    related = "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in a.get("related", []))
    body = [banner_block(path, a["title"], a["desc"], [("Home", "/en/"), ("Tech", "/en/tech/"), (a["title"], None)], "banner-news.jpg")]
    body.append(f'<section><div class="wrap doc"><div class="note"><b>Direct answer:</b> {esc(a["answer"])}</div>'
                f'<p class="note">Published: {a["date"]} · Author: Kejia Electric engineering team · Keywords: {esc(", ".join(a["keywords"][:6]))}</p>'
                f'{sec_html}<h2>FAQ</h2><div class="faq">{faq_html}</div>'
                f'<div class="pills">{related}</div>'
                f'<p><a class="btn" href="/en/contact/">Talk to an engineer</a> <a class="btn dk" href="/en/selector/">Selection tool</a></p></div></section>')
    body.append(inquiry_block(a["title"], path, "en"))
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": a["title"], "description": a["desc"],
           "inLanguage": "en", "datePublished": a["date"], "dateModified": a["date"],
           "mainEntityOfPage": BASE + path, "author": {"@id": BASE + "/#org"}, "publisher": {"@id": BASE + "/#org"},
           "keywords": ", ".join(a["keywords"]), "articleSection": a["cat"]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in a["faq"]]}]
    layout("en", path, f"{a['title']}_Kejia Electric", a["desc"], "".join(body), jsonld=ld)
    reg("en", path, a["title"], "tech", "0.6", lastmod=a["date"])


def build_zh():
    base_pairs = set(all_combos())
    for vin, vout in PAIRS:
        if (vin, vout) in base_pairs:
            continue
        product_zh(vin, vout)
    for a in ZH_ARTICLES:
        article_zh(a, a["slug"] in EN_ARTICLES)


def build_en():
    base_pairs = set(all_combos())
    for vin, vout in PAIRS:
        if (vin, vout) in base_pairs:
            continue
        product_en(vin, vout)
    for slug, a in EN_ARTICLES.items():
        article_en(a, slug)