# -*- coding: utf-8 -*-
"""English pages: home, products, hubs, 812 combination pages, applications, tech, misc"""
from site_core import *  # noqa
from site_core import D, C, BASE, BRAND_EN, OUT, ROOT, TODAY, V, TIER_W, WIRE, IMG_POOL  # noqa
from build_zh import news_items  # noqa
from dcdc_extra_products import PAIRS as EXTRA_PAIRS  # noqa
from dcdc_seo_en import EN_ARTICLES  # noqa

def build_en():
    p = "/en/"
    slides = ["banner-home.jpg", "banner-step-up.jpg", "banner-step-down.jpg"]
    hs = ['<div class="hero">'] + [f'<div class="slide{" on" if i == 0 else ""}" style="background-image:url(/img/{s})"></div>' for i, s in enumerate(slides)]
    hs.append(f'<div class="wrap txt"><small>{esc(C["tagline_en"])}</small><h1>Industrial DC-DC Converter Manufacturer</h1><p>DC24V to DC2000V · 29 voltage levels · 812 boost / step-down combinations · 100W to 50kW</p><a class="btn" href="/en/products/">View Products</a> <a class="btn gh" href="/en/selector/">Selection Tool</a></div><div class="dots">' + "".join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(3)) + "</div></div>")
    body = ["".join(hs)]
    body.append('<section><div class="wrap"><h2 class="sec-t">Why Choose Kejia Electric?</h2><p class="sec-p">We do the selection work first: voltage range, current direction and cooling, before price.</p><div class="why">'
                '<div class="it"><div class="ic">V</div><h3>Full voltage range</h3><p>29 voltage levels from DC24V to DC2000V and 812 boost / step-down combination pages.</p></div>'
                '<div class="it"><div class="ic">A</div><h3>High current and high voltage</h3><p>100W to 50kW, paralleled current sharing on low-voltage outputs, insulation and balancing on high-voltage outputs.</p></div>'
                '<div class="it"><div class="ic">S</div><h3>Custom engineering</h3><p>Wide input, CV/CC/CP control, isolated or non-isolated, optional interfaces and mounting.</p></div>'
                '<div class="it"><div class="ic">T</div><h3>Unit-by-unit testing</h3><p>Dielectric withstand, accuracy, efficiency, ripple, temperature rise and protection on every unit.</p></div></div></div></section>')
    feats = [("p-cab-1.jpg", "dc24v-to-dc48v-step-up", "DC24V to DC48V Step-up Converter", "100W-1kW, telecom and AGV"),
             ("p-cab-3.jpg", "dc48v-to-dc24v-step-down", "DC48V to DC24V Step-down Converter", "300W-2kW, telecom rails"),
             ("p-rack-a.jpg", "dc110v-to-dc48v-step-down", "DC110V to DC48V Step-down Converter", "1kW-5kW, DC panel supplies"),
             ("p-cab-4.jpg", "dc220v-to-dc110v-step-down", "DC220V to DC110V Step-down Converter", "1kW-5kW, substation control"),
             ("p-rack-b.jpg", "dc400v-to-dc48v-step-down", "DC400V to DC48V Step-down Converter", "2kW-20kW, PV/storage aux"),
             ("p-cab-5.jpg", "dc600v-to-dc24v-step-down", "DC600V to DC24V Step-down Converter", "2kW-20kW, plating and industrial"),
             ("p-desk-a.jpg", "dc800v-to-dc400v-step-down", "DC800V to DC400V Step-down Converter", "5kW-50kW, 800V platforms"),
             ("p-rack-c.jpg", "dc1500v-to-dc400v-step-down", "DC1500V to DC400V Step-down Converter", "10kW-50kW, 1500V PV")]
    cards = "".join(pcard(img, t, f"/en/products/{s}/", d, "View More") for img, s, t, d in feats)
    body.append(f'<section class="dark"><div class="wrap"><h2 class="sec-t">Popular Voltage Combinations</h2><p class="sec-p">Start from a common voltage pair and open the page for ratings, topology, wiring and acceptance.</p><div class="pgrid">{cards}</div><p style="text-align:center;margin:28px 0 0"><a class="btn" href="/en/products/">All 812 combinations</a> <a class="btn gh" href="/en/voltage-matrix/">Voltage matrix</a></p></div></section>')
    body.append(f'<section><div class="wrap"><div class="about"><div><h2>About Shandong Kejia Electric</h2><p class="lead">Kejia Electric, based at No.1617 Shiji Avenue, Zhangqiu District, Jinan, builds industrial power and conversion equipment.</p><p>{esc(D.ABOUT_EN[0])}</p><p>{esc(D.ABOUT_EN[1])}</p><a class="btn" href="/en/about/">Learn more</a> <a class="btn dk" href="/en/download/">Download brochure</a></div><div class="ph"><img src="/img/ws-1.jpg" alt="Kejia Electric workshop" width="862" height="646" loading="lazy"><img src="/img/ws-2.jpg" alt="Kejia Electric assembly area" width="864" height="576" loading="lazy"><img src="/img/ws-3.jpg" alt="Kejia Electric test area" width="862" height="646" loading="lazy"><img src="/img/ws-4.jpg" alt="Kejia Electric cabinet assembly" width="865" height="649" loading="lazy"></div></div></div></section>')
    arts = "".join(f'<div class="a"><h3><a href="/en/tech/{a["slug"]}/">{esc(a["en_title"])}</a></h3><p>{esc(a["en_desc"])}</p><a class="rm" href="/en/tech/{a["slug"]}/">READ MORE...</a></div>' for a in D.TECH[:4])
    tabs = "".join(f'<a class="{"on" if i == 0 else ""}" href="/en/tech/{a["slug"]}/">{esc(a["cat"])} {i + 1}</a>' for i, a in enumerate(D.TECH[:4]))
    body.append(f'<section style="background:var(--bg)"><div class="wrap"><h2 class="sec-t">Technical Library</h2><p class="sec-p">Selection, topology, thermal design, wiring and acceptance - written for engineers on site.</p><div class="tabs"><div class="tl">{tabs}<a href="/en/tech/">All technical articles</a></div><div class="artlist">{arts}</div></div></div></section>')
    acs = "".join(f'<a class="card" href="/en/applications/{a["slug"]}/"><span class="tag">{esc(a["en"])}</span><h3>{esc(a["en"])}</h3><p>{esc(a["en_summary"])}</p></a>' for a in D.APPS[:6])
    body.append(f'<section><div class="wrap"><h2 class="sec-t">Applications</h2><p class="sec-p">Different DC buses and load profiles lead to different selection priorities.</p><div class="grid3">{acs}</div></div></section>')
    body.append(f'<section class="dark"><div class="wrap"><h2 class="sec-t">Need Selection Support?</h2><p class="sec-p">Send input voltage range, output voltage and current, and ambient temperature. Our engineers reply with a model and wiring advice.</p><p style="text-align:center"><a class="btn" href="/en/contact/">Send inquiry</a> <a class="btn gh" href="mailto:{C["email"]}">{C["email"]}</a></p></div></section>')
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/en/", "name": BRAND_EN, "description": "Kejia Electric manufactures DC-DC converters from DC24V to DC2000V: 29 voltage levels, 812 boost and step-down combinations, 100W to 50kW.", "inLanguage": ["en"], "publisher": {"@id": BASE + "/#org"}}]
    layout("en", p, "DC-DC Converter Manufacturer_DC24V to DC2000V Boost & Buck Power Supplies_Kejia Electric",
           "Kejia Electric manufactures DC-DC converters from DC24V to DC2000V: 29 voltage levels, 812 boost and step-down combinations, 100W to 50kW, wide input and custom designs.", "".join(body), jsonld=ld)
    reg("en", p, "Home", "home", "1.0")

