# -*- coding: utf-8 -*-
"""kjpwr.com DC/DC 直流变换电源站内容数据（中文/英文）"""

COMPANY = dict(
    name="山东科嘉电气有限公司", name_en="Shandong Kejia Electric Co., Ltd.",
    brand="科嘉电气", brand_en="KEJIA ELECTRIC",
    domain="dcdc.kjpwr.com", base="https://dcdc.kjpwr.com",
    phone="15820090586", phone_en="+86 158 2009 0586", email="15820090586@163.com",
    wechat="15820090586", whatsapp="+8615820090586",
    addr="济南市章丘区世纪大道1617号", addr_en="No.1617 Shiji Avenue, Zhangqiu District, Jinan, Shandong, China",
    addr_short="济南市章丘区",
    tagline="工业 DC/DC 直流变换电源制造商",
    tagline_en="Industrial DC-DC Converter Manufacturer",
)

VOLTAGES = [24, 28, 48, 60, 72, 96, 100, 110, 200, 220, 240, 270, 300, 350, 375, 380, 400, 450, 480, 500,
            540, 600, 700, 750, 800, 1000, 1200, 1500, 2000]

COMMON = {24, 28, 48, 60, 72, 96, 110, 220, 300, 400, 600, 800, 1000}

# 每个电压等级的行业语境（zh, en）
VMETA = {
    24: ("车载电子、工业控制柜、AGV 与通信设备的常用低压", "vehicle electronics, control cabinets, AGVs and telecom equipment"),
    28: ("航空地面电源、特种车辆与军工电子母线", "aircraft ground power, special vehicles and military electronics"),
    48: ("通信电源、数据中心、AGV 与储能低压母线", "telecom power, data centers, AGVs and low-voltage energy storage buses"),
    60: ("工业安全电压上限附近的控制与通信电源", "control and telecom supplies near the industrial safety-voltage limit"),
    72: ("电动车辆、叉车与离网光伏电池组", "electric vehicles, forklifts and off-grid PV battery packs"),
    96: ("通信机房、储能电池簇与工业控制母线", "telecom rooms, storage battery clusters and industrial control buses"),
    100: ("工业控制、船舶与实验室直流母线", "industrial control, marine and laboratory DC buses"),
    110: ("电力直流屏、变电站控制母线的标准电压", "power DC panels and substation control buses"),
    200: ("储能系统、电动车辆与工业直流母线", "energy storage systems, electric vehicles and industrial DC buses"),
    220: ("电力直流屏操作电源、变电站合闸母线", "substation DC operating supplies and closing buses"),
    240: ("工业直流母线、船舶与储能系统", "industrial DC buses, marine and storage systems"),
    270: ("航空、特种车辆与军工直流母线", "aviation, special vehicles and military DC buses"),
    300: ("光伏直流侧、储能与工业母线", "PV DC side, energy storage and industrial buses"),
    350: ("光伏组串、工业母线与轨道交通", "PV strings, industrial buses and rail transit"),
    375: ("航空与特种装备直流母线", "aviation and special equipment DC buses"),
    380: ("工业母线、轨道交通与船舶", "industrial buses, rail transit and marine systems"),
    400: ("光伏、储能、充电设施与工业直流母线", "PV, energy storage, EV charging and industrial DC buses"),
    450: ("光伏、储能与船舶电力", "PV, energy storage and marine power"),
    480: ("工业母线、数据中心与充电设施", "industrial buses, data centers and charging facilities"),
    500: ("光伏、储能与工业直流母线", "PV, energy storage and industrial DC buses"),
    540: ("船舶、轨道交通与工业母线", "marine, rail transit and industrial buses"),
    600: ("光伏、储能与工业直流母线", "PV, energy storage and industrial DC buses"),
    700: ("光伏组串与储能簇级母线", "PV strings and storage cluster buses"),
    750: ("船舶、轨道交通与工业直流母线", "marine, rail transit and industrial DC buses"),
    800: ("800V 新能源汽车、光伏与储能", "800V electric vehicles, PV and energy storage"),
    1000: ("光伏、储能与充电设施高压母线", "high-voltage buses in PV, storage and EV charging"),
    1200: ("光伏、储能与轨道交通", "PV, energy storage and rail transit"),
    1500: ("1500V 光伏系统与大型储能", "1500V PV systems and large-scale storage"),
    2000: ("高压直流输电试验、特种电源与科研装置", "HVDC test benches, special power supplies and research equipment"),
}

