# -*- coding: utf-8 -*-
"""kjpwr.com DC/DC 站点生成器：公共配置、模板与部件"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "content"))
import dcdc as D  # noqa


OUT = ROOT / "dist"
C = D.COMPANY

BASE = C["base"]

BRAND = C["brand"]

BRAND_EN = C["brand_en"]

TODAY = date.today().isoformat()

INDEXNOW_KEY = "kjpwrindexnow20261228a1b2c3d4e5f6"
V = D.VOLTAGES

PAGES = []

def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))

def write(rel, text):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")

def reg(lang, path, title, kind="page", pr="0.6", lastmod=TODAY):
    PAGES.append(dict(lang=lang, path=path, loc=BASE + path, title=title, kind=kind, pr=pr, lastmod=lastmod))

def zh_path(en_path):
    return en_path[3:] if en_path.startswith("/en/") else en_path

TIER_W = {t: w for t, w in D.POWER_TIERS}

WIRE = [0.75, 1.0, 1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240]

def wire_mm2(i):
    need = i / 4.0
    for s in WIRE:
        if s >= need:
            return s
    return 240

def fmt_a(i):
    return f"{i:.0f}" if i >= 100 else (f"{i:.1f}" if i >= 10 else f"{i:.2f}")

def metrics(vin, vout):
    up = vout > vin
    ratio = vout / vin
    duty = (1 - vin / vout) if up else (vout / vin)
    if ratio > 6 or ratio < 1 / 6:
        eff = 90
    elif ratio > 4 or ratio < 0.25:
        eff = 92
    elif ratio > 2.5 or ratio < 0.4:
        eff = 93
    else:
        eff = 94
    if up:
        if ratio <= 4:
            topo_zh, topo_en, iso = "非隔离 Boost（升压）拓扑", "non-isolated boost", False
        elif ratio <= 8:
            topo_zh, topo_en, iso = "隔离型推挽/全桥升压拓扑", "isolated push-pull / full-bridge boost", True
        else:
            topo_zh, topo_en, iso = "隔离型全桥加变压器升压拓扑", "isolated full-bridge with step-up transformer", True
    else:
        if ratio >= 0.25:
            topo_zh, topo_en, iso = "非隔离同步整流 Buck（降压）拓扑", "non-isolated synchronous buck", False
        elif ratio >= 0.1:
            topo_zh, topo_en, iso = "隔离型全桥或 LLC 谐振降压拓扑", "isolated full-bridge or LLC resonant", True
        else:
            topo_zh, topo_en, iso = "隔离型全桥/LLC 或两级降压拓扑", "isolated full-bridge/LLC or two-stage buck", True
    tiers = D.tiers_for(vout)
    return dict(up=up, ratio=ratio, duty=duty * 100, eff=eff, topo_zh=topo_zh, topo_en=topo_en, iso=iso,
                tiers=tiers, pmin=TIER_W[tiers[0]], pmax=TIER_W[tiers[-1]])

def slug_of(vin, vout):
    return f"dc{vin}v-to-dc{vout}v-{'step-up' if vout > vin else 'step-down'}"

def name_zh(vin, vout):
    return f"DC{vin}V转DC{vout}V直流{'升压' if vout > vin else '降压'}电源"

def name_en(vin, vout):
    return f"DC{vin}V to DC{vout}V {'Step-up' if vout > vin else 'Step-down'} Converter"

def all_combos():
    return [(a, b) for a in V for b in V if a != b]

CSS = r"""
:root{--o:#f2620f;--o2:#d9540a;--dk:#1f1f1f;--dk2:#2b2b2b;--ink:#262626;--mut:#666;--line:#e6e6e6;--bg:#f6f7f8}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:15px/1.8 "Microsoft YaHei","PingFang SC","Noto Sans CJK SC",Arial,Helvetica,sans-serif;color:var(--ink);background:#fff}
a{color:inherit;text-decoration:none}img{max-width:100%;height:auto;display:block}picture{display:contents}
.wrap{width:1200px;max-width:100%;margin:0 auto;padding:0 16px}
.topbar{background:#111;color:#bbb;font-size:13px}
.topbar .wrap{display:flex;justify-content:space-between;align-items:center;min-height:38px;gap:12px;flex-wrap:wrap}
.topbar a{color:#ddd}.topbar a:hover{color:var(--o)}
.topbar .l{display:flex;gap:18px;align-items:center}
header.hd{position:sticky;top:0;z-index:60;background:#fff;box-shadow:0 1px 0 rgba(0,0,0,.06)}
.hd .wrap{display:flex;align-items:center;height:76px;gap:10px}
.logo img{height:46px;width:auto}
.nav{margin-left:auto;display:flex;align-items:stretch;height:76px}
.nav .item{position:relative}
.nav .item>a{display:flex;align-items:center;height:76px;padding:0 17px;font-size:15.5px;font-weight:600;color:#1f1f1f}
.nav .item>a:hover,.nav .item.on>a{color:var(--o);background:#fff7f2}
.nav .sub{display:none;position:absolute;left:0;top:76px;min-width:220px;background:#fff;border-top:3px solid var(--o);box-shadow:0 12px 30px rgba(0,0,0,.14);padding:6px 0;z-index:70}
.nav .item:hover .sub,.nav .item:focus-within .sub{display:block}
.nav .sub a{display:block;padding:10px 18px;font-size:14px;color:#333;border-bottom:1px solid #f2f2f2}
.nav .sub a:hover{color:var(--o);background:#fff7f2}
.menu-btn{display:none;margin-left:auto;width:42px;height:36px;font-size:22px;border:1px solid var(--line);background:#fff;color:#333;border-radius:3px}
.lang{margin-left:8px;font-size:13px;color:#666;white-space:nowrap}
.lang a{padding:4px 8px;border:1px solid var(--line);border-radius:3px}
.lang a.on{background:var(--o);color:#fff;border-color:var(--o)}
.btn{display:inline-block;padding:10px 24px;border-radius:22px;background:var(--o);color:#fff;font-weight:700;border:0;cursor:pointer;font-size:14px;line-height:1.4}
.btn:hover{background:var(--o2)}.btn.gh{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.7)}.btn.gh:hover{background:rgba(255,255,255,.15)}
.btn.dk{background:#222}.btn.dk:hover{background:#000}
.hero{position:relative;height:470px;overflow:hidden;background:#111}
.hero .slide{position:absolute;inset:0;background:center/cover no-repeat;opacity:0;transition:opacity .9s}
.hero .slide.on{opacity:1}
.hero .txt{position:relative;z-index:2;padding:92px 0 0;color:#fff}
.hero .txt small{display:inline-block;font-size:14px;letter-spacing:2px;color:#ffb48a;margin-bottom:12px}
.hero .txt h1{margin:0 0 14px;font-size:44px;line-height:1.25;font-weight:800;max-width:760px}
.hero .txt p{margin:0 0 26px;font-size:17px;color:#e9e9e9;max-width:700px}
.hero .dots{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);display:flex;gap:8px;z-index:3}
.hero .dots i{display:block;width:30px;height:4px;background:rgba(255,255,255,.5);cursor:pointer}
.hero .dots i.on{background:var(--o)}
.banner{position:relative;background:#151515 center/cover no-repeat;color:#fff;padding:56px 0 44px}
.banner:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(12,20,30,.88) 0%,rgba(12,20,30,.62) 50%,rgba(12,20,30,.2) 100%)}
.banner .wrap{position:relative;z-index:2}
.banner .crumb{font-size:13px;color:#c9c9c9;margin-bottom:8px}
.banner .crumb a{color:#e2e2e2}.banner .crumb a:hover{color:var(--o)}
.banner h1{margin:0 0 8px;font-size:32px;line-height:1.3}
.banner p{margin:0;color:#dcdcdc;max-width:800px;font-size:15px}
section{padding:54px 0}
.sec-t{text-align:center;margin:0 0 8px;font-size:30px;font-weight:800;color:#222}
.sec-t:after{content:"";display:block;width:56px;height:3px;background:var(--o);margin:14px auto 0}
.sec-p{text-align:center;color:var(--mut);max-width:820px;margin:0 auto 30px}
.dark{background:#232323;color:#eee}
.dark .sec-t{color:#fff}.dark .sec-p{color:#bbb}
.why{display:grid;grid-template-columns:repeat(4,1fr);gap:26px;margin-top:10px}
.why .ic{width:44px;height:44px;border-radius:50%;background:#fff3ec;color:var(--o);display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:800;margin-bottom:10px}
.why h3{margin:0 0 6px;font-size:17px}.why p{margin:0;color:#666;font-size:14px}
.pgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.pcard{background:#fff;border:1px solid #eee;border-radius:2px;padding:16px;display:flex;flex-direction:column;text-align:center;color:#262626}
.pcard .im{height:200px;display:flex;align-items:center;justify-content:center;margin-bottom:10px}
.pcard .im img{max-height:200px;width:auto;object-fit:contain}
.pcard h3{margin:0 0 6px;font-size:15.5px;line-height:1.45;color:#1f1f1f;font-weight:700}
.pcard p{margin:0 0 14px;color:#777;font-size:13px;line-height:1.6;flex:1}
.pcard .btn{padding:7px 20px;font-size:13px;align-self:center}
.about{display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:center}
.about h2{font-size:30px;margin:0 0 14px;line-height:1.3}
.about p{color:#555;margin:0 0 12px}
.about .lead{font-weight:700;color:#222}
.about .ph{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.about .ph img{height:170px;width:100%;object-fit:cover;border-radius:2px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:34px;text-align:center}
.stats b{display:block;font-size:30px;color:var(--o);line-height:1.3}
.stats span{font-size:13px;color:#666}
.tabs{display:grid;grid-template-columns:300px 1fr;gap:30px}
.tabs .tl a{display:block;padding:12px 16px;border:1px solid var(--line);border-radius:4px;margin-bottom:10px;font-weight:600;color:#333;text-align:center;line-height:1.45;font-size:14px}
.tabs .tl a.on{background:var(--o);color:#fff;border-color:var(--o)}
.artlist .a{padding:0 0 16px;margin-bottom:16px;border-bottom:1px dashed #ddd}
.artlist .a h3{margin:0 0 6px;font-size:18px}
.artlist .a p{margin:0 0 6px;color:#666;font-size:14px}
.artlist .a .rm{color:#e62e2e;font-size:13px;font-weight:700}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{border:1px solid var(--line);border-radius:3px;padding:18px;background:#fff;display:block}
.card h3{margin:0 0 8px;font-size:17px}
.card p{margin:0;color:#666;font-size:14px}
.caseimg{height:200px;overflow:hidden;margin:-18px -18px 14px}
.caseimg img{width:100%;height:100%;object-fit:cover}
.tag{display:inline-block;font-size:12px;color:var(--o);background:#fff2ea;padding:2px 10px;border-radius:10px;margin-bottom:8px}
.doc h2{font-size:24px;margin:34px 0 12px;line-height:1.4}
.doc h3{font-size:19px;margin:24px 0 8px}
.doc p{margin:0 0 14px;color:#333}
.doc ul,.doc ol{padding-left:22px;margin:0 0 14px;color:#333}
.doc li{margin-bottom:7px}
.note{background:#fafafa;border-left:3px solid var(--o);padding:12px 16px;color:#555;font-size:14px;margin:0 0 18px}
.tbl{width:100%;border-collapse:collapse;margin:0 0 20px;font-size:14px}
.tbl th,.tbl td{border:1px solid #e3e3e3;padding:9px 12px;text-align:left;vertical-align:top}
.tbl th{background:#f4f6f8;font-weight:700}
.tbl.spec td:nth-child(odd){background:#f4f6f8;font-weight:700;width:20%}
.two{display:grid;grid-template-columns:1.05fr .95fr;gap:30px;align-items:start}
.two .im{border:1px solid var(--line);padding:20px;border-radius:3px;display:flex;justify-content:center;align-items:center;min-height:340px}
.two .im img{max-height:360px;width:auto}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 18px}
.pills a{border:1px solid var(--line);border-radius:16px;padding:5px 14px;font-size:13px;color:#444}
.pills a:hover{border-color:var(--o);color:var(--o)}
.matrix{display:grid;grid-template-columns:repeat(30,minmax(30px,1fr));gap:2px;font-size:11px;min-width:960px}
.matrix a,.matrix span{display:flex;align-items:center;justify-content:center;height:28px;border-radius:2px;background:#f1f1f1;color:#555}
.matrix a.up{background:#e8f2ff;color:#1556a0}.matrix a.dn{background:#e9f7ec;color:#1e6b33}
.matrix a:hover{background:var(--o);color:#fff}
.matrix .hd{background:#222;color:#fff;font-weight:700}
.mwrap{overflow-x:auto;padding-bottom:8px}
.vlist h2{font-size:19px;margin:26px 0 10px;border-left:4px solid var(--o);padding-left:10px}
.vlist a{display:inline-block;margin:0 6px 8px 0;padding:4px 10px;background:#f5f6f7;border-radius:3px;font-size:13px;color:#333}
.vlist a:hover{background:var(--o);color:#fff}
.faq details{border:1px solid var(--line);border-radius:3px;padding:12px 16px;margin-bottom:10px;background:#fff}
.faq summary{font-weight:700;cursor:pointer;font-size:15px}
.faq p{margin:8px 0 0;color:#555}
form.inq label{display:block;font-size:13px;color:#555;margin-bottom:4px}
form.inq input,form.inq select,form.inq textarea{width:100%;padding:9px 10px;border:1px solid #d8d8d8;border-radius:3px;font:inherit;margin-bottom:12px}
form.inq textarea{height:96px}
form.inq .row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.selform label{display:block;font-size:14px;color:#444;margin-bottom:4px}
.selform select{width:100%;padding:9px 10px;border:1px solid #d8d8d8;border-radius:3px;font:inherit;margin-bottom:14px}
footer.ft{background:#1b1b1b;color:#a9a9a9;font-size:14px;padding:44px 0 0;margin-top:10px}
.ft .cols{display:grid;grid-template-columns:1.3fr 1fr 1fr 1.2fr;gap:30px}
.ft h4{color:#fff;font-size:16px;margin:0 0 14px}
.ft a:hover{color:var(--o)}.ft li{list-style:none;margin-bottom:8px}
.ft ul{padding:0;margin:0}
.ft .desc{line-height:1.8}
.ft .qr{width:110px;background:#fff;padding:6px;border-radius:3px;margin-top:10px}
.copy{border-top:1px solid #2c2c2c;margin-top:30px;padding:16px 0;font-size:13px;color:#888;display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}
.float{position:fixed;right:18px;bottom:18px;z-index:99;font-size:14px}
.float .btn-c{width:56px;height:56px;border-radius:50%;background:var(--o);color:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(0,0,0,.25);cursor:pointer;font-weight:800;font-size:13px;text-align:center;line-height:1.15}
.float .panel{display:none;position:absolute;right:0;bottom:66px;width:240px;background:#fff;border-radius:6px;box-shadow:0 8px 30px rgba(0,0,0,.22);padding:14px}
.float .panel.on{display:block}
.float .panel h5{margin:0 0 8px;font-size:15px;color:#222}
.float .panel a{display:block;padding:7px 0;border-bottom:1px solid #f0f0f0;color:#333;font-size:13.5px}
.float .panel a:last-child{border-bottom:0}
.float .panel img{width:120px;margin:8px auto 4px}
.float .panel small{color:#888;display:block;text-align:center}
@media(max-width:1000px){.why,.pgrid,.grid3,.stats{grid-template-columns:repeat(2,1fr)}.tabs,.about,.two,.ft .cols{grid-template-columns:1fr}.hero{height:400px}.hero .txt h1{font-size:30px}.hero .txt{padding-top:56px}}
@media(max-width:760px){.nav{display:none;position:absolute;left:0;right:0;top:76px;height:auto;background:#fff;flex-direction:column;box-shadow:0 10px 20px rgba(0,0,0,.12);padding:6px 0}
.nav.on{display:flex}.nav .item>a{height:auto;padding:12px 18px}.nav .sub{position:static;box-shadow:none;border-top:0;padding:0 0 0 16px}
.hd .wrap{position:relative}.hd .lang{display:none}
.menu-btn{display:block}.pgrid,.grid2,.why,.stats{grid-template-columns:1fr 1fr}.sec-t{font-size:24px}.banner h1{font-size:23px}}
"""

JS = r"""
(function(){
var hero=document.querySelector('.hero');
if(hero){var ss=hero.querySelectorAll('.slide'),ds=hero.querySelectorAll('.dots i'),i=0;
function go(n){i=(n+ss.length)%ss.length;for(var k=0;k<ss.length;k++){ss[k].className='slide'+(k===i?' on':'');if(ds[k])ds[k].className=k===i?'on':'';}}
for(var k=0;k<ds.length;k++)(function(k){ds[k].onclick=function(){go(k)}})(k);
setInterval(function(){go(i+1)},5000);}
var mb=document.querySelector('.menu-btn'),nv=document.querySelector('nav.nav');
if(mb&&nv)mb.onclick=function(){nv.className=nv.className.indexOf('on')>-1?'nav':'nav on'};
var fb=document.getElementById('floatBtn'),fp=document.getElementById('floatPanel');
if(fb&&fp)fb.onclick=function(){fp.className=fp.className.indexOf('on')>-1?'panel':'panel on'};
var sel=document.querySelector('.selform');
if(sel){sel.onsubmit=function(e){e.preventDefault();
var vin=sel.querySelector('[name=vin]'),vout=sel.querySelector('[name=vout]'),pw=sel.querySelector('[name=pw]');
var a=+vin.value,b=+vout.value;
if(a===b){alert('输入与输出电压不能相同');return}
var en=location.pathname.indexOf('/en/')===0;
location.href=(en?'/en':'')+'/products/dc'+a+'v-to-dc'+b+'v-'+(b>a?'step-up':'step-down')+'/';};}
})();
"""

LANG_JS = r"""
(function(){
try{
 if(location.pathname!=='/')return;
 if(/[?&]lang=zh/.test(location.search))return;
 if(/bot|spider|crawl/i.test(navigator.userAgent))return;
 if(document.cookie.indexOf('lang=zh')>-1)return;
 var done=false;
 function toEn(){if(!done){done=true;location.replace('/en/');}}
 fetch('https://ipapi.co/json/',{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){
   if(j&&j.country_code&&['CN','HK','MO','TW'].indexOf(j.country_code)<0)toEn();
 }).catch(function(){});
}catch(e){}
})();
"""

def nav_items(lang):
    p = "/en" if lang == "en" else ""
    if lang == "en":
        return [("Home", p + "/"), ("About", p + "/about/"),
                ("Products", p + "/products/", [("Step-up Converters", p + "/products/step-up/"), ("Step-down Converters", p + "/products/step-down/"), ("Voltage Matrix", p + "/voltage-matrix/"), ("Selection Tool", p + "/selector/")]),
                ("Applications", p + "/applications/"), ("Tech", p + "/tech/"), ("News", p + "/news/"), ("Contact", p + "/contact/")]
    return [("首页", p + "/"), ("关于我们", p + "/about/"),
            ("产品中心", p + "/products/", [("升压转换器", p + "/products/step-up/"), ("降压转换器", p + "/products/step-down/"), ("电压矩阵图", p + "/voltage-matrix/"), ("选型工具", p + "/selector/")]),
            ("行业应用", p + "/applications/"), ("技术资料", p + "/tech/"), ("新闻资讯", p + "/news/"), ("联系我们", p + "/contact/")]

def header(lang, path, has_alt=True):
    items = nav_items(lang)
    cur = path[3:] if (lang == "en" and path.startswith("/en/")) else path
    h = ['<div class="topbar"><div class="wrap"><div class="l">']
    if lang == "en":
        h.append(f'<span>Tel: <a href="tel:{C["phone_en"].replace(" ", "")}">{C["phone_en"]}</a></span><span>Email: <a href="mailto:{C["email"]}">{C["email"]}</a></span></div><div class="l"><a href="/">中文</a></div></div></div>')
    else:
        h.append(f'<span>电话：{C["phone"]}（微信同号）</span><span>邮箱：<a href="mailto:{C["email"]}">{C["email"]}</a></span></div><div class="l"><span>WhatsApp：+86 158 2009 0586</span></div></div></div>')
    h.append('<header class="hd"><div class="wrap">')
    h.append(f'<a class="logo" href="{"/en/" if lang == "en" else "/"}"><img src="/img/logo.png" alt="{BRAND if lang == "zh" else BRAND_EN + " logo"}" width="138" height="46"></a>')
    h.append('<nav class="nav">')
    for it in items:
        name, href = it[0], it[1]
        if href in ("/", "/en/") and cur == href:
            on = ' class="item on"'
        elif href not in ("/", "/en/") and (cur == href or cur.startswith(href)):
            on = ' class="item on"'
        else:
            on = ' class="item"'
        h.append(f'<div{on}><a href="{href}">{esc(name)}</a>')
        if len(it) > 2:
            h.append('<div class="sub">' + "".join(f'<a href="{u}">{esc(n)}</a>' for n, u in it[2]) + "</div>")
        h.append("</div>")
    h.append("</nav>")
    if lang == "en":
        h.append(f'<div class="lang"><a href="{zh_path(path)}">中文</a> <a class="on" href="#">EN</a></div>')
    elif has_alt:
        h.append(f'<div class="lang"><a class="on" href="#">中文</a> <a href="/en{path}">EN</a></div>')
    else:
        h.append('<div class="lang"><a class="on" href="#">中文</a></div>')
    h.append('<button class="menu-btn" aria-label="menu">&#9776;</button></div></header>')
    return "".join(h)

def footer(lang):
    if lang == "en":
        return f"""<footer class="ft"><div class="wrap"><div class="cols">
<div><h4>{esc(C['name_en'])}</h4><p class="desc">{esc(BRAND_EN)} designs and builds industrial DC-DC converters from DC24V to DC2000V: boost and step-down, 100W to 50kW, isolated or non-isolated, with wide input ranges and custom interfaces.</p></div>
<div><h4>Site Navigation</h4><ul><li><a href="/en/">Home</a></li><li><a href="/en/about/">About</a></li><li><a href="/en/products/">Products</a></li><li><a href="/en/applications/">Applications</a></li><li><a href="/en/tech/">Tech</a></li><li><a href="/en/news/">News</a></li><li><a href="/en/contact/">Contact</a></li></ul></div>
<div><h4>Product Navigation</h4><ul><li><a href="/en/products/step-up/">Step-up Converters</a></li><li><a href="/en/products/step-down/">Step-down Converters</a></li><li><a href="/en/voltage-matrix/">Voltage Matrix</a></li><li><a href="/en/selector/">Selection Tool</a></li><li><a href="/en/download/">Brochure</a></li></ul></div>
<div><h4>Contact Information</h4><ul><li>Tel: {esc(C['phone_en'])}</li><li>Email: <a href="mailto:{C['email']}">{C['email']}</a></li><li>WhatsApp: {esc(C['whatsapp'])}</li><li>Address: {esc(C['addr_en'])}</li></ul><img class="qr" src="/img/qr-wechat.jpg" width="160" height="160" alt="WeChat QR" loading="lazy"></div>
</div><div class="copy"><span>© 2026 {esc(C['name_en'])}. All rights reserved.</span><span><a href="/en/sitemap/">Sitemap</a> · <a href="/en/privacy/">Privacy</a></span></div></div></footer>"""
    return f"""<footer class="ft"><div class="wrap"><div class="cols">
<div><h4>{esc(C['name'])}</h4><p class="desc">科嘉电气专注工业 DC/DC 直流变换电源，覆盖 DC24V～DC2000V 共 29 个电压等级，提供升压、降压两类方案，功率 100W～50kW，支持宽压输入、恒压/恒流控制与按工况定制。</p></div>
<div><h4>网站导航</h4><ul><li><a href="/">首页</a></li><li><a href="/about/">关于我们</a></li><li><a href="/products/">产品中心</a></li><li><a href="/applications/">行业应用</a></li><li><a href="/tech/">技术资料</a></li><li><a href="/news/">新闻资讯</a></li><li><a href="/contact/">联系我们</a></li></ul></div>
<div><h4>产品导航</h4><ul><li><a href="/products/step-up/">升压转换器</a></li><li><a href="/products/step-down/">降压转换器</a></li><li><a href="/voltage-matrix/">电压矩阵图</a></li><li><a href="/selector/">选型工具</a></li><li><a href="/download/">公司样册下载</a></li></ul></div>
<div><h4>联系方式</h4><ul><li>电话：{esc(C['phone'])}（微信同号）</li><li>邮箱：<a href="mailto:{C['email']}">{C['email']}</a></li><li>WhatsApp：{esc(C['whatsapp'])}</li><li>地址：{esc(C['addr'])}</li></ul><img class="qr" src="/img/qr-wechat.jpg" width="160" height="160" alt="科嘉电气微信二维码" loading="lazy"></div>
</div><div class="copy"><span>© 2026 {esc(C['name'])} 版权所有</span><span><a href="/sitemap/">网站地图</a> · <a href="/privacy/">隐私政策</a> · <a href="/llms.txt">数据索引</a></span></div></div></footer>"""

def floater(lang):
    if lang == "en":
        return f"""<div class="float"><div class="panel" id="floatPanel"><h5>Contact {esc(BRAND_EN)}</h5><a href="tel:{C['phone_en'].replace(' ', '')}">Tel: {esc(C['phone_en'])}</a><a href="https://wa.me/{C['whatsapp'].replace('+', '')}" rel="nofollow">WhatsApp: {esc(C['whatsapp'])}</a><a href="mailto:{C['email']}">Email: {esc(C['email'])}</a><a href="/en/contact/">Send inquiry</a><img src="/img/qr-wechat.jpg" width="160" height="160" alt="WeChat QR" loading="lazy"><small>WeChat: {esc(C['wechat'])}</small></div><div class="btn-c" id="floatBtn">Chat<br>Now</div></div>"""
    return f"""<div class="float"><div class="panel" id="floatPanel"><h5>联系科嘉电气</h5><a href="tel:{C['phone']}">电话：{esc(C['phone'])}（微信同号）</a><a href="https://wa.me/{C['whatsapp'].replace('+', '')}" rel="nofollow">WhatsApp：{esc(C['whatsapp'])}</a><a href="mailto:{C['email']}">邮箱：{esc(C['email'])}</a><a href="/contact/">在线询盘</a><img src="/img/qr-wechat.jpg" width="160" height="160" alt="科嘉电气微信二维码" loading="lazy"><small>扫码加微信</small></div><div class="btn-c" id="floatBtn">在线<br>客服</div></div>"""


def org_jsonld(lang="zh"):
    if lang == "en":
        desc = "Industrial DC-DC converter manufacturer: DC24V to DC2000V, 29 voltage levels, 812 boost and step-down combinations, 100W to 50kW, wide input and custom designs."
    else:
        desc = "工业 DC/DC 直流变换电源制造商：DC24V～DC2000V，29 个电压等级，812 个升压/降压组合，功率 100W～50kW，支持宽压输入与按工况定制。"
    return {
        "@context": "https://schema.org", "@type": "Organization", "@id": BASE + "/#org",
        "name": C["name"], "alternateName": C["name_en"], "description": desc,
        "url": BASE + "/", "logo": BASE + "/img/logo.png",
        "telephone": "+86" + C["phone"], "email": C["email"],
        "address": {"@type": "PostalAddress", "streetAddress": C["addr"] if lang == "zh" else C["addr_en"],
                    "addressLocality": "Jinan", "addressRegion": "Shandong", "addressCountry": "CN"},
        "contactPoint": [{"@type": "ContactPoint", "telephone": "+86" + C["phone"], "email": C["email"],
                           "contactType": "sales", "areaServed": ["CN", "Worldwide"],
                           "availableLanguage": ["zh-CN", "en"]}],
        "sameAs": ["https://www.kjpwr.com/"]
    }


_IMG_MANIFEST = None


def _get_img_manifest():
    global _IMG_MANIFEST
    if _IMG_MANIFEST is not None:
        return _IMG_MANIFEST
    p = ROOT / "img" / "opt" / "manifest.json"
    try:
        _IMG_MANIFEST = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    except Exception:
        _IMG_MANIFEST = {}
    return _IMG_MANIFEST


def enhance_html(html):
    """Serve WebP variants with fallback, and fill width/height from the image manifest."""
    manifest = _get_img_manifest()
    if not manifest:
        return html
    for name, info in manifest.items():
        variants = info.get("v") or []
        if variants:
            html = html.replace(f"url(/img/{name})", f"url(/img/opt/{variants[-1][1]})")

    def repl(m):
        tag = m.group(0)
        ms = re.search(r'src="/img/([^"]+)"', tag)
        if not ms:
            return tag
        info = manifest.get(ms.group(1))
        if not info:
            return tag
        if "width=" not in tag:
            tag = tag.replace("<img ", f'<img width="{info["w"]}" height="{info["h"]}" ', 1)
        variants = info.get("v") or []
        if not variants:
            return tag
        srcset = ", ".join(f"/img/opt/{fn} {w}w" for w, fn, _ in variants)
        fallback = variants[0][1]
        tag = tag.replace(f'src="/img/{ms.group(1)}"', f'src="/img/opt/{fallback}"', 1)
        if "srcset=" not in tag:
            tag = tag.replace("<img ", f'<img srcset="{srcset}" sizes="(max-width: 768px) 100vw, 760px" ', 1)
        return tag

    return re.sub(r"<img\b[^>]*>", repl, html)


def layout(lang, path, title, desc, body, banner=None, h1="", lead="", crumbs=None, jsonld=None, extra="", noindex=False, has_alt=True):
    alt = ("/en" + path) if lang == "zh" else zh_path(path)
    ld = list(jsonld or [])
    ld.append(org_jsonld(lang))
    if crumbs:
        items = []
        for i, (n, u) in enumerate(crumbs):
            it = {"@type": "ListItem", "position": i + 1, "name": n}
            if u:
                it["item"] = BASE + u
            items.append(it)
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    ld_txt = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    html = f"""<!doctype html><html lang="{'en' if lang == 'en' else 'zh-CN'}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}{path}">{('<link rel="alternate" hreflang="zh-CN" href="' + BASE + (path if lang == 'zh' else alt) + '"><link rel="alternate" hreflang="en" href="' + BASE + (alt if lang == 'zh' else path) + '"><link rel="alternate" hreflang="x-default" href="' + BASE + (path if lang == 'zh' else alt) + '">') if has_alt else ('<link rel="alternate" hreflang="zh-CN" href="' + BASE + path + '"><link rel="alternate" hreflang="x-default" href="' + BASE + path + '">')}
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:type" content="website"><meta property="og:image" content="{BASE}/img/banner-home.jpg">
{robots}<link rel="icon" href="/img/logo.png"><link rel="stylesheet" href="/static/style.css">{extra}{ld_txt}</head><body>
{header(lang, path, has_alt)}
{banner or ''}
{body}
{footer(lang)}{floater(lang)}<script src="/static/app.js" defer></script>
{'<script src="/static/lang.js" defer></script>' if path == '/' else ''}</body></html>"""
    html = enhance_html(html)
    write((path.lstrip("/") + "index.html") if path.endswith("/") else path.lstrip("/"), html)
    return html

def banner_block(path, h1, lead, crumbs=None, img="banner-products.jpg"):
    cb = ""
    if crumbs:
        parts = []
        for n, u in crumbs:
            parts.append(f'<a href="{u}">{esc(n)}</a>' if u else esc(n))
        cb = '<div class="crumb">' + " / ".join(parts) + "</div>"
    return f'<div class="banner" style="background-image:url(/img/{img})"><div class="wrap">{cb}<h1>{esc(h1)}</h1><p>{esc(lead)}</p></div></div>'

def pcard(img, title, href, sub="", btn="查看详情"):
    return f'<div class="pcard"><div class="im"><img src="/img/{img}" alt="{esc(title)}" loading="lazy" width="400" height="300"></div><h3>{esc(title)}</h3><p>{esc(sub)}</p><a class="btn" href="{href}">{btn}</a></div>'

IMG_POOL = ["p-cab-1.jpg", "p-cab-2.jpg", "p-rack-a.jpg", "p-rack-b.jpg", "p-cab-4.jpg", "p-cab-5.jpg", "p-desk-a.jpg", "p-rack-c.jpg", "p-cabinet.jpg", "p-desk-b.jpg", "p-cab-3.jpg", "p-cab-6.jpg"]

def inquiry_block(product, srcpath="", lang="zh"):
    if lang == "en":
        return f"""<section id="inquiry" style="background:var(--bg)"><div class="wrap"><h2 class="sec-t">Send an Inquiry</h2><p class="sec-p">Tell us input voltage range, output voltage and current, and ambient temperature; an engineer will reply with a model and wiring advice.</p>
<form class="inq card" action="https://formsubmit.co/{C['email']}" method="POST" style="max-width:760px;margin:0 auto">
<input type="hidden" name="_subject" value="Website inquiry: {esc(product)}"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_template" value="table"><input type="hidden" name="source_page" value="{esc(srcpath)}">
<div class="row"><div><label>Name</label><input name="name" required></div><div><label>Email / Phone</label><input name="contact" required></div></div>
<div class="row"><div><label>Input voltage (V)</label><input name="input_voltage" placeholder="e.g. 600"></div><div><label>Output voltage (V)</label><input name="output_voltage" placeholder="e.g. 48"></div></div>
<div class="row"><div><label>Power / Current</label><input name="power" placeholder="e.g. 10kW or 200A"></div><div><label>Quantity</label><input name="quantity" placeholder="e.g. 5"></div></div>
<label>Requirement</label><textarea name="message" placeholder="Application, ambient temperature, isolation, communication...">{esc(product)}</textarea>
<button class="btn" type="submit">Submit Inquiry</button></form></div></section>"""
    return f"""<section id="inquiry" style="background:#fff"><div class="wrap"><h2 class="sec-t">在线询盘</h2><p class="sec-p">填写输入电压范围、输出电压电流与现场环境，工程师给出型号与接线建议。</p>
<form class="inq card" action="https://formsubmit.co/{C['email']}" method="POST" style="max-width:760px;margin:0 auto">
<input type="hidden" name="_subject" value="官网询盘：{esc(product)}"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_template" value="table"><input type="hidden" name="来源页面" value="{esc(srcpath)}">
<div class="row"><div><label>称呼</label><input name="称呼" required></div><div><label>手机/邮箱</label><input name="联系方式" required></div></div>
<div class="row"><div><label>输入电压（V）</label><input name="输入电压" placeholder="如 600"></div><div><label>输出电压（V）</label><input name="输出电压" placeholder="如 48"></div></div>
<div class="row"><div><label>功率/电流</label><input name="功率或电流" placeholder="如 10kW 或 200A"></div><div><label>数量</label><input name="数量" placeholder="如 5 台"></div></div>
<label>需求说明</label><textarea name="需求说明" placeholder="应用场景、环境温度、是否要求隔离、通讯接口等">{esc(product)}</textarea>
<button class="btn" type="submit">提交询盘</button></form></div></section>"""

def combo_json(vin, vout, zh=True):
    up = vout > vin
    m = metrics(vin, vout)
    return {"@context": "https://schema.org", "@type": "Product",
            "name": name_zh(vin, vout) if zh else name_en(vin, vout),
            "url": BASE + ("/products/" if zh else "/en/products/") + slug_of(vin, vout) + "/",
            "image": BASE + "/img/p-cab-1.jpg",
            "description": f"DC{vin}V to DC{vout}V {'step-up' if up else 'step-down'} DC-DC converter, {D.tiers_for(vout)[0]} to {D.tiers_for(vout)[-1]}, efficiency {m['eff']}%, {m['topo_en']}." if not zh else f"DC{vin}V转DC{vout}V直流{'升压' if up else '降压'}电源，功率{D.tiers_for(vout)[0]}～{D.tiers_for(vout)[-1]}，效率不低于{m['eff']}%，{m['topo_zh']}。",
            "brand": {"@type": "Brand", "name": BRAND if zh else BRAND_EN},
            "manufacturer": {"@id": BASE + "/#org"},
            "additionalProperty": [{"@type": "PropertyValue", "name": "输入电压" if zh else "Input voltage", "value": f"DC{vin}V"},
                                    {"@type": "PropertyValue", "name": "输出电压" if zh else "Output voltage", "value": f"DC{vout}V"},
                                    {"@type": "PropertyValue", "name": "功率范围" if zh else "Power range", "value": f"{D.tiers_for(vout)[0]}-{D.tiers_for(vout)[-1]}"}]}
