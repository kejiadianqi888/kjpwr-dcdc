# -*- coding: utf-8 -*-
"""DC/DC 站点长文本内容：技术文章、FAQ、案例、公司简介"""
TECH = [
    dict(slug="dcdc-selection-guide", cat="选型指南", title="DC-DC 电源选型七步法：从输入范围到降额余量",
         en_title="Seven Steps to Select a DC-DC Converter: From Input Range to Derating Margin",
         desc="把输入电压、输出精度、功率余量、效率、隔离、散热、安规七项排好顺序，选型就不会来回改。",
         en_desc="Order the seven factors correctly - input range, output accuracy, power margin, efficiency, isolation, cooling and safety - and selection stops going in circles.",
         body=[
             ("第一步：把输入电压写成范围，而不是一个点", [
                 "很多现场写需求只给“输入 48V、输出 24V”，实际电池组满电 58V、放空 42V，遇到浪涌还会更高。选型前先量出最低、最高和持续时间最长的工作电压，再为最高电压留 1.2 倍瞬态余量，为最低电压核对输入电流是否超过额定值。",
                 "输入范围宽度直接决定拓扑：输入最低值低于输出值时，必须选升压或升降压拓扑；输入最高值远高于输出值时，则要考虑降压的占空比下限与最小压差。"]),
             ("第二步：确认输出要恒压、恒流还是恒功率", [
                 "设备厂要的是稳定电压，电池充电要的是恒流恒压两段，加热与电解负载可能要求恒功率。三种控制方式的交流响应、短路行为和保护逻辑都不同，需求写错，样机必然返工。"]),
             ("第三步：按持续电流算功率，并留 20%～30% 余量", [
                 "功率等于输出电压乘持续电流，不是乘峰值电流。留余量是因为电源在高温、低输入电压和高海拔下都要降额运行：45℃以上每升高 1℃通常再降 1%～2%。如果负载有电机或容性启动冲击，还要单独核算过流点。"]),
             ("第四步：看懂效率曲线的形状", [
                 "标称“效率 94%”通常指额定输入、满载输出这一点。真正省电的是 30%～80% 负载段，如果曲线在这一段明显下陷，长期运行损耗会比预期高很多。效率每差 2%，5kW 电源每小时多损耗约 100Wh，机箱温升也会同步上升。"]),
             ("第五步：隔离还是非隔离，按接地与干扰决定", [
                 "非隔离方案体积小、效率高、成本低，适合输入输出共地、后面没有需要与输入隔离的传感器场合；隔离方案用在高低压两侧需要电气隔离、系统有绝缘监测、或存在较大地电位差与共模干扰的场合。隔离耐压要按系统要求选 1500V AC 或 3000V AC。"]),
             ("第六步：把散热方式定下来", [
                 "自然冷却只适用于损耗小、机柜通风好的低功率场合；2kW 以上、或环境温度超过 40℃ 的场合基本都需要强制风冷，粉尘大的现场要评估防尘网与清理周期，无法通风时考虑水冷或液冷。"]),
             ("第七步：安规与认证按目的地确认", [
                 "国内项目关注 GB/行业标准与出厂检验报告，出口要确认 CE、UL 或对应市场的安规与 EMC 要求。高压输出（600V 以上）还有爬电距离、电气间隙和耐压试验的额外要求，选型阶段就要和厂家对清楚。"]),
         ],
         en_body=[
             ("Step 1: Write the input as a range, not a single point", [
                 "Specifications often say '48V input, 24V output', while the real battery pack sits at 58V full and 42V empty, with transients above that. Measure the minimum, maximum and longest-duration input voltages first, keep 1.2x for transients, and check that input current at the minimum voltage stays within rating.",
                 "The width of the input range decides the topology: if the lowest input is below the output, a boost or buck-boost stage is required; if the highest input is far above the output, check the minimum duty cycle and dropout."]),
             ("Step 2: Decide constant-voltage, constant-current or constant-power", [
                 "Machine builders want a stable voltage, battery chargers want two-stage CC/CV, and heating or electrolysis loads may need constant power. Transient response, short-circuit behaviour and protection logic differ between the three, and a wrong requirement always means rework."]),
             ("Step 3: Size the power from continuous current and leave 20%-30% margin", [
                 "Power is output voltage times continuous current, not peak current. The margin exists because a supply derates at high temperature, low input and altitude: above 45C every degree usually costs another 1%-2%. If the load is a motor or has capacitive inrush, check the overcurrent point separately."]),
             ("Step 4: Read the shape of the efficiency curve", [
                 "A '94% efficiency' headline usually refers to one point at nominal input and full load. The energy-saving zone is 30%-80% load; if the curve sags there, long-term losses will exceed expectations. Each 2% of efficiency means about 100Wh more heat per hour on a 5kW supply."]),
             ("Step 5: Isolated or non-isolated, decided by grounding and noise", [
                 "Non-isolated designs are smaller, more efficient and cheaper, and fit cases where input and output share ground and no isolated sensors are involved. Isolated designs fit cases with safety separation, insulation monitoring, large ground potential differences or common-mode noise. Choose 1500V AC or 3000V AC isolation per system requirements."]),
             ("Step 6: Fix the cooling method", [
                 "Natural convection suits low-loss, well-ventilated cabinets. Above 2kW or above 40C ambient, forced air is normally required; dusty sites need a service plan for filters, and enclosed locations may need water or liquid cooling."]),
             ("Step 7: Confirm safety approvals for the destination market", [
                 "Domestic projects look at national or industry standards and factory test reports; exports need CE, UL or local safety and EMC approvals. Above 600V output there are extra creepage, clearance and dielectric test requirements that must be agreed before the order."]),
         ]),
    dict(slug="boost-vs-buck", cat="原理与拓扑", title="升压（Boost）与降压（Buck）的区别：占空比、电流与选型边界",
         en_title="Boost vs Buck: Duty Cycle, Current and the Selection Boundary",
         desc="同样是把一个直流电压变成另一个，升压和降压在占空比、输入电流、器件应力和保护逻辑上完全不同。",
         en_desc="Both change one DC voltage to another, yet boost and buck differ completely in duty cycle, input current, device stress and protection.",
         body=[
             ("占空比决定工作点", [
                 "理想降压电路里，输出电压等于输入电压乘占空比 D，D = Vout / Vin。24V 降到 12V 时 D 约 50%；48V 降到 5V 时 D 只有 10%，这么窄的导通时间对驱动和采样都是考验。",
                 "理想升压电路里，D = 1 − Vin / Vout。24V 升到 48V 时 D 约 50%；24V 升到 220V 时 D 接近 89%，此时电感电流纹波、二极管反向恢复和输出电容纹波电流都会显著变大。"]),
             ("电流在哪一侧更大", [
                 "降压时输入电流小于输出电流，大电流出现在输出侧；升压时输入电流大于输出电流，大电流出现在输入侧。24V 升 48V、输出 20A，输入侧就要吃进约 42A，输入端子、线径和保险丝都要按这一侧来选。",
                 "这一点在现场最容易被忽略：按输出电流选输入线，满载运行十分钟端子就发热，严重时线皮发硬。"]),
             ("器件承受的电压应力", [
                 "降压电路中开关管承受的电压接近输入电压，输入越高应力越大；升压电路中开关管和整流器件承受的电压接近输出电压，输出越高应力越大。无论哪种，器件耐压至少要留 1.2～1.5 倍余量，600V 以上还要考虑串并联均压。"]),
             ("什么时候不能用简单升压", [
                 "输入电压高于输出电压时，普通 Boost 电路会因为体二极管直通而失控，必须改用升降压（Buck-Boost）或隔离型拓扑。电池供电的设备尤其要注意：满电电压高于目标输出时，需要具备升降压能力的变换器。",
                 "升压比超过 4～5 倍时，效率、纹波和器件应力都会明显恶化，工程上更倾向于用中间母线分两级变换，或采用带变压器的隔离拓扑。"]),
             ("选型边界小结", [
                 "先看输入与输出的高低关系定方向；再看压比是否落在 0.25～4 的舒适区；超出舒适区优先考虑隔离拓扑或两级方案；最后按大电流所在的那一侧核算线径、端子与保护阈值。"]),
         ],
         en_body=[
             ("Duty cycle sets the operating point", [
                 "In an ideal buck stage, Vout equals Vin times D, so D = Vout / Vin. Dropping 24V to 12V gives about 50%; dropping 48V to 5V gives only 10%, a very narrow on-time that challenges gate drive and current sensing.",
                 "In an ideal boost stage, D = 1 - Vin / Vout. Boosting 24V to 48V gives about 50%; boosting 24V to 220V gives almost 89%, where inductor ripple, diode reverse recovery and output-capacitor ripple current all grow sharply."]),
             ("Which side carries the larger current", [
                 "A buck converter has input current below output current, so the high current is on the output side. A boost converter has input current above output current, so the high current is on the input side. Boosting 24V to 48V at 20A draws about 42A at the input, and terminals, wiring and fuses must be sized for that side.",
                 "This is the most common field mistake: wiring chosen from output current gets hot within ten minutes at full load."]),
             ("Voltage stress on the devices", [
                 "In a buck circuit the switch blocks roughly the input voltage, so higher input means higher stress. In a boost circuit the switch and rectifier block roughly the output voltage, so higher output means higher stress. In both cases keep 1.2-1.5x voltage margin, and above 600V consider series or paralleled devices with balancing."]),
             ("When a simple boost will not do", [
                 "If the input can rise above the output, a plain boost stage loses control through its body diode and needs a buck-boost or isolated topology. Battery-powered equipment must pay special attention because a fully charged pack can exceed the target output.",
                 "Above a 4-5x boost ratio, efficiency, ripple and device stress all degrade; in practice a two-stage design with an intermediate bus or an isolated transformer topology is preferred."]),
             ("Summary of the selection boundary", [
                 "First set the direction from the input-output relationship, then check whether the ratio sits in the comfortable 0.25-4 zone, then prefer isolated or two-stage designs outside that zone, and finally size wires, terminals and protection thresholds from the side carrying the larger current."]),
         ]),
    dict(slug="isolated-vs-non-isolated", cat="原理与拓扑", title="隔离型与非隔离型 DC-DC 怎么选：共地、安规与抗干扰",
         en_title="Isolated vs Non-Isolated DC-DC: Grounding, Safety and Noise Immunity",
         desc="隔离不是为了好看，而是为了解决共地环流、安规隔离和共模干扰三类问题。",
         en_desc="Isolation is not decoration: it solves ground loops, safety separation and common-mode noise.",
         body=[
             ("非隔离电路的优点与边界", [
                 "非隔离 Buck 或 Boost 电路输入输出共用一条地线，元件少、效率高、体积小，同功率下成本可以低不少。它适用于输入输出本来就在同一个接地系统、后级设备不再要求与输入电气隔离的场合，例如同一机柜内从 48V 母线取 24V 给控制器和传感器供电。",
                 "边界在于：输入侧出现高压窜入、或输出端需要与人体可接触部分保持安全电压隔离时，非隔离方案不能满足要求。"]),
             ("隔离电路解决什么问题", [
                 "隔离型变换器通过变压器把能量传过去，输入地与输出地分开。它解决了三个问题：第一是安规隔离，输出侧可触及部分与危险电压之间达到规定的耐压；第二是共地环流，两端地电位不同时不会有大电流在地线上流动；第三是共模干扰，输入侧的开关噪声不容易直接耦合到输出侧的敏感负载。",
                 "电力直流屏、变电站、轨道交通与船舶系统通常要求隔离，因为这些系统的地电位随故障电流波动，且后级接有保护与控制设备。"]),
             ("隔离耐压与安规距离", [
                 "常见的隔离耐压等级有 1500V AC/1min 与 3000V AC/1min。耐压等级提高后，变压器绕组间的绝缘、光耦与 PCB 爬电距离都要同步加大，体积和成本随之上升。",
                 "600V 以上的高压输入或输出，还要按工作电压核算电气间隙与爬电距离，必要时做局部放电测试。选型时让厂家明确给出耐压等级与测试条件，不要只看“隔离”两个字。"]),
             ("漏电流与共模噪声", [
                 "隔离电源的输入输出之间和输出对地之间都存在寄生电容，高频开关时会有共模电流流过。精密测量设备、医疗与传感器供电场合，要关注电源的共模噪声指标，并在输出侧加共模电感或磁环。"]),
             ("选择建议", [
                 "同一接地系统、没有安规隔离要求、成本敏感：选非隔离。跨系统供电、有绝缘监测、后级是保护或通信设备、地电位差大：选隔离。介于两者之间的，先按系统接地图核对，再决定。"]),
         ],
         en_body=[
             ("Strengths and limits of non-isolated designs", [
                 "A non-isolated buck or boost stage shares one ground between input and output, uses fewer parts, runs more efficiently and is smaller and cheaper at the same power. It fits cases where input and output already share a grounded system and the load needs no safety separation, for example deriving 24V from a 48V bus inside the same cabinet.",
                 "The limit is safety: where a high voltage can appear on the input, or the output must remain separated from accessible parts, a non-isolated design is not acceptable."]),
             ("What isolation solves", [
                 "An isolated converter transfers energy through a transformer and keeps input and output grounds apart. It solves three problems: safety separation to the required withstand voltage on accessible parts, ground-loop currents when the two grounds sit at different potentials, and common-mode noise coupling from the input side into sensitive loads.",
                 "Power DC panels, substations, rail transit and marine systems usually require isolation because ground potential moves with fault current and protection or control equipment sits on the output."]),
             ("Withstand voltage and safety distances", [
                 "Common isolation ratings are 1500V AC and 3000V AC for one minute. A higher rating forces thicker transformer insulation, longer creepage on optocouplers and PCB, and therefore larger size and cost.",
                 "Above 600V input or output, calculate clearance and creepage from the working voltage and consider partial-discharge testing. Ask the supplier for the isolation rating and its test conditions rather than the word 'isolated' alone."]),
             ("Leakage current and common-mode noise", [
                 "Parasitic capacitance exists between input and output and from output to earth, so high-frequency switching drives common-mode current. Precision instruments, medical and sensor supplies should look at the common-mode noise figure and may add a common-mode choke on the output."]),
             ("Recommendation", [
                 "Same grounded system, no safety separation, cost sensitive: choose non-isolated. Cross-system supply, insulation monitoring, protection or telecom loads, large ground potential difference: choose isolated. In between, check the system grounding diagram first."]),
         ]),
    dict(slug="efficiency-loss-thermal", cat="效率与散热", title="DC-DC 的效率、损耗与散热降额：数字背后的账",
         en_title="Efficiency, Loss and Thermal Derating in DC-DC Converters",
         desc="效率每差一个百分点，发热和电费都会跟着变；会算这笔账，才知道电源该怎么选。",
         en_desc="Every efficiency point changes heat and energy cost; being able to do the arithmetic tells you how to specify the supply.",
         body=[
             ("损耗怎么算", [
                 "损耗功率 = 输出功率 ×（1/效率 − 1）。一台 5kW、效率 94% 的电源，满载损耗约 319W；效率降到 90%，损耗变成 556W，多出 237W 的热量，相当于多了一个小电熨斗一直放在机柜里。",
                 "损耗主要来自三部分：开关管与二极管的导通和开关损耗，磁性元件（电感、变压器）的铜损与铁损，以及输入输出电容与控制电路的损耗。高压大电流场合，导通损耗和磁性元件损耗占大头。"]),
             ("效率曲线为什么不是平的", [
                 "轻载时固定损耗（驱动、控制、磁芯损耗）占比高，效率偏低；接近满载时导通损耗随电流平方上升，效率也会回落。最高效率点通常出现在 50%～80% 负载。选型时要看实际工作点落在曲线的哪一段，而不是只看最高值。"]),
             ("温升与降额的换算", [
                 "机箱温升大约等于损耗除以散热能力。风冷机箱每瓦损耗大约带来 0.5～1℃ 的温升（视风量与散热面积而定）。若环境温度 45℃、器件允许结温 125℃、结到散热器热阻 0.5℃/W，那么允许损耗就能算出一个上限。",
                 "厂家给出的降额曲线一般以环境温度为横轴：45℃ 以下可满载，45℃ 以上按每℃ 1%～2% 降额，55℃ 时可能只剩 70% 的输出能力。选型时要把现场夏季最高温度和柜内温升一起算进去。"]),
             ("散热方式怎么选", [
                 "100W～500W：自然冷却或小型风扇；1kW～5kW：强制风冷为主；10kW 以上：大功率风道、水冷或液冷。粉尘、油雾、腐蚀性气体环境要选防护等级更高的机箱并定期清理滤网；密闭柜内无法通风时只能选液冷或把热量导出柜外。"]),
             ("给选型的三条实操建议", [
                 "一，按现场最高环境温度降额后的功率来选，不要按铭牌满载功率选；二，关注 40%～70% 负载段的效率；三，给散热留风道，机柜进出风口不要被线槽挡住，多台并排安装时留出 50mm 以上间距。"]),
         ],
         en_body=[
             ("How loss is calculated", [
                 "Loss = output power x (1/efficiency - 1). A 5kW supply at 94% dissipates about 319W at full load; at 90% the loss becomes 556W, an extra 237W of heat, roughly a small iron left running inside the cabinet.",
                 "Loss comes from three places: conduction and switching loss in semiconductors, copper and core loss in magnetics, and loss in input/output capacitors and control circuitry. At high voltage and high current, conduction and magnetic losses dominate."]),
             ("Why the efficiency curve is not flat", [
                 "At light load, fixed losses (gate drive, control, core) dominate and efficiency is low; near full load, conduction loss rises with current squared and efficiency falls again. The peak usually sits between 50% and 80% load, so check where the real operating point lands on the curve rather than the headline peak."]),
             ("Temperature rise and derating", [
                 "Enclosure temperature rise is roughly loss divided by cooling capability, about 0.5-1C per watt for a forced-air chassis depending on airflow and surface area. With 45C ambient, a 125C junction limit and 0.5C/W junction-to-heatsink resistance, maximum allowed loss can be calculated directly.",
                 "Manufacturer derating curves use ambient temperature on the horizontal axis: full load below 45C, then 1%-2% per degree, so only about 70% remains at 55C. Include the hottest summer ambient and the rise inside the cabinet when specifying."]),
             ("Choosing the cooling method", [
                 "100W-500W: natural convection or a small fan; 1kW-5kW: forced air; above 10kW: ducted high-power air, water or liquid cooling. Dust, oil mist or corrosive gas call for a higher IP enclosure and a filter cleaning plan; sealed cabinets without airflow need liquid cooling or heat rejection outside the cabinet."]),
             ("Three practical rules", [
                 "First, specify from the derated power at the hottest site ambient, not the nameplate full-load rating. Second, look at efficiency between 40% and 70% load. Third, leave an airflow path: keep cable ducts away from intake and exhaust vents and leave at least 50mm between side-by-side units."]),
         ]),
    dict(slug="wiring-and-acceptance", cat="接线与验收", title="DC-DC 电源的接线、线径与出厂验收项目",
         en_title="Wiring, Wire Gauge and Factory Acceptance for DC-DC Supplies",
         desc="一套可照着做的接线步骤和验收清单，覆盖线径计算、压降核算、绝缘耐压与保护动作验证。",
         en_desc="A step-by-step wiring procedure and acceptance checklist covering wire gauge, voltage drop, dielectric withstand and protection verification.",
         body=[
             ("接线前先算三件事", [
                 "一算电流：输入电流 = 输出功率 ÷（输入电压 × 效率），输出电流 = 输出功率 ÷ 输出电压。二算线径：柜内铜线按 4A/mm² 左右选取，10A 选 2.5mm²，20A 选 6mm²，42A 选 16mm²，并按现场敷设方式与环境温度修正。三算压降：导线压降 = 电流 × 电阻，直流低压大电流场合线路压降应控制在额定电压的 1% 以内。"]),
             ("标准接线步骤", [
                 "1. 断电、验电、挂牌上锁；2. 核对铭牌上的输入输出电压与极性标识；3. 固定机箱，保证进出风口畅通并留出散热间距；4. 先接保护地 PE，再接输入正负极，最后接输出正负极；5. 检查所有端子力矩，轻拉线缆确认无松动；6. 空载上电，测量输出电压与极性；7. 逐步加载到 30%、50%、80%、100%，记录电压、电流与温升。"]),
             ("上电与关机顺序", [
                 "上电：先确认输入电压在允许范围内，合上输入开关，电源自检后使能输出；带远端使能（EN）的机型应先给使能信号再加载。关机：先卸负载再断输入，避免带载断开时输入端产生过电压。"]),
             ("出厂验收清单", [
                 "外观与标识：机箱无变形，铭牌、警示标识、端子标识完整。绝缘与耐压：输入对输出、输入对地、输出对地按额定耐压测试 1 分钟，无击穿、漏电流在限值内。输出精度：空载、半载、满载三点测量，误差在 ±1% 以内。效率：额定输入满载实测，不低于标称值 2 个百分点。纹波：20MHz 带宽限制、接地弹簧测量，峰峰值不大于标称值。",
                 "温升：满载连续运行 30 分钟，关键器件温升不超过规定值。保护动作：模拟输出过压、过流、短路与过温，确认保护动作并恢复后能自启。均流（并机机型）：多台并联时各台输出电流偏差不大于 5%。"]),
             ("常见验收不通过的原因", [
                 "线径偏小导致满载压降超标；输入端子力矩不足导致温升偏高；纹波测量用了长地线夹把噪声当成纹波；效率测试没有扣除线损；并机均流线未接导致一台满载另一台空载。"]),
         ],
         en_body=[
             ("Three calculations before wiring", [
                 "First, current: input current = output power / (input voltage x efficiency), output current = output power / output voltage. Second, wire gauge: cabinet copper wire at about 4A/mm2, so 10A uses 2.5mm2, 20A uses 6mm2, 42A uses 16mm2, corrected for installation method and ambient temperature. Third, voltage drop: drop = current x resistance, and on low-voltage high-current DC lines it should stay within 1% of rated voltage."]),
             ("Standard wiring procedure", [
                 "1. Isolate, prove dead, tag and lock out. 2. Check nameplate input/output voltage and polarity markings. 3. Mount the enclosure with clear intake and exhaust and space for cooling. 4. Connect protective earth first, then input positive and negative, then output positive and negative. 5. Check terminal torque and tug each wire. 6. Power up with no load and measure output voltage and polarity. 7. Load at 30%, 50%, 80% and 100% and record voltage, current and temperature rise."]),
             ("Power-up and shutdown order", [
                 "Power up: confirm input voltage is within range, close the input breaker, let the supply self-check and enable the output; with remote enable (EN), apply the enable signal before loading. Shut down: remove the load first, then input, so no input overvoltage is generated by abrupt load removal."]),
             ("Factory acceptance checklist", [
                 "Appearance and marking: no cabinet distortion, nameplate, warning and terminal labels complete. Insulation and withstand: input-to-output, input-to-earth and output-to-earth at rated voltage for one minute with no breakdown and leakage within limits. Output accuracy: measured at no load, half load and full load, within +/-1%. Efficiency: measured at rated input and full load, not more than 2 points below the stated value. Ripple: measured with 20MHz bandwidth limit and a ground spring, peak-to-peak within the stated value.",
                 "Temperature rise: 30 minutes at full load, key components within limits. Protection: simulate output overvoltage, overcurrent, short circuit and over-temperature, confirm trip and auto-restart after recovery. Current sharing (parallel units): output current deviation between units within 5%."]),
             ("Common reasons for failing acceptance", [
                 "Undersized wires causing excessive drop at full load; insufficient terminal torque raising temperature; using a long ground lead for ripple measurement and reading noise as ripple; not subtracting cable loss in efficiency tests; leaving the current-sharing line unconnected so one unit runs at full load while another idles."]),
         ]),
    dict(slug="high-voltage-safety", cat="高压与安规", title="600V 以上高压 DC-DC 的绝缘、耐压与安规要点",
         en_title="Insulation, Withstand and Safety for DC-DC Converters Above 600V",
         desc="高压直流变换器的绝缘配合、爬电距离、串联均压与试验方法，是低价产品最容易省掉的部分。",
         en_desc="Insulation coordination, creepage, series voltage balancing and test methods are the first things low-cost high-voltage supplies cut.",
         body=[
             ("电压等级变了，设计逻辑就变了", [
                 "600V 以下，很多问题靠常规绝缘材料就能解决；到了 1000V、1500V 甚至 2000V，空气间隙、沿面爬电路径、材料耐电痕化和局部放电都成为决定因素。高压直流没有交流过零点，电弧更不容易熄灭，开断与保护都要按直流特性设计。"]),
             ("爬电距离与电气间隙", [
                 "爬电距离按工作电压、污染等级和绝缘材料组别查表确定，通常要求每千伏工作电压对应数毫米的沿面距离；电气间隙还要叠加雷电或操作过电压。粉尘与潮湿环境下需要增加污染等级，或使用灌封、涂覆工艺。",
                 "PCB 开槽、加隔离筋、选用 CTI 较高的基材，是常用的低成本手段。"]),
             ("器件串联与均压", [
                 "2000V 输出时，单个开关器件的耐压往往不够，需要两个或更多器件串联。串联的关键是静态均压（并联均压电阻）和动态均压（吸收电容、驱动同步）。均压设计不好，先达到耐压极限的那只器件会先失效，进而引发整机损坏。"]),
             ("试验与验收", [
                 "高压机型出厂应逐台做绝缘耐压试验并记录漏电流；有条件的增加局部放电测试。验收时要核对试验电压持续时间、判定电流阈值和试验设备的容量，不要把“打过耐压”当成一句口头承诺。"]),
             ("使用现场的安全要求", [
                 "高压输出端子必须加防护罩并标识“危险电压”；断电后输出电容仍可能带电，维护前应等待放电或加装放电电阻；机箱保护地必须可靠连接，接地电阻符合现场规范。"]),
         ],
         en_body=[
             ("Above 600V the design logic changes", [
                 "Below 600V, ordinary insulation materials solve most problems. At 1000V, 1500V and beyond, air clearance, surface creepage path, tracking resistance and partial discharge become decisive. DC has no AC zero crossing, so arcs are harder to extinguish and breaking and protection must be designed for DC behaviour."]),
             ("Creepage and clearance", [
                 "Creepage distance comes from tables indexed by working voltage, pollution degree and material group, typically several millimetres per kilovolt of working voltage; clearance must also add lightning or switching impulse. Dust and humidity raise the pollution degree, calling for potting or conformal coating.",
                 "PCB slots, barrier ribs and substrates with higher CTI are the usual low-cost measures."]),
             ("Series connection and voltage sharing", [
                 "At 2000V output a single switch rarely has enough voltage rating, so two or more are stacked in series. The key is static sharing through parallel resistors and dynamic sharing through snubber capacitors and synchronised gate drive. Poor sharing lets the first device to reach its limit fail and take the whole unit with it."]),
             ("Testing and acceptance", [
                 "High-voltage units should be dielectric tested one by one with leakage current recorded, and partial-discharge tested where available. At acceptance, check test voltage, duration, trip current threshold and test equipment capacity rather than accepting a verbal assurance."]),
             ("Safety requirements on site", [
                 "High-voltage output terminals need covers and a 'hazardous voltage' label. After power-off the output capacitors may still be charged, so wait for discharge or fit bleed resistors before service. Protective earth must be reliably bonded with site-compliant resistance."]),
         ]),
    dict(slug="ripple-measurement", cat="测试方法", title="纹波与噪声怎么测：示波器测量的五个坑",
         en_title="How to Measure Ripple and Noise: Five Traps with an Oscilloscope",
         desc="同样的电源，不同的测法能测出差三倍的纹波。改掉五个习惯，读数才可信。",
         en_desc="The same supply can show three times the ripple with a different probing method. Fix five habits and the reading becomes trustworthy.",
         body=[
             ("坑一：用长地线夹", [
                 "示波器探头自带的长地线形成一个环路天线，把空间开关噪声耦合进来，测出来的“纹波”很多时候是辐射噪声而不是电源输出。正确做法是拆掉地线夹，用接地弹簧直接跨接在输出电容两端测量。"]),
             ("坑二：不设带宽限制", [
                 "纹波和噪声是两个频段：纹波是开关频率及其谐波（几十 kHz 到几百 kHz），噪声是开关瞬间的高频尖峰（几 MHz 到几十 MHz）。测纹波时开 20MHz 带宽限制，测噪声时再看全带宽，两者分开记录。"]),
             ("坑三：测量点不在输出端", [
                 "探头接在负载端，测到的是电源纹波加线路压降与负载噪声。验收应在电源输出端子或输出电容引脚处测量，负载端另测一次作为系统噪声参考。"]),
             ("坑四：忽略探头衰减与档位", [
                 "测量前先用示波器的探头补偿做校准；垂直档位选在能看清波形的较小值（如 20mV/div），并开启 AC 耦合隔离直流分量，避免直流偏置把波形推出屏幕。"]),
             ("坑五：只看峰峰值不看示波器带宽", [
                 "一台带宽 20MHz 的示波器看不到 50MHz 的尖峰。测量高频噪声要用带宽不低于 100MHz 的示波器；同时记录示波器带宽、探头接法、负载电流和输入电压，数据才有比较意义。"]),
         ],
         en_body=[
             ("Trap 1: the long ground clip", [
                 "The long ground lead of a scope probe forms a loop antenna that picks up radiated switching noise, so the 'ripple' on screen is often radiation rather than the supply output. Remove the clip and use a ground spring directly across the output capacitor."]),
             ("Trap 2: no bandwidth limit", [
                 "Ripple and noise live in different bands: ripple is the switching frequency and its harmonics (tens to hundreds of kHz), noise is the high-frequency spike at each switching edge (several MHz to tens of MHz). Use the 20MHz limit for ripple and full bandwidth for noise, and record them separately."]),
             ("Trap 3: measuring away from the output", [
                 "At the load, the probe sees supply ripple plus cable drop and load noise. Acceptance measurements belong at the supply output terminals or output capacitor pins, with a second reading at the load as system reference."]),
             ("Trap 4: ignoring probe attenuation and scale", [
                 "Compensate the probe first, choose a sensitive vertical scale where the waveform is visible (for example 20mV/div) and use AC coupling to remove the DC component so the trace stays on screen."]),
             ("Trap 5: not recording scope bandwidth", [
                 "A 20MHz scope cannot see a 50MHz spike. Use at least 100MHz bandwidth for noise, and record scope bandwidth, probing method, load current and input voltage so readings are comparable."]),
         ]),
]