POWER_TIERS = [("100W", 100), ("300W", 300), ("500W", 500), ("1kW", 1000), ("2kW", 2000), ("3kW", 3000),
               ("5kW", 5000), ("10kW", 10000), ("20kW", 20000), ("30kW", 30000), ("50kW", 50000)]


def tiers_for(v):
    if v <= 24:
        return ["100W", "300W", "500W", "1kW"]
    if v <= 48:
        return ["100W", "300W", "500W", "1kW"]
    if v <= 110:
        return ["300W", "500W", "1kW", "2kW"]
    if v <= 300:
        return ["1kW", "2kW", "3kW", "5kW"]
    if v <= 600:
        return ["2kW", "5kW", "10kW", "20kW"]
    if v <= 1200:
        return ["5kW", "10kW", "20kW", "30kW"]
    return ["10kW", "20kW", "30kW", "50kW"]


def watts(label):
    return float(label.replace("kW", "")) * 1000 if "kW" in label else float(label.replace("W", ""))


def scenario(v):
    if v <= 60:
        return "通信基站、AGV 与机器人、车载电子、工业控制柜"
    if v <= 110:
        return "电力直流屏、变电站操作电源、通信机房、轨道交通辅助电源"
    if v <= 300:
        return "电力操作电源、储能 BMS、伺服驱动、电动车辆、电解电镀"
    if v <= 600:
        return "光伏直流侧、储能 PCS、充电桩功率模块、工业变频母线"
    if v <= 800:
        return "光伏组串逆变、储能簇级、电动汽车快充、电解与电镀电源"
    if v <= 1200:
        return "1500V 光伏前级、轨道交通牵引、船舶电力、高压试验"
    return "高压直流试验、脉冲功率、静电除尘、科研电源装置"


def scenario_en(v):
    if v <= 60:
        return "telecom base stations, AGVs and robots, vehicle electronics, industrial control cabinets"
    if v <= 110:
        return "power DC panels, substation operating supplies, telecom rooms, rail auxiliary supplies"
    if v <= 300:
        return "power operating supplies, storage BMS, servo drives, electric vehicles, electroplating"
    if v <= 600:
        return "PV DC side, storage PCS, EV charger power modules, industrial converter buses"
    if v <= 800:
        return "PV string inverters, storage cluster level, EV fast charging, electrolysis and plating"
    if v <= 1200:
        return "1500V PV front end, rail traction, marine power, high-voltage test"
    return "HVDC test, pulsed power, electrostatic precipitators, research power supplies"


