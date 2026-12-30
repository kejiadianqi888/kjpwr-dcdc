# -*- coding: utf-8 -*-
"""中文页面：首页、产品中心、812 电压组合页、矩阵、选型、行业、技术、新闻等"""
from site_core import *  # noqa
from site_core import D, C, BASE, BRAND, OUT, PAGES, ROOT, TODAY, V, TIER_W, WIRE, IMG_POOL  # noqa
from dcdc_extra_products import PAIRS as EXTRA_PAIRS  # noqa
from dcdc_seo_zh import ZH_ARTICLES  # noqa

def build_home():
    p = "/"
    slides = [("banner-home.jpg",), ("banner-step-up.jpg",), ("banner-step-down.jpg",)]
    hs = ['<div class="hero">'] + [f'<div class="slide{" on" if i == 0 else ""}" style="background-image:url(/img/{s[0]})"></div>' for i, s in enumerate(slides)]
    hs.append(f'<div class="wrap txt"><small>{esc(C["tagline"])}</small><h1>工业 DC/DC 直流变换电源</h1><p>DC24V～DC2000V · 29 个电压等级 · 812 个升压/降压组合 · 100W～50kW</p><a class="btn" href="/products/">查看产品中心</a> <a class="btn gh" href="/selector/">在线选型</a></div>')
    hs.append('<div class="dots">' + "".join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(3)) + "</div></div>")
    body = ["".join(hs)]
    body.append('<section><div class="wrap"><h2 class="sec-t">为什么选择科嘉电气？</h2><p class="sec-p">做直流变换电源，先算清电压、电流与散热，再谈价格。</p><div class="why">'
                '<div class="it"><div class="ic">V</div><h3>全电压谱系</h3><p>DC24V 到 DC2000V 共 29 个电压等级，812 个升压/降压组合均可查参数、接线与验收。</p></div>'
                '<div class="it"><div class="ic">A</div><h3>大电流与高压都能做</h3><p>100W～50kW，低压侧支持并机均流，高压侧按绝缘与均压要求设计。</p></div>'
                '<div class="it"><div class="ic">S</div><h3>按工况定制</h3><p>宽范围输入、恒压/恒流/恒功率、隔离或非隔离，通讯接口与安装方式可选。</p></div>'
                '<div class="it"><div class="ic">T</div><h3>逐台出厂测试</h3><p>绝缘耐压、输出精度、效率、纹波、温升与保护动作，逐项记录。</p></div>'
                '</div><div class="stats"><div><b>29</b><span>电压等级</span></div><div><b>812</b><span>升压/降压组合</span></div><div><b>100W～50kW</b><span>功率范围</span></div><div><b>24V～2000V</b><span>电压范围</span></div></div></div></section>')
    feats = [("p-cab-1.jpg", "dc24v-to-dc48v-step-up", "DC24V转DC48V升压电源", "通信/AGV 低压升压，100W～1kW"),
             ("p-cab-3.jpg", "dc48v-to-dc24v-step-down", "DC48V转DC24V降压电源", "通信电源互转，300W～2kW"),
             ("p-rack-a.jpg", "dc110v-to-dc48v-step-down", "DC110V转DC48V降压电源", "直流屏取电，1kW～5kW"),
             ("p-cab-4.jpg", "dc220v-to-dc110v-step-down", "DC220V转DC110V降压电源", "变电站控制母线，1kW～5kW"),
             ("p-rack-b.jpg", "dc400v-to-dc48v-step-down", "DC400V转DC48V降压电源", "光伏/储能辅源，2kW～20kW"),
             ("p-cab-5.jpg", "dc600v-to-dc24v-step-down", "DC600V转DC24V降压电源", "电镀/工业母线，2kW～20kW"),
             ("p-desk-a.jpg", "dc800v-to-dc400v-step-down", "DC800V转DC400V降压电源", "800V 平台/储能簇，5kW～50kW"),
             ("p-rack-c.jpg", "dc1500v-to-dc400v-step-down", "DC1500V转DC400V降压电源", "1500V 光伏前级，10kW～50kW")]
    cards = "".join(pcard(img, t, f"/products/{s}/", d) for img, s, t, d in feats)
    body.append(f'<section class="dark"><div class="wrap"><h2 class="sec-t">热门电压组合</h2><p class="sec-p">从常用电压入手，进入对应组合页查看参数表、拓扑、接线与验收方法。</p><div class="pgrid">{cards}</div><p style="text-align:center;margin:28px 0 0"><a class="btn" href="/products/">全部 812 个组合</a> <a class="btn gh" href="/voltage-matrix/">电压矩阵图</a></p></div></section>')
    up4 = [(48, 110), (48, 220), (24, 110), (110, 220)]
    dn4 = [(220, 48), (400, 110), (800, 220), (1000, 220)]
    for title, desc, pairs, more in [("直流升压转换器（Boost）", "输入电压低于输出电压时选升压：24V 升 48V、48V 升 220V、300V 升 800V……共 406 个组合。", up4, "/products/step-up/"),
                                     ("直流降压转换器（Buck）", "输入电压高于输出电压时选降压：220V 降 110V、800V 降 400V、1500V 降 400V……共 406 个组合。", dn4, "/products/step-down/")]:
        cs = "".join(pcard(IMG_POOL[(a + b + i) % len(IMG_POOL)], name_zh(a, b), f"/products/{slug_of(a, b)}/", D.scenario(b)[:20]) for i, (a, b) in enumerate(pairs))
        body.append(f'<section class="dark" style="background:#1c1c1c"><div class="wrap"><h2 class="sec-t">{esc(title)}</h2><p class="sec-p">{esc(desc)}</p><div class="pgrid">{cs}</div><p style="text-align:center;margin:26px 0 0"><a class="btn" href="{more}">查看全部组合</a></p></div></section>')
    body.append(f'<section><div class="wrap"><div class="about"><div><h2>关于山东科嘉电气</h2><p class="lead">科嘉电气位于济南市章丘区世纪大道1617号，专注工业电源与电能变换设备。</p><p>{esc(D.ABOUT_ZH[0])}</p><p>{esc(D.ABOUT_ZH[1])}</p><a class="btn" href="/about/">了解更多</a> <a class="btn dk" href="/download/">下载公司样册</a></div><div class="ph"><img src="/img/ws-1.jpg" alt="科嘉电气生产车间" width="862" height="646" loading="lazy"><img src="/img/ws-2.jpg" alt="科嘉电气装配区" width="864" height="576" loading="lazy"><img src="/img/ws-3.jpg" alt="科嘉电气测试区" width="862" height="646" loading="lazy"><img src="/img/ws-4.jpg" alt="科嘉电气机柜装配" width="865" height="649" loading="lazy"></div></div></div></section>')
    tabs = "".join(f'<a class="{"on" if i == 0 else ""}" href="/tech/{a["slug"]}/">{esc(a["title"])}</a>' for i, a in enumerate(D.TECH[:4]))
    arts = "".join(f'<div class="a"><h3><a href="/tech/{a["slug"]}/">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p><a class="rm" href="/tech/{a["slug"]}/">READ MORE……</a></div>' for a in D.TECH[:4])
    body.append(f'<section style="background:var(--bg)"><div class="wrap"><h2 class="sec-t">技术资料</h2><p class="sec-p">选型、拓扑、散热、接线与验收，写给现场工程师的直流变换知识库。</p><div class="tabs"><div class="tl">{tabs}<a href="/tech/">全部技术文章</a></div><div class="artlist">{arts}</div></div></div></section>')
    acs = "".join(f'<a class="card" href="/applications/{a["slug"]}/"><span class="tag">{esc(a["name"])}</span><h3>{esc(a["name"])}</h3><p>{esc(a["summary"])}</p></a>' for a in D.APPS[:6])
    body.append(f'<section><div class="wrap"><h2 class="sec-t">行业应用</h2><p class="sec-p">不同行业的直流母线电压与负载特性不同，选型重点也不同。</p><div class="grid3">{acs}</div></div></section>')
    body.append(f'<section class="dark"><div class="wrap"><h2 class="sec-t">需要选型支持？</h2><p class="sec-p">把输入电压范围、输出电压与电流、环境温度告诉我们，工程师给出型号与接线建议。</p><p style="text-align:center"><a class="btn" href="/contact/">在线询盘</a> <a class="btn gh" href="tel:{C["phone"]}">致电 {esc(C["phone"])}</a></p></div></section>')
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": BRAND, "description": "山东科嘉电气提供DC24V～DC2000V工业DC/DC直流变换电源，覆盖29个电压等级812个升降压组合，功率100W～50kW。", "inLanguage": ["zh-CN", "en"], "publisher": {"@id": BASE + "/#org"}}]
    layout("zh", p, "DC/DC直流变换电源_DC24V-2000V直流升压器_直流降压器厂家_山东科嘉电气",
           "山东科嘉电气有限公司提供DC24V～DC2000V直流升压、降压变换电源，覆盖29个电压等级812个组合，功率100W～50kW，支持宽压输入与按工况定制。", "".join(body), jsonld=ld)
    reg("zh", p, "首页", "home", "1.0")

