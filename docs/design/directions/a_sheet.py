"""Direction A, «Чертёж»: a technical drawing sheet with a title block. Light sheet, blueprint in dark."""
from content import CV, REPO, ru, en, case

CSS = """
@font-face{font-family:SS;src:url(../fonts/SofiaSans.woff2);font-weight:100 900}
@font-face{font-family:SSC;src:url(../fonts/SofiaSansCondensed.woff2);font-weight:100 900}
:root{--bg:#F2F6FB;--ink:#12264A;--soft:#42587F;--line:#2C5AA0;--hair:#A9BDDB;--fill:#DCE7F6;--btn:#1B4A94;--btnink:#FFFFFF}
@media(prefers-color-scheme:dark){:root{--bg:#10305F;--ink:#F1F6FD;--soft:#C3D5EF;--line:#9FC0EC;--hair:#4A6FA5;--fill:#1C427A;--btn:#F1F6FD;--btnink:#10305F}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 18px/1.5 SS,sans-serif;font-variant-numeric:tabular-nums}
a{color:inherit;text-underline-offset:.2em;text-decoration-thickness:1px}
:focus-visible{outline:3px solid var(--line);outline-offset:3px}::selection{background:var(--line);color:var(--bg)}
.skip{position:absolute;left:-999px}.skip:focus{left:30px;top:30px;background:var(--bg);padding:8px}
.sheet{margin:20px;border:2px solid var(--ink)}
h1,h2,h3{font-family:SSC,sans-serif;text-wrap:balance;margin:0;line-height:1.05}
header{display:flex;align-items:center;gap:28px;padding:0 28px;border-bottom:1px solid var(--line);min-height:60px;font-size:17px}
header b{font:700 22px SSC;margin-right:auto}header b a{text-decoration:none}nav{display:flex;gap:24px}nav a{text-decoration:none}nav a:hover{text-decoration:underline}header a{padding:10px 0}
.ds{font:400 16px SS;color:var(--soft);margin-left:14px;text-decoration:underline!important}.top{display:grid;grid-template-columns:420px 1fr}
.who{padding:56px 28px 40px;display:flex;flex-direction:column}
h1{font-size:88px;font-weight:700;letter-spacing:-.015em;line-height:.92}
.role{font:500 32px/1.15 SSC;margin:18px 0 0;color:var(--line)}.lead{font-size:21px;line-height:1.4;margin:26px 0 0;max-width:30ch}
.draw{border-left:1px solid var(--line);padding:26px 28px 14px;margin:0}
.draw svg{width:100%;height:auto;display:block}figcaption{font-size:16px;color:var(--soft);margin-top:10px}
/* title block */
.block{display:grid;grid-template-columns:1.5fr 1.2fr 1.5fr 1fr 1fr;border-top:2px solid var(--ink);border-bottom:1px solid var(--line)}
.block>div,.block>a{padding:12px 18px 14px 28px;border-left:1px solid var(--line);min-height:86px}
.block>:first-child{border-left:0}.block>*+*{padding-left:18px}
dt,.lab{font-size:15px;color:var(--soft);display:block}dd{margin:2px 0 0;font-weight:600;line-height:1.3}
.block a{background:var(--btn);color:var(--btnink);text-decoration:none;font:700 21px/1.15 SSC}.block a+a{border-left-color:var(--btnink)}
.block a small{display:block;font:400 15px/1.3 SS;margin-top:4px}
section{padding:64px 28px 0}h2{font-size:42px;font-weight:700;margin-bottom:22px}
table{border-collapse:collapse;width:100%}th{font-weight:400;font-size:15px;color:var(--soft);text-align:left;padding:8px 16px 8px 0}
td{border-top:1px solid var(--hair);padding:18px 16px 18px 0;vertical-align:top}tr:first-child td{border-top:2px solid var(--ink)}
td:first-child{width:36%}td a{font:600 25px/1.15 SSC}td.n{white-space:nowrap;width:16%}
/* experience as dimension lines */
.dim svg{width:100%;height:auto;display:block}.jobs{list-style:none;margin:26px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:20px}
.jobs li{font-size:17px;line-height:1.4}.jobs b{display:block;font:600 21px/1.15 SSC;margin:2px 0 6px}
.jobs span{color:var(--soft)}
.skills{display:grid;grid-template-columns:repeat(4,1fr);gap:32px}.skills h3{font-size:22px;font-weight:600;padding-bottom:10px;border-bottom:2px solid var(--ink);min-height:58px;display:flex;align-items:end}
.skills ul{list-style:none;margin:0;padding:0}.skills li{display:flex;justify-content:space-between;gap:10px;border-bottom:1px solid var(--hair);padding:7px 0}.skills i{font-style:normal;font-weight:700}
.note{color:var(--soft);font-size:16px;margin:-12px 0 20px}
footer{margin-top:72px;border-top:2px solid var(--ink);display:grid;grid-template-columns:1fr auto auto;align-items:stretch}
footer p{margin:0;padding:20px 28px;font-size:16px;color:var(--soft);max-width:70ch}footer a{padding:20px 24px;border-left:1px solid var(--line);display:flex;align-items:center;font-weight:600}
/* case */
.case .intro{display:grid;grid-template-columns:1fr 330px;border-bottom:2px solid var(--ink)}
.case .intro>div{padding:52px 28px 40px}.case h1{font-size:68px;max-width:13ch}.case .intro p{font-size:21px;line-height:1.45;max-width:52ch;margin:22px 0 0}
.facts{margin:0;border-left:1px solid var(--line);display:grid;grid-auto-rows:1fr auto}.facts div{padding:14px 20px;border-bottom:1px solid var(--line)}.facts>a{background:var(--btn);color:var(--btnink);font:700 21px SSC;padding:18px 20px;text-decoration:none}
.arch{display:grid;grid-template-columns:1fr 330px;border-bottom:2px solid var(--ink)}.arch figure{margin:0;padding:28px}.arch svg{width:100%;height:auto;display:block}
.spec{border-left:1px solid var(--line)}.spec h2{font-size:30px;padding:24px 20px 14px;margin:0}.spec ol{list-style:none;margin:0;padding:0;counter-reset:n}
.spec li{counter-increment:n;border-top:1px solid var(--hair);padding:11px 20px 11px 54px;position:relative;line-height:1.35}.spec li:before{content:counter(n);position:absolute;left:20px;font:700 22px/1.2 SSC;color:var(--line)}.spec b{display:block}
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px}.two p,.two ul{margin:0 0 14px;max-width:62ch}.two ul{padding-left:20px}.two li{margin-bottom:10px}
.res td:first-child{width:50%}.res strong{font:700 34px/1 SSC;white-space:nowrap}
.tall{display:none!important}
svg text{font-family:SS,sans-serif;fill:var(--ink)}svg .b{font-family:SSC;font-weight:700}svg .s{fill:var(--soft)}
svg .l{stroke:var(--line);stroke-width:2;fill:none}svg .bx{fill:var(--fill);stroke:var(--ink);stroke-width:2}svg .ex{fill:none;stroke:var(--line);stroke-width:2;stroke-dasharray:7 5}svg .c{fill:var(--bg);stroke:var(--line);stroke-width:1.5}svg .h{fill:var(--line)}
@media(max-width:760px){body{font-size:17px}.sheet{margin:10px}
header{flex-wrap:wrap;gap:0 18px;padding:8px 16px}header b{flex:1 0 60%;font-size:20px}nav{order:3;width:100%;justify-content:space-between;gap:8px}
.top,.case .intro,.arch,.two,.skills,footer{grid-template-columns:1fr}.who{padding:34px 16px 26px}h1{font-size:62px}.case h1{font-size:46px}.role{font-size:27px}.lead{font-size:19px;margin-top:18px}
.block{grid-template-columns:1fr 1fr;}.block>div,.block>a,.block>*+*{padding:12px 16px;min-height:0;border-left:0;border-top:1px solid var(--line)}.block>div{grid-column:1/-1}.block>div:first-child{border-top:0}.block a+a{border-left:1px solid var(--btnink)}
main{display:flex;flex-direction:column}.top{display:contents}.who{order:-3}.block{order:-2;border-top:2px solid var(--ink)}.top .draw{order:-1}.draw{border-left:0;border-top:1px solid var(--line);padding:20px 16px}.wide{display:none!important}.tall{display:block!important}
section{padding:48px 16px 0}h2{font-size:34px}
table,tbody,tr,td{display:block;width:auto!important}thead{display:none}td{border:0!important;padding:0 0 4px}tr{border-top:1px solid var(--hair);padding:16px 0}tr:first-child{border-top:2px solid var(--ink)}td.n{color:var(--soft);display:inline-block;margin-right:14px;padding-top:4px}
.jobs{display:flex;flex-direction:column-reverse;gap:0;margin-top:0;border-top:2px solid var(--ink)}.jobs li{border-bottom:1px solid var(--hair);padding:14px 0}.skills h3{min-height:0}
.case .intro>div{padding:32px 16px 26px}.case .intro p{font-size:19px}.facts{border-left:0;border-top:1px solid var(--line)}.facts div,.facts>a{padding:12px 16px}.arch figure{padding:20px 16px}.spec{border-left:0;border-top:1px solid var(--line)}.spec h2{padding-left:16px}.spec li{padding-left:48px}.spec li:before{left:16px}.two{gap:0}.two section+section{padding-top:48px}
footer{margin-top:48px}footer p{padding:18px 16px}footer a{border-left:0;border-top:1px solid var(--line);padding:14px 16px}}
"""