def build_en_products():
    p = "/en/products/"
    body = banner_block(p, "DC-DC Converter Products", "DC24V to DC2000V, 29 voltage levels, 812 boost and step-down combinations.", [("Home", "/en/"), ("Products", None)])
    body += '<section><div class="wrap"><div class="grid2"><div class="card"><h3>Step-up Converters (Boost)</h3><p>Input below output, 406 combinations: 24V to 48V, 48V to 220V, 300V to 800V...</p><p style="margin-top:12px"><a class="btn" href="/en/products/step-up/">Step-up hub</a></p></div><div class="card"><h3>Step-down Converters (Buck)</h3><p>Input above output, 406 combinations: 220V to 110V, 800V to 400V, 1500V to 400V...</p><p style="margin-top:12px"><a class="btn" href="/en/products/step-down/">Step-down hub</a></p></div></div></div></section>'
    picks = [(24, 48), (48, 24), (48, 110), (110, 48), (220, 110), (110, 220), (220, 48), (400, 48), (48, 400), (600, 24), (800, 400), (400, 800), (800, 48), (1000, 220), (1500, 400), (2000, 1000)]
    cs = "".join(pcard(IMG_POOL[(a + b + i) % len(IMG_POOL)], name_en(a, b), f"/en/products/{slug_of(a, b)}/", f"{D.tiers_for(b)[0]}-{D.tiers_for(b)[-1]}", "View More") for i, (a, b) in enumerate(picks))
    body += f'<section class="dark"><div class="wrap"><h2 class="sec-t">Common Combinations</h2><div class="pgrid">{cs}</div></div></section>'
    ex_links = "".join(f'<a href="/en/products/{slug_of(a, b)}/">{a}V to {b}V</a>' for a, b in EXTRA_PAIRS)
    body += f'<section style="background:var(--bg)"><div class="wrap"><h2 class="sec-t">Low-Voltage and Special Conversions</h2><p class="sec-p">Keyword-driven additions covering 12V/5V/3V rails, 24V to 12V, 48V/60V/72V to 12V and other special pairs, each with ratings, wiring and acceptance notes.</p><div class="pills" style="justify-content:center">{ex_links}</div></div></section>'
    layout("en", p, "DC-DC Converter Products_DC24V to DC2000V Boost & Buck Converters_Kejia Electric", "Kejia Electric DC-DC converter products: find boost and step-down converters from DC24V to DC2000V by direction, power and application.", body)
    reg("en", p, "Products", "hub", "0.8")

