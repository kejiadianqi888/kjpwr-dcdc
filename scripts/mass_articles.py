# -*- coding: utf-8 -*-
"""批量技术文章生成与发布（1 万篇级）。

设计要点（对齐 GitHub SEO Skill 的写法与承接口径）：
* 每篇文章 = 1 个主技术切面（决定标题、直接回答、FAQ）+ 3 个支撑切面 + 1 个应用落地段；
* 正文里的电流、线径、损耗、降额、纹波、寿命等数值按电压组合与功率档实时计算，
  同一组合不同切面、同一组合不同应用的数字与叙述都不同，避免模板化重复；
* 每页带 TechArticle + FAQPage 结构化数据、面包屑、真实内链（产品页 / 电压矩阵 /
  选型工具 / 同组合的相邻文章）；
* 技术资料列表分页（120 篇/页），避免单页放一万张卡片。
"""
import hashlib
import json
import math
import re
from pathlib import Path

from site_core import BASE, PAGES, OUT, D, V, esc, banner_block, layout, reg, slug_of, name_zh
from build_seo_content import article_zh
from mass_banks import MODULES, APPS  # noqa

_ROOT = Path(__file__).resolve().parent.parent
TOTAL = 10000
PER_PAGE = 120
M_BY_KEY = {m["key"]: m for m in MODULES}
FUND = ["selection", "current", "wire", "thermal", "eff", "ripple", "topo", "iso", "emc", "protect",
        "startup", "parallel", "wiring", "commission", "fault", "derate", "standard", "life", "cost"]
SCENARIO = {"substation": ["battery"], "telecom": ["telecom"], "storage": ["storage", "battery"],
            "pv": ["mppt"], "agv": ["agv"], "ev": ["ev"], "rail": ["rail"], "marine": ["marine"],
            "plating": ["plating"], "laser": ["laser"], "heater": ["heat"], "datacenter": ["battery"]}
APPS_BY_KEY = {a[0]: a for a in APPS}