ARW = '<defs><marker id="m@" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path class="h" d="M0 1 10 5 0 9z"/></marker></defs>'
def box(x, y, w, h, t, s, cls="bx"):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}"/><text class="b" x="{x+w/2}" y="{y+h/2-3}" text-anchor="middle" font-size="25">{t}</text><text class="s" x="{x+w/2}" y="{y+h/2+20}" text-anchor="middle" font-size="16">{s}</text>'
def arr(d, two=False): return f'<path class="l" d="{d}" marker-end="url(#m@)"{" marker-start=\'url(#m@)\'" if two else ""}/>'
def lab(x, y, t, a="middle"): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="16">{t}</text>'
def num(x, y, n, lx, ly): return f'<path class="l" style="stroke-width:1.2" d="M{x} {y}L{lx} {ly}"/><circle class="h" cx="{lx}" cy="{ly}" r="3.5"/><circle class="c" cx="{x}" cy="{y}" r="17"/><text class="b" x="{x}" y="{y+7}" text-anchor="middle" font-size="20">{n}</text>'

W = {"ru": dict(you="Вы", task="задача", ask="что делать?", act="действие", cmd="команда", res="результат", chat=("Чат", "спрашивает разрешение"), ag=("Агент", "не больше 50 шагов"), cl=("Клиент модели", "один интерфейс"), tools=("Инструменты", "команды bash"), mem=("Память", "факты между запусками"), m="Языковая модель", facts="факты"),
     "en": dict(you="You", task="task", ask="what next?", act="action", cmd="command", res="result", chat=("Chat", "asks permission"), ag=("Agent", "50 steps at most"), cl=("Model client", "one interface"), tools=("Tools", "bash commands"), mem=("Memory", "facts between runs"), m="Language model", facts="facts")}