def build_en_directions():
    for up in (True, False):
        path = "/en/products/step-up/" if up else "/en/products/step-down/"
        h1 = "Step-up DC-DC Converters (Boost)" if up else "Step-down DC-DC Converters (Buck)"
        lead = "Input below output: 406 combinations from DC24V to DC2000V." if up else "Input above output: 406 combinations from DC24V to DC2000V."
        intro = ("A boost stage raises a lower DC voltage. Ideal duty cycle D = 1 - Vin/Vout: 24V to 48V is about 50%, 24V to 220V is about 89%, so input current, inductor ripple and device stress need checking. If the input can exceed the output, use a buck-boost or isolated topology."
                 if up else
                 "A buck stage lowers a higher DC voltage. Ideal duty cycle D = Vout/Vin: 48V to 24V is about 50%, 48V to 5V is only 10%. Input current is lower than output current, so wires, terminals and protection on the output side carry the high current.")
        groups = []
        for a in V:
            items = [b for b in V if (b > a if up else b < a)]
            if not items:
                continue
            links = "".join(f'<a href="/en/products/{slug_of(a, b)}/">{a}V to {b}V</a>' for b in items)
            groups.append(f'<h2>Input DC{a}V ({len(items)} combinations)</h2><div>{links}</div>')
        body = banner_block(path, h1, lead, [("Home", "/en/"), ("Products", "/en/products/"), (h1, None)], "banner-step-up.jpg" if up else "banner-step-down.jpg")
        body += f'<section><div class="wrap"><p class="note">{esc(intro)}</p></div></section><section style="padding-top:0"><div class="wrap vlist">{"".join(groups)}</div></section>'
        layout("en", path, ("Step-up DC-DC Converters_Boost Power Supplies DC24V-2000V_Kejia Electric" if up else "Step-down DC-DC Converters_Buck Power Supplies DC24V-2000V_Kejia Electric"), lead, body)
        reg("en", path, h1, "hub", "0.8")

def build_en_power():
    for label, w in D.POWER_TIERS:
        path = f"/en/products/power/{label.lower()}/"
        items = [(a, b) for a in V for b in V if a != b and label in D.tiers_for(b)]
        links = "".join(f'<a href="/en/products/{slug_of(a, b)}/">{a}V to {b}V</a>' for a, b in items)
        body = banner_block(path, f"{label} DC-DC Converters", f"All voltage combinations in the {label} power class ({len(items)} pages).", [("Home", "/en/"), ("Products", "/en/products/"), (label, None)]) + f'<section><div class="wrap vlist"><h2>{label} combinations</h2><div>{links}</div></div></section>'
        layout("en", path, f"{label} DC-DC Converter_{label} Boost & Step-down Power Supplies_Kejia Electric", f"Kejia Electric {label} DC-DC converters covering DC24V to DC2000V boost and step-down combinations.", body)
        reg("en", path, f"{label} DC-DC", "hub", "0.5")