# 每个切面的直接回答（40～60 字，供摘要型片段抽取）
ANSWERS = {
    "selection": [
        "{app}用 DC{vin}V 转 DC{vout}V 电源，先写清输入 {vin_min}V～{vin_max}V、输出 {vout}V/{iout}A、{pout} 功率档，按 {eff}% 效率算输入电流 {iin}A，再留 20%～30% 余量选型。",
        "选 DC{vin}V 转 DC{vout}V 电源的要点是：输入三个电压值、输出持续与峰值电流、{dir}比 {ratio} 对应的拓扑、以及现场温度降额，四项齐了再谈型号。",
    ],
    "current": [
        "{vin}V 转 {vout}V、{pout} 输出时，输出电流约 {iout}A，按 {eff}% 效率折算输入电流约 {iin}A；{dir}时电流大的一侧才是线径与端子的选型依据。",
        "计算公式是 输入电流 = 输出功率 ÷ 效率 ÷ 输入电压。{pout} 档、{eff}% 效率下输入约 {iin}A，最低输入 {vin_min}V 时还要再高约 {delta_a}A 的一档。",
    ],
    "wire": [
        "{iout}A 输出按每平方毫米 4A 估算需要 {wire_out}mm²，成束敷设按 0.8 降容；输入 {iin}A 对应 {wire_in}mm²，熔断器取 {fuse_in}A 与 {fuse_out}A。",
        "DC{vin}V 转 DC{vout}V 的配线按电流大的一侧定：输入 {wire_in}mm²、输出 {wire_out}mm²，压接后按 0.5 倍额定电流测温升再验收。",
    ],
    "thermal": [
        "{pout} 是 25℃ 的数，效率 {eff}% 意味着满载损耗 {loss_w}W；机柜 55℃ 时按每摄氏度降 1%～2%，可用功率约 {derated_w}W。",
        "DC{vin}V 转 DC{vout}V、{pout} 档，满载损耗 {loss_w}W，散热没做好时温升会把可用功率压到 {derated_w}W 以下，先算损耗再选风扇。",
    ],
    "eff": [
        "{pout} 档按 {eff}% 效率算，满载损耗 {loss_w}W，按每天 12 小时、每年 300 天运行，多耗约 {kwh_year}kWh，电费约 {cost_year} 元。",
        "效率要按目标负载率比较：{eff}% 是常用值，掉到 {eff_low}% 时输入电流会从 {iin}A 涨到 {iin_low}A，线径与熔断器要按后者复核。",
    ],
    "ripple": [
        "{vout}V 输出按 1% 纹波计约 {ripple_mv}mV，测量要去掉探头地线帽、限带 20MHz；最差点出现在 {vin_min}V 满载，靠输出电容、电感与回路面积压下来。",
        "DC{vout}V 输出的纹波目标取 {ripple_mv}mV，先加 LC 或 π 型滤波，再看电容的 ESR 与纹波电流额定值，提频是最后一步。",
    ],
    "topo": [
        "{vin}V 转 {vout}V 的{dir}比约 {ratio}，单级非隔离 {dir_short} 可用但占空比余量要够；输入在 {vin_min}V～{vin_max}V 波动时评估两级方案。",
        "拓扑按{dir}比选：{ratio} 倍时单级可用，超过 8 倍或输入宽范围就要考虑两级或隔离全桥，最坏工况是 {vin_min}V 满载高温。",
    ],
    "iso": [
        "输入 {vin}V 与输出 {vout}V 两端是否共地、有无绝缘监测、有无跨区采样，是判断要不要隔离的三个问题；隔离耐压常取 1.5kVAC 或 3kVAC/1min。",
        "DC{vin}V 转 DC{vout}V 若跨接地系统或人体可触及，必须选隔离型，耐压按绝缘配合取 {isolation_dist}mm 爬电距离以上。",
    ],
    "emc": [
        "EMC 超标的排查顺序是：先缩功率回路面积，再加共模电感与 Y 电容，最后才加屏蔽；传导看 150kHz～30MHz，辐射看 30MHz 以上。",
        "DC{vin}V 转 DC{vout}V 的共模电流来自开关沿 dv/dt，输入长线就是天线，输入端一级共模电感通常比输出滤波更有效。",
    ],
    "protect": [
        "过流点取 1.2～1.5 倍即 {ocp_a}A，过压取 {ovp_v}V，输入欠压按 {vin_min}V 的 90% 设置，过温要在散热最坏点之上并自恢复。",
        "DC{vout}V 输出的保护阈值按负载耐压与正常波动之间取：OVP {ovp_v}V、OCP {ocp_a}A，验收时把锁死与自恢复写清楚。",
    ],
    "startup": [
        "输出电容上电等效短路，浪涌可达额定 5～10 倍；软启动时间要大于 C×V/I 的爬升时间，否则会一直卡在限流状态。",
        "带 {iout}A 输出的 DC{vout}V 电源接大电容负载，先算爬升时间再设软启动，超过 2000μF 建议预充或分段上电。",
    ],
    "parallel": [
        "两台 {pout} 并机靠均流母线才能分得匀，下垂法精度约 ±10%，主动均流可到 ±3%～5%，输出还要加 ORing 做故障隔离。",
        "并机扩容先解决均流再谈冗余：总输出 {iout_total}A 的过流点重设，单机退出后剩余容量要能顶住全部负载。",
    ],
    "wiring": [
        "屏蔽层单端接地、信号地与功率地单点连接、端子按厂家力矩压实，这三条做到，{iout}A 输出端子的温升通常会降下来。",
        "DC{vin}V 转 DC{vout}V 的接线顺序：先接保护地，再接输入，最后接输出；共地系统只留一个接地点。",
    ],
    "commission": [
        "上电验收按空载→30%→60%→100% 逐级加载，每级记录输入电压、输出电压、输出电流，满载 30 分钟温升不超过 40K。",
        "{vin}V 转 {vout}V 的验收必须覆盖边界点 {vin_min}V 与 {vin_max}V，保护功能实做一次，不能只看标称点正常。",
    ],
    "fault": [
        "输出掉压先测输入是否低于 {vin_min}V、线径是否够 {wire_in}mm²；空载正常带载掉压查线径与限流点，空载就不对查采样与基准。",
        "DC{vin}V 转 DC{vout}V 现场的“时好时坏”，八成套在端子松动、风扇堵塞或环境温度上，按输入→空载→带载→温度的顺序查。",
    ],
    "derate": [
        "海拔每升 1000m 对流散热降 5%～8%，2000m 时 {pout} 档按 {altitude_w}W 使用；盐雾环境靠三防漆与端子镀层。",
        "IP65 机箱密封好但只能靠壳体传导，{loss_w}W 损耗需要足够散热面积，粉尘环境别靠百叶窗加风扇。",
    ],
    "standard": [
        "爬电距离按工作电压、污染等级 2、材料组 IIIa 查表，{vin}V 侧通常 3～6mm，隔离侧按 {isolation_dist}mm 以上留。",
        "认证前备齐原理图、布局、BOM、关键件证书与变压器规格书，测试覆盖耐压、绝缘电阻、温升、异常与 EMC。",
    ],
    "life": [
        "寿命瓶颈在电解电容和风扇：105℃/5000 小时的电容在 65℃ 下约 {cap_life} 小时，纹波涨到 {ripple_mv}mV 的两倍就该换。",
        "DC{vin}V 转 DC{vout}V 电源的巡检看四项：输出纹波、风扇转速、端子温升、机柜进出风温差，比只看报警更早发现问题。",
    ],
    "battery": [
        "给 {vout}V 电池组充电要恒流限压：恒流 0.1～0.2C，到 {vout}V 附近转恒压，浮充按单体 2.25～2.27V 折算。",
        "DC{vin}V 转 DC{vout}V 做充电电源，输出要加防反灌，充电电流按电池容量算而不是按 {iout}A 额定值算。",
    ],
    "mppt": [
        "光伏组串输入要按最低温开路电压算上限，{vin}V 标称的组串冬天可能超过 {vin_max}V；夜间反灌与防雷要一起做。",
        "DC{vin}V 转 DC{vout}V 接在组串与逆变器之间，输入侧加防雷、输出侧加防反灌，共模滤波要核漏电流。",
    ],
    "storage": [
        "储能辅助电源从母线取电，要在 {vin_min}V～{vin_max}V 全范围稳定输出 {vout}V，并做双路切换或并机冗余。",
        "PCS 辅助回路失电等于整机失控，{pout} 档做冗余成本不高，输入端还要能扛住电池簇接入的浪涌。",
    ],
    "telecom": [
        "通信 -48V 系统正极接地，接 {vin}V 输入前必须确认极性；{vout}V 输出要落在设备 -40V～-57V 的输入范围内。",
        "基站供电通常 N+1 冗余、均流 ±5% 以内，直流侧加浪涌保护器，接地排单点接地。",
    ],
    "rail": [
        "机车辅助电源输入取自牵引中间直流环节，{vin}V 标称要按 {vin_min}V～{vin_max}V 宽压设计，含再生制动抬升。",
        "轨道场景按 EN 61373 振动、-40～+70℃、EN 50121 EMC 设计，辅助供电通常双机并联，单机短时过载 1.5 倍。",
    ],
    "marine": [
        "船上 IT 接地系统对非隔离方案敏感，DC{vin}V 转 DC{vout}V 建议隔离；金属件镀层、PCB 三防、端子防松三件事都要做。",
        "机舱 55℃、通风差，{pout} 档要按降额后的 {derated_w}W 使用，风扇选耐盐雾型号。",
    ],
    "plating": [
        "电镀要低压大电流，{vout}V/{iout}A 的场合母排与端子接触电阻就是主要损耗，纹波控制在 5%（{ripple_mv}mV）以内。",
        "镀层一致性靠恒流精度，±1% 起步，精密镀 ±0.5%，采样用四线制把母排压降排除。",
    ],
    "laser": [
        "脉冲负载按平均功率选电源，脉冲能量交给输出电容；{vout}V 输出每焦耳脉冲能量约需 {cap_pulse}μF。",
        "激光电源的动态恢复时间目标 200～500μs，脉冲电流会反灌输入，需要 LC 或去耦电容。",
    ],
    "heat": [
        "电阻丝冷态电流是稳态的 8～10 倍，{vout}V 加热负载要按冷态电流校核过流点，或用软启动与分段投入。",
        "加热调功优先过零触发，相位切割的谐波对 {vout}V 输出电容压力大；加热丝断路要靠电流检测发现。",
    ],
    "agv": [
        "AGV 电池 {vin_min}V～{vin_max}V 全范围要稳定输出 {vout}V，伺服回灌要靠制动电阻或双向变换消化。",
        "电池仓 50℃ 环境按 {derated_w}W 使用 {pout} 档，连接器带锁扣、端子防松、PCB 三防，振动按车载等级考核。",
    ],
    "ev": [
        "800V 平台器件耐压按 {vin_max}V 以上选，高低压之间隔离耐压 2.5kV 以上，非隔离方案在车上基本不能用。",
        "充电桩辅助电源输入 200～1000V，用宽压或两级方案；车规温度 -40～+85℃，靠壳体传导散热。",
    ],
    "cost": [
        "{vin}V 转 {vout}V、{pout} 档的成本大头是磁件、开关管与驱动、输出电容，{dir}比 {ratio} 决定磁件体积。",
        "降本先看能否收窄输入范围，范围每放宽一档成本涨 5%～10%；电容寿命、端子用料、散热风道不能省。",
    ],
}