def svg(l, alt, numbered):
    t = W[l]; n = numbered
    wide = f'<svg class="wide" viewBox="0 0 800 470" role="img" aria-label="{alt}">{ARW}' + \
        lab(8, 210, t["you"], "start") + arr("M36 205H98") + lab(66, 192, t["task"]) + \
        box(102, 160, 204, 90, *t["chat"]) + arr("M306 205H346", True) + box(350, 160, 180, 90, *t["ag"]) + \
        arr("M400 160V70H586") + lab(410, 60, t["ask"], "start") + arr("M590 104H480V156") + lab(490, 126, t["act"], "start") + \
        box(590, 42, 190, 90, *t["cl"]) + \
        arr("M480 250V300H586") + lab(490, 290, t["cmd"], "start") + arr("M590 352H400V254") + lab(410, 374, t["res"], "start") + \
        box(590, 282, 190, 90, *t["tools"]) + box(102, 340, 204, 90, *t["mem"]) + arr("M310 385H366V254", True) + lab(318, 410, t["facts"], "start") + \
        f'<rect class="ex" x="590" y="172" width="190" height="46"/><text x="685" y="201" text-anchor="middle" font-size="17">{t["m"]}</text>' + arr("M685 136V168", True) + \
        (num(66, 118, 1, 136, 175) + num(330, 100, 2, 375, 172) + num(560, 20, 3, 606, 56) + num(550, 420, 4, 610, 358) + num(66, 310, 5, 126, 352) if n else "") + "</svg>"
    tall = f'<svg class="tall" viewBox="-2 0 334 642" role="img" aria-label="{alt}">{ARW}' + \
        lab(76, 18, t["you"] + ": " + t["task"]) + arr("M76 26V50") + box(0, 54, 200, 84, *t["chat"]) + arr("M76 142V186", True) + \
        box(0, 190, 200, 84, *t["ag"]) + arr("M200 212H304V350") + lab(210, 204, t["ask"], "start") + arr("M240 354V260H204") + lab(212, 243, t["act"], "start") + \
        box(140, 354, 190, 84, *t["cl"]) + arr("M235 438V466") + f'<rect class="ex" x="140" y="470" width="190" height="40"/><text x="235" y="496" text-anchor="middle" font-size="17">{t["m"]}</text>' + \
        arr("M112 274V552") + lab(105, 322, t["cmd"], "end") + arr("M22 556V278") + lab(30, 500, t["res"], "start") + \
        box(0, 556, 150, 84, *t["tools"]) + box(166, 556, 164, 84, t["mem"][0], t["facts"]) + arr("M190 552V532H128V278", True) + \
        (num(236, 74, 1, 188, 90) + num(172, 164, 2, 156, 202) + num(196, 326, 3, 184, 366) + num(66, 532, 4, 52, 568) + num(312, 532, 5, 304, 568) if n else "") + "</svg>"
    svg.i += 2
    return wide.replace("m@", f"m{svg.i}") + tall.replace("m@", f"m{svg.i+1}")