def build_products():
    p = "/products/"
    parts = [banner_block(p, "DC/DC 直流变换电源产品中心", "DC24V～DC2000V，29 个电压等级，812 个升压/降压组合；也可按功率与行业进入。", [("首页", "/"), ("产品中心", None)])]
    parts.append('<section><div class="wrap"><h2 class="sec-t">按变换方向选</h2><div class="grid2">'
                 '<div class="card"><h3>直流升压转换器（Boost）</h3><p>输入低于输出，406 个组合：24V 升 48V、48V 升 220V、300V 升 800V……</p><p style="margin-top:12px"><a class="btn" href="/products/step-up/">进入升压栏目</a></p></div>'
                 '<div class="card"><h3>直流降压转换器（Buck）</h3><p>输入高于输出，406 个组合：220V 降 110V、800V 降 400V、1500V 降 400V……</p><p style="margin-top:12px"><a class="btn" href="/products/step-down/">进入降压栏目</a></p></div></div></div></section>')
    tier_links = "".join(f'<a href="/products/power/{t.lower()}/">{t}</a>' for t, _ in D.POWER_TIERS)
    parts.append(f'<section style="background:var(--bg)"><div class="wrap"><h2 class="sec-t">按功率选型</h2><p class="sec-p">同一功率档下的全部电压组合。</p><div class="pills" style="justify-content:center">{tier_links}</div><div class="pills" style="justify-content:center"><a href="/voltage-matrix/">29×29 电压矩阵图</a><a href="/selector/">在线选型工具</a></div></div></section>')
    picks = [(24, 48), (48, 24), (48, 110), (110, 48), (220, 110), (110, 220), (220, 48), (400, 48), (48, 400), (600, 24), (800, 400), (400, 800), (800, 48), (1000, 220), (1500, 400), (2000, 1000)]
    cs = "".join(pcard(IMG_POOL[(a + b + i) % len(IMG_POOL)], name_zh(a, b), f"/products/{slug_of(a, b)}/", f"{D.tiers_for(b)[0]}～{D.tiers_for(b)[-1]} · {D.scenario(b)[:18]}") for i, (a, b) in enumerate(picks))
    parts.append(f'<section class="dark"><div class="wrap"><h2 class="sec-t">常用电压组合</h2><div class="pgrid">{cs}</div></div></section>')
    ex_links = "".join(f'<a href="/products/{slug_of(a, b)}/">DC{a}V转DC{b}V</a>' for a, b in EXTRA_PAIRS)
    parts.append('<section style="background:var(--bg)"><div class="wrap"><h2 class="sec-t">低压与特殊电压转换</h2><p class="sec-p">按关键词补充的 12V/5V/3V 低压转换、24V↔12V、48V/60V/72V 转 12V 及特殊电压组合，均提供参数、接线与验收说明。</p><div class="pills" style="justify-content:center">' + ex_links + '</div></div></section>')
    layout("zh", p, "DC/DC直流变换电源产品中心_DC24V-2000V升压降压转换器_科嘉电气",
           "科嘉电气DC/DC产品中心：按升压/降压方向、按功率、按行业查找DC24V～DC2000V直流变换电源，共812个电压组合。", "".join(parts))
    reg("zh", p, "产品中心", "hub", "0.9")

def build_direction_hub(up=True):
    path = "/products/step-up/" if up else "/products/step-down/"
    h1 = "直流升压转换器（Boost）" if up else "直流降压转换器（Buck）"
    lead = "输入电压低于输出电压时使用升压拓扑，共 406 个电压组合。" if up else "输入电压高于输出电压时使用降压拓扑，共 406 个电压组合。"
    if up:
        intro = "升压变换把较低的直流电压抬升到所需电压，理想占空比 D = 1 − Vin/Vout。24V 升 48V 时约占 50%，24V 升 220V 时接近 89%，要重点核算输入电流、电感纹波与器件应力。输入可能高于输出时不能使用简单 Boost 电路，应选升降压或隔离拓扑。"
    else:
        intro = "降压变换把较高的直流电压降到负载电压，理想占空比 D = Vout/Vin。48V 降 24V 时约占 50%，48V 降 5V 时只有 10% 左右。降压时输入电流小于输出电流，大电流在输出侧，线径、端子与保护阈值都按输出侧核算。"
    groups = []
    for a in V:
        items = [b for b in V if (b > a if up else b < a)]
        if not items:
            continue
        links = "".join(f'<a href="/products/{slug_of(a, b)}/">{a}V→{b}V</a>' for b in items)
        groups.append(f'<h2>输入 DC{a}V（{len(items)} 个{"升压" if up else "降压"}组合）</h2><div>{links}</div>')
    body = banner_block(path, h1, lead, [("首页", "/"), ("产品中心", "/products/"), (("升压转换器" if up else "降压转换器"), None)], "banner-step-up.jpg" if up else "banner-step-down.jpg")
    body += f'<section><div class="wrap"><p class="note">{esc(intro)}</p></div></section><section style="padding-top:0"><div class="wrap vlist">{"".join(groups)}</div></section>'
    layout("zh", path, ("直流升压转换器_Boost升压电源_DC24V-2000V升压模块_科嘉电气" if up else "直流降压转换器_Buck降压电源_DC24V-2000V降压模块_科嘉电气"), lead, body)
    reg("zh", path, h1, "hub", "0.9")