# 通用 FAQ 池（问题与答案都带实时计算值）
FAQ_POOL = [
    ("DC{vin}V 转 DC{vout}V 电源的效率一般多少？",
     "这一档按 {eff}% 估算，满载损耗约 {loss_w}W。效率随输入电压和负载率变化，{vin_min}V 输入时会略低，比较时要固定输入、负载率和温度三个条件。"),
    ("DC{vin}V 转 DC{vout}V 的输入电流和输出电流差多少？",
     "输出 {iout}A、输入约 {iin}A，相差 {delta_a}A。{dir}时电流大的一侧是线径和端子的瓶颈，熔断器按最坏输入电流的 1.5 倍取。"),
    ("{pout} 的电源能带多大负载？",
     "按持续负载算可以带 {pout}，但要按环境温度降额；55℃ 机柜里大约只能长期带 {derated_w}W，启动冲击大的负载还要再留余量。"),
    ("DC{vin}V 转 DC{vout}V 用多粗的线？",
     "输入侧 {wire_in}mm²、输出侧 {wire_out}mm² 是起步值，成束敷设按 0.8 降容，长线还要算压降，压接后测端子温升确认。"),
    ("输出纹波要求 {ripple_mv}mV 能做到吗？",
     "可以，但要看测法：去掉探头地线帽、20MHz 限带、在输出端子处测。电路上先加 LC 或 π 型滤波，再看电容 ESR 与纹波电流额定值。"),
    ("{app}现场最容易出什么问题？",
     "常见是输入电压掉到 {vin_min}V 以下、端子没压实、散热风道被线束挡住。{app} 的负载启动冲击也比试验台大，过流点要按实际负载核。"),
    ("要不要选隔离型？",
     "看三个问题：两端是否共地、有没有绝缘监测、有没有跨区采样线。有一个是“是”就选隔离型，耐压常取 1.5kVAC 或 3kVAC/1min。"),
    ("电源寿命大概多久？",
     "瓶颈在电容和风扇。105℃/5000 小时的电容在 65℃ 环境下约 {cap_life} 小时，风扇含油轴承 2～3 万小时，滚珠 5～7 万小时。"),
    ("{dir}比 {ratio} 会不会太大？",
     "{ratio} 倍还在单级非隔离可做范围内，但占空比余量要够；输入在 {vin_min}V～{vin_max}V 波动时建议评估两级方案。"),
    ("并机能不能直接并联？",
     "不能直接并。要有均流措施，下垂法精度约 ±10%，主动均流母线可到 ±3%～5%，输出还要加 ORing 二极管做故障隔离。"),
    ("上电就跳保护是什么原因？",
     "先看负载电容：上电瞬间等效短路，浪涌可达额定 5～10 倍。软启动时间要大于 C×V/I 的爬升时间，超过 2000μF 建议预充。"),
    ("验收要测哪些点？",
     "空载、30%、60%、100% 四级加载，加测 {vin_min}V 与 {vin_max}V 两个边界点，满载 30 分钟温升不超过 40K，保护功能实做一次。"),
]

KEYWORD_TAILS = [
    "DC{vin}V转DC{vout}V", "DC{vin}V转DC{vout}V电源", "DC{vin}V转DC{vout}V{pout}",
    "{vin}V转{vout}V{dir}电源", "{vin}V转{vout}V电源模块", "DC{vin}V转DC{vout}V选型",
    "DC{vin}V转DC{vout}V接线", "DC{vout}V{app}供电", "DC{vin}V转DC{vout}V纹波",
    "DC{vin}V转DC{vout}V效率", "DC{vin}V转DC{vout}V散热", "DC{vin}V转DC{vout}V厂家",
]


def _h(*parts):
    return int(hashlib.md5("|".join(str(p) for p in parts).encode()).hexdigest()[:8], 16)


def _pick(seq, seed):
    return seq[seed % len(seq)]


FUSES = [2, 4, 6, 10, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315,
         400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3000, 4000]
WIRE = [0.75, 1.0, 1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240, 300, 400]
TIERS = [100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 7500, 10000, 15000, 20000, 30000, 50000]


def _wire(i):
    need = max(0.5, i / 4.0)
    for s in WIRE:
        if s >= need:
            return s
    return 400