svg.i = 0

def dim(d):
    x = lambda y: 6 + (y - 1998) * (1168 / 28)
    o = '<svg class="wide" viewBox="0 0 1180 92" aria-hidden="true">' + ARW.replace("m@", "md")
    for a, b, *_ in reversed(d["jobs"]):
        o += f'<path class="l" style="stroke-width:1.2" d="M{x(a)} 14V84"/><path class="l" d="M{x(a)+2} 46H{x(b)-2}" marker-end="url(#md)" marker-start="url(#md)"/><text class="b" x="{(x(a)+x(b))/2}" y="34" text-anchor="middle" font-size="20">{b-a}</text><text class="s" x="{x(a)+6}" y="82" font-size="16">{a}</text>' if a != 2017 else \
             f'<path class="l" style="stroke-width:1.2" d="M{x(a)} 14V60"/><path class="l" d="M{x(a)+2} 46H{x(b)-2}"/><text class="b" x="{(x(a)+x(b))/2}" y="34" text-anchor="middle" font-size="20">1</text>'
    return o + f'<path class="l" style="stroke-width:1.2" d="M{x(2026)} 14V84"/></svg>'

def shell(d, title, body, cls, alt):
    nav = "".join(f'<a href="{d["home"] if cls else ""}{h}">{t}</a>' for t, h in d["nav"])
    return f'''<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>{title}</title><style>{CSS}</style></head><body><a class="skip" href="#main">{d['skip']}</a><div class="sheet {cls}"><header><b><a href="{d['home']}">{d['name']}</a> <a class="ds" href="#contact">{d['demo_s']}</a></b><nav>{nav}</nav>{alt}</header><main id="main">{body}</main><footer id="contact"><p>{d['demo']}</p><a href="https://mazurov.net/contact">{d['contact_addr']}</a><a href="{CV}">{d['cv']} ({d['cv_note']})</a></footer></div></body></html>'''