def build_power_tiers():
    for label, w in D.POWER_TIERS:
        path = f"/products/power/{label.lower()}/"
        items = [(a, b) for a in V for b in V if a != b and label in D.tiers_for(b)]
        links = "".join(f'<a href="/products/{slug_of(a, b)}/">{a}V→{b}V</a>' for a, b in items)
        body = banner_block(path, f"{label} DC/DC 直流变换电源", f"功率档 {label} 的全部电压组合，共 {len(items)} 个页面。", [("首页", "/"), ("产品中心", "/products/"), (label, None)])
        body += f'<section><div class="wrap vlist"><h2>{label} 全部电压组合</h2><div>{links}</div></div></section>'
        layout("zh", path, f"{label} DC/DC直流变换电源_{label}直流升压降压转换器_科嘉电气", f"科嘉电气{label}功率档DC/DC直流变换电源，覆盖DC24V～DC2000V全部升压、降压电压组合。", body)
        reg("zh", path, f"{label} DC/DC电源", "hub", "0.6")

def combo_zh(vin, vout):
    m = metrics(vin, vout)
    up = m["up"]
    tiers = m["tiers"]
    p0, p1 = tiers[0], tiers[-1]
    i_in_max = m["pmax"] / (vin * m["eff"] / 100)
    i_out_max = m["pmax"] / vout
    i_out_min = m["pmin"] / vout
    in_lo, in_hi = round(vin * 0.75), round(vin * 1.25)
    d_pct = m["duty"]
    v_ovp, v_uvp = round(vout * 1.1), round(vout * 0.9)
    loss = m["pmax"] * (1 - m["eff"] / 100)
    w_in, w_out = wire_mm2(i_in_max), wire_mm2(i_out_max)
    tier_rows = "".join(f"<tr><td>{t}</td><td>{fmt_a(TIER_W[t] / vout)} A</td><td>{fmt_a(TIER_W[t] / (vin * m['eff'] / 100))} A</td></tr>" for t in tiers)
    spec = f"""<table class="tbl spec">
<tr><td>额定输入电压</td><td>DC{vin}V</td><td>输入电压范围</td><td>DC{in_lo}V～DC{in_hi}V（-25%～+25%）</td></tr>
<tr><td>额定输出电压</td><td>DC{vout}V</td><td>输出电压调节</td><td>DC{round(vout * 0.9)}V～DC{round(vout * 1.1)}V（±10%）</td></tr>
<tr><td>电压变换比</td><td>{m['ratio']:.2f}（{'升压' if up else '降压'}）</td><td>理想占空比</td><td>{d_pct:.1f}%</td></tr>
<tr><td>功率档位</td><td>{' / '.join(tiers)}</td><td>建议输出电流</td><td>{fmt_a(i_out_min)} A～{fmt_a(i_out_max)} A</td></tr>
<tr><td>最大输入电流</td><td>{fmt_a(i_in_max)} A（{p1} 满载）</td><td>整机效率</td><td>≥{m['eff']}%（满载）</td></tr>
<tr><td>拓扑结构</td><td>{m['topo_zh']}</td><td>隔离方式</td><td>{'隔离型（输入输出不共地）' if m['iso'] else '非隔离型（输入输出共地）'}</td></tr>
<tr><td>隔离耐压</td><td>{'3000V AC/1min（≥600V 侧）' if max(vin, vout) >= 600 else '1500V AC/1min（可选 3000V AC）'}</td><td>纹波与噪声</td><td>≤1%（Vp-p）或 ≤100mV，取较大者</td></tr>
<tr><td>保护功能</td><td>输入欠压/过压、输出过压（{v_ovp}V±2%）、过流（1.2 倍额定）、短路、过温（85℃）</td><td>冷却方式</td><td>{'强制风冷' if m['pmax'] >= 2000 else '自然冷却或强制风冷'}</td></tr>
<tr><td>工作温度</td><td>-20℃～+55℃，45℃以上按 1%～2%/℃ 降额</td><td>通讯接口</td><td>RS485 / Modbus、CAN、干接点（选配）</td></tr>
<tr><td>安装方式</td><td>机架式 19 英寸 / 立式机柜 / 壁挂（按机型）</td><td>参考标准</td><td>按订货技术协议与出厂检验要求</td></tr>
</table>
<p class="note">表中为典型参数，用于选型初筛；具体数值以订货型号的技术协议与出厂检验报告为准。输出电压、功率、通讯接口与安装方式可按需求定制。</p>"""
    vin_meta = D.VMETA[vin][0]
    vout_meta = D.VMETA[vout][0]
    sc = D.scenario(vout)
    if up:
        opening = (f"DC{vin}V 转 DC{vout}V 直流升压电源用于把 {vin}V 直流母线抬升到 {vout}V。输入侧通常来自{vin_meta}，输出侧多用于{vout_meta}；{sc}等场景都能见到这一组合。"
                   f"按功率档 {p0}～{p1} 计算，输出电流约 {fmt_a(i_out_min)}～{fmt_a(i_out_max)} A，输入电流最大约 {fmt_a(i_in_max)} A。")
        topo_p = (f"输入 {vin}V 经输入滤波、软启动与保护电路后进入 {m['topo_zh']}。Boost 电路在主开关管导通时由电感储能，关断时电感与输入电源叠加向输出侧释放能量，理想占空比 D = 1 − Vin / Vout = 1 − {vin}/{vout} ≈ {d_pct:.1f}%。"
                  f"在额定 {vin}V 输入、{vout}V 输出时，开关管与整流器件承受的电压不低于输出电压，按 1.2 倍余量应选 {round(vout * 1.2)}V 以上耐压的器件；电感平均电流约等于输入电流，满载时约 {fmt_a(i_in_max)} A，饱和电流按 1.3 倍以上选取。")
        if m["iso"]:
            topo_p += f"该组合升压比达到 {m['ratio']:.1f} 倍，采用隔离型拓扑：高频变压器承担主要升压，占空比不受 {d_pct:.1f}% 的限制，副边整流管与输出电容的电压应力也更容易控制，同时实现输入输出电气隔离。"
        else:
            topo_p += "该升压比落在非隔离 Boost 的常规区间，效率高、体积小；若现场要求输入输出电气隔离，或后级接有需要与母线隔离的传感器与保护装置，请在询价时改用隔离型方案。"
    else:
        opening = (f"DC{vin}V 转 DC{vout}V 直流降压电源用于把 {vin}V 直流母线降到 {vout}V。输入侧通常来自{vin_meta}，输出侧多用于{vout_meta}；{sc}等场景都能见到这一组合。"
                   f"按功率档 {p0}～{p1} 计算，输出电流约 {fmt_a(i_out_min)}～{fmt_a(i_out_max)} A，输入电流最大约 {fmt_a(i_in_max)} A。")
        topo_p = (f"输入 {vin}V 经输入滤波、软启动与保护电路后进入 {m['topo_zh']}。Buck 电路由开关管斩波、电感与电容滤波得到输出，理想占空比 D = Vout / Vin = {vout}/{vin} ≈ {d_pct:.1f}%。"
                  f"在额定 {vin}V 输入时，开关管承受的电压接近输入电压，按 1.2 倍余量应选 {round(vin * 1.2)}V 以上耐压的器件；输出电流平均值为 {fmt_a(i_out_max)} A（{p1} 满载），续流器件与输出电容的电流应力都集中在这一侧。")
        if m["iso"]:
            topo_p += f"该组合降压比只有 {m['ratio']:.2f}（输出约为输入的 {m['ratio'] * 100:.0f}%），采用隔离型拓扑：高频变压器承担主要压降，副边同步整流后在输出侧滤波，同时实现输入输出电气隔离。"
        else:
            topo_p += "该降压比落在同步 Buck 的常规区间（0.25～1），同步整流降低续流损耗，效率较高；需要输入输出隔离、绝缘监测兼容或抗共模干扰的场合，请改用隔离型方案。"
    wire_p = (f"按最大电流估算：输入侧最大约 {fmt_a(i_in_max)} A，柜内铜线按 4A/mm² 建议截面不小于 {w_in} mm²；输出侧最大约 {fmt_a(i_out_max)} A，建议截面不小于 {w_out} mm²。"
              f"直流低压大电流回路的线路压降应控制在额定电压的 1% 以内，线缆过长时加大截面并复核实测压降。")
    steps = ("<ol>"
             "<li>断电、验电、挂牌上锁，核对电源铭牌上的输入输出电压与极性标识。</li>"
             "<li>固定机箱，确认进出风口畅通，多台并排时同机箱间距不小于 50mm。</li>"
             "<li>先接保护地 PE，再接输入正负极，最后接输出正负极；端子按标称力矩紧固后轻拉确认。</li>"
             f"<li>确认输入电压在 DC{in_lo}V～DC{in_hi}V 范围内，合上输入开关，观察面板自检与输出电压。</li>"
             f"<li>空载测量输出电压应为 DC{vout}V±1%；带远端使能（EN）的机型先确认使能逻辑再给信号。</li>"
             "<li>按 30%、50%、80%、100% 逐步加载，记录电压、电流、纹波与温升，确认保护未误动作。</li>"
             "<li>关机时先卸负载再断输入，避免带载断开引起输入端过电压。</li></ol>")
    accept = (f"<ul>"
              f"<li><b>输出精度</b>：空载、半载、满载三点测量，{vout}V 输出误差在 ±1% 以内。</li>"
              f"<li><b>效率</b>：额定 {vin}V 输入、满载实测不低于 {m['eff']}%；同时记录 30%、50%、80% 负载点的效率。</li>"
              f"<li><b>纹波与噪声</b>：示波器 20MHz 带宽限制、接地弹簧跨接输出电容测量，峰峰值不大于 1% 输出电压（{round(vout * 0.01)}V）或 100mV，取较大者。</li>"
              f"<li><b>温升</b>：满载连续运行 30 分钟，关键器件不超过降额曲线规定值；{p1} 满载损耗约 {loss:.0f} W，散热条件按此预留。</li>"
              f"<li><b>绝缘耐压</b>：隔离机型按 {'3000V AC' if max(vin, vout) >= 600 else '1500V AC'}/1min 测试，无击穿、漏电流在限值内。</li>"
              f"<li><b>保护动作</b>：输出过压点 {v_ovp}V±2%（欠压点 {v_uvp}V）、过流点 1.2 倍额定（{fmt_a(i_out_max * 1.2)} A）、输出短路与过温应可靠动作，排除故障后可自恢复。</li>"
              f"<li><b>并机均流</b>（并机机型）：多台并联时各台电流偏差不大于 5%。</li></ul>")
    mist = [
        f"<b>按标称功率选型，忽略降额。</b>{p1} 是 25℃ 下的满载值；机柜内温度常到 45℃ 以上，按 1%～2%/℃ 降额后可用功率会明显下降，应按现场温度折减选型。",
        (f"<b>只看输出电流，不算输入电流。</b>升压时输入电流大于输出电流：{vout}V 侧 {fmt_a(i_out_max)} A 时，{vin}V 侧约 {fmt_a(i_in_max)} A，输入线径与保险丝必须按这一侧选。" if up else
         f"<b>只看输入电流，不算输出电流。</b>降压时输出电流大于输入电流：{vin}V 侧输入只有约 {fmt_a(i_in_max)} A，{vout}V 侧却有 {fmt_a(i_out_max)} A，输出母排与端子按这一侧选。"),
        f"<b>忽略输入范围下限。</b>输入跌到 DC{in_lo}V 时输入电流升至约 {fmt_a(m['pmax'] / (in_lo * m['eff'] / 100))} A，输入欠压保护点应设在 {in_lo}V 以下并留回差。",
        ("<b>把隔离与共地混用。</b>非隔离机型的输入负极与输出负极直通，若两端各自接地会形成环流；需要两端独立接地或接入绝缘监测系统时必须选隔离机型。" if not m["iso"] else
         "<b>把隔离机型当作可以随意接地。</b>隔离机型的输入地与输出地分开，但各自仍须按系统接地图一点接地，输出浮地时需抑制共模噪声。"),
        f"<b>按自然冷却估散热。</b>满载损耗约 {loss:.0f} W，密闭机柜内这些热量会使环境温度继续升高，必须保证风道或改用液冷，滤网要定期清理。",
    ]
    if up and m["ratio"] > 4:
        mist.append(f"<b>用非隔离 Boost 做高升压比。</b>{vin}V 升到 {vout}V 的升压比为 {m['ratio']:.1f}，已超出常规 Boost 的舒适区，应使用隔离拓扑或两级变换，否则效率、纹波与器件应力都会失控。")
    if (not up) and m["ratio"] < 0.25:
        mist.append(f"<b>用单级 Buck 硬吃大压差。</b>{vin}V 降到 {vout}V 的降压比只有 {m['ratio']:.2f}，占空比仅 {d_pct:.1f}%，单级 Buck 的最小导通时间难以保证，应选隔离拓扑或两级降压。")
    if vout <= 48:
        mist.append(f"<b>低压大电流不核算端子温升。</b>{vout}V 侧电流可达 {fmt_a(i_out_max)} A，端子与母排要按实测温升选型，不能只看载流量标称值。")
    sel = (f"<ul><li><b>功率</b>：按持续负载电流乘输出电压计算，再按现场最高环境温度降额后留 20%～30% 余量；本组合可选档位 {' / '.join(tiers)}。</li>"
           f"<li><b>拓扑</b>：{m['topo_zh']}，{'隔离型' if m['iso'] else '非隔离型'}；系统要求输入输出隔离或需接绝缘监测时改选隔离机型。</li>"
           f"<li><b>输入</b>：按 DC{in_lo}V～DC{in_hi}V 设计，最高输入留 1.2 倍瞬态余量；输入侧熔断器额定电流不小于 {fmt_a(i_in_max * 1.25)} A。</li>"
           f"<li><b>输出</b>：需要恒流充电时选恒压/恒流（CC/CV）机型；需要并联扩容时选带均流并机功能的机型。</li>"
           f"<li><b>散热与安装</b>：{'强制风冷，保证进出风间距' if m['pmax'] >= 2000 else '自然冷却或小风量强制风冷'}；机柜内安装时预留散热空间。</li></ul>")
    faqs = [
        (f"DC{vin}V 转 DC{vout}V 电源的输入电压允许范围是多少？", f"额定 DC{vin}V，允许 DC{in_lo}V～DC{in_hi}V；最高输入留 1.2 倍瞬态余量，最低输入时输入电流约 {fmt_a(m['pmax'] / (in_lo * m['eff'] / 100))} A。"),
        (f"输出电压 DC{vout}V 可以微调吗？", f"可以。输出电压在 DC{round(vout * 0.9)}V～DC{round(vout * 1.1)}V 范围内可调（±10%），稳压精度 ±0.5%～±1%。"),
        (f"{vin}V 转 {vout}V 的效率是多少？", f"满载效率不低于 {m['eff']}%；{p1} 满载时损耗约 {loss:.0f} W，散热设计按这个损耗预留。"),
        ("可以长期满载运行吗？", "可以，但需按环境温度降额：45℃ 以下可满载，45℃ 以上按 1%～2%/℃ 降额，55℃ 时约为额定的 70%～80%。"),
        ("能并联扩容吗？", "支持并机的机型可并联，各台均流偏差不大于 5%；不支持并机的机型不能直接并联。"),
        ("能定制电压、功率或通讯接口吗？", "可以。输入输出电压在 DC24V～DC2000V 范围内、功率 100W～50kW 均可按需求定制，可选 RS485/Modbus、CAN 与干接点。"),
    ]
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    rels = []
    i = V.index(vin)
    for j in (i - 1, i + 1):
        if 0 <= j < len(V):
            rels.append((slug_of(V[j], vout), name_zh(V[j], vout)))
    k = V.index(vout)
    for j in (k - 1, k + 1):
        if 0 <= j < len(V):
            rels.append((slug_of(vin, V[j]), name_zh(vin, V[j])))
    rel = "".join(f'<a href="/products/{s}/">{esc(t)}</a>' for s, t in rels) + '<a href="/products/step-up/">升压转换器</a><a href="/products/step-down/">降压转换器</a><a href="/voltage-matrix/">电压矩阵图</a>'
    pimg = IMG_POOL[(vin + vout) % len(IMG_POOL)]
    parts = [banner_block(f"/products/{slug_of(vin, vout)}/", name_zh(vin, vout),
                          f"输入 DC{vin}V｜输出 DC{vout}V｜{p0}～{p1}｜效率 ≥{m['eff']}%｜{m['topo_zh']}",
                          [("首页", "/"), ("产品中心", "/products/"), ("升压转换器" if up else "降压转换器", "/products/step-up/" if up else "/products/step-down/"), (f"DC{vin}V转DC{vout}V", None)],
                          "banner-step-up.jpg" if up else "banner-step-down.jpg")]
    parts.append(f'<section><div class="wrap"><div class="two"><div class="im"><img src="/img/{pimg}" alt="{esc(name_zh(vin, vout))}" width="520" height="420"></div><div class="doc"><div class="note"><b>直接回答：</b>DC{vin}V 转 DC{vout}V 直流{"升压" if up else "降压"}电源，输入范围 DC{in_lo}V～DC{in_hi}V，输出 DC{vout}V，功率 {p0}～{p1}，满载效率 ≥{m["eff"]}%，采用{m["topo_zh"]}。满载输出电流约 {fmt_a(i_out_max)} A，最大输入电流约 {fmt_a(i_in_max)} A；按最高环境温度降额后留 20%～30% 余量。</div><p>{esc(opening)}</p><p class="note">下面按“参数表 → 拓扑 → 接线 → 验收 → 误区 → 选型 → 问答”展开，现场施工和验收可以直接照着做。</p><p><a class="btn" href="#inquiry">获取报价</a> <a class="btn dk" href="/contact/">技术咨询</a></p><div class="pills">{rel}</div></div></div></div></section>')
    parts.append(f'<section style="padding-top:0"><div class="wrap doc"><h2>一、技术参数</h2>{spec}<h2>功率档位与电流对照</h2><table class="tbl"><tr><th>功率档</th><th>额定输出电流（DC{vout}V）</th><th>输入电流（DC{vin}V，效率按 {m["eff"]}%）</th></tr>{tier_rows}</table></div></section>')
    parts.append(f'<section style="background:var(--bg)"><div class="wrap doc"><h2>二、拓扑与工作原理</h2><p>{esc(topo_p)}</p><h2>三、接线与上电步骤</h2><p>{esc(wire_p)}</p>{steps}</div></section>')
    parts.append(f'<section><div class="wrap doc"><h2>四、验收与测试方法</h2>{accept}<h2>五、常见误区</h2><ul>{"".join("<li>" + x + "</li>" for x in mist)}</ul><h2>六、选型建议</h2>{sel}</div></section>')
    parts.append(f'<section style="background:var(--bg)"><div class="wrap doc faq"><h2>七、常见问题</h2>{faq_html}</div></section>')
    parts.append(inquiry_block(f"DC{vin}V转DC{vout}V直流{'升压' if up else '降压'}电源", f"/products/{slug_of(vin, vout)}/"))
    title = f"DC{vin}V转DC{vout}V直流{'升压' if up else '降压'}电源_{vin}V转{vout}V转换器_{p0}-{p1}_效率≥{m['eff']}%_科嘉电气"
    desc = f"DC{vin}V转DC{vout}V直流{'升压' if up else '降压'}电源：输入DC{in_lo}V～{in_hi}V，输出DC{vout}V±1%，功率{p0}～{p1}，效率≥{m['eff']}%，{m['topo_zh']}；含参数表、接线步骤、验收方法与常见误区。"
    layout("zh", f"/products/{slug_of(vin, vout)}/", title, desc, "".join(parts), jsonld=[combo_json(vin, vout, True), faq_ld])
    reg("zh", f"/products/{slug_of(vin, vout)}/", name_zh(vin, vout), "product", "0.8")