# ---------------- 常见问题 ----------------
FAQ = [
    ("DC/DC 电源和直流稳压电源有什么区别？", "DC/DC 变换器的输入是直流，输出也是直流，只完成电压变换与稳压；通常说的直流稳压电源若输入是交流，则内部包含 AC/DC 整流加 DC/DC 变换两级。选型时先确认供电来源是直流母线还是交流电网。", "dcdc"),
    ("升压器和降压器可以互相替代吗？", "不能。升压拓扑只能把电压抬高，降压拓扑只能把电压降低；输入可能高于也可能低于输出时，需要升降压（Buck-Boost）或隔离型拓扑。", "topology"),
    ("DC/DC 电源的效率一般是多少？", "非隔离低压差机型可达 95%～97%，隔离型常见 90%～94%，高压输入或高压输出的大功率机型在 92%～95% 之间。具体以实测曲线为准，并关注 40%～70% 负载段。", "spec"),
    ("隔离型与非隔离型怎么选？", "同一接地系统、无安规隔离要求可选非隔离；跨系统供电、有绝缘监测或后级为保护与通信设备时选隔离。", "topology"),
    ("输入电压波动范围应该怎么给？", "给出最低、最高和持续时间最长的工作电压，并按最高电压留 1.2 倍瞬态余量；电池供电的设备还要按满电与放空两端核算。", "select"),
    ("电源需要留多少功率余量？", "按现场最高温度降额后的功率计算，通常再留 20%～30%。电机、容性负载启动冲击要单独核算过流点。", "select"),
    ("大电流输出时线径怎么选？", "柜内铜线可按 4A/mm² 估算，并按敷设方式和温度修正；线路压降控制在额定电压的 1% 以内，端子与母排温升要实测。", "wire"),
    ("DC/DC 电源可以并联扩容吗？", "支持并机的机型可以并联，需连接均流线，各台电流偏差一般不大于 5%；不支持并机的机型不能直接并联。", "use"),
    ("电源温升多少算正常？", "满载稳定后机箱表面温升通常在 25～40K 之间，关键器件不超过降额曲线规定值。环境温度超过 45℃ 时应按降额曲线使用。", "thermal"),
    ("输出端需要加电容吗？", "长线供电或负载突变场合，输出端可加低 ESR 电解电容与高频陶瓷电容，容量按纹波电流与动态响应要求选取，过大容量可能触发启动过流。", "use"),
    ("高压输出机型有什么特别要求？", "输出端子需加防护罩，机箱可靠接地，断电后需等待电容放电；选型时确认爬电距离、耐压等级与是否做局部放电测试。", "safety"),
    ("能定制输入输出电压吗？", "可以。科嘉电气提供 DC24V～DC2000V 范围内的电压、功率、通讯接口与安装方式定制，提供需求参数即可出方案。", "custom"),
]