def home(d):
    l = d["lang"]; f, s = d["name"].split()
    rows = "".join(f'<tr><td><a href="case.html">{t}</a></td><td>{x}</td><td class="n">{st}</td><td class="n">{w}</td></tr>' for t, x, w, st in d["plist"])
    heads = ("Проект", "Что делает", "Технологии", "Когда") if l == "ru" else ("Project", "What it does", "Technology", "When")
    jobs = "".join(f'<li>{y}<b>{r}</b><span>{x}</span></li>' for _, _, y, r, x in reversed(d["jobs"]))
    sk = "".join(f'<div><h3>{g}</h3><ul>' + "".join(f"<li>{n}<i>{y}</i></li>" for n, y in it) + "</ul></div>" for g, it in d["sk"])
    L = ("Что умею", "Где", "Языки", "Устройство AI-агента на Go. Как он работает, рассказано на странице проекта.") if l == "ru" else ("Experience", "Where", "Languages", "How the AI agent in Go is built. The project page explains how it works.")
    if l == "ru": L = ("Опыт",) + L[1:]
    body = f'''<div class="top"><div class="who"><h1>{f}<br>{s}</h1><p class="role">{d['role']}</p><p class="lead">{d['lead']} {d['status']}.</p></div>
<figure class="draw"><a href="case.html" aria-label="{d['open']}: {d['plist'][0][0]}">{svg(l, L[3], False)}</a><figcaption>{L[3]}</figcaption></figure></div>
<div class="block"><div><span class="lab">{L[0]}</span><dd>{d['exp_short']}</dd></div><div><span class="lab">{L[1]}</span><dd>{d['place']}</dd></div><div><span class="lab">{L[2]}</span><dd>{d['langs']}</dd></div><a href="{CV}">{d['cv']}<small>{d['cv_note']}</small></a><a href="https://mazurov.net/contact">{d['contact']}<small>{d['contact_addr']}</small></a></div>
<section id="projects"><h2>{d['projects']}</h2><table><thead><tr>{"".join(f"<th>{h}</th>" for h in heads)}</tr></thead><tbody>{rows}</tbody></table></section>
<section id="experience" class="dim"><h2>{d['experience']}</h2>{dim(d)}<ul class="jobs">{jobs}</ul></section>
<section id="skills"><h2>{d['skills']}</h2><p class="note">{d['skills_note']}. <a href="#">{d['more_skills']}</a></p><div class="skills">{sk}</div></section>'''.replace("<dd>", "<b>").replace("</dd>", "</b>")
    return shell(d, f"{d['name']}, {d['role_plain']}", body, "", f'<a href="{d["alt"]}" lang="{d["other"]}">{d["switch"]}</a>')

def study():
    c = case; d = ru
    ul = lambda x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
    facts = "".join(f'<div><span class="lab">{a}</span><b>{b}</b></div>' for a, b in c["facts"])
    parts = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in c["parts"])
    res = "".join(f'<tr><td>{a}</td><td class="n"><strong>{b}</strong></td><td>{x}</td></tr>' for a, b, x in c["results"])
    body = f'''<div class="intro"><div><h1>{c['title']}</h1><p>{c['summary']}</p></div><div class="facts" style="padding:0">{facts}<a href="{REPO}">{c['code']}</a></div></div>
<div class="arch"><figure>{svg('ru', c['alt'], True)}</figure><div class="spec"><h2>{c['h'][2]}</h2><ol>{parts}</ol></div></div>
<div class="two"><section><h2>{c['h'][0]}</h2>{"".join(f"<p>{p}</p>" for p in c['problem'])}</section><section><h2>{c['h'][1]}</h2>{ul(c['approach'])}</section></div>
<section class="res"><h2>{c['h'][3]}</h2><p class="note">{c['results_note']}</p><table><tbody>{res}</tbody></table></section>
<div class="two"><section><h2>{c['h'][4]}</h2>{ul(c['limits'])}</section></div>'''
    return shell(d, f"{c['title']}: {d['name']}", body, "case", '<a href="#" lang="en">English</a>')

pages = {"home.html": lambda: home(ru), "home-en.html": lambda: home(en), "case.html": study}