def matrix_html(en=False):
    rows = ['<div class="mwrap"><div class="matrix">']
    rows.append('<span class="hd">' + ("In＼Out" if en else "输入＼输出") + '</span>' + "".join(f'<span class="hd">{v}V</span>' for v in V))
    for a in V:
        cells = [f'<span class="hd">{a}V</span>']
        for b in V:
            if a == b:
                cells.append('<span>—</span>')
            else:
                href = f"/{'en/' if en else ''}products/{slug_of(a, b)}/"
                cells.append(f'<a class="{"up" if b > a else "dn"}" href="{href}" title="{esc(name_en(a, b) if en else name_zh(a, b))}">{b}</a>')
        rows.append("".join(cells))
    rows.append("</div></div>")
    return "".join(rows)

def build_matrix():
    p = "/voltage-matrix/"
    legend = '<p class="note">横读为输入电压，竖读为输出电压：<span style="color:#1556a0">蓝色格为升压（输出&gt;输入）</span>，<span style="color:#1e6b33">绿色格为降压（输出&lt;输入）</span>，点击任意格进入对应电压组合页。共 29 个电压等级、812 个组合。</p>'
    body = banner_block(p, "直流电压转换对照表 · 29×29 电压矩阵", "DC24V～DC2000V 全部升压/降压组合一览，点击格子进入对应产品页。", [("首页", "/"), ("产品中心", "/products/"), ("电压矩阵图", None)]) + f'<section><div class="wrap">{legend}{matrix_html()}</div></section>'
    layout("zh", p, "直流电压转换对照表_DC24V-2000V升降压电压矩阵_DC-DC组合大全_科嘉电气", "29个直流电压等级、812个升压/降压组合的电压矩阵图，点击格子查看DC24V～DC2000V各电压组合的参数、接线与验收。", body)
    reg("zh", p, "电压矩阵图", "hub", "0.9")
    legend_en = '<p class="note">Read horizontally for input voltage and vertically for output voltage: blue cells are step-up (output above input), green cells are step-down (output below input). 29 voltage levels, 812 combinations.</p>'
    body_en = banner_block("/en/voltage-matrix/", "DC Voltage Conversion Matrix: 29 × 29", "Every boost and step-down combination from DC24V to DC2000V; click a cell to open the product page.", [("Home", "/en/"), ("Products", "/en/products/"), ("Voltage Matrix", None)]) + f'<section><div class="wrap">{legend_en}{matrix_html(True)}</div></section>'
    layout("en", "/en/voltage-matrix/", "DC Voltage Conversion Matrix_DC24V-2000V Boost & Buck Combinations_Kejia Electric", "Interactive 29x29 DC voltage matrix with 812 boost and step-down combinations from DC24V to DC2000V.", body_en)
    reg("en", "/en/voltage-matrix/", "Voltage Matrix", "hub", "0.8")