def _fuse(i):
    target = i * 1.5
    for s in FUSES:
        if s >= target:
            return s
    return 4000


def numbers(vin, vout, pout):
    up = vout > vin
    ratio = (vout / vin) if up else (vin / vout)
    if ratio <= 2:
        eff = 94.0
    elif ratio <= 4:
        eff = 92.0
    elif ratio <= 8:
        eff = 90.0
    elif ratio <= 15:
        eff = 88.0
    else:
        eff = 86.5
    if pout >= 10000:
        eff -= 1.0
    elif pout <= 300:
        eff -= 1.5
    eff = round(eff, 1)
    pin = pout / (eff / 100)
    iin = pin / vin
    iout = pout / vout
    loss = pout - pout * eff / 100
    kwh = loss * 12 * 300 / 1000
    cap_life = int(5000 * 2 ** ((105 - 65) / 10))
    d = dict(
        vin=vin, vout=vout,
        dir="升压" if up else "降压",
        dir_short="Boost" if up else "Buck",
        ratio=f"{ratio:.1f}",
        ratio_range="1～4 倍" if ratio <= 4 else ("4～8 倍" if ratio <= 8 else "8 倍以上"),
        pout=f"{pout // 1000}kW" if pout >= 1000 else f"{pout}W",
        pout_w=pout,
        pin_w=round(pin),
        eff=f"{eff:.1f}",
        eff_low=f"{eff - 3:.1f}",
        iin=f"{iin:.1f}",
        iin_low=f"{pin / (eff - 3) * 100 / vin:.1f}",
        iout=f"{iout:.1f}",
        iout_total=f"{iout * 2:.0f}",
        delta_a=f"{abs(iin - iout):.1f}",
        loss_w=round(loss),
        kwh_year=f"{kwh:.0f}",
        cost_year=f"{kwh * 0.7:.0f}",
        wire_in=f"{_wire(iin)}",
        wire_out=f"{_wire(iout)}",
        fuse_in=str(_fuse(iin)),
        fuse_out=str(_fuse(iout)),
        vin_min=round(vin * 0.85),
        vin_max=round(vin * 1.15),
        ripple_mv=int(round(vout * 0.01 * 1000)),
        ocp_a=f"{iout * 1.35:.0f}",
        ovp_v=f"{vout * 1.1:.0f}",
        derated_w=round(pout * 0.8),
        altitude_w=round(pout * 0.93),
        cap_life=cap_life,
        cap_pulse=f"{20500000 // max(1, vout * vout)}",
        isolation_dist="4" if vin <= 120 else ("6" if vin <= 300 else "8"),
        cable_len="10",
        temp="55",
        isolation="隔离" if ratio > 8 else "按系统定",
        topo=("同步 Buck" if not up and ratio <= 10 else ("Boost" if up and ratio <= 4 else "隔离全桥 / LLC")),
    )
    return d