# ---------------- 案例 ----------------
CASES = [
    dict(img="case-1.jpg", title="1500V 光伏组串降压电源批量交付", tag="光伏", text="西北某光伏电站的组串前级采用 DC1500V 转 DC800V 隔离降压模块，配套 MPPT 后级使用。现场最低输入 900V，最高 1400V，按最高输入核算器件耐压余量并做高温降额，连续运行两年无故障。"),
    dict(img="case-2.jpg", title="储能 PCS 辅助电源改造：DC800V 转 DC48V", tag="储能", text="PCS 控制柜原来从 220V 交流取电，断电切换时存在切换时间。改为从直流母线 DC800V 直接取电，经隔离 DC/DC 输出 48V/2kW 供给控制与通信设备，切换时间降为零。"),
    dict(img="case-3.jpg", title="充电站点 DC800V 转 DC48V 辅助供电", tag="充电", text="充电站监控、计费与照明需要 48V 直流，早期方案用多台 AC/DC 适配器。改用 DC800V 转 DC48V 机架式电源后，单柜供电，效率提升，维护点减少。"),
    dict(img="case-4.jpg", title="轨道交通辅助变流：DC750V 转 DC110V", tag="轨交", text="地铁车辆辅助变流系统需要从 750V 母线取电，为控制与照明提供 110V 直流。电源按 0.6～1.2 倍宽输入设计，通过振动与湿热试验后装车运行。"),
    dict(img="case-5.jpg", title="变电站直流屏改造：DC220V 转 DC110V 与 DC48V", tag="电力", text="老站直流屏合闸母线为 220V，控制母线需 110V，通信设备需 48V。加装两组 DC/DC 变换器后，取消了原有的电阻降压方案，柜内温升明显下降。"),
    dict(img="case-6.jpg", title="通信机房 24V 与 48V 系统互转", tag="通信", text="专网机房原有 24V 供电，扩容设备为 48V。采用 DC24V 转 DC48V 升压电源，输入按电池组 21V～29V 核算，输出 48V/3kW，带均流并联。"),
    dict(img="case-7.jpg", title="AGV 车载 DC72V 转 DC24V/DC12V", tag="AGV", text="锂电叉车改 AGV 后需要 24V 给工控机与传感器、12V 给相机供电。选用宽压输入隔离模块，按电池最低 54V 核算输入电流，运行一年无异常。"),
    dict(img="case-8.jpg", title="电镀线直流母线取电：DC600V 转 DC24V 大电流", tag="电镀", text="电镀车间整流柜输出 600V 直流母线，槽边需要 24V/2000A 低压大电流。采用多台 DC/DC 模块并机均流，母排压降与端子温升实测合格。"),
]

