# -*- coding: utf-8 -*-
"""English SEO articles (bilingual subset covering English keyword gaps)."""

EN_ARTICLES = {
    "dcdc-working-principle-demand": dict(
        cat="Topology", date="2026-12-29",
        title="How a DC-DC Converter Works: Six Topologies, Symbol Reading and Selection",
        desc="A practical explanation of DC-DC converter working principles, the Buck, Boost, Buck-Boost, forward, flyback and LLC topologies, and how to read a converter symbol on a schematic.",
        primary="DC-DC converter working principle",
        keywords=["dc dc topology", "dc-dc topology", "what is a dc converter", "dc-dc converter symbol", "dc to dc converter symbol", "dc dc converter topology"],
        answer="A DC-DC converter chops a DC input into high-frequency pulses, stores energy in inductors and capacitors, then rectifies and filters it back to a regulated DC output. Buck, boost and buck-boost handle non-isolated conversion; flyback, forward, half-bridge, full-bridge and LLC add a high-frequency transformer for isolation or a large voltage ratio.",
        sections=[
            dict(h="What a DC converter actually does", p=[
                "A DC converter changes one DC voltage to another. The input is switched by MOSFETs at tens to hundreds of kilohertz; inductors and capacitors store and release energy, and a feedback loop adjusts the switch duty cycle to hold the output steady. A linear regulator also changes DC voltage, but it burns the difference as heat; a switching converter moves energy in packets and reaches 90%-97% efficiency.",
                "On a schematic a DC-DC converter has no single symbol. Look for the power stage: a MOSFET switch, a diode or synchronous rectifier, an inductor, input and output capacitors, and a transformer in isolated designs. The switch node is the copper island between the MOSFET, diode/rectifier and inductor; its shape tells you which topology you are looking at."]),
            dict(h="Six topologies at a glance", p=[
                "Buck steps down and boost steps up with a single switch and no isolation. Buck-boost lets the output sit above or below a varying input, which suits battery-powered loads. Flyback stores energy in the transformer inductance while the switch is on and transfers it when the switch turns off; forward transfers energy while the switch is on. Half-bridge, full-bridge and LLC use two or four switches to drive the transformer and dominate above roughly 500W-1kW.",
                "The ideal duty cycle is D = Vout/Vin for buck, D = 1 - Vin/Vout for boost, and D = Vout/(Vin+Vout) for buck-boost. When a single-stage ratio goes beyond about 4-5x in either direction, duty cycle or minimum on-time becomes impractical; use an isolated transformer topology or a two-stage design."],
                table=dict(head=["Topology", "Duty cycle", "Isolation", "Typical power", "Typical use"], rows=[
                    ["Buck", "Vout/Vin", "No", "100W-50kW", "48V to 24V, 400V to 48V, 24V to 12V"],
                    ["Boost", "1 - Vin/Vout", "No", "100W-20kW", "12V to 24V, 48V to 110V"],
                    ["Buck-boost", "Vout/(Vin+Vout)", "No", "10W-500W", "Battery rails that cross the output voltage"],
                    ["Flyback", "Set by turns ratio", "Yes", "1W-100W", "Auxiliary supplies, chargers"],
                    ["Forward", "Set by turns ratio", "Yes", "50W-500W", "Industrial and telecom auxiliaries"],
                    ["LLC / full-bridge", "Turns ratio + resonant tank", "Yes", "1kW-50kW", "Chargers, storage PCS, EV supplies"]])),
            dict(h="Where the losses come from", p=[
                "Conduction loss in switches and rectifiers, switching loss, inductor copper and core loss, and control/driver loss make up most of the heat. At low voltage and high current, conduction loss dominates, so synchronous rectification replaces Schottky diodes and adds 2-4 efficiency points. At high voltage, switching loss and device voltage rating matter more, which is why LLC and phase-shifted full-bridge are common above 1kW.",
                "A headline efficiency figure is measured at nominal input and full load. Check the 30%-80% load band instead: a 5kW supply at 94% dissipates about 300W at full load. In a sealed cabinet that heat raises ambient temperature, forces derating of 1%-2% per degree above 45C, and eventually trips over-temperature protection."]),
            dict(h="Five questions before choosing a model", p=[
                "Write down the input range, output voltage and current, isolation requirement, ambient temperature and cooling method, then the answers pick the topology. If input and output share ground, non-isolated buck or boost is smaller and more efficient. If the two sides are grounded separately, have insulation monitoring or carry common-mode noise, specify an isolated model.",
                "Check current on the high-current side. A 12V to 24V boost at 10A output draws about 21A from a 12V input; a 24V to 12V buck at 10A output draws only about 5.3A input. Fuses, terminal blocks and cable sizes follow the high-current side, not the output label.",
                "The converter symbol in a schematic is therefore read by tracing the switch node and the inductor position, not by looking for a box marked DC-DC."]),
        ],
        faq=[
            ("What is a DC converter?", "A device that changes one DC voltage into another DC voltage, using switching, magnetic storage and feedback control. It can step up, step down or isolate."),
            ("What does DC-DC topology mean?", "The arrangement of switches, inductors, capacitors and transformers in the power stage, such as buck, boost, flyback or LLC."),
            ("How do I recognize a DC-DC converter symbol?", "Find the MOSFET switch, diode or synchronous rectifier, inductor and capacitors. There is no single symbol; the connection of these parts defines the converter."),
            ("Why is boost input current higher than output current?", "Power is conserved. A boost output at higher voltage carries lower current, so the low-voltage input must carry a proportionally higher current."),
            ("When should I choose an isolated topology?", "When input and output must be galvanically separated, when the ratio exceeds about 4-5x, or when the system has separate grounds, insulation monitoring or high common-mode noise.")],
        related=[("Seven-step selection guide", "/en/tech/dcdc-selection-guide/"), ("Boost vs buck", "/en/tech/boost-vs-buck/"), ("Isolated vs non-isolated", "/en/tech/isolated-vs-non-isolated/"), ("Topology selection", "/en/tech/dcdc-topology-selection-demand/")],
    ),
    "boost-buck-circuit-design-demand": dict(
        cat="Circuits", date="2026-12-29",
        title="Boost and Buck Converter Circuits: Schematics, Practical Choices and How to Convert 24V to 12V",
        desc="How a boost or buck converter circuit works, why resistors fail as DC-DC converters, and how to convert 24V to 12V, 48V to 12V or 12V to 24V with practical current calculations.",
        primary="how to convert 24V to 12V",
        keywords=["how to convert 24v to 12v", "how to convert from 6v to 12v", "boost converter circuit", "buck converter circuit", "isolated dc-dc converter 12v to 5v"],
        answer="To convert 24V to 12V efficiently, use a synchronous buck converter rated for the load current. A boost converter raises 12V to 24V or 6V to 12V by storing energy in an inductor while the switch is on. Series resistors or linear regulators only suit tiny currents because they waste the voltage difference as heat and the output changes with load.",
        sections=[
            dict(h="How the buck and boost circuits work", p=[
                "In a buck circuit a high-side MOSFET connects the input to an inductor and output capacitor; when the switch opens, a diode or low-side synchronous MOSFET carries the inductor current. The switch node swings between Vin and ground, and the LC filter averages it to Vout = D x Vin. In a boost circuit the inductor sits in series with the input and a low-side MOSFET pulls its right end to ground to store energy; when the switch opens, the inductor voltage adds to Vin and pushes current through the diode to the output.",
                "The component placement is the fastest way to tell them apart. Inductor in series with the input and switch to ground: boost. Switch in series with the input and inductor in series with the output: buck. A transformer means an isolated topology such as flyback, forward, half-bridge or LLC."]),
            dict(h="Why resistors and linear regulators are poor choices", p=[
                "For 24V to 12V at 5A, a series resistor would need R = (24-12)/5 = 2.4 ohm and would dissipate 60W, cutting efficiency to 50%. At no load the output rises close to 24V and can destroy 12V equipment; as load changes, the voltage moves in proportion. A 7812 linear regulator holds voltage steady but still drops 12V across the pass transistor: 12W of heat at 1A, 60W at 5A.",
                "A synchronous buck module at 5A runs at roughly 94%-96% efficiency, dissipating about 3-5W, and includes current limit, short-circuit and thermal protection. Use a resistor or linear regulator only for milliamps or noise-sensitive analog loads with a small voltage drop."]),
            dict(h="Current and wire sizing examples", table=dict(head=["Conversion", "Load", "Output power", "Input current (approx.)", "Note"], rows=[
                ["24V to 12V", "5A", "60W", "2.7A", "1.5 mm2 output wire"],
                ["24V to 12V", "20A", "240W", "10.6A", "Use terminals rated for 20A"],
                ["48V to 12V", "50A", "600W", "13.3A", "Output busbar or 16 mm2 cable"],
                ["12V to 24V", "5A", "120W", "10.6A", "Input side carries the high current"],
                ["6V to 12V", "2A", "24W", "4.5A", "Check input low-voltage cutoff"],
                ["12V to 5V (isolated)", "2A", "10W", "0.95A", "Choose isolated module for separate grounds"]])),
            dict(h="Practical build and wiring notes", p=[
                "Keep the input capacitor, MOSFET, rectifier and output capacitor loop small on the PCB; keep the feedback trace away from the switch node and inductor. Select the inductor for 20%-40% ripple current and a saturation current at least 1.3x the peak current. For a 48V to 12V, 10A converter at 300kHz with 30% ripple, L = (48-12) x 0.25 / (3 x 300k) = 10 uH.",
                "Connect input polarity first, then output, with a fuse on the input sized for 1.5-2x maximum input current. Measure no-load output, then load at 30%, 50%, 80% and 100% and check ripple with a 20MHz bandwidth limit and a ground spring. Never leave the output floating on a boost converter: many boost ICs cannot regulate with no load and will overshoot."]),
        ],
        faq=[
            ("How to convert 24V to 12V?", "Use a synchronous buck converter (DC-DC step-down module) rated for at least 1.3x the maximum load current. Resistors or linear regulators are only practical for very small currents."),
            ("How to convert from 6V to 12V?", "Use a boost converter. At 12V/2A output the 6V input draws about 4.5A, so size the input wire, fuse and connector for that current."),
            ("Can I convert 24V to 12V with a resistor?", "Only for tiny fixed loads. The voltage varies with load and the resistor wastes most of the power as heat."),
            ("What is an isolated DC-DC converter 12V to 5V used for?", "It provides a 5V rail that is galvanically separated from the 12V system, used for sensors, communication ports or circuits that must not share ground."),
            ("Why does my boost converter overshoot at no load?", "A boost stage cannot stop current instantly; with no load the minimum on-time still pumps energy into the output capacitor and voltage rises. Fit a minimum load or use a converter with burst mode.")],
        related=[("24V to 12V converter", "/en/products/dc24v-to-dc12v-step-down/"), ("DC-DC working principle", "/en/tech/dcdc-working-principle-demand/"), ("Protection circuits", "/en/tech/dcdc-protection-circuits-demand/"), ("Selection guide", "/en/tech/dcdc-selection-guide/")],
    ),
    "dcdc-topology-selection-demand": dict(
        cat="Topology", date="2026-12-29",
        title="Flyback, Forward, Half-Bridge, Full-Bridge or LLC: DC-DC Topology Selection",
        desc="Compare flyback, forward, half-bridge, full-bridge, phase-shifted full-bridge and LLC resonant converters by power range, efficiency and application, plus gate-drive basics.",
        primary="DC-DC topology selection",
        keywords=["dc-dc flyback topology", "llc resonant converter design", "llc resonant converter working", "full bridge dc dc converter design", "1.5kv dc dc converter topology", "dc dc step up converter design", "fixed input dc dc converter topology"],
        answer="Match the topology to power, isolation and voltage ratio: flyback up to about 100W, forward for 50W-500W low-ripple supplies, half-bridge around 300W-2kW, and full-bridge, phase-shifted full-bridge or LLC above 1kW for efficiency. For 1.5kV or high-voltage buses use a three-level, input-series or LLC/full-bridge arrangement to keep individual device stress manageable.",
        sections=[
            dict(h="Single-switch topologies: flyback and forward", p=[
                "A flyback converter stores energy in the transformer magnetizing inductance while the switch conducts and delivers it to the secondary when the switch turns off. It needs few parts, supports multiple outputs and works over a wide input range, which makes it the default below about 100W. Its limits are high ripple, limited transformer utilization and high peak currents as power rises.",
                "A forward converter transfers energy to the secondary while the switch is on and needs a reset winding or active clamp to reset the core each cycle. Ripple is lower and dynamic response better, so forward suits 50W-500W industrial and telecom auxiliary supplies. A push-pull stage uses two switches alternately and suits low-voltage input with higher current, but switches must withstand twice the input voltage and flux imbalance must be controlled."]),
            dict(h="Bridge topologies and LLC", p=[
                "A half-bridge drives the transformer with two switches and two split capacitors; switch voltage stress equals the input bus, which suits 400V-class inputs. A full bridge uses four switches and applies the full bus voltage across the transformer, scaling to much higher power at the cost of more gates to drive. Phase-shifted full-bridge adjusts the phase between the two legs to achieve zero-voltage turn-on and is popular for high-power fixed-bus designs.",
                "LLC adds a resonant inductor, resonant capacitor and the transformer magnetizing inductance after the bridge. The tank shapes the current so primary switches turn on at zero voltage and secondary rectifiers turn off at zero current, giving high efficiency and lower EMI. The trade-off is that gain depends on load and magnetic parameters, so regulation becomes difficult at very light load or over an extremely wide input range. Design the resonant tank for the nominal operating point and verify light-load and full-load gain."]),
            dict(h="Design notes for 1.5kV and wide-input buses", p=[
                "At 1.5kV DC input, a two-level full bridge forces each switch to block the full bus plus ringing, so 1.7kV SiC devices or a three-level topology are used. Three-level legs halve device voltage stress and allow lower-voltage MOSFETs with better figure of merit, at the cost of neutral-point balancing and more complex gate timing. Input-series arrangements achieve a similar goal when devices cannot be paralleled for voltage.",
                "For a fixed input bus, a narrower duty or frequency range lets you optimize the transformer turns ratio and resonant tank for efficiency. Wide-input designs must check maximum input current at low line, minimum on-time or maximum frequency at high line, and transformer saturation under transient. A two-stage approach (boost or buck front end followed by an isolated stage) often beats a single stage when the ratio spans more than 4-5x."]),
            dict(h="Gate drive and dead time", p=[
                "Half-bridge and full-bridge legs must never conduct both switches at once. Set dead time long enough for the outgoing switch to turn off and the node to settle, but not so long that body-diode conduction raises loss. High-side switches usually use bootstrap capacitors that recharge only while the low side conducts; at very high duty or during a long fault state the bootstrap can droop and cause false turn-off.",
                "Keep gate loops short, use Kelvin source connections where available and check gate waveforms with a differential probe before applying high power. Start with current-limited low-voltage bring-up, verify no shoot-through, then raise the bus gradually and record efficiency, switch-node overshoot and device temperature."]),
        ],
        faq=[
            ("Is flyback or forward more efficient?", "At the same power a forward converter usually has lower ripple and slightly higher efficiency, but needs a core reset and more components. Flyback is simpler and cheaper below about 100W."),
            ("Why use LLC for EV chargers and server power?", "LLC achieves zero-voltage switching and low reverse-recovery loss, which raises efficiency and power density at high power."),
            ("What topology for a 1.5kV DC-DC converter?", "Three-level, input-series or LLC/full-bridge topologies with high-voltage SiC devices reduce per-switch voltage stress; the final choice depends on power and isolation requirements."),
            ("How do I avoid half-bridge shoot-through?", "Set adequate dead time in both controller and gate driver, verify propagation delay, prevent bootstrap undervoltage and check gate waveforms under low-voltage bring-up."),
            ("How do I choose between fixed-input and wide-input designs?", "A fixed input lets you optimize turns ratio and tank for efficiency; a wide input needs checking of low-line current, high-line timing and transformer saturation, often with a two-stage design.")],
        related=[("DC-DC working principle", "/en/tech/dcdc-working-principle-demand/"), ("Isolated vs non-isolated", "/en/tech/isolated-vs-non-isolated/"), ("High-voltage safety", "/en/tech/high-voltage-dcdc-safety/"), ("Design and acceptance", "/en/tech/dcdc-design-test-acceptance-demand/")],
    ),
    "dcdc-protection-circuits-demand": dict(
        cat="Protection", date="2026-12-29",
        title="DC-DC Converter Protection Circuits: Reverse Polarity, OVP, OCP, Short Circuit and Surge",
        desc="How to design DC-DC converter protection: input reverse-polarity protection, output over-voltage, over-current and short-circuit protection, anti-backfeed, surge suppression and testing.",
        primary="DC-DC protection circuit",
        keywords=["dc-dc protection circuit", "over voltage protection dc-dc converter", "dc-dc protection", "dc-dc converter protection circuit", "reverse polarity protection"],
        answer="Design protection in layers: input fuse and reverse-polarity protection, input surge suppression, output over-voltage and over-current/short-circuit protection, and anti-backfeed where multiple supplies or batteries are involved. Set OVP near 110%-115% of nominal output and OCP around 1.2-1.5x rated current, then verify trip points and recovery with a real load.",
        sections=[
            dict(h="Input reverse-polarity protection", p=[
                "A series diode is the simplest reverse-polarity protection, but its forward drop costs power: at 24V/20A, 0.7V means 14W of heat. For low-voltage high-current inputs use a P-channel MOSFET in the positive line with the gate pulled to ground through a resistor; correct polarity drives Vgs negative and turns the FET on, reverse polarity leaves it off.",
                "Place the protection device after the input fuse and size it for the maximum input current and ambient temperature. An ideal-diode controller is an option at higher power. Reverse-polarity protection is not over-current protection; the converter still needs a fuse and electronic current limit."]),
            dict(h="Output OVP, OCP and short circuit", p=[
                "Over-voltage protection compares the output against a reference and trips or limits the converter when output exceeds roughly 110%-115% of nominal, with 3%-5% hysteresis to avoid nuisance trips on load transients. Over-current protection is normally set at 1.2x rated current; short-circuit protection should limit current or enter hiccup mode so the switches and inductor do not overheat.",
                "Decide whether each fault latches or auto-recovers. Short circuit and over-temperature usually hiccup and recover after the fault clears. Output over-voltage that could damage downstream loads is better latched with an alarm contact, requiring manual reset. Record trip point, recovery point and response time with an electronic load and oscilloscope; panel LEDs alone are not acceptance evidence."]),
            dict(h="Anti-backfeed and surge protection", p=[
                "Anti-backfeed prevents an external voltage at the output from feeding back into the converter. This matters with parallel supplies, battery banks and loads with large capacitance. Use a Schottky or ideal diode in the output, or specify a converter with built-in reverse-current blocking, and add ORing control when combining supplies. For battery chargers, use CC/CV control and an output relay so the battery cannot discharge into the supply.",
                "For surge and lightning, combine a metal-oxide varistor (MOV) and gas discharge tube at the input with a TVS diode and common-mode choke behind them. Select the MOV by maximum continuous voltage, surge current rating and clamp voltage, and bond the protective ground with a short, thick conductor. A TVS alone cannot absorb a direct lightning surge; multi-stage protection and equipotential bonding are required in railway and outdoor installations."]),
            dict(h="Test sequence and common mistakes", p=[
                "Typical tests include reverse polarity at limited current, output over-voltage, over-current, short circuit, input under/over-voltage, over-temperature and dielectric withstand. For each protection record trip value, recovery value and time. Keep short-circuit tests brief and watch case temperature rather than leaving the unit in short circuit for minutes.",
                "Two common mistakes are setting thresholds too close to nominal so start-up inrush trips protection, and not testing recovery. Another is sizing the input fuse only for nominal current without temperature derating, so a fuse opens on a hot summer day at full load. Check that protection coordination is selective: the fuse clears a catastrophic fault while electronic protection handles overload."]),
        ],
        faq=[
            ("What is the simplest reverse-polarity protection?", "A series diode for low currents; a P-channel MOSFET or ideal-diode controller for high currents to avoid diode loss."),
            ("Can OVP and OCP replace each other?", "No. OVP monitors output voltage, OCP monitors current; they protect different failure modes and need separate settings."),
            ("Why does my DC-DC not restart after a short circuit?", "The protection may be latched, or the hiccup timer has not elapsed, or the short is still present. Remove the fault and reset or power-cycle."),
            ("When do I need an output blocking diode?", "When multiple supplies are paralleled, a battery is connected, or a large capacitive load can back-feed the output. The diode adds voltage drop and loss."),
            ("How do I choose a surge protector?", "Match maximum continuous voltage, surge rating and clamp voltage to the port, and provide a short, low-impedance ground. Use multi-stage protection in harsh environments.")],
        related=[("High-voltage safety", "/en/tech/high-voltage-dcdc-safety/"), ("DC-DC working principle", "/en/tech/dcdc-working-principle-demand/"), ("Design and acceptance", "/en/tech/dcdc-design-test-acceptance-demand/"), ("Wiring and acceptance", "/en/tech/wiring-and-acceptance/")],
    ),
    "dcdc-components-pcb-repair": dict(
        cat="Components", date="2026-12-29",
        title="DC-DC Converter Design: Symbols, Inductor and Capacitor Selection, PCB Layout and Repair",
        desc="How to read DC-DC converter symbols, calculate inductance and saturation current, choose output capacitors and feedback networks, lay out the PCB for EMC, and troubleshoot common faults.",
        primary="DC-DC converter design",
        keywords=["dc-dc converter symbol", "dc dc converter symbol", "dc-dc power module design", "dc power supply design", "dc-dc converter design", "dc dc converter design"],
        answer="For DC-DC converter design, calculate inductance from ripple current and switching frequency, choose saturation current at least 1.3x the peak current, use low-ESR output capacitors, and keep the power loop and switch node small on the PCB. Read the schematic symbol by identifying the switch, inductor, rectifier and transformer rather than looking for a generic DC-DC box.",
        sections=[
            dict(h="Reading symbols and datasheet parameters", p=[
                "A schematic has separate symbols for MOSFETs (G, D, S), diodes, inductors, polarized and ceramic capacitors, and transformers with polarity dots. The DC-DC function emerges from how they are connected: inductor in series with the input and switch to ground is a boost; switch in series with the input and inductor in series with the output is a buck. Polarity dots on a transformer tell you which way the secondary conducts relative to the primary switch.",
                "On a datasheet check input range, output accuracy, maximum current, efficiency curve, ripple test conditions, isolation voltage, derating curve and protection features. A 1000W module rated at 25C may deliver only 700W at 50C; an efficiency headline of 95% may apply only at one load point. Use the curves at your actual input voltage, load and temperature."]),
            dict(h="Inductor, capacitor and feedback calculations", p=[
                "For a buck converter, L = (Vin - Vout) x D / (delta-I x fsw). At 48V to 12V, 10A output, 300kHz and 30% ripple (3A), L = (48-12) x 0.25 / (3 x 300k) = 10uH. The peak current is about 11.5A, so choose a saturation current of at least 15A and an rms current rating above 10A. Undersized inductance causes large ripple and premature current-limit action; saturation causes a current spike and switch failure.",
                "Select output capacitance by ripple current rating, ESR and load-step requirement, not by capacitance alone. Ceramic capacitors lose effective capacitance under DC bias, so read the derating curve. A small feed-forward capacitor across the upper feedback resistor improves transient response and phase margin, but too large a value couples output ripple into the feedback node and causes jitter. Route the feedback trace away from the switch node and Kelvin-sense at the output capacitor."]),
            dict(h="PCB layout and EMC", p=[
                "Keep the input capacitor, high-side switch, freewheeling rectifier and output capacitor loop as small as possible; use short, wide copper for high current. The switch node should be compact rather than a large antenna. Keep gate-drive loops short, separate analog and power grounds, and connect them at one point. Use a multilayer board with a solid ground plane where possible.",
                "EMC problems are best fixed at the source: add an RC snubber or ferrite bead at the switch node, slow the gate turn-on with a larger gate resistor if switching loss allows, add a common-mode choke and Y capacitors at input/output, and check whether the issue is conducted or radiated and at which frequency. Do not blindly add capacitors; measure before and after."]),
            dict(h="Inductor heating, capacitor faults and repair", p=[
                "An inductor that runs hot may be saturating, have excessive DC resistance or carry more ripple current than rated. Check the peak current, core material and temperature rise. An output capacitor that is bulging, dried out or high-ESR raises ripple and can make the loop unstable; replace with a low-ESR part of equal or higher ripple rating.",
                "When a supply is dead, check the fuse, then MOSFETs, rectifier diodes and input electrolytic capacitor for shorts before replacing the fuse and powering up. A blown fuse usually means a downstream short. For output low or noisy, check feedback resistors, current-sense resistor solder joints and output capacitors. Use an isolated transformer and differential probe when probing the primary side; discharge high-voltage capacitors before touching the board."]),
        ],
        faq=[
            ("Is a larger inductor always better in a DC-DC converter?", "No. Larger inductance lowers ripple but slows transient response, increases size and copper loss, and can reduce phase margin. Target 20%-40% ripple current."),
            ("Why does my inductor overheat?", "Common causes are insufficient saturation current, high DC resistance, excessive switching frequency or output over-current. Check peak current against the saturation rating."),
            ("Does a bigger output capacitor always reduce ripple?", "ESR matters as much as capacitance. Low-ESR capacitors reduce ripple; ceramic capacitors may lose much of their capacitance under DC bias."),
            ("What does a feed-forward capacitor across the feedback resistor do?", "It adds phase lead and improves load-transient response, but too large a value injects noise and can cause instability."),
            ("What is the first step when repairing a DC-DC supply?", "Disconnect power, discharge capacitors, and check the fuse, MOSFETs and rectifier for shorts before applying power again.")],
        related=[("DC-DC working principle", "/en/tech/dcdc-working-principle-demand/"), ("Topology selection", "/en/tech/dcdc-topology-selection-demand/"), ("Efficiency and thermal", "/en/tech/efficiency-loss-thermal/"), ("Ripple measurement", "/en/tech/ripple-measurement/")],
    ),
    "renewable-storage-charger-dcdc": dict(
        cat="Applications", date="2026-12-29",
        title="DC-DC in PV, Energy Storage and EV Chargers: MPPT, Bidirectional Converters and Design",
        desc="How DC-DC converters are used in photovoltaic systems, battery storage PCS and EV charger modules, including MPPT boost, bidirectional converter design, high-voltage safety and maintenance.",
        primary="EV charger DC-DC design",
        keywords=["ev charger design", "pv dc-dc converter", "bidirectional dc-dc converter design", "energy storage pcs dc-dc", "charging pile dc-dc module"],
        answer="PV DC-DC stages track the maximum power point and match string voltage to a DC bus, usually with a boost or isolated full-bridge. Storage uses bidirectional DC-DC between battery clusters and the bus, often isolated CLLC or dual-active-bridge at high power. EV charger modules use isolated full-bridge, LLC or phase-shifted full-bridge to convert a 700V-800V bus to the vehicle voltage at 95%+ efficiency.",
        sections=[
            dict(h="PV DC-DC and MPPT", p=[
                "A PV string's voltage moves with irradiance and temperature, so the front-end converter continuously adjusts its operating point to stay near maximum power. A non-isolated boost is common when the string voltage is below the DC bus; when the string is above the bus, a buck stage or isolated full-bridge with transformer is used. MPPT algorithms such as perturb-and-observe or incremental conductance adjust the duty cycle and track the peak within a second or less.",
                "High DC voltage brings arc-fault risk. At 1000V or 1500V, a loose connector or damaged insulation can sustain a series arc because DC has no zero crossing. Designs include arc-fault detection, rapid shutdown and string-level fuses. PCB creepage and clearance, connector ratings and enclosure insulation must follow the high-voltage category, not low-voltage layout habits."]),
            dict(h="Storage PCS and bidirectional DC-DC", p=[
                "Battery clusters need a bidirectional DC-DC between the battery and the DC bus because battery voltage varies with state of charge and the bus must stay regulated. Low-power designs use a bidirectional buck/boost; high-power isolated designs use dual-active-bridge or CLLC. The controller transitions smoothly between charge and discharge current loops to avoid current spikes and circulating currents when multiple converters are paralleled.",
                "A storage PCS usually combines an AC-DC stage with the DC-DC stage. The DC side needs cluster-level fuses, contactors and a pre-charge circuit to limit inrush into the DC-link capacitors. Bidirectional converters in parallel need current sharing and oscillation damping; if two voltage loops compete, low-frequency oscillation appears, especially at light load."]),
            dict(h="EV charger DC-DC modules", p=[
                "A DC fast charger rectifies three-phase AC to a 700V-800V DC bus, then a bank of isolated DC-DC modules converts it to the vehicle's required voltage and current. Each module is typically 20kW-40kW and may be paralleled to build 120kW-240kW systems. The module needs wide output voltage range, smooth CC/CV transition and efficiency above 95% to keep cooling and operating cost under control.",
                "Thermal design and serviceability decide module life. Air-cooled chargers need clean filters and unobstructed airflow; liquid-cooled designs need coolant quality and leak checks. Common module faults include output over-voltage, over-current, communication loss, fan failure and current-sharing imbalance. Maintainers should isolate the faulty module using the charger's maintenance interface, not hot-plug power connectors under load."]),
            dict(h="PV-storage-charging integration", p=[
                "An integrated PV-storage-charging system links solar, batteries and chargers on a common AC or DC bus. Start the design with a power balance across a typical day: PV peak output, storage charge/discharge power and charger peak load. Then select bus voltage and grounding, and design the energy management and fault isolation strategy so one branch can be serviced while the others keep running.",
                "Every conversion stage adds loss. Share a DC bus where possible to reduce conversion steps, but keep isolation where safety or insulation monitoring requires it. Bond PV mounting, storage cabinets, charger enclosures and signal grounds to one equipotential system, and coordinate surge protective devices at AC and DC ports."]),
        ],
        faq=[
            ("Why does a PV boost converter increase yield?", "MPPT keeps the string at its maximum power point and matches its voltage to the inverter or DC bus, so less available power is lost."),
            ("Does a storage bidirectional DC-DC need isolation?", "Not always. Low-voltage, low-power systems can be non-isolated; high-voltage or systems requiring separate battery and bus grounds use isolated topologies."),
            ("What should I check when paralleling charger modules?", "Use modules designed for parallel operation, connect current-share and communication lines, plan N+1 redundancy and verify sharing accuracy at 25%-100% load."),
            ("What causes DC arc faults in PV systems?", "Loose connectors, damaged insulation or broken conductors create a gap that sustains an arc because DC does not cross zero. Detection and rapid shutdown are required."),
            ("How can I improve integrated PV-storage-charging efficiency?", "Reduce conversion stages, share a DC bus where feasible, specify high-efficiency converters and keep cables and connectors short and correctly sized.")],
        related=[("Photovoltaic applications", "/en/applications/photovoltaic/"), ("Energy storage applications", "/en/applications/energy-storage/"), ("EV charging applications", "/en/applications/ev-charging/"), ("High-voltage safety", "/en/tech/high-voltage-dcdc-safety/")],
    ),
    "dc-panel-substation-rail-ship": dict(
        cat="Power & Telecom", date="2026-12-29",
        title="DC-DC in Power DC Panels, Substations, Rail, Marine and Telecom Power Systems",
        desc="What DC-DC converters do in substation DC panels, rail power supplies, marine battery charging boards and telecom sites, plus why telecom systems use -48V and what power substations are.",
        primary="DC-DC in substation DC panels",
        keywords=["what is power substation", "power substation", "dc panel power module", "substation dc system", "telecom -48v power", "railway power supply"],
        answer="A power substation is a facility that transforms and distributes electricity between transmission and distribution networks; its control and protection equipment runs from a 220V or 110V DC panel backed by batteries. DC-DC modules drop that DC bus to 48V, 24V or 12V for communication and monitoring devices. Telecom sites use -48V because higher voltage lowers cable loss, the level is relatively safe, and negative polarity reduces corrosion of outdoor lines.",
        sections=[
            dict(h="Power substations and DC panels", p=[
                "A substation steps voltage up or down, switches circuits, protects lines and houses control, protection and communication equipment. Its DC panel includes AC-fed rectifiers, a battery bank, monitoring and distribution feeders, supplying trip coils, protection relays, signal lamps and communication devices at DC220V or DC110V. DC-DC converters inside the panel provide isolated 48V, 24V or 12V rails for monitors, sensors and gateways.",
                "Reliability comes from the battery: if AC input fails, the battery carries the DC bus without interruption. An insulation monitoring device continuously checks bus-to-ground resistance and alarms on the first ground fault. DC-DC modules for this application need wide input range covering battery boost and discharge voltages, low output ripple, adequate isolation voltage and operation at cabinet temperatures above 45C with derating."]),
            dict(h="Railway power supplies and marine charging boards", p=[
                "Railway signalling and interlocking power supplies combine dual AC inputs, rectifiers, DC-DC converters and battery banks. The environment is electrically noisy, so surge protection at power ports, common-mode filtering and proper grounding are critical. Common DC outputs are 24V, 48V and 110V, depending on the signalling system.",
                "Marine charging boards manage charging and discharging of the ship's battery bank from the DC bus or generators. Marine voltage levels include 24V, 48V and 220V, and converters must tolerate generator voltage swings, vibration, humidity and salt fog. Specify isolation, conformal coating where required, reverse-polarity protection and battery over-charge/over-discharge protection."]),
            dict(h="Why telecom power is -48V", p=[
                "Telecom sites use -48V for three practical reasons. A 48V rail carries far less current than a 12V rail for the same power, reducing copper loss over long runs. It sits near the safety-voltage boundary, limiting electric shock risk. Negative polarity with positive grounding reduces electrochemical corrosion of outdoor copper pairs in humid environments. These historical advantages became a global standard.",
                "A telecom power system has AC-DC rectifier modules, a controller, a battery bank and DC-DC converters that feed 3.3V, 5V and 12V loads inside equipment. Rectifiers and DC-DC modules are usually hot-swappable and configured N+1 so a single failure does not drop the site. Acceptance checks include output voltage, ripple, current sharing, battery charge current, alarm contacts and insulation."]),
            dict(h="Selection and acceptance checklist", p=[
                "Check that the input range covers the battery's equalize and float voltages as well as end-of-discharge voltage. Confirm isolation voltage, insulation monitoring compatibility, ripple and transient response. For railways and marine use, check surge, humidity, vibration and certification requirements. Plan cooling and derating for a closed cabinet at 45C or higher.",
                "On commissioning, verify module address and communication, current sharing, output voltage and ripple, insulation alarm test, battery charge current and failover. For redundant systems, take one module offline and confirm the remaining modules carry full load with the correct alarm. Verify surge protective devices and their ground connections."]),
        ],
        faq=[
            ("What is a power substation?", "A facility that transforms voltage, switches circuits and routes electricity between transmission and distribution networks, with control, protection and metering equipment."),
            ("What does the DC-DC module do in a DC panel?", "It converts the 220V or 110V station battery bus to isolated 48V, 24V or 12V for communication, monitoring and control devices."),
            ("Why is telecom power -48V instead of +48V?", "Positive grounding reduces corrosion of outdoor copper lines, 48V reduces current and loss, and the voltage is relatively safe. The convention became a standard."),
            ("How do I protect railway power ports?", "Use multi-stage surge protection, low-impedance equipotential bonding, common-mode filtering and physical separation between power and signal cables."),
            ("How is a marine DC-DC different from an industrial one?", "Marine units require salt-fog and humidity protection, vibration resistance, wide input range and often higher isolation and corrosion-resistant connectors.")],
        related=[("Power DC panel applications", "/en/applications/dc-screen/"), ("Rail transit applications", "/en/applications/rail-transit/"), ("Telecom applications", "/en/applications/telecom/"), ("Protection circuits", "/en/tech/dcdc-protection-circuits-demand/")],
    ),
    "high-voltage-dcdc-safety": dict(
        cat="High Voltage", date="2026-12-29",
        title="High-Voltage DC-DC Design: 1000V/1500V, Multipliers, Insulation and Safety Distances",
        desc="Design notes for 600V-2000V DC-DC converters: isolated full-bridge and LLC, voltage multiplier limits, creepage and clearance, device selection, insulation testing and discharge safety.",
        primary="high-voltage DC-DC design",
        keywords=["1.5kv dc dc converter topology", "high voltage dc dc converter", "voltage multiplier dc dc", "1500v dc-dc converter"],
        answer="For 600V-2000V DC-DC conversion, use an isolated full-bridge, LLC or phase-shifted full-bridge so the transformer handles the ratio, rather than a single-stage boost at extreme duty. Select switches and rectifiers with at least 1.5x voltage margin, follow creepage and clearance rules, add discharge resistors and test insulation and discharge time on every unit.",
        sections=[
            dict(h="Topology choices above 600V", p=[
                "A non-isolated boost above 600V output operates at very high duty cycle, suffers severe inductor ripple and diode reverse-recovery loss, and exposes the switch to the full output voltage. An isolated full-bridge or LLC lets the transformer turns ratio carry the step-up while the primary switches only see the input bus. On the secondary, rectifier voltage rating and transformer parasitic capacitance dominate the layout.",
                "For 1000V/1500V inputs, a two-level bridge forces each switch to block the full bus plus ringing. Use 1.7kV SiC MOSFETs or a three-level topology that halves device stress. Input-series bridge cells achieve a similar result. Each approach adds gate-timing and voltage-balancing complexity, so prototype and verify switch-node overshoot before full power."]),
            dict(h="What voltage multipliers can and cannot do", p=[
                "A diode-capacitor voltage multiplier stacks AC peak voltages to produce high DC with few components. It suits microamps to milliamps, such as electrostatic precipitators, sensor bias or laser supplies. It cannot run from a DC input directly; it needs an AC source or a high-frequency inverter ahead of it. Output sag under load is large and ripple is high.",
                "A 12V to 1000V converter is an 83x ratio; a single boost stage cannot regulate it and a multiplier only delivers tiny current. For real power, use an isolated full-bridge with a high turns ratio, or a two-stage design: 12V to an intermediate bus, then LLC or full-bridge to 1000V. Calculate efficiency and device stress at every stage."]),
            dict(h="Creepage, clearance and component selection", p=[
                "PCB spacing follows the working voltage, pollution degree and insulation material group. Typical measures include slots between high-voltage and low-voltage areas, high-voltage connectors, rounded pads, conformal coating or potting. Do not copy a low-voltage layout and shrink spacing; use the applicable safety standard and have the layout reviewed before fabrication.",
                "Choose MOSFETs and SiC devices by voltage rating, on-resistance, package thermal resistance and switching loss. Secondary rectifiers need at least 2x the output voltage rating. Output capacitors may need series connection for voltage rating and ripple current sharing. Use resistor chains for high-voltage feedback so no single resistor exceeds its working voltage."]),
            dict(h="Safety, discharge and testing", p=[
                "Output capacitors retain hazardous charge after shutdown. Fit a discharge resistor, label the discharge time and measure the output with a rated high-voltage meter before servicing. Never probe high-voltage nodes with a standard oscilloscope ground clip; use a differential probe or isolated scope. Keep high-voltage terminals guarded against accidental contact.",
                "Factory tests include dielectric withstand, output accuracy, ripple, efficiency, over-voltage, short-circuit, over-temperature and discharge time. Use a hipot tester with the correct trip current and validate its ground and discharge function. For 1500V products, check partial discharge where the standard requires it and document creepage distances in the technical file."]),
        ],
        faq=[
            ("Can I use a voltage multiplier for DC-DC conversion?", "Only for very small currents and when an AC or high-frequency source feeds it. It cannot deliver significant power and has poor load regulation."),
            ("How do I build a 12V to 1000V supply?", "Use an isolated full-bridge or a two-stage design; a single boost cannot handle an 83x ratio reliably. Verify device ratings and insulation distances."),
            ("What topology is used for 1.5kV DC-DC?", "Three-level, input-series or isolated LLC/full-bridge topologies with high-voltage SiC devices to limit per-switch voltage stress."),
            ("How is creepage distance determined?", "By working voltage, pollution degree, material group and the applicable safety standard; slots, coating and potting are used to achieve it."),
            ("Why is there voltage after shutdown?", "The output capacitors are still charged. Wait for the discharge resistor and verify with a high-voltage meter before touching the terminals.")],
        related=[("High-voltage safety basics", "/en/tech/high-voltage-safety/"), ("Photovoltaic applications", "/en/applications/photovoltaic/"), ("Energy storage applications", "/en/applications/energy-storage/"), ("EV charging applications", "/en/applications/ev-charging/")],
    ),
    "dcdc-design-test-acceptance-demand": dict(
        cat="Design & Test", date="2026-12-29",
        title="DC Power Supply Design and Acceptance: From Specification to Test and Troubleshooting",
        desc="A step-by-step DC-DC power supply design process: specification, topology choice, component sizing, prototype bring-up, acceptance tests and field troubleshooting.",
        primary="DC power supply design",
        keywords=["dc power supply design", "dc-dc power module design", "fixed input dc dc converter topology", "dc-dc power supply design", "dc-dc converter testing"],
        answer="Start with a written specification covering input range, output accuracy, power, isolation, efficiency, ripple, ambient temperature, size and interfaces. Then select the topology, calculate currents and losses, choose components, lay out the PCB, bring up the prototype under current limit, and accept it through efficiency, ripple, transient, protection, temperature-rise, EMC and dielectric tests.",
        sections=[
            dict(h="Write the specification first", p=[
                "A complete specification includes minimum, nominal and maximum input voltage plus transients; output voltage, accuracy, current or power; ripple and noise; load transient requirement; efficiency target; isolation voltage; protections; ambient temperature; cooling; dimensions; mounting; communication interfaces and safety approvals. Most redesigns trace back to a missing input range or a power figure without a maximum current.",
                "Separate continuous and peak ratings. Motor, relay and capacitive loads draw several times rated current at start-up; record peak current and duration. For battery inputs, state full-charge and end-of-discharge voltages. State the maximum cabinet temperature, because a supply rated 1000W at 25C may only deliver 700W at 50C."]),
            dict(h="Topology and component design", p=[
                "Choose the topology from the input-output relationship: boost when input is always below output, buck when always above, buck-boost when the input crosses the output, and an isolated flyback, forward, full-bridge or LLC when isolation or a ratio beyond 4-5x is required. Calculate maximum input current, output current and device voltage/current stress, then loss and temperature rise, then select the inductor, capacitors, switches, rectifiers and controller.",
                "Fixed-input and wide-input designs optimize differently. A fixed bus lets you choose turns ratio and duty for best efficiency. A wide input requires checking maximum input current at low line, minimum on-time or maximum frequency at high line, and transformer saturation during transients. A two-stage approach often beats a single stage when the ratio range is wide."]),
            dict(h="Prototype bring-up order", p=[
                "First power the auxiliary and control circuits without the main power stage; verify controller supply, gate waveforms and enable logic. Then apply input through a current-limited supply and raise voltage slowly, watching start-up current, output voltage and switch waveforms. After confirming no over-voltage, shoot-through or excessive ringing, connect an electronic load and step from 10% to 100%, recording input/output, efficiency and component temperatures.",
                "Run a 50% to 100% load step and record overshoot, sag and recovery time. Test input under-voltage, input over-voltage, output OVP, OCP, short circuit and over-temperature, recording trip and recovery values. Finish with dielectric withstand, EMC pre-scan and a full-load burn-in. Keep a test record for every unit or at least every design revision."]),
            dict(h="Acceptance tests and troubleshooting", table=dict(head=["Test", "Method", "Typical pass criterion"], rows=[
                ["Output accuracy", "No-load, half-load, full-load", "+/-1% or per datasheet"],
                ["Efficiency", "Rated input at 30/50/80/100% load", "Full-load target met; curve smooth"],
                ["Ripple and noise", "20MHz bandwidth, ground spring", "<=1% Vpp or 100mV, whichever is higher"],
                ["Load transient", "50% to 100% step", "Overshoot/sag and recovery within spec"],
                ["Protection", "OVP, OCP, short, OTP, input UVP", "Correct trip and recovery"],
                ["Temperature rise", "Full load for at least 30 minutes", "Components within derating curve"],
                ["Dielectric", "Apply test voltage for 1 minute", "No breakdown, leakage within limit"],
                ["EMC", "Conducted and radiated pre-scan", "Meets target market standard"]])),
            dict(h="Field troubleshooting", p=[
                "No output: check input power, polarity, enable signal, output fuse and whether the unit is in protection. Low output: check low line, load above rating, cable drop and constant-current mode. High ripple: check output capacitor ageing, grounding and cable length, and add filtering at the load if needed.",
                "Repeated restart: check input sag, over-temperature and load start-up inrush. Poor current sharing: check share bus wiring, addresses, parameters and symmetry of output cables. After a blown fuse or failed switch, do not simply replace parts and re-apply power; check MOSFETs, rectifiers, input capacitor and snubber for shorts first."]),
        ],
        faq=[
            ("What is the first step in DC power supply design?", "Write a clear specification with input range, output, power, isolation, efficiency, ripple, temperature and dimensions. Missing requirements cause most rework."),
            ("How do fixed-input and wide-input topologies differ?", "Fixed input allows a narrower, more efficient design; wide input requires checking low-line current, high-line timing and transformer saturation, often with a two-stage approach."),
            ("Why bring up a prototype with current limit?", "It limits fault current from assembly mistakes and protects devices while you verify waveforms and control logic."),
            ("How long should a burn-in test run?", "At least 30 minutes to several hours, depending on the product standard and customer requirement. High-temperature burn-in exposes early failures in capacitors, magnetics and solder joints."),
            ("Why does a power supply restart repeatedly in the field?", "Common causes are input under-voltage, over-temperature derating, start-up inrush tripping over-current protection, or a shorted output. Measure input, current and temperature in sequence.")],
        related=[("Seven-step selection guide", "/en/tech/dcdc-selection-guide/"), ("Ripple measurement", "/en/tech/ripple-measurement/"), ("Efficiency and thermal", "/en/tech/efficiency-loss-thermal/"), ("Wiring and acceptance", "/en/tech/wiring-and-acceptance/")],
    ),
}