def tables(kind, c):
    head_rows = {
        "currents": (["项目", "数值", "说明"], [
            ["输入电压", f"{c['vin']}V（{c['vin_min']}～{c['vin_max']}V）", "母线波动按 ±15% 估"],
            ["输出电压 / 电流", f"{c['vout']}V / {c['iout']}A", f"功率档 {c['pout']}"],
            ["输入电流", f"{c['iin']}A", f"效率 {c['eff']}% 折算"],
            ["满载损耗", f"{c['loss_w']}W", "按损耗布散热"],
            ["最坏输入电流", f"{c['vin_min']}V 下更高", "熔断器按此值 1.5 倍"],
        ]),
        "wire": (["回路", "电流", "线径", "熔断器"], [
            ["输入侧", f"{c['iin']}A", f"{c['wire_in']}mm²", f"{c['fuse_in']}A"],
            ["输出侧", f"{c['iout']}A", f"{c['wire_out']}mm²", f"{c['fuse_out']}A"],
            ["成束敷设", "—", "按 0.8 降容", "—"],
            ["短时峰值", f"{float(c['iout']) * 1.5:.0f}A", "按峰值复核", "—"],
        ]),
        "thermal": (["环境温度", "降额系数", f"{c['pout']} 可用功率"], [
            ["25℃", "1.00", f"{c['pout_w']}W"],
            ["45℃", "1.00", f"{c['pout_w']}W"],
            ["55℃", "0.80", f"{c['derated_w']}W"],
            ["65℃", "0.60", f"{round(c['pout_w'] * 0.6)}W"],
            ["密闭机柜", "0.60～0.70", f"{round(c['pout_w'] * 0.65)}W"],
        ]),
        "losses": (["负载率", "效率", "损耗", "年耗电（12h×300d）"], [
            ["40%", f"{float(c['eff']) - 2:.1f}%", f"{round(c['loss_w'] * 0.3)}W", f"{round(float(c['kwh_year']) * 0.3)}kWh"],
            ["60%", f"{float(c['eff']) - 1:.1f}%", f"{round(c['loss_w'] * 0.5)}W", f"{round(float(c['kwh_year']) * 0.5)}kWh"],
            ["80%", f"{c['eff']}%", f"{round(c['loss_w'] * 0.8)}W", f"{round(float(c['kwh_year']) * 0.8)}kWh"],
            ["100%", f"{float(c['eff']) - 0.5:.1f}%", f"{c['loss_w']}W", f"{c['kwh_year']}kWh"],
        ]),
        "ripple": (["项目", "取值", "做法"], [
            ["纹波目标", f"≤{c['ripple_mv']}mV", "输出的 1%"],
            ["测量带宽", "20MHz", "限带测真实纹波"],
            ["最差点", f"{c['vin_min']}V 满载", "占空比最大"],
            ["输出电容", "按 ESR 与纹波电流选", "固态 + 电解并联"],
            ["二级滤波", "LC 或 π 型", "先滤波再提频"],
        ]),
        "ratio": (["项目", "数值", "判断"], [
            ["输入 / 输出", f"{c['vin']}V / {c['vout']}V", c["dir"]],
            ["变换比", f"{c['ratio']}", "单级可做范围 1～8 倍"],
            ["推荐拓扑", c["topo"], "按最坏工况复核"],
            ["开关频率", "40～100kHz", "效率与体积折中"],
            ["两级方案", "输入宽范围时评估", "多一级损耗与成本"],
        ]),
        "isolation": (["项目", "取值", "依据"], [
            ["是否隔离", c["isolation"], "共地 / 绝缘监测 / 跨区采样"],
            ["耐压", "1.5kVAC 或 3kVAC/1min", "按绝缘配合"],
            ["爬电距离", f"≥{c['isolation_dist']}mm", "污染等级 2、材料组 IIIa"],
            ["漏电流", "按 Y 电容容量核算", "医疗与船用更严"],
            ["效率代价", "低 2～4 个百分点", "隔离型的固有成本"],
        ]),
        "emc": (["频段", "主要来源", "对策"], [
            ["150kHz～1MHz", "差模，输入电流脉动", "X 电容 + 差模电感"],
            ["1～30MHz", "共模，dv/dt 与散热器", "共模电感 + Y 电容"],
            ["30MHz 以上", "辐射，长线与回路面积", "缩面积、双绞、磁环"],
            ["输出侧", f"{c['vout']}V 长线", "双绞或加磁环"],
            ["机柜", "多点接地环路", "单点接地 + 高频电容"],
        ]),
        "protection": (["保护项", "阈值", "动作"], [
            ["过流", f"{c['ocp_a']}A", "限流或打嗝，按负载定"],
            ["过压", f"{c['ovp_v']}V", "锁死或自恢复"],
            ["欠压", f"{c['vin_min']}V 的 90%", "告警并降载"],
            ["过温", "散热最坏点之上", "自恢复"],
            ["短路", "按峰值 3 倍", "打嗝，10s 重试"],
        ]),
        "startup": (["负载电容", "爬升时间（{0}A 限流）".format(c["iout"]), "建议"], [
            ["1000μF", f"{round(1000 * c['vout'] / 1e6 / float(c['iout']) * 1000)}ms", "软启动即可"],
            ["4700μF", f"{round(4700 * c['vout'] / 1e6 / float(c['iout']) * 1000)}ms", "软启动加长"],
            ["10000μF", f"{round(10000 * c['vout'] / 1e6 / float(c['iout']) * 1000)}ms", "建议预充"],
            ["冷态灯丝 / 电机", "—", "按 5～10 倍浪涌校核"],
        ]),
        "parallel": (["方式", "均流精度", "适用"], [
            ["下垂法", "±10%", "负载稳定、成本敏感"],
            ["主动均流母线", "±3%～5%", "负载变化快"],
            ["N+1 冗余", "±5%", "通信与数据中心"],
            ["ORing 二极管", "压降 0.4～0.7V", "故障隔离"],
            ["总电流", f"{c['iout_total']}A", "过流点重设"],
        ]),
        "wiring": (["部位", "做法", "常见错误"], [
            ["屏蔽层", "单端接地", "两端接地形成地环路"],
            ["信号地", "单点接功率地", "就近乱接"],
            ["端子", "按厂家力矩", "力矩不足发热"],
            ["接地母线", "一个接地点", "多点接地电位差"],
            ["端子温升", "满载 30min ≤30K", "不测温直接验收"],
        ]),
        "commission": (["步骤", "操作", "判据"], [
            ["空载", f"{c['vin_min']}V 升到 {c['vin']}V", f"输出 {c['vout']}V 稳定"],
            ["30% 负载", "加假负载", "掉压 ≤1%"],
            ["100% 负载", f"{c['iout']}A", "温升 ≤40K"],
            ["边界点", f"{c['vin_min']}V / {c['vin_max']}V", "无保护误动"],
            ["保护", "短路 / 过压 / 过温", "动作正确可恢复"],
        ]),
        "fault": (["现象", "先查", "再查"], [
            ["输出掉压", f"输入是否低于 {c['vin_min']}V", "线径与端子"],
            ["带载跳保护", "限流点与负载峰值", "输出电容与软启动"],
            ["空载异常", "反馈采样与基准", "软启动电路"],
            ["啸叫", "环路补偿", "磁件与气隙"],
            ["时好时坏", "端子松动", "风扇与温度"],
        ]),
        "derate": (["条件", "降额", "可用功率"], [
            ["海拔 1000m", "1.00", f"{c['pout_w']}W"],
            ["海拔 2000m", "0.93", f"{c['altitude_w']}W"],
            ["盐雾环境", "结构防护", "三防漆 + 镀层"],
            ["IP65 机箱", "靠壳体传导", "按损耗算面积"],
            ["粉尘", "正压或加大面积", "不开百叶窗加风扇"],
        ]),
        "standard": (["项目", "要求", "备注"], [
            ["爬电距离", f"≥{c['isolation_dist']}mm", "隔离侧"],
            ["电气间隙", "按工作电压查表", "结构尺寸"],
            ["耐压", "1.5kVAC 或 3kVAC/1min", "按绝缘配合"],
            ["温升", "关键件不超限", "满载 30min"],
            ["EMC", "EN 61800 / UL 508C 一类", "按目标市场"],
        ]),
        "life": (["部件", "寿命", "判据"], [
            ["电解电容", f"{c['cap_life']}h（65℃）", f"纹波涨到 {c['ripple_mv']}mV 两倍"],
            ["风扇（含油）", "2～3 万小时", "转速下降或异响"],
            ["风扇（滚珠）", "5～7 万小时", "同上"],
            ["端子", "按温升判断", "满载温升 >30K"],
            ["巡检周期", "季度", "纹波 / 转速 / 温升 / 温差"],
        ]),
        "battery": (["项目", "取值", "说明"], [
            ["恒流", "0.1～0.2C", "按电池容量算"],
            ["转恒压点", f"{c['vout']}V 附近", "按单体电压折算"],
            ["浮充", "单体 2.25～2.27V", "温度补偿"],
            ["防反灌", "二极管或理想二极管", "停机倒灌"],
            ["均充", "每季度一次", "长期浮充场景"],
        ]),
        "pv": (["项目", "取值", "说明"], [
            ["输入上限", f"{c['vin_max']}V 以上", "最低温开路电压"],
            ["防雷", "直流侧 SPD", "户外必备"],
            ["反灌", "输出加二极管", "夜间组件不发电"],
            ["母线", "600～800V 常见", "器件耐压 1000V 以上"],
            ["共模", "组串对地电容大", "核漏电流"],
        ]),
        "storage": (["项目", "取值", "说明"], [
            ["输入范围", f"{c['vin_min']}～{c['vin_max']}V", "随 SOC 变化"],
            ["冗余", "双路切换或并机", "失电等于失控"],
            ["浪涌", "电池簇接入", "前级加限流"],
            ["纹波", f"≤{c['ripple_mv']}mV", "通讯模块敏感"],
            ["保持时间", "按 BMS 需求", "记录保存"],
        ]),
        "telecom": (["项目", "取值", "说明"], [
            ["系统电压", "-48V，正极接地", "上电前确认极性"],
            ["设备输入", "-40～-57V", f"核对 {c['vout']}V"],
            ["冗余", "N+1", "均流 ±5%"],
            ["防雷", "直流 SPD", "机房必备"],
            ["接地", "单点接地", "接地排"],
        ]),
        "rail": (["项目", "要求", "标准"], [
            ["输入", f"{c['vin_min']}～{c['vin_max']}V", "含再生制动"],
            ["振动", "1 类或 2 类", "EN 61373"],
            ["温度", "-40～+70℃", "宽温设计"],
            ["EMC", "EN 50121", "车载"],
            ["过载", "1.5 倍短时", "双机并联"],
        ]),
        "marine": (["项目", "要求", "说明"], [
            ["接地", "IT 系统", "非隔离会拉低绝缘"],
            ["盐雾", "镀层 + 三防漆", "端子防松"],
            ["温度", "机舱 55℃", f"按 {c['derated_w']}W 使用"],
            ["振动", "船级社要求", "紧固件防松"],
            ["岸电", "电压核对", "必要时中间变换"],
        ]),
        "plating": (["项目", "取值", "说明"], [
            ["输出", f"{c['vout']}V / {c['iout']}A", "低压大电流"],
            ["纹波", f"≤{c['ripple_mv']}mV", "镀层光亮"],
            ["恒流精度", "±1%（精密 ±0.5%）", "四线制采样"],
            ["母排", "按电流选截面", "接触电阻是损耗"],
            ["防腐", "三防 + 正压通风", "酸雾环境"],
        ]),
        "pulse": (["项目", "取值", "说明"], [
            ["平均功率", f"{c['pout']}", "按平均选电源"],
            ["储能电容", f"约 {c['cap_pulse']}μF/J", "允许 5% 跌落"],
            ["动态恢复", "200～500μs", "环路带宽"],
            ["输入去耦", "LC 或电容", "脉冲反灌"],
            ["峰值电流", "按负载波形", "单独校核"],
        ]),
        "heater": (["项目", "取值", "说明"], [
            ["冷态电流", "稳态的 8～10 倍", "按此校核过流点"],
            ["调功", "过零触发优先", "相位切割谐波大"],
            ["软启动", "分段或预充", "避免冷启动过流"],
            ["断路检测", "电流模拟量", "单组故障定位"],
            ["分区供电", "多组独立", "不影响生产"],
        ]),
        "agv": (["项目", "取值", "说明"], [
            ["电池范围", f"{c['vin_min']}～{c['vin_max']}V", "随 SOC 变化"],
            ["环境温度", "电池仓 50℃", f"按 {c['derated_w']}W 使用"],
            ["回灌", "制动电阻或双向", "伺服减速"],
            ["连接器", "带锁扣", "振动环境"],
            ["防护", "三防 + 防松", "车载等级"],
        ]),
        "ev": (["项目", "取值", "说明"], [
            ["高压平台", "400V / 800V", f"耐压按 {c['vin_max']}V 以上"],
            ["隔离耐压", "2.5kV 以上", "高低压之间"],
            ["辅助电源输入", "200～1000V", "宽压或两级"],
            ["温度", "-40～+85℃", "105℃ 电容"],
            ["散热", "壳体传导", "尽量不用风扇"],
        ]),
        "cost": (["项目", "占比", "降本空间"], [
            ["磁件", "30%～40%", "平台化复用模具"],
            ["开关管与驱动", "20%～30%", "按最坏工况选型"],
            ["输出电容", "10%～15%", "不降寿命等级"],
            ["结构与散热", "10%～15%", "不省风道"],
            ["认证与测试", "5%～10%", "一次做对省返工"],
        ]),
    }
    head, rows = head_rows.get(kind, (["项目", "取值"], [["—", "—"]]))
    return {"head": head, "rows": rows}