def selector_form(en=False):
    opts_v = "".join(f'<option value="{v}">{v}V</option>' for v in V)
    opts_p = "".join(f'<option value="{w}">{t}</option>' for t, w in D.POWER_TIERS)
    if en:
        return f'<form class="selform card" style="max-width:620px;margin:0 auto"><label>Input voltage (V)</label><select name="vin">{opts_v}</select><label>Output voltage (V)</label><select name="vout">{opts_v}</select><label>Power</label><select name="pw">{opts_p}</select><p style="color:#888;font-size:13px">Choose input, output and power; the matching converter page will open.</p><button class="btn" type="submit">Open converter page</button></form>'
    return f'<form class="selform card" style="max-width:620px;margin:0 auto"><label>输入电压（V）</label><select name="vin">{opts_v}</select><label>输出电压（V）</label><select name="vout">{opts_v}</select><label>功率</label><select name="pw">{opts_p}</select><p style="color:#888;font-size:13px">选择后点击按钮，将跳转到对应电压组合页，查看参数表、拓扑、接线与验收。</p><button class="btn" type="submit">查看推荐型号页</button></form>'

def build_selector():
    p = "/selector/"
    body = banner_block(p, "DC/DC 电源在线选型工具", "选择输入电压、输出电压与功率，直接进入对应的电压组合页。", [("首页", "/"), ("选型工具", None)]) + f'<section><div class="wrap">{selector_form()}</div></section>'
    layout("zh", p, "DC/DC电源选型工具_输入输出电压功率快速选型_科嘉电气", "输入输入电压、输出电压与功率，快速找到科嘉电气对应的DC/DC直流变换电源型号页。", body)
    reg("zh", p, "选型工具", "hub", "0.8")
    body_en = banner_block("/en/selector/", "DC-DC Selection Tool", "Pick input voltage, output voltage and power to open the matching converter page.", [("Home", "/en/"), ("Selection Tool", None)]) + f'<section><div class="wrap">{selector_form(True)}</div></section>'
    layout("en", "/en/selector/", "DC-DC Converter Selection Tool_Kejia Electric", "Choose input voltage, output voltage and power to find the matching Kejia DC-DC converter.", body_en)
    reg("en", "/en/selector/", "Selection Tool", "page", "0.5")