# ---------------- 行业应用 ----------------
APPS = [
    dict(slug="photovoltaic", name="光伏直流变换", en="Photovoltaic DC-DC", img="case-1.jpg",
         summary="组串电压 300V～1500V 的宽范围输入前级、MPPT 后级降压与逆变器辅助电源。",
         en_summary="Wide-input front ends for 300V-1500V string voltages, MPPT post-stage step-down and inverter auxiliary supplies.",
         body=[
             "光伏阵列的直流侧电压会随光照强度、组件温度和串联片数在很大范围内漂移：一台 1500V 组串在清晨可能只有 900V，正午满载接近 1400V。前级 DC/DC 要做的不是把某个固定电压变一下，而是在这段宽范围里持续追踪最大功率点，并把能量稳定送给后级母线或储能电池。",
             "科嘉的 300V～1500V 系列产品覆盖组串前级、MPPT 后级降压、跟踪支架与汇流箱辅助电源三类位置。常见链路是 DC1200V 转 DC400V（前级到中间母线）与 DC400V 转 DC48V（母线取电给通信与监控设备）。设计时要首先核对最低输入电压下的占空比与输入电流，再核算最高输入电压时功率器件的耐压余量。",
             "光伏现场昼夜温差大、机箱内外温差也大，效率每提高 1 个百分点，100kW 系统每小时就少损失约 1kWh。因此选型时不要只看标称效率，要看 30%～80% 负载区间的效率曲线是否平坦。",
         ],
         en_body=[
             "The DC voltage on a PV array drifts widely with irradiance, cell temperature and the number of modules in series: a 1500V string may sit at 900V at dawn and approach 1400V at noon. A front-end DC-DC converter is therefore not simply changing one fixed voltage; it tracks the maximum power point across that range and feeds a stable bus or battery.",
             "Kejia's 300V-1500V range covers string front ends, MPPT post-stage step-down, tracker and combiner-box auxiliary supplies. Typical links are DC1200V to DC400V (string to intermediate bus) and DC400V to DC48V (bus to communication and monitoring loads). Check duty cycle and input current at the lowest input first, then the voltage margin of power devices at the highest input.",
             "Because day-night and cabinet temperature swings are large on site, every 1% of efficiency saves about 1kWh per hour on a 100kW system. Look at the efficiency curve between 30% and 80% load rather than the headline number.",
         ],
         pairs=[(1500, 800), (1200, 400), (1000, 400), (800, 400), (400, 48), (600, 400)]),
    dict(slug="energy-storage", name="储能系统 DC-DC", en="Energy Storage DC-DC", img="case-2.jpg",
         summary="储能簇级、PCS 辅助电源与电池簇间电压匹配的升压/降压变换。",
         en_summary="Boost and step-down conversion for storage cluster level, PCS auxiliary supplies and battery cluster matching.",
         body=[
             "储能系统里电压等级多：电池簇 600V～1000V，直流母线 400V～800V，PCS 控制与 BMS 辅助电源则是 24V/48V。DC/DC 变换器承担三类工作：簇级电压抬升、簇间均衡、以及从高压母线取电给控制柜供电。",
             "簇级变换要在电池 SOC 变化导致的宽输入范围内保持输出稳定，充电时是降压、放电时是升压，因此双向拓扑（Boost/Buck 双向）比单向更常用。若只做辅助电源，则更看重输入耐压、EMC 与长期免维护。",
             "常见电压组合：DC600V 转 DC48V、DC800V 转 DC400V、DC1000V 转 DC400V、DC48V 升 DC400V。选型时给输入留足 1.3 倍电压余量，并确认系统要求的是恒压、恒流还是恒功率控制。",
         ],
         en_body=[
             "Storage systems use several voltage levels: battery clusters at 600V-1000V, DC buses at 400V-800V, and 24V/48V auxiliary rails for PCS control and BMS. The DC-DC converter does three jobs: cluster voltage boosting, inter-cluster balancing, and deriving control power from the high-voltage bus.",
             "A cluster-level converter must hold its output steady while the battery SOC moves the input across a wide range; it steps down while charging and boosts while discharging, so a bidirectional topology is usually preferred. Auxiliary supplies put more weight on input withstand, EMC and maintenance-free life.",
             "Typical links: DC600V to DC48V, DC800V to DC400V, DC1000V to DC400V and DC48V boost to DC400V. Leave 1.3x voltage margin on the input and confirm whether the system needs constant-voltage, constant-current or constant-power control.",
         ],
         pairs=[(800, 400), (1000, 400), (600, 48), (48, 400), (600, 400), (1000, 800)]),
    dict(slug="ev-charging", name="电动汽车与充电设施", en="EV & Charging", img="case-3.jpg",
         summary="800V/400V 平台车载变换、充电模块与站点辅助电源的 DC/DC 方案。",
         en_summary="DC-DC solutions for 800V/400V vehicle platforms, charger modules and site auxiliary supplies.",
         body=[
             "800V 高压平台车型增多后，充电桩与车载电源都要同时面对 400V 与 800V 两套体系。充电模块内部通常先把三相电整流到 700V～800V 直流母线，再用 DC/DC 变换到 200V～1000V 的宽范围输出以适配不同车型。",
             "车载 DC/DC 负责把动力电池电压降到 12V/24V 给低压电器供电，输入随电量在 300V～800V 间变化，输出需要长时间稳定且纹波低。充电站里的监控、计费与枪线控制则常通过 DC800V 转 DC48V 或 DC24V 取电。",
             "这一领域对效率、散热和安规同时敏感：效率决定充电模块温升和寿命，散热决定机箱体积，安规决定隔离耐压与爬电距离。选型时应要求厂家给出满载效率、40℃环温下的降额曲线以及隔离耐压测试报告。",
         ],
         en_body=[
             "As 800V vehicle platforms grow, chargers and on-board supplies must serve both 400V and 800V systems. Charger modules usually rectify three-phase AC onto a 700V-800V DC bus and then use a DC-DC stage to deliver 200V-1000V for different vehicles.",
             "On-board DC-DC converters step the traction battery down to 12V/24V for low-voltage loads; the input moves between 300V and 800V with state of charge while the output must stay stable and low in ripple. Monitors, billing units and gun controllers on a charging site often draw power through DC800V to DC48V or DC24V converters.",
             "Efficiency, thermal design and safety rules matter at once here: efficiency sets module temperature rise and life, cooling sets enclosure size, and safety rules set isolation withstand and creepage. Ask for full-load efficiency, derating curves at 40C ambient and an isolation test report.",
         ],
         pairs=[(800, 400), (800, 24), (400, 24), (800, 48), (400, 110), (1000, 400)]),
    dict(slug="rail-transit", name="轨道交通与船舶", en="Rail Transit & Marine", img="case-4.jpg",
         summary="牵引与辅助变流系统的 110V/220V/540V/750V 控制与负载电源。",
         en_summary="110V/220V/540V/750V control and load supplies for traction and auxiliary converter systems.",
         body=[
             "轨道交通车辆的直流母线常见 750V（地铁第三轨/接触网）与 1500V（干线），辅助变流系统再从母线取电，变换成 110V 控制电源、220V 空调与照明电源，以及 24V/48V 的传感器与通信电源。船舶电力系统则多见 540V/750V 直流或 400V/440V 交流。",
             "车载与船用环境对振动、湿热、盐雾和电磁兼容都有额外要求，电源必须通过相应的振动与湿热试验，接插件与紧固件要防松。宽输入范围（如 0.6～1.2 倍额定）是硬指标，因为受电弓离线、负载突变都会造成母线跌落或过冲。",
             "科嘉 DC750V 转 DC110V、DC750V 转 DC220V、DC540V 转 DC110V、DC1500V 转 DC400V 等组合常用于此。选型时应确认输入瞬间过压耐受、输出短路保护方式以及是否要求冗余并机。",
         ],
         en_body=[
             "Rail vehicles commonly run on 750V (metro third rail or catenary) and 1500V (mainline) DC buses. Auxiliary converters tap that bus to produce 110V control power, 220V air-conditioning and lighting rails, and 24V/48V for sensors and communications. Marine systems often use 540V/750V DC or 400V/440V AC.",
             "On-board and marine environments add vibration, damp heat, salt mist and EMC requirements. Supplies must pass the relevant vibration and damp-heat tests, with locking connectors and fasteners. A wide input range (for example 0.6-1.2 times nominal) is essential because pantograph gaps and load steps cause dips and overshoots.",
             "Typical Kejia links are DC750V to DC110V, DC750V to DC220V, DC540V to DC110V and DC1500V to DC400V. Confirm transient overvoltage withstand, short-circuit protection mode and whether redundant parallel operation is required.",
         ],
         pairs=[(750, 110), (750, 220), (540, 110), (1500, 400), (750, 24), (540, 24)]),
    dict(slug="dc-screen", name="电力直流屏与变电站", en="Power DC Panels & Substations", img="case-5.jpg",
         summary="110V/220V 直流屏操作电源、合闸母线与控制母线的互转与降压。",
         en_summary="Conversion and step-down between 110V/220V DC panel operating supplies, closing buses and control buses.",
         body=[
             "变电站直流系统以 110V 或 220V 蓄电池组为后备，正常时由充电装置浮充，事故时电池放电维持保护、测控与断路器操作。当现场需要 48V/24V 通信电源、或需要把 220V 合闸母线降到 110V 控制母线时，就用到 DC/DC 变换器。",
             "这一场景最看重三点：一是输入范围要覆盖充电机的均充电压（220V 系统可到 250V 以上）；二是输出不能把电网侧的干扰传到保护装置，隔离和滤波必须到位；三是效率与温升，直流屏柜内空间小、散热条件差。",
             "常见组合：DC220V 转 DC110V、DC220V 转 DC48V、DC110V 转 DC48V、DC220V 转 DC24V。若直流系统有绝缘监测装置，需要考虑 DC/DC 接地方式与监测兼容，避免误发接地告警。",
         ],
         en_body=[
             "Substation DC systems use 110V or 220V battery banks as backup, float-charged in normal operation and discharging on faults to keep protection, metering and breaker operation alive. When a site needs 48V/24V telecom power, or needs to drop a 220V closing bus to a 110V control bus, a DC-DC converter is used.",
             "Three things matter most: the input range must cover the charger equalising voltage (over 250V on a 220V system); the output must not pass grid-side noise into protection relays, so isolation and filtering must be solid; and efficiency and temperature rise matter because panel space and cooling are limited.",
             "Typical links: DC220V to DC110V, DC220V to DC48V, DC110V to DC48V and DC220V to DC24V. Where an insulation monitoring device is installed, check the DC-DC grounding scheme so it does not trigger false earth faults.",
         ],
         pairs=[(220, 110), (220, 48), (110, 48), (220, 24), (110, 24), (220, 96)]),
    dict(slug="telecom", name="通信与数据中心", en="Telecom & Data Centers", img="case-6.jpg",
         summary="48V/24V 通信电源系统互转、机房高压直流改造与设备供电。",
         en_summary="48V/24V telecom power conversion, HVDC room retrofits and equipment supplies.",
         body=[
             "通信局站以 -48V 直流系统为主，旧站点和部分专网还在用 24V，设备搬迁或扩容时就需要 48V 与 24V 互转；新建大型数据中心则尝试 240V/336V 高压直流供电，以减少配电损耗。",
             "通信负载对电源的要求集中在：输出纹波低、动态响应快（负载阶跃时电压跌落小）、并联均流可靠、支持远端监控。设备通常 24 小时不间断运行，MTBF 与可维护性比单机效率更重要。",
             "常用组合：DC48V 转 DC24V、DC24V 升 DC48V、DC240V 转 DC48V、DC48V 转 DC12V。48V 转 24V 的电流会翻倍，线径与端子温升要在设计阶段核算清楚。",
         ],
         en_body=[
             "Telecom sites mainly run -48V DC, while legacy sites and private networks still use 24V, so 48V-to-24V conversion is needed during migration and expansion. New large data centers are trying 240V/336V HVDC distribution to cut losses.",
             "Telecom loads demand low ripple, fast transient response, reliable current sharing and remote monitoring. Equipment runs 24 hours a day, so MTBF and serviceability matter more than single-unit efficiency.",
             "Common links: DC48V to DC24V, DC24V boost to DC48V, DC240V to DC48V and DC48V to DC12V. Converting 48V to 24V doubles the current, so wire gauge and terminal temperature rise must be checked at design time.",
         ],
         pairs=[(48, 24), (24, 48), (240, 48), (96, 48), (240, 110), (110, 48)]),
    dict(slug="agv-robotics", name="AGV 与移动机器人", en="AGV & Robotics", img="case-7.jpg",
         summary="24V/48V/72V 锂电池组到 12V/24V/48V 的宽压输入车载变换电源。",
         en_summary="Wide-input on-board converters from 24V/48V/72V lithium packs to 12V/24V/48V loads.",
         body=[
             "AGV 与移动机器人多用 24V、48V 或 72V 锂电池组，行走电机、举升机构、激光雷达、工业相机与工控机各自需要不同电压。电池从满电到欠压工作，电压变化可达 30%，DC/DC 必须在整个区间保持稳定输出。",
             "机器人内部空间紧凑、散热条件差，电源要小体积、高效率、低噪声，还要能承受电机启停带来的电流冲击和反灌。电磁兼容方面，电机驱动器的开关噪声容易串入传感器电源，隔离型变换器通常更稳妥。",
             "常见组合：DC48V 转 DC24V、DC48V 转 DC12V、DC72V 转 DC24V、DC24V 转 DC48V（大功率驱动母线）、DC72V 转 DC12V。选型时要按最低电池电压核算输入电流，避免欠压时输入侧过流保护误动作。",
         ],
         en_body=[
             "AGVs and mobile robots usually carry 24V, 48V or 72V lithium packs, while drive motors, lifts, lidars, cameras and industrial PCs need different rails. Pack voltage swings by up to 30% from full charge to cut-off, and the DC-DC must hold its output across that whole range.",
             "Space is tight and cooling is poor inside a robot, so supplies need small size, high efficiency and low noise, and must survive current surges and back-feed from motor starts and stops. Since motor-drive switching noise easily couples into sensor rails, isolated converters are usually the safer choice.",
             "Common links: DC48V to DC24V, DC48V to DC12V, DC72V to DC24V, DC24V boost to DC48V and DC72V to DC12V. Calculate input current at the lowest battery voltage so that input overcurrent protection does not trip during undervoltage.",
         ],
         pairs=[(48, 24), (48, 96), (72, 24), (24, 48), (60, 24), (96, 24)]),
    dict(slug="electroplating", name="电解电镀与工业电源", en="Electroplating & Industrial", img="case-8.jpg",
         summary="低压大电流的电解、电镀、阳极氧化与表面处理直流电源变换。",
         en_summary="Low-voltage high-current DC conversion for electrolysis, plating, anodising and surface finishing.",
         body=[
             "电解与电镀槽的工艺电压通常只有 6V～24V，电流却从几百安到上万安；有些工艺还需要 48V～110V 的中等电压。为槽体供电的直流电源往往由整流柜输出 600V 或 400V 直流母线，再经 DC/DC 大电流降压到槽边电压。",
             "这类应用对稳流精度、纹波和长时间满载能力要求高：镀层厚度的均匀性直接受电流波动影响。设备要能在潮湿、酸碱气氛中长期工作，柜体防腐、风道防尘和端子温升都要专门处理。",
             "常见组合：DC600V 转 DC24V、DC400V 转 DC24V、DC600V 转 DC48V、DC480V 转 DC24V。大电流输出时要核算母排截面积与压降，必要时多台并机均流。",
         ],
         en_body=[
             "Electrolysis and plating baths typically run at 6V-24V but draw hundreds to tens of thousands of amperes; some processes need intermediate 48V-110V rails. The rectifier cabinet often outputs a 600V or 400V DC bus, which a high-current DC-DC stage steps down to bath voltage.",
             "These applications demand tight current regulation, low ripple and long full-load operation, because coating thickness uniformity is directly affected by current fluctuation. Equipment must survive humid, acid or alkaline air, so cabinet corrosion protection, dust-proof ducts and terminal temperature rise all need specific attention.",
             "Common links: DC600V to DC24V, DC400V to DC24V, DC600V to DC48V and DC480V to DC24V. For high-current outputs, check busbar cross-section and voltage drop, and parallel several units for current sharing where needed.",
         ],
         pairs=[(600, 24), (400, 24), (600, 48), (480, 24), (400, 48), (300, 24)]),
]

# ---------------- 技术文章（中文） ----------------

from dcdc_extra import TECH, FAQ, CASES, ABOUT_ZH, ABOUT_EN, IDX  # noqa