_CJK = re.compile(r"([\u4e00-\u9fff（）%、，。：；！？·—])\s+([\u4e00-\u9fff（）%、，。：；！？·—])")


def _clean(t):
    return _CJK.sub(r"\1\2", t)


def _fill(tpl, c):
    try:
        return _clean(tpl.format(**c))
    except KeyError:
        return _clean(tpl)


def build_specs(total=TOTAL):
    pairs = [(a, b) for a in V for b in V if a != b]
    specs = []
    j = 0
    while len(specs) < total:
        for p_idx, (vin, vout) in enumerate(pairs):
            if len(specs) >= total:
                break
            a_idx = (p_idx * 5 + j * 3) % len(APPS)
            app = APPS[a_idx]
            pool = FUND + SCENARIO.get(app[0], [])
            mod = M_BY_KEY[pool[(p_idx * 7 + j * 11) % len(pool)]]
            pout = TIERS[(p_idx * 3 + j * 5) % len(TIERS)]
            # 按输出电流上限（≤1000A）与电压等级修正功率档，避免物理上不合理的组合
            while pout / vout > 1000 or pout / (vin * 0.9) > 1200:
                pout //= 2
            if vout >= 1000 or vin >= 1000:
                pout = min(pout, 20000)
            slug = f"dc{vin}v-to-dc{vout}v-{mod['key']}-{app[0]}"
            seed = _h(slug)
            if seed % 3 == 0:
                date = f"2026-11-{(seed % 28) + 1:02d}"
            elif seed % 3 == 1:
                date = f"2026-12-{(seed % 28) + 1:02d}"
            else:
                date = f"2026-12-{(seed % 20) + 1:02d}"
            specs.append(dict(slug=slug, vin=vin, vout=vout, pout=pout, module=mod["key"],
                              app=app[0], app_name=app[1], app_desc=app[2], seed=seed,
                              date=date, p_idx=p_idx, j=j))
        j += 1
    return specs[:total]