# ---------------- 关于我们 ----------------
ABOUT_ZH = [
    "山东科嘉电气有限公司位于济南市章丘区世纪大道1617号，是一家专注工业电源与电能变换设备研发、生产与销售的企业。公司产品覆盖 DC/DC 直流变换电源、变频电源、岸电电源与工业试验电源等，服务光伏、储能、电力、轨道交通、通信、电动汽车与电镀电解等行业。",
    "在 DC/DC 方向，科嘉电气建立了从 DC24V 到 DC2000V 的电压谱系，可提供升压与降压两类变换方案，功率覆盖 100W 至 50kW，支持宽范围输入、恒压/恒流/恒功率控制以及隔离或非隔离拓扑。产品在出厂前逐台进行绝缘耐压、输出精度、效率、纹波与保护动作测试，并可按工况定制通讯接口、安装方式与防护等级。",
    "公司拥有完整的生产与测试条件：柜体加工与装配、功率模块测试台、老化与温升试验区，以及整机耐压与 EMC 预测试设备。我们更愿意把选型阶段做扎实——先核对输入范围、电流方向与散热条件，再谈价格，这样交付到现场的设备才经得起长时间满载运行。",
]
ABOUT_EN = [
    "Shandong Kejia Electric Co., Ltd. is located at No.1617 Shiji Avenue, Zhangqiu District, Jinan, and focuses on the development, production and sales of industrial power supplies and power conversion equipment. The product range covers DC-DC converters, frequency converters, shore power supplies and industrial test power supplies, serving photovoltaic, energy storage, power, rail transit, telecom, electric vehicle and electroplating industries.",
    "In DC-DC, Kejia Electric has built a voltage range from DC24V to DC2000V with both boost and step-down solutions, power from 100W to 50kW, wide input ranges, constant-voltage/constant-current/constant-power control and isolated or non-isolated topologies. Every unit is tested for dielectric withstand, output accuracy, efficiency, ripple and protection before shipment, and communication interfaces, mounting and protection ratings can be customised.",
    "The company has complete production and test facilities: cabinet fabrication and assembly, power module test benches, burn-in and temperature-rise areas, plus dielectric and EMC pre-test equipment. We prefer to do the selection work thoroughly - confirming input range, current direction and cooling conditions before discussing price - so that equipment delivered to site survives long full-load operation.",
]

IDX = [
    "本站为山东科嘉电气有限公司 DC/DC 直流变换电源产品与技术资料库，覆盖 DC24V～DC2000V 共 29 个电压等级、812 个升压/降压组合。",
    "所有页面均为静态生成，提供中英文双语版本；英文站位于 /en/ 目录。",
    "页面中的结构数据：Organization / WebSite（全站）、BreadcrumbList（全站）、Product（产品页）、TechArticle（技术文章）、FAQPage（问答页）。",
]