def combo_en(vin, vout):
    m = metrics(vin, vout)
    up = m["up"]
    tiers = m["tiers"]
    p0, p1 = tiers[0], tiers[-1]
    i_in_max = m["pmax"] / (vin * m["eff"] / 100)
    i_out_max = m["pmax"] / vout
    i_out_min = m["pmin"] / vout
    in_lo, in_hi = round(vin * 0.75), round(vin * 1.25)
    loss = m["pmax"] * (1 - m["eff"] / 100)
    w_in, w_out = wire_mm2(i_in_max), wire_mm2(i_out_max)
    v_ovp = round(vout * 1.1)
    tier_rows = "".join(f"<tr><td>{t}</td><td>{fmt_a(TIER_W[t] / vout)} A</td><td>{fmt_a(TIER_W[t] / (vin * m['eff'] / 100))} A</td></tr>" for t in tiers)
    spec = f"""<table class="tbl spec">
<tr><td>Rated input</td><td>DC{vin}V</td><td>Input range</td><td>DC{in_lo}V to DC{in_hi}V (-25% to +25%)</td></tr>
<tr><td>Rated output</td><td>DC{vout}V</td><td>Output adjustment</td><td>DC{round(vout * 0.9)}V to DC{round(vout * 1.1)}V (+/-10%)</td></tr>
<tr><td>Conversion ratio</td><td>{m['ratio']:.2f} ({'step-up' if up else 'step-down'})</td><td>Ideal duty cycle</td><td>{m['duty']:.1f}%</td></tr>
<tr><td>Power ratings</td><td>{' / '.join(tiers)}</td><td>Output current range</td><td>{fmt_a(i_out_min)} A to {fmt_a(i_out_max)} A</td></tr>
<tr><td>Max input current</td><td>{fmt_a(i_in_max)} A at {p1}</td><td>Efficiency</td><td>>= {m['eff']}% at full load</td></tr>
<tr><td>Topology</td><td>{m['topo_en']}</td><td>Isolation</td><td>{'Isolated (separate grounds)' if m['iso'] else 'Non-isolated (common ground)'}</td></tr>
<tr><td>Dielectric withstand</td><td>{'3000V AC/1min (>=600V side)' if max(vin, vout) >= 600 else '1500V AC/1min (3000V AC optional)'}</td><td>Ripple and noise</td><td><= 1% Vp-p or <= 100mV, whichever is greater</td></tr>
<tr><td>Protection</td><td>Input UVP/OVP, output OVP ({v_ovp}V +/-2%), OCP (1.2 x rated), short circuit, OTP (85C)</td><td>Cooling</td><td>{'Forced air' if m['pmax'] >= 2000 else 'Natural convection or forced air'}</td></tr>
<tr><td>Ambient temperature</td><td>-20C to +55C, derating 1%-2% per degree above 45C</td><td>Interfaces</td><td>RS485/Modbus, CAN, dry contacts (optional)</td></tr>
<tr><td>Mounting</td><td>19-inch rack / floor cabinet / wall mount</td><td>Standards</td><td>Per order technical agreement and factory test report</td></tr>
</table>
<p class="note">Typical values for first-pass selection; final figures follow the order technical agreement and factory test report. Output voltage, power, interfaces and mounting can be customised.</p>"""
    if up:
        opening = f"A DC{vin}V to DC{vout}V step-up converter raises a {vin}V DC bus to {vout}V. The input typically comes from {D.VMETA[vin][1]}, and the output feeds {D.VMETA[vout][1]}. With power ratings from {p0} to {p1}, output current is about {fmt_a(i_out_min)}-{fmt_a(i_out_max)} A and maximum input current about {fmt_a(i_in_max)} A."
        topo = f"Input power passes EMI filtering, soft start and protection into a {m['topo_en']} stage. In a boost stage the inductor stores energy while the switch conducts and releases it together with the input source when the switch opens, giving D = 1 - Vin/Vout = 1 - {vin}/{vout} = about {m['duty']:.1f}%. At rated input the switch and rectifier block at least the output voltage, so choose devices above {round(vout * 1.2)}V with 1.2x margin; the average inductor current equals input current, about {fmt_a(i_in_max)} A at {p1}, so saturation should be rated 1.3x above that."
    else:
        opening = f"A DC{vin}V to DC{vout}V step-down converter drops a {vin}V DC bus to {vout}V. The input typically comes from {D.VMETA[vin][1]}, and the output feeds {D.VMETA[vout][1]}. With power ratings from {p0} to {p1}, output current is about {fmt_a(i_out_min)}-{fmt_a(i_out_max)} A and maximum input current about {fmt_a(i_in_max)} A."
        topo = f"Input power passes EMI filtering, soft start and protection into a {m['topo_en']} stage. The buck switch chops the input and an LC filter smooths the output, giving D = Vout/Vin = {vout}/{vin} = about {m['duty']:.1f}%. At rated input the switch blocks roughly the input voltage, so choose devices above {round(vin * 1.2)}V with 1.2x margin; the output side carries {fmt_a(i_out_max)} A at {p1}, and that is where freewheeling device and output capacitor stress concentrate."
    if m["iso"]:
        topo += " Because the ratio leaves the comfortable single-stage zone, an isolated transformer topology is used: the high-frequency transformer handles the ratio, duty is no longer limited to the figure above, and secondary rectifier and capacitor stress are easier to manage. Input and output are galvanically separated."
    else:
        topo += " This ratio sits in the normal non-isolated zone, giving high efficiency and small size. Where the site requires galvanic separation or insulation monitoring, choose the isolated version when ordering."
    wire = f"Estimate from maximum current: input up to about {fmt_a(i_in_max)} A, so cabinet copper wiring at 4A/mm2 needs at least {w_in} mm2; output up to about {fmt_a(i_out_max)} A needs at least {w_out} mm2. Keep line drop within 1% of rated voltage on low-voltage high-current DC circuits and increase the cross-section for long runs."
    steps = f"<ol><li>Isolate, prove dead, lock out; check nameplate voltage and polarity.</li><li>Mount the unit with clear intake and exhaust and at least 50mm between side-by-side units.</li><li>Connect PE first, then input, then output; tighten terminals to rated torque and tug each wire.</li><li>Confirm input is within DC{in_lo}V to DC{in_hi}V, close the input breaker and check self-test and output.</li><li>Measure no-load output at DC{vout}V +/-1%; apply the enable signal if fitted.</li><li>Load at 30%, 50%, 80% and 100%, recording voltage, current, ripple and temperature rise.</li><li>Shut down by removing the load before input to avoid input overvoltage.</li></ol>"
    accept = (f"<ul><li><b>Accuracy</b>: no-load, half-load and full-load readings within +/-1% of {vout}V.</li><li><b>Efficiency</b>: at rated {vin}V input and full load, not below {m['eff']}%; record 30%, 50% and 80% load points as well.</li><li><b>Ripple and noise</b>: 20MHz bandwidth limit and ground spring across the output capacitor; peak-to-peak within 1% of output voltage ({round(vout * 0.01)}V) or 100mV, whichever is greater.</li><li><b>Temperature rise</b>: 30 minutes at full load within limits; allow cooling for about {loss:.0f} W loss at {p1}.</li><li><b>Dielectric withstand</b>: isolated units at {'3000V AC' if max(vin, vout) >= 600 else '1500V AC'} for one minute with no breakdown.</li><li><b>Protection</b>: output OVP at {v_ovp}V +/-2%, OCP at 1.2 x rated ({fmt_a(i_out_max * 1.2)} A), short circuit and over-temperature trip and recover.</li><li><b>Current sharing</b> (parallel units): deviation within 5%.</li></ul>")
    mist = [
        f"<b>Sizing from nameplate power and ignoring derating.</b> {p1} is a 25C rating; inside a cabinet above 45C the usable power falls by 1%-2% per degree.",
        (f"<b>Using output current to size input wiring.</b> In boost mode input current exceeds output current: at {fmt_a(i_out_max)} A on the {vout}V side the {vin}V side draws about {fmt_a(i_in_max)} A." if up else
         f"<b>Using input current to size output wiring.</b> In buck mode output current exceeds input current: the {vin}V side draws about {fmt_a(i_in_max)} A while the {vout}V side delivers {fmt_a(i_out_max)} A."),
        f"<b>Ignoring the low end of the input range.</b> At DC{in_lo}V input current rises to about {fmt_a(m['pmax'] / (in_lo * m['eff'] / 100))} A; set input UVP below {in_lo}V with hysteresis.",
        ("<b>Mixing isolated and common-ground wiring.</b> A non-isolated unit ties input and output negative terminals together; grounding both ends creates a loop." if not m["iso"] else
         "<b>Treating an isolated unit as freely groundable.</b> Input and output grounds are separate but each must still be referenced once per the system grounding plan; floating outputs need common-mode noise control."),
        f"<b>Assuming natural convection.</b> About {loss:.0f} W of loss at full load raises the air inside a sealed cabinet; provide an airflow path or liquid cooling and clean filters regularly.",
    ]
    if up and m["ratio"] > 4:
        mist.append(f"<b>Using a non-isolated boost at a high ratio.</b> The {m['ratio']:.1f}x ratio is beyond the comfortable boost zone; use an isolated or two-stage design.")
    if (not up) and m["ratio"] < 0.25:
        mist.append(f"<b>Forcing a single-stage buck on a large ratio.</b> The ratio is {m['ratio']:.2f} and duty only {m['duty']:.1f}%; use an isolated or two-stage design.")
    faqs = [
        (f"What is the input voltage range of the DC{vin}V to DC{vout}V converter?", f"Rated DC{vin}V, operating DC{in_lo}V to DC{in_hi}V, with 1.2x transient margin at the top. At the low end input current reaches about {fmt_a(m['pmax'] / (in_lo * m['eff'] / 100))} A."),
        (f"Can the DC{vout}V output be trimmed?", f"Yes, DC{round(vout * 0.9)}V to DC{round(vout * 1.1)}V (+/-10%), with +/-0.5% to +/-1% regulation."),
        (f"What efficiency does the {vin}V to {vout}V converter reach?", f"At least {m['eff']}% at full load; loss at {p1} is about {loss:.0f} W, which sets the cooling requirement."),
        ("Can it run at full load continuously?", "Yes, with derating: full load below 45C ambient, 1%-2% per degree above 45C, roughly 70%-80% of rating at 55C."),
        ("Can units be paralleled?", "Parallel-capable models share current within 5%; models without current sharing must not be paralleled directly."),
        ("Can voltage, power or interfaces be customised?", "Yes. Input and output from DC24V to DC2000V and 100W to 50kW, with RS485/Modbus, CAN and dry contacts."),
    ]
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    rels = []
    i = V.index(vin)
    for j in (i - 1, i + 1):
        if 0 <= j < len(V):
            rels.append((slug_of(V[j], vout), name_en(V[j], vout)))
    k = V.index(vout)
    for j in (k - 1, k + 1):
        if 0 <= j < len(V):
            rels.append((slug_of(vin, V[j]), name_en(vin, V[j])))
    rel = "".join(f'<a href="/en/products/{s}/">{esc(t)}</a>' for s, t in rels) + '<a href="/en/products/step-up/">Step-up converters</a><a href="/en/products/step-down/">Step-down converters</a><a href="/en/voltage-matrix/">Voltage matrix</a>'
    pimg = IMG_POOL[(vin + vout) % len(IMG_POOL)]
    tier_rows_h = f'<table class="tbl"><tr><th>Rating</th><th>Output current (DC{vout}V)</th><th>Input current (DC{vin}V, {m["eff"]}%)</th></tr>{tier_rows}</table>'
    parts = [banner_block(f"/en/products/{slug_of(vin, vout)}/", name_en(vin, vout), f"Input DC{vin}V | Output DC{vout}V | {p0}-{p1} | Efficiency >= {m['eff']}% | {m['topo_en']}",
                          [("Home", "/en/"), ("Products", "/en/products/"), ("Step-up" if up else "Step-down", "/en/products/step-up/" if up else "/en/products/step-down/"), (f"{vin}V to {vout}V", None)],
                          "banner-step-up.jpg" if up else "banner-step-down.jpg")]
    parts.append(f'<section><div class="wrap"><div class="two"><div class="im"><img src="/img/{pimg}" alt="{esc(name_en(vin, vout))}" width="520" height="420"></div><div class="doc"><div class="note"><b>Direct answer:</b> The DC{vin}V to DC{vout}V {('step-up' if up else 'step-down')} converter accepts DC{in_lo}V to DC{in_hi}V, delivers DC{vout}V at {p0} to {p1}, and achieves at least {m['eff']}% full-load efficiency using {m['topo_en']}. Full-load output current is about {fmt_a(i_out_max)} A and maximum input current about {fmt_a(i_in_max)} A; derate for ambient temperature and leave 20%-30% margin.</div><p>{esc(opening)}</p><p><a class="btn" href="#inquiry">Get a quote</a> <a class="btn dk" href="/en/contact/">Technical support</a></p><div class="pills">{rel}</div></div></div></div></section>')
    parts.append(f'<section style="padding-top:0"><div class="wrap doc"><h2>1. Technical Data</h2>{spec}<h2>Ratings and Current</h2>{tier_rows_h}</div></section>')
    parts.append(f'<section style="background:var(--bg)"><div class="wrap doc"><h2>2. Topology and Operation</h2><p>{esc(topo)}</p><h2>3. Wiring and Power-up</h2><p>{esc(wire)}</p>{steps}</div></section>')
    parts.append(f'<section><div class="wrap doc"><h2>4. Acceptance and Testing</h2>{accept}<h2>5. Common Pitfalls</h2><ul>{"".join("<li>" + x + "</li>" for x in mist)}</ul><p>The standard topology is {esc(m["topo_en"])}; isolated models are available where the system requires galvanic separation. Power ratings for this combination are {" / ".join(tiers)}.</p></div></section>')
    parts.append(f'<section style="background:var(--bg)"><div class="wrap doc faq"><h2>6. FAQ</h2>{faq_html}</div></section>')
    parts.append(inquiry_block(f"DC{vin}V to DC{vout}V {('step-up' if up else 'step-down')} converter", f"/en/products/{slug_of(vin, vout)}/", "en"))
    title = f"DC{vin}V to DC{vout}V {('Step-up' if up else 'Step-down')} Converter_{p0}-{p1}_Efficiency {m['eff']}%_Kejia Electric"
    desc = f"DC{vin}V to DC{vout}V {('step-up' if up else 'step-down')} DC-DC converter: input DC{in_lo}V-{in_hi}V, output DC{vout}V +/-1%, {p0}-{p1}, efficiency >= {m['eff']}%, {m['topo_en']}. Ratings, wiring, acceptance and pitfalls."
    layout("en", f"/en/products/{slug_of(vin, vout)}/", title, desc, "".join(parts), jsonld=[combo_json(vin, vout, False), faq_ld])
    reg("en", f"/en/products/{slug_of(vin, vout)}/", name_en(vin, vout), "product", "0.7")