def build_article(spec, all_slugs):
    mod = M_BY_KEY[spec["module"]]
    c = numbers(spec["vin"], spec["vout"], spec["pout"])
    c["app"] = spec["app_name"]
    c["app_desc"] = spec["app_desc"]
    seed = spec["seed"]

    # 标题
    tpl = _pick(mod["titles"], seed)
    title = _fill(tpl, c)
    if "{app}" not in tpl:
        title = f"{title}（{c['app']}）"
    if seed % 7 == 0:
        title = f"{title}附计算表"

    desc = _fill("{app}用的 DC{vin}V 转 DC{vout}V {dir}电源：按 {pout} 档给出输入 {iin}A、输出 {iout}A、"
                 "线径、散热降额与验收判据，附计算表与常见误区。", c)

    answer = _fill(_pick(ANSWERS[spec["module"]], seed), c)

    sections = []
    # 主切面
    sections.append({
        "h": _fill(_pick(mod["heads"], seed), c),
        "p": [_fill(x, c) for x in _pick(mod["paras"], seed)],
        "list": [_fill(x, c) for x in _pick(mod["lists"], seed)],
        "table": tables(mod["table"], c),
    })
    # 三个支撑切面（无表格，控制页面体积）
    others = [M_BY_KEY[k] for k in FUND if k != spec["module"]]
    import random as _random
    rng = _random.Random(seed)
    picked = rng.sample(others, min(4, len(others)))
    for i, m in enumerate(picked):
        sections.append({
            "h": _fill(_pick(m["heads"], seed + i), c),
            "p": [_fill(x, c) for x in _pick(m["paras"], seed + i)],
            "list": [_fill(x, c) for x in _pick(m["lists"], seed + i)][:3],
        })
    # 应用落地段
    app_variants = [
        [f"{c['app_desc']}这类现场，DC{c['vin']}V 转 DC{c['vout']}V 的电源通常装在机柜或设备内部，"
         f"先把{c['vin_min']}V～{c['vin_max']}V 的输入范围和 {c['iout']}A 的持续电流写进技术协议，"
         f"再按 {c['derated_w']}W 的降额后功率核对散热，最后才谈外形与安装方式。",
         f"{c['app']}的验收建议按三步走：厂内按 30%/60%/100% 加载记录数据，现场复核输入电压与端子温升，"
         f"运行一个月后回看纹波有没有从 {c['ripple_mv']}mV 明显变大。三步都留数据，后续扩容才有依据。"],
        [f"把 DC{c['vin']}V 转 DC{c['vout']}V 这套方案放到{c['app']}里，最容易忽略的是输入侧的波动："
         f"母线掉到 {c['vin_min']}V 时输入电流会比标称高出一成以上，{c['wire_in']}mm² 的线径是下限不是上限。",
         f"{c['app']}的柜内温度往往比室温高 10～15℃，{c['pout']} 的电源在这个温度下只有 {c['derated_w']}W 的长期能力。"
         f"做方案时把这个数直接写进负载表，比现场再补风机省事。"],
        [f"{c['app']}的负载不是恒定值：启动、切换、故障重合闸都会带来冲击。DC{c['vin']}V 转 DC{c['vout']}V 的过流点按 "
         f"{c['ocp_a']}A 设，软启动时间要和负载电容匹配，别让电源在启动阶段一直卡在限流。",
         f"备件和维护角度，{c['app']}建议按 {c['cap_life']} 小时的电容寿命倒排巡检：纹波、端子温升、风扇转速三项每季度记一次，"
         f"数据有趋势比看单次数值更有用。"],
    ]
    sections.append({
        "h": f"在{c['app']}里的落地顺序",
        "p": app_variants[seed % 3],
        "list": [f"输入范围 {c['vin_min']}V～{c['vin_max']}V，按最坏值选器件",
                 f"持续 {c['iout']}A，峰值按{c['app']}负载启动倍数校核",
                 f"散热按 {c['derated_w']}W 可用功率设计风道",
                 f"验收记录纹波 {c['ripple_mv']}mV 的初始值"],
    })

    # FAQ：4 条，按 seed 轮转
    faq = []
    for n in range(4):
        q, a = FAQ_POOL[(seed + n * 5) % len(FAQ_POOL)]
        faq.append((_fill(q, c), _fill(a, c)))

    # 关键词
    keys = [f"DC{spec['vin']}V转DC{spec['vout']}V"] + [_fill(_pick(KEYWORD_TAILS, seed + n * 3), c) for n in range(5)]
    keys = list(dict.fromkeys(keys))

    # 相关内链
    idx = all_slugs.get(spec["slug"])
    related = [
        (name_zh(spec["vin"], spec["vout"]), f"/products/{slug_of(spec['vin'], spec['vout'])}/"),
        ("电压矩阵", "/voltage-matrix/"),
        ("在线选型工具", "/selector/"),
    ]
    if idx is not None:
        for off in (1, -1, 7):
            j = idx + off
            if 0 <= j < len(all_slugs_order):
                s2 = all_slugs_order[j]
                related.append((f"{s2['app_name']}：DC{s2['vin']}V转DC{s2['vout']}V {M_BY_KEY[s2['module']]['name']}",
                                f"/tech/{s2['slug']}/"))

    return dict(slug=spec["slug"], cat=f"{mod['name']}·{spec['app_name']}", date=spec["date"],
                title=title, desc=desc, primary=keys[0], keywords=keys, answer=answer,
                sections=sections, faq=faq, related=related[:7])