def build_apps():
    p = "/applications/"
    cards = "".join(f'<a class="card" href="/applications/{a["slug"]}/"><span class="tag">{esc(a["name"])}</span><h3>{esc(a["name"])}</h3><p>{esc(a["summary"])}</p></a>' for a in D.APPS)
    body = banner_block(p, "DC/DC 电源行业应用", "光伏、储能、充电、轨交、电力直流屏、通信、AGV 与电镀电解的直流变换方案。", [("首页", "/"), ("行业应用", None)], "banner-apps.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("zh", p, "DC/DC电源行业应用_光伏储能充电轨交电力通信_直流变换方案_科嘉电气", "科嘉电气DC/DC直流变换电源在光伏、储能、充电桩、轨道交通、电力直流屏、通信、AGV与电镀电解行业的应用方案。", body)
    reg("zh", p, "行业应用", "hub", "0.8")
    for a in D.APPS:
        path = f"/applications/{a['slug']}/"
        tiers = "".join(f'<a href="/products/{slug_of(x, y)}/">{esc(name_zh(x, y))}</a>' for x, y in a["pairs"])
        body = banner_block(path, a["name"], a["summary"], [("首页", "/"), ("行业应用", "/applications/"), (a["name"], None)], "banner-apps.jpg")
        body += '<section><div class="wrap doc">' + "".join(f"<p>{esc(x)}</p>" for x in a["body"]) + f'<h2>典型电压组合</h2><div class="pills">{tiers}</div><p><a class="btn" href="/contact/">咨询选型</a></p></div></section>' + inquiry_block(a["name"], path)
        layout("zh", path, f"{a['name']}_DC/DC直流变换电源方案_科嘉电气", a["summary"], body)
        reg("zh", path, a["name"], "app", "0.7")

def build_tech():
    p = "/tech/"
    cards = "".join(f'<a class="card" href="/tech/{a["slug"]}/"><span class="tag">{esc(a["cat"])}</span><h3>{esc(a["title"])}</h3><p>{esc(a["desc"])}</p></a>' for a in D.TECH)
    cards += "".join(f'<a class="card" href="/tech/{a["slug"]}/"><span class="tag">{esc(a["cat"])}</span><h3>{esc(a["title"])}</h3><p>{esc(a["desc"])}</p></a>' for a in ZH_ARTICLES)
    body = banner_block(p, "DC/DC 技术资料", "选型、拓扑、散热、接线验收与安规，写给现场工程师的直流变换知识库。", [("首页", "/"), ("技术资料", None)], "banner-news.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("zh", p, "DC/DC技术资料_直流变换器选型_拓扑_散热_接线验收_科嘉电气", "DC/DC直流变换电源技术资料：选型七步法、Boost与Buck对比、隔离与非隔离、效率与散热降额、接线验收、高压安规与纹波测量。", body)
    reg("zh", p, "技术资料", "hub", "0.8")
    for a in D.TECH:
        path = f"/tech/{a['slug']}/"
        doc = "".join(f"<h2>{esc(h)}</h2>" + "".join(f"<p>{esc(x)}</p>" for x in ps) for h, ps in a["body"])
        body = banner_block(path, a["title"], a["desc"], [("首页", "/"), ("技术资料", "/tech/"), (a["title"], None)], "banner-news.jpg")
        body += f'<section><div class="wrap doc"><p class="note">{esc(a["desc"])}</p><p class="note">发布日期：2026-12-29 · 更新日期：2026-12-29 · 作者：山东科嘉电气技术团队</p>{doc}<p><a class="btn" href="/contact/">需要选型支持？</a> <a class="btn dk" href="/voltage-matrix/">查看电压矩阵</a></p></div></section>'
        ld = {"@context": "https://schema.org", "@type": "TechArticle", "headline": a["title"], "description": a["desc"], "inLanguage": "zh-CN", "datePublished": "2026-12-29", "dateModified": "2026-12-29", "mainEntityOfPage": BASE + path, "author": {"@id": BASE + "/#org"}, "publisher": {"@id": BASE + "/#org"}}
        layout("zh", path, f"{a['title']}_DC/DC技术资料_科嘉电气", a["desc"], body, jsonld=[ld])
        reg("zh", path, a["title"], "tech", "0.6", lastmod="2026-12-29")

def load_auto_news():
    f = ROOT / "data" / "news_auto.json"
    if f.exists():
        try:
            return json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []

def news_items(en=False):
    out = []
    for i, x in enumerate(load_auto_news()):
        title = (x.get("title_en") if en and x.get("title_en") else x.get("title", ""))
        out.append(dict(slug=f"news-{i + 1}", title=title, excerpt=x.get("excerpt_en") if en and x.get("excerpt_en") else x.get("excerpt", ""),
                        body=(x.get("body_en") if en and x.get("body_en") else x.get("body", [])), date=x.get("date", TODAY)))
    return out

def build_news():
    p = "/news/"
    items = news_items(False)
    cards = "".join(f'<div class="card"><span class="tag">{esc(x["date"])}</span><h3><a href="/news/{x["slug"]}/">{esc(x["title"])}</a></h3><p>{esc(x["excerpt"])}</p></div>' for x in items) or "<p>暂无内容</p>"
    body = banner_block(p, "新闻资讯与技术动态", "DC/DC 直流变换电源的选型实践、行业应用与产品动态。", [("首页", "/"), ("新闻资讯", None)], "banner-news.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("zh", p, "DC/DC直流变换电源新闻资讯_技术动态_科嘉电气", "科嘉电气DC/DC直流变换电源新闻资讯与技术动态，分享选型实践与行业应用。", body)
    reg("zh", p, "新闻资讯", "hub", "0.7")
    for x in items:
        path = f"/news/{x['slug']}/"
        doc = "".join(f"<p>{esc(par)}</p>" for par in x["body"])
        body = banner_block(path, x["title"], x["excerpt"], [("首页", "/"), ("新闻资讯", "/news/"), (x["date"], None)], "banner-news.jpg") + f'<section><div class="wrap doc"><p class="note">发布日期：{esc(x["date"])}</p>{doc}</div></section>'
        ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": x["title"], "datePublished": x["date"], "description": x["excerpt"], "inLanguage": "zh-CN", "mainEntityOfPage": BASE + path, "author": {"@id": BASE + "/#org"}}
        layout("zh", path, f"{x['title']}_科嘉电气", x["excerpt"], body, jsonld=[ld])
        reg("zh", path, x["title"], "news", "0.6")

def build_cases():
    p = "/cases/"
    cards = "".join(f'<div class="card"><div class="caseimg"><img src="/img/{c["img"]}" alt="{esc(c["title"])}" loading="lazy"></div><span class="tag">{esc(c["tag"])}</span><h3>{esc(c["title"])}</h3><p>{esc(c["text"])}</p></div>' for c in D.CASES)
    body = banner_block(p, "项目案例", "科嘉电气 DC/DC 直流变换电源在各行业现场的应用。", [("首页", "/"), ("项目案例", None)], "banner-about.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("zh", p, "DC/DC电源项目案例_光伏储能充电轨交电力_科嘉电气", "科嘉电气DC/DC直流变换电源在光伏、储能、充电、轨交、电力、通信、AGV与电镀行业的现场应用案例。", body)
    reg("zh", p, "项目案例", "page", "0.6")

def build_faq():
    p = "/faq/"
    cats = {"dcdc": "概念区别", "topology": "拓扑与隔离", "spec": "参数指标", "select": "选型方法", "wire": "接线与安装", "thermal": "散热与温升", "use": "使用维护", "safety": "高压与安规", "custom": "定制"}
    groups = {}
    for q, a, c in D.FAQ:
        groups.setdefault(cats.get(c, "其他"), []).append((q, a))
    html = "".join(f"<h2>{esc(k)}</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in v) for k, v in groups.items())
    body = banner_block(p, "常见问题 FAQ", "关于 DC/DC 直流变换电源选型、使用、散热与安规的高频问题。", [("首页", "/"), ("常见问题", None)], "banner-products.jpg") + f'<section><div class="wrap doc faq">{html}</div></section>'
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in D.FAQ]}
    layout("zh", p, "DC/DC电源常见问题_选型_隔离_散热_接线_科嘉电气", "DC/DC直流变换电源常见问题解答：与直流稳压电源的区别、升压降压选择、效率、隔离、功率余量、线径、并机、温升与高压安规。", body, jsonld=[ld])
    reg("zh", p, "常见问题", "page", "0.7")

def build_about():
    p = "/about/"
    doc = "".join(f"<p>{esc(x)}</p>" for x in D.ABOUT_ZH)
    ws_dims = {1: (862, 646), 2: (864, 576), 3: (862, 646), 4: (865, 649)}
    ws = "".join(f'<img src="/img/ws-{i}.jpg" alt="科嘉电气车间与生产设备" width="{ws_dims[i][0]}" height="{ws_dims[i][1]}" loading="lazy">' for i in range(1, 5))
    body = banner_block(p, "关于山东科嘉电气", "专注工业电源与电能变换设备，DC/DC 直流变换电源覆盖 DC24V～DC2000V。", [("首页", "/"), ("关于我们", None)], "banner-about.jpg")
    body += f'<section><div class="wrap"><div class="two"><div class="doc">{doc}<p><b>公司名称：</b>{esc(C["name"])}<br><b>地址：</b>{esc(C["addr"])}<br><b>电话：</b>{esc(C["phone"])}（微信同号）<br><b>邮箱：</b>{esc(C["email"])}</p><p><a class="btn" href="/contact/">联系我们</a> <a class="btn dk" href="/download/">下载公司样册</a></p></div><div class="ph" style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{ws}</div></div></div></section>'
    layout("zh", p, "关于我们_山东科嘉电气有限公司_DC/DC直流变换电源制造商", "山东科嘉电气有限公司，位于济南市章丘区世纪大道1617号，专注工业电源与电能变换设备，DC/DC直流变换电源覆盖DC24V～DC2000V。", body)
    reg("zh", p, "关于我们", "page", "0.6")

def build_contact():
    p = "/contact/"
    info = f"""<div class="doc"><h2>联系方式</h2><p><b>公司名称：</b>{esc(C['name'])}</p><p><b>电话：</b><a href="tel:{C['phone']}">{esc(C['phone'])}</a>（微信同号）</p><p><b>邮箱：</b><a href="mailto:{C['email']}">{esc(C['email'])}</a></p><p><b>WhatsApp：</b>{esc(C['whatsapp'])}</p><p><b>地址：</b>{esc(C['addr'])}</p><img src="/img/qr-wechat.jpg" alt="科嘉电气微信二维码" width="160" height="160" style="width:160px;margin-top:8px"></div>"""
    body = banner_block(p, "联系我们", "选型咨询、报价与定制需求，欢迎来电或在线留言。", [("首页", "/"), ("联系我们", None)], "banner-contact.jpg") + f'<section><div class="wrap"><div class="two">{info}<div>{inquiry_block("联系科嘉电气", "/contact/")}</div></div></div></section>'
    layout("zh", p, "联系我们_山东科嘉电气有限公司_电话15820090586", f"山东科嘉电气有限公司联系方式：电话{C['phone']}（微信同号），邮箱{C['email']}，地址{C['addr']}。", body)
    reg("zh", p, "联系我们", "page", "0.6")

def build_download():
    p = "/download/"
    body = banner_block(p, "公司样册下载", "科嘉电气 DC/DC 直流变换电源产品样册（PDF），包含电压谱系、产品系列与选型说明。", [("首页", "/"), ("样册下载", None)], "banner-about.jpg")
    body += '<section><div class="wrap"><div class="card" style="max-width:760px;margin:0 auto;display:flex;gap:20px;align-items:center;flex-wrap:wrap"><img src="/img/p-cab-1.jpg" alt="科嘉电气DC/DC电源样册" style="width:180px;height:auto"><div><h3>山东科嘉电气 DC/DC 直流变换电源产品样册</h3><p>DC24V～DC2000V 电压谱系、升压/降压拓扑、常用组合与选型步骤。</p><p style="margin-top:12px"><a class="btn" href="/assets/brochure.pdf" download>下载 PDF 样册</a> <a class="btn dk" href="/contact/">索取完整规格书</a></p></div></div></div></section>'
    layout("zh", p, "公司样册下载_DC/DC直流变换电源产品样册_科嘉电气", "下载山东科嘉电气DC/DC直流变换电源产品样册PDF，查看DC24V～DC2000V电压谱系、拓扑与选型说明。", body)
    reg("zh", p, "公司样册下载", "page", "0.5")

def build_privacy():
    body = banner_block("/privacy/", "隐私政策", "我们如何处理您通过网站提交的联系信息。", [("首页", "/"), ("隐私政策", None)], "banner-contact.jpg") + '<section><div class="wrap doc"><p>您在本站询盘表单中填写的称呼、联系方式与需求说明，仅用于回复本次咨询与后续技术沟通，不会向第三方出售或共享。</p><p>本站在浏览器本地存储少量语言偏好；访问统计仅记录页面访问情况，不用于识别个人身份。</p><p>如需查询或删除您提交的信息，请通过邮箱 ' + esc(C["email"]) + ' 联系我们。</p></div></section>'
    layout("zh", "/privacy/", "隐私政策_科嘉电气", "科嘉电气官网隐私政策：联系信息仅用于回复咨询，不向第三方出售或共享。", body)
    reg("zh", "/privacy/", "隐私政策", "page", "0.2")

def build_sitemap_html():
    groups = []
    for a in V:
        links = "".join(f'<a href="/products/{slug_of(a, b)}/">DC{a}V转DC{b}V{"升压" if b > a else "降压"}</a>' for b in V if b != a)
        groups.append(f"<h2>DC{a}V 输入</h2><div>{links}</div>")
    body = banner_block("/sitemap/", "网站地图", "全站页面索引：产品中心、812 个电压组合、行业应用、技术资料与新闻。", [("首页", "/"), ("网站地图", None)]) + '<section><div class="wrap vlist"><h2>主要栏目</h2><div><a href="/">首页</a><a href="/about/">关于我们</a><a href="/products/">产品中心</a><a href="/products/step-up/">升压转换器</a><a href="/products/step-down/">降压转换器</a><a href="/applications/">行业应用</a><a href="/tech/">技术资料</a><a href="/news/">新闻资讯</a><a href="/cases/">项目案例</a><a href="/faq/">常见问题</a><a href="/download/">样册下载</a><a href="/contact/">联系我们</a><a href="/voltage-matrix/">电压矩阵图</a><a href="/selector/">选型工具</a></div>' + "".join(groups) + "</div></section>"
    layout("zh", "/sitemap/", "网站地图_DC/DC直流变换电源全站页面索引_科嘉电气", "科嘉电气DC/DC直流变换电源网站地图，包含812个电压组合页面及全部栏目索引。", body)
    reg("zh", "/sitemap/", "网站地图", "page", "0.4")