def build_en_apps():
    p = "/en/applications/"
    cards = "".join(f'<a class="card" href="/en/applications/{a["slug"]}/"><span class="tag">{esc(a["en"])}</span><h3>{esc(a["en"])}</h3><p>{esc(a["en_summary"])}</p></a>' for a in D.APPS)
    body = banner_block(p, "DC-DC Converter Applications", "Boost and step-down conversion for PV, storage, EV charging, rail, power DC panels, telecom, AGVs and electroplating.", [("Home", "/en/"), ("Applications", None)], "banner-apps.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("en", p, "DC-DC Converter Applications_PV, Storage, EV Charging, Rail, Telecom_Kejia Electric", "Kejia Electric DC-DC converters in photovoltaic, energy storage, EV charging, rail transit, power DC panels, telecom, AGV and electroplating applications.", body)
    reg("en", p, "Applications", "hub", "0.7")
    for a in D.APPS:
        path = f"/en/applications/{a['slug']}/"
        tiers = "".join(f'<a href="/en/products/{slug_of(x, y)}/">{esc(name_en(x, y))}</a>' for x, y in a["pairs"])
        body = banner_block(path, a["en"], a["en_summary"], [("Home", "/en/"), ("Applications", "/en/applications/"), (a["en"], None)], "banner-apps.jpg")
        body += '<section><div class="wrap doc">' + "".join(f"<p>{esc(x)}</p>" for x in a["en_body"]) + f'<h2>Typical combinations</h2><div class="pills">{tiers}</div><p><a class="btn" href="/en/contact/">Ask an engineer</a></p></div></section>' + inquiry_block(a["en"], path, "en")
        layout("en", path, f"{a['en']} DC-DC Converters_Kejia Electric", a["en_summary"], body)
        reg("en", path, a["en"], "app", "0.6")

def build_en_tech():
    p = "/en/tech/"
    cards = "".join(f'<a class="card" href="/en/tech/{a["slug"]}/"><span class="tag">{esc(a["cat"])}</span><h3>{esc(a["en_title"])}</h3><p>{esc(a["en_desc"])}</p></a>' for a in D.TECH)
    cards += "".join(f'<a class="card" href="/en/tech/{slug}/"><span class="tag">{esc(a["cat"])}</span><h3>{esc(a["title"])}</h3><p>{esc(a["desc"])}</p></a>' for slug, a in EN_ARTICLES.items())
    body = banner_block(p, "Technical Library", "Selection, topology, thermal design, wiring, acceptance and safety for DC-DC converters.", [("Home", "/en/"), ("Tech", None)], "banner-news.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("en", p, "DC-DC Converter Technical Library_Selection, Topology, Thermal, Wiring_Kejia Electric", "Technical articles on DC-DC converter selection, boost vs buck, isolation, efficiency and thermal derating, wiring and acceptance, high-voltage safety and ripple measurement.", body)
    reg("en", p, "Tech", "hub", "0.7")
    for a in D.TECH:
        path = f"/en/tech/{a['slug']}/"
        doc = "".join(f"<h2>{esc(h)}</h2>" + "".join(f"<p>{esc(x)}</p>" for x in ps) for h, ps in a["en_body"])
        body = banner_block(path, a["en_title"], a["en_desc"], [("Home", "/en/"), ("Tech", "/en/tech/"), (a["en_title"], None)], "banner-news.jpg")
        body += f'<section><div class="wrap doc"><p class="note">{esc(a["en_desc"])}</p><p class="note">Published: 2026-12-29 · Updated: 2026-12-29 · Author: Kejia Electric engineering team</p>{doc}<p><a class="btn" href="/en/contact/">Talk to an engineer</a> <a class="btn dk" href="/en/voltage-matrix/">Voltage matrix</a></p></div></section>'
        ld = {"@context": "https://schema.org", "@type": "TechArticle", "headline": a["en_title"], "description": a["en_desc"], "inLanguage": "en", "datePublished": "2026-12-29", "dateModified": "2026-12-29", "mainEntityOfPage": BASE + path, "author": {"@id": BASE + "/#org"}, "publisher": {"@id": BASE + "/#org"}}
        layout("en", path, f"{a['en_title']}_Kejia Electric", a["en_desc"], body, jsonld=[ld])
        reg("en", path, a["en_title"], "tech", "0.5", lastmod="2026-12-29")

def build_en_misc():
    doc = "".join(f"<p>{esc(x)}</p>" for x in D.ABOUT_EN)
    ws_dims = {1: (862, 646), 2: (864, 576), 3: (862, 646), 4: (865, 649)}
    ws = "".join(f'<img src="/img/ws-{i}.jpg" alt="Kejia Electric workshop" width="{ws_dims[i][0]}" height="{ws_dims[i][1]}" loading="lazy">' for i in range(1, 5))
    body = banner_block("/en/about/", "About Shandong Kejia Electric", "Industrial power and conversion equipment, DC-DC converters from DC24V to DC2000V.", [("Home", "/en/"), ("About", None)], "banner-about.jpg")
    body += f'<section><div class="wrap"><div class="two"><div class="doc">{doc}<p><b>Company:</b> {esc(C["name_en"])}<br><b>Address:</b> {esc(C["addr_en"])}<br><b>Tel:</b> {esc(C["phone_en"])}<br><b>Email:</b> {esc(C["email"])}</p><p><a class="btn" href="/en/contact/">Contact us</a> <a class="btn dk" href="/en/download/">Download brochure</a></p></div><div class="ph" style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{ws}</div></div></div></section>'
    layout("en", "/en/about/", "About Kejia Electric_DC-DC Converter Manufacturer in Jinan, China", "Shandong Kejia Electric Co., Ltd., No.1617 Shiji Avenue, Zhangqiu District, Jinan, China. Industrial DC-DC converters from DC24V to DC2000V.", body)
    reg("en", "/en/about/", "About", "page", "0.5")

    info = f'<div class="doc"><h2>Contact</h2><p><b>Company:</b> {esc(C["name_en"])}</p><p><b>Tel:</b> {esc(C["phone_en"])}</p><p><b>Email:</b> <a href="mailto:{C["email"]}">{C["email"]}</a></p><p><b>WhatsApp:</b> {esc(C["whatsapp"])}</p><p><b>Address:</b> {esc(C["addr_en"])}</p><img src="/img/qr-wechat.jpg" alt="WeChat QR" width="160" height="160" style="width:160px;margin-top:8px"></div>'
    body = banner_block("/en/contact/", "Contact Us", "Selection advice, quotation and custom designs.", [("Home", "/en/"), ("Contact", None)], "banner-contact.jpg")
    body += f'<section><div class="wrap"><div class="two">{info}<div>{inquiry_block("Contact Kejia Electric", "/en/contact/", "en")}</div></div></div></section>'
    layout("en", "/en/contact/", "Contact Kejia Electric_DC-DC Converter Manufacturer", f"Contact Shandong Kejia Electric: tel {C['phone_en']}, email {C['email']}, address {C['addr_en']}.", body)
    reg("en", "/en/contact/", "Contact", "page", "0.5")

    body = banner_block("/en/download/", "Brochure Download", "Kejia Electric DC-DC converter catalogue (PDF): voltage range, series and selection notes.", [("Home", "/en/"), ("Download", None)], "banner-about.jpg")
    body += '<section><div class="wrap"><div class="card" style="max-width:760px;margin:0 auto;display:flex;gap:20px;align-items:center;flex-wrap:wrap"><img src="/img/p-cab-1.jpg" alt="Kejia DC-DC converter brochure" style="width:180px"><div><h3>Kejia Electric DC-DC Converter Catalogue</h3><p>Voltage range DC24V-DC2000V, boost and step-down topologies, common combinations and selection steps.</p><p style="margin-top:12px"><a class="btn" href="/assets/brochure.pdf" download>Download PDF</a> <a class="btn dk" href="/en/contact/">Request datasheets</a></p></div></div></div></section>'
    layout("en", "/en/download/", "Brochure Download_DC-DC Converter Catalogue_Kejia Electric", "Download the Kejia Electric DC-DC converter catalogue PDF covering DC24V to DC2000V voltage range, topologies and selection.", body)
    reg("en", "/en/download/", "Download", "page", "0.4")

    faq_en = [
        ("What is the difference between a DC-DC converter and a DC power supply?", "A DC-DC converter takes DC in and delivers DC out, changing and regulating voltage. A bench DC power supply usually takes AC in, so it contains an AC-DC rectifier followed by a DC-DC stage."),
        ("Can a step-up converter replace a step-down converter?", "No. A boost topology only raises voltage and a buck topology only lowers it. When the input may be above or below the output, use a buck-boost or isolated topology."),
        ("What efficiency do DC-DC converters achieve?", "Non-isolated low-ratio models reach 95%-97%; isolated models are typically 90%-94%; high-voltage or high-power models sit around 92%-95%. Check the 40%-70% load band."),
        ("Isolated or non-isolated?", "Choose non-isolated for a shared grounded system with no separation requirement; choose isolated for cross-system supplies, insulation monitoring, or protection and telecom loads."),
        ("How much power margin should I leave?", "Size from the derated power at the hottest ambient and add 20%-30%. Motor and capacitive inrush need separate overcurrent checks."),
        ("Can units be paralleled?", "Parallel-capable models share current within 5% when the sharing line is connected; other models must not be paralleled."),
    ]
    html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq_en)
    body = banner_block("/en/faq/", "FAQ", "Frequently asked questions on DC-DC converter selection, use, thermal design and safety.", [("Home", "/en/"), ("FAQ", None)], "banner-products.jpg") + f'<section><div class="wrap doc faq">{html}</div></section>'
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_en]}
    layout("en", "/en/faq/", "DC-DC Converter FAQ_Kejia Electric", "DC-DC converter FAQ: difference from DC power supplies, boost vs buck, efficiency, isolation, power margin and paralleling.", body, jsonld=[ld])
    reg("en", "/en/faq/", "FAQ", "page", "0.5")

    cards = "".join(f'<div class="card"><div class="caseimg"><img src="/img/{c["img"]}" alt="{esc(c["title"])}" loading="lazy"></div><span class="tag">{esc(c["tag"])}</span><h3>{esc(c["title"])}</h3><p>{esc(c["text"])}</p></div>' for c in D.CASES)
    body = banner_block("/en/cases/", "Project Cases", "DC-DC converter installations in photovoltaic, storage, charging, rail, power, telecom, AGV and plating sites.", [("Home", "/en/"), ("Cases", None)], "banner-about.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("en", "/en/cases/", "DC-DC Converter Project Cases_Kejia Electric", "Kejia Electric DC-DC converter project cases in PV, storage, EV charging, rail, power, telecom, AGV and electroplating.", body)
    reg("en", "/en/cases/", "Cases", "page", "0.4")

    body = banner_block("/en/privacy/", "Privacy Policy", "How we handle the contact information you submit.", [("Home", "/en/"), ("Privacy", None)], "banner-contact.jpg") + '<section><div class="wrap doc"><p>Name, contact details and requirements submitted through the inquiry form are used only to answer this inquiry and follow up technically, and are not sold or shared with third parties.</p><p>This site stores a language preference locally in your browser; analytics record page visits only.</p><p>To access or delete your submitted information, email ' + esc(C["email"]) + '.</p></div></section>'
    layout("en", "/en/privacy/", "Privacy Policy_Kejia Electric", "Kejia Electric privacy policy: contact information is used only to answer inquiries and is not sold or shared.", body)
    reg("en", "/en/privacy/", "Privacy Policy", "page", "0.2")

    groups = []
    for a in V:
        links = "".join(f'<a href="/en/products/{slug_of(a, b)}/">{a}V to {b}V</a>' for b in V if b != a)
        groups.append(f"<h2>Input DC{a}V</h2><div>{links}</div>")
    body = banner_block("/en/sitemap/", "Sitemap", "Index of all pages: products, 812 voltage combinations, applications, technical articles and news.", [("Home", "/en/"), ("Sitemap", None)]) + '<section><div class="wrap vlist"><h2>Main sections</h2><div><a href="/en/">Home</a><a href="/en/about/">About</a><a href="/en/products/">Products</a><a href="/en/products/step-up/">Step-up</a><a href="/en/products/step-down/">Step-down</a><a href="/en/applications/">Applications</a><a href="/en/tech/">Tech</a><a href="/en/news/">News</a><a href="/en/cases/">Cases</a><a href="/en/faq/">FAQ</a><a href="/en/download/">Download</a><a href="/en/contact/">Contact</a><a href="/en/voltage-matrix/">Voltage matrix</a><a href="/en/selector/">Selection tool</a></div>' + "".join(groups) + "</div></section>"
    layout("en", "/en/sitemap/", "Sitemap_DC-DC Converter Pages_Kejia Electric", "Sitemap of Kejia Electric DC-DC converter site, including 812 voltage combination pages.", body)
    reg("en", "/en/sitemap/", "Sitemap", "page", "0.4")

    items = news_items(True)
    cards = "".join(f'<div class="card"><span class="tag">{esc(x["date"])}</span><h3><a href="/en/news/{x["slug"]}/">{esc(x["title"])}</a></h3><p>{esc(x["excerpt"])}</p></div>' for x in items) or "<p>No articles yet.</p>"
    body = banner_block("/en/news/", "News & Insights", "Selection practice, applications and product news for DC-DC converters.", [("Home", "/en/"), ("News", None)], "banner-news.jpg") + f'<section><div class="wrap"><div class="grid3">{cards}</div></div></section>'
    layout("en", "/en/news/", "DC-DC Converter News & Insights_Kejia Electric", "News and technical insights on DC-DC converter selection and applications from Kejia Electric.", body)
    reg("en", "/en/news/", "News", "hub", "0.5")
    for x in items:
        path = f"/en/news/{x['slug']}/"
        doc = "".join(f"<p>{esc(p)}</p>" for p in x["body"])
        body = banner_block(path, x["title"], x["excerpt"], [("Home", "/en/"), ("News", "/en/news/"), (x["date"], None)], "banner-news.jpg") + f'<section><div class="wrap doc"><p class="note">Published: {esc(x["date"])}</p>{doc}</div></section>'
        layout("en", path, f"{x['title']}_Kejia Electric", x["excerpt"], body)
        reg("en", path, x["title"], "news", "0.4")