all_slugs_order = []
MASS_COUNT = 0
MASS_PAGES = 1


def _paged_cards(items, page, per_page=PER_PAGE):
    start = (page - 1) * per_page
    chunk = items[start:start + per_page]
    cards = "".join(
        f'<a class="card" href="/tech/{a["slug"]}/"><span class="tag">{esc(a["cat"])}</span>'
        f'<h3>{esc(a["title"])}</h3><p>{esc(a["desc"][:90])}</p></a>' for a in chunk)
    return cards


def rebuild_tech_index(mass_items, total_pages):
    # 去掉旧的技术资料首页登记，重建为分页列表
    PAGES[:] = [x for x in PAGES if x["loc"] != BASE + "/tech/"]
    for page in range(1, total_pages + 1):
        path = "/tech/" if page == 1 else f"/tech/p/{page}/"
        cards = _paged_cards(mass_items, page)
        nav = []
        if page > 1:
            prev = "/tech/" if page == 2 else f"/tech/p/{page - 1}/"
            nav.append(f'<a href="{prev}">上一页</a>')
        nav.append(f'<span>第 {page} / {total_pages} 页</span>')
        if page < total_pages:
            nav.append(f'<a href="/tech/p/{page + 1}/">下一页</a>')
        body = banner_block(path, "DC/DC 技术资料",
                            "按电压组合、应用场景与工程切面整理的直流变换技术文章，含计算表、验收判据与常见误区。",
                            [("首页", "/"), ("技术资料", None)], "banner-news.jpg")
        body += (f'<section><div class="wrap"><p class="note">共 {len(mass_items)} 篇，按每页 {PER_PAGE} 篇分页。'
                 f'<a href="/voltage-matrix/">按电压组合查产品</a> · <a href="/selector/">在线选型</a></p>'
                 f'<div class="pills">{"".join(nav)}</div><div class="grid3">{cards}</div></div></section>')
        layout("zh", path, f"DC/DC技术资料_{page}_直流变换器选型与工程资料_科嘉电气",
               "DC/DC 直流变换电源技术资料：按电压组合与应用场景整理的选型、电流核算、线径、散热降额、验收与故障排查文章。",
               body)
        reg("zh", path, f"技术资料 第{page}页", "hub", "0.8" if page == 1 else "0.5")


def run_mass_zh(total=TOTAL):
    global all_slugs_order
    from auto_articles import AUTO_ZH
    specs = build_specs(total)
    all_slugs_order = specs
    slug_index = {s["slug"]: i for i, s in enumerate(specs)}
    from dcdc_seo_zh import ZH_ARTICLES
    items = [dict(slug=a["slug"], title=a["title"], desc=a["desc"], cat=a["cat"]) for a in list(D.TECH) + list(ZH_ARTICLES) + list(AUTO_ZH)]
    for spec in specs:
        a = build_article(spec, slug_index)
        article_zh(a, False)
        items.append(dict(slug=a["slug"], title=a["title"], desc=a["desc"], cat=a["cat"]))
    total_pages = math.ceil(len(items) / PER_PAGE)
    rebuild_tech_index(items, total_pages)
    # llms 索引
    from site_core import write
    write("llms-tech.txt", "# DC/DC 技术资料文章索引\n\n" + "\n".join(
        f"- [{a['title']}]({BASE}/tech/{a['slug']}/)" for a in items) + "\n")
    global MASS_COUNT, MASS_PAGES
    MASS_COUNT, MASS_PAGES = len(items), total_pages
    return len(items)


def export_keywords(path):
    specs = build_specs(TOTAL)
    import csv
    rows = []
    for s in specs:
        c = numbers(s["vin"], s["vout"], s["pout"])
        c["app"] = s["app_name"]
        mod = M_BY_KEY[s["module"]]
        primary = [
            f"DC{s['vin']}V转DC{s['vout']}V",
            f"DC{s['vin']}V转DC{s['vout']}V电源",
            f"{s['vin']}V转{s['vout']}V电源模块",
            f"DC{s['vin']}V转DC{s['vout']}V{mod['name']}",
        ]
        for kw in primary + [_fill(_pick(KEYWORD_TAILS, s["seed"] + n * 3), c) for n in range(4)]:
            rows.append({"关键词": kw, "语言": "中文", "关键词分类": "程序化长尾词",
                         "主题/产品线": f"{s['vin']}V转{s['vout']}V·{s['app_name']}",
                         "关键词类型": f"{mod['name']}长尾", "搜索意图": "技术选型/方案查找",
                         "来源": "自动扩词（电压组合×工程切面×应用场景）",
                         "触发种子词": f"DC{s['vin']}V转DC{s['vout']}V",
                         "建议承接页": f"/tech/{s['slug']}/", "相关度": "高", "状态": "已发布"})
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def post_llms():
    """在 llms.txt 生成之后补上全量文章索引入口。"""
    f = OUT / "llms.txt"
    if not f.exists() or not MASS_COUNT:
        return
    text = f.read_text(encoding="utf-8")
    if "llms-tech.txt" in text:
        return
    text += (f"\n## 全量技术文章（{MASS_COUNT} 篇）\n"
             f"- 文章索引：{BASE}/llms-tech.txt\n"
             f"- 技术资料分页：{BASE}/tech/ （每页 {PER_PAGE} 篇，共 {MASS_PAGES} 页）\n")
    f.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    import sys
    n = export_keywords(str(_ROOT / "data" / "mass_keywords.csv"))
    print("keywords:", n)
