"""Direction B, «Маршрут»: wayfinding signs and one line that runs through the whole page. One theme."""
from content import CV, REPO, ru, en, case
CSS = """
@font-face{font-family:G;src:url(../fonts/GolosText.woff2);font-weight:400 900}
:root{--g:#0B4A3B;--g2:#0F5D4A;--y:#FFCB2E;--w:#FFFFFF;--mist:#E9F2EE;--ink:#0C241D;--soft:#41594F;--mint:#CFE6DC;--x:76px}
*,*:before{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--w);color:var(--ink);font:400 18px/1.5 G,sans-serif;font-variant-numeric:tabular-nums;position:relative}
a{color:inherit;text-underline-offset:.2em;text-decoration-thickness:2px}:focus-visible{outline:3px solid var(--ink);outline-offset:3px}.field :focus-visible{outline-color:var(--w)}::selection{background:var(--y);color:var(--ink)}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:var(--w);color:var(--ink);padding:8px;z-index:9}
h1,h2,h3,p{margin:0}h1,h2,h3{text-wrap:balance}
.field{background:var(--g);color:var(--w)}
.wrap{max-width:1280px;margin:0 auto;padding:0 56px 0 160px;position:relative}
/* the line */
.wrap:before{content:"";position:absolute;left:var(--x);top:0;bottom:0;width:12px;background:var(--y)}
  .first:before{top:200px}.last:before{bottom:auto;height:74px}
.stop{position:relative}.stop:before{content:"";position:absolute;left:calc(var(--x) - 160px - 14px);top:.06em;width:40px;height:40px;border-radius:50%;background:var(--w);border:8px solid var(--ink)}
.halt{position:relative}.halt:before{content:"";position:absolute;left:calc(var(--x) - 160px + 12px);top:1.1em;width:22px;height:6px;background:var(--y)}
header{display:flex;gap:26px;align-items:center;min-height:76px;margin-left:-84px;font-size:17px}header b{font-size:20px;margin-right:auto}header a{text-decoration:none;padding:11px 0}header a:hover{text-decoration:underline}
.ds{font-size:16px;font-weight:400;color:var(--mint);margin-left:12px;text-decoration:underline!important}.lang{border:2px solid var(--w);border-radius:6px;padding:6px 14px!important}
.hero{display:grid;grid-template-columns:1fr 430px;gap:56px;padding:90px 0 64px;align-items:start}
h1{font-size:84px;line-height:.98;font-weight:800;letter-spacing:-.03em}.hero .stop:before{border-color:var(--g);box-shadow:0 0 0 6px var(--y);top:.35em}
.hero h1.stop:before{top:24px}.lead{font-size:24px;line-height:1.4;margin-top:28px;max-width:26ch}
.meta{color:var(--mint);margin-top:20px;font-size:18px}
.signs{list-style:none;margin:6px 0 0;padding:0;border-radius:10px;overflow:hidden;background:var(--g2)}
.signs a{display:flex;align-items:center;gap:20px;padding:17px 22px;text-decoration:none;font-weight:700;font-size:25px;line-height:1.15;min-height:82px}.signs li+li{border-top:2px solid var(--g)}
.signs small{display:block;font-weight:400;font-size:16px;margin-top:4px;color:var(--mint)}.signs svg{flex:none;width:40px;height:40px}.signs a:hover{background:#13705A}
.signs .go a{background:var(--y);color:var(--ink)}.signs .go small{color:var(--ink)}
section{padding:72px 0 0}h2{font-size:44px;line-height:1.05;font-weight:800;letter-spacing:-.02em;margin-bottom:26px}
.board{list-style:none;margin:0;padding:0}.board li{border-top:2px solid var(--mist);padding:20px 0;display:grid;grid-template-columns:1fr 1.15fr 150px;gap:28px;align-items:start}
.board a{font-weight:700;font-size:22px;line-height:1.25}.board time{color:var(--soft)}.board span{display:block;color:var(--soft)}
.years{list-style:none;margin:0;padding:0}.years li{display:grid;grid-template-columns:190px 1fr;gap:24px;padding:16px 0}.years b{font-size:26px;line-height:1.2;font-weight:800;white-space:nowrap}.years strong{font-size:20px;display:block;line-height:1.3}.years span{color:var(--soft)}
.skills{display:grid;grid-template-columns:repeat(2,1fr);gap:36px 56px}.skills h3{font-size:21px;margin-bottom:10px}.skills p{line-height:1.9}
.skills span{white-space:nowrap;margin-right:14px}.skills i{font-style:normal;font-weight:700;background:var(--mist);border-radius:4px;padding:2px 7px;margin-left:4px}
.note{color:var(--soft);margin:-14px 0 24px}
main .wrap{padding-bottom:88px}.end .wrap{padding-top:56px;padding-bottom:36px}.end h2{font-size:52px}.end .stop:before{border-color:var(--g);box-shadow:0 0 0 6px var(--y)}
.acts{display:flex;gap:14px;flex-wrap:wrap;margin:8px 0 48px}.acts a{padding:15px 24px;border-radius:8px;font-weight:700;font-size:20px;text-decoration:none;border:2px solid var(--w)}.acts a:first-child{background:var(--y);color:var(--ink);border-color:var(--y)}
.demo{color:var(--mint);font-size:16px;max-width:75ch}
/* case */
.case .hero{grid-template-columns:1fr 340px;padding-bottom:52px}.case h1{font-size:66px;max-width:12ch}.case .lead{font-size:21px;max-width:46ch}
.facts{margin:6px 0 0}.facts div{padding:12px 0;border-bottom:2px solid var(--g2)}.facts small{display:block;color:var(--mint);font-size:16px}.facts b{font-size:19px}.facts a{display:block;background:var(--y);color:var(--ink);font-weight:700;font-size:20px;padding:15px 20px;border-radius:8px;text-decoration:none;margin-top:20px}
.txt{max-width:66ch}.txt p+p{margin-top:14px}.txt ul{margin:0;padding-left:20px}.txt li{margin-bottom:10px}
.ring{background:var(--g);color:var(--w);border-radius:12px;padding:28px;margin:0}.ring svg{width:100%;height:auto;display:block}
.parts{list-style:none;margin:24px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:22px;font-size:17px;line-height:1.4}.parts b{display:block;font-size:19px}
.res{display:grid;grid-template-columns:1fr 1fr;gap:0 56px;list-style:none;margin:0;padding:0}.res li{border-top:2px solid var(--mist);padding:18px 0;display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:baseline}.res b{font-size:30px;font-weight:800;white-space:nowrap}
svg text{font-family:G,sans-serif;fill:#fff}svg .b{font-weight:800}svg .m{fill:var(--mint)}
.tall{display:none!important}
@media(max-width:760px){:root{--x:16px}body{font-size:17px}.wrap{padding:0 18px 0 54px}.wrap:before{width:8px}.first:before{top:176px}.last:before{height:66px}
.stop:before{left:calc(var(--x) - 54px - 10px);width:28px;height:28px;border-width:6px;top:.12em}.halt:before{left:calc(var(--x) - 54px + 8px);width:14px;height:5px;top:1.15em}
header{flex-wrap:wrap;margin-left:-36px;gap:0 16px;padding-top:12px}header{gap:0 8px}header b{flex:1 1 0;font-size:17px;white-space:nowrap}.ds{margin-left:6px;font-size:15px}.lang{padding:6px 10px!important;font-size:16px}header nav{order:3;width:100%;display:flex;justify-content:space-between}
.hero,.case .hero{grid-template-columns:1fr;gap:28px;padding:40px 0 36px}h1{font-size:47px}.case h1{font-size:42px}.hero h1.stop:before{top:10px;box-shadow:0 0 0 4px var(--y)}.lead,.case .lead{font-size:20px;margin-top:18px}.meta{margin-top:14px;font-size:17px}
.signs a{font-size:21px;min-height:64px;padding:12px 16px;gap:14px}.signs svg{width:32px;height:32px}
section{padding-top:54px}h2{font-size:33px}.board li{grid-template-columns:1fr;gap:6px;padding:16px 0}.board a{font-size:20px}.years li{grid-template-columns:1fr;gap:4px}.years b{font-size:22px}.skills,.res{grid-template-columns:1fr}.res li{grid-template-columns:96px 1fr}.res b{font-size:25px}
main .wrap{padding-bottom:60px}.end h2{font-size:38px}.acts a{width:100%}.ring{margin-left:-54px;margin-right:-18px;border-radius:0;padding:24px 18px;position:relative}.wide{display:none!important}.tall{display:block!important}.parts{grid-template-columns:1fr;gap:14px}}
@media(min-width:761px){header nav{display:flex;gap:26px}}
"""
A = '<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="5"><path d="{}"/></svg>'
DOWN, RIGHT, SAVE = A.format("M20 5V34M8 22 20 34 32 22"), A.format("M5 20H34M22 8 34 20 22 32"), A.format("M20 4V26M10 17 20 27 30 17M5 36H35")

def st(x, y, t, s, a="start", dx=30, dy=0):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="#0C241D" stroke-width="7"/><text class="b" x="{x+dx}" y="{y+dy}" font-size="26" text-anchor="{a}">{t}</text><text class="m" x="{x+dx}" y="{y+dy+24}" font-size="17" text-anchor="{a}">{s}</text>'
def tri(x, y, r): return f'<path fill="#0C241D" transform="translate({x} {y}) rotate({r})" d="M-9 -8 9 0 -9 8z"/>'
def ring(alt):
    Y = 'fill="none" stroke="#FFCB2E" stroke-width="12"'
    wide = f'<svg class="wide" viewBox="0 0 980 440" role="img" aria-label="{alt}"><path {Y} d="M40 220H470"/><circle cx="620" cy="220" r="150" {Y}/><path {Y} stroke-dasharray="18 12" d="M470 220V400H330"/>' + \
        st(40, 220, "Вы", "пишете задачу", dx=-14, dy=-54) + st(240, 220, "Чат", "спрашивает разрешение", "middle", 0, 50) + st(470, 220, "Агент", "ведёт цикл", "end", -30, -54) + \
        st(620, 70, "Модель", "решает, что делать", dx=26, dy=-34) + st(770, 220, "Инструменты", "выполняют команду", dx=30, dy=0) + st(620, 370, "Результат", "возвращается к модели", dx=34, dy=22) + \
        st(330, 400, "Память", "факты между запусками", "end", -30, 0) + tri(514, 114, -45) + tri(726, 114, 45) + tri(726, 326, 135) + tri(514, 326, 225) + \
        '<text class="b" x="620" y="216" text-anchor="middle" font-size="24">По кругу</text><text class="m" x="620" y="242" text-anchor="middle" font-size="17">не больше 50 шагов</text></svg>'
    tall = f'<svg class="tall" viewBox="0 0 354 640" role="img" aria-label="{alt}"><path {Y} d="M24 30V370"/><circle cx="112" cy="370" r="88" {Y}/><path {Y} stroke-dasharray="18 12" d="M24 370V600"/>' + \
        st(24, 30, "Вы", "пишете задачу") + st(24, 125, "Чат", "спрашивает разрешение") + st(24, 370, "Агент", "ведёт цикл", dx=28, dy=-4) + \
        st(112, 282, "Модель", "решает, что делать", dx=22, dy=-32) + st(200, 370, "Инструменты", "запускают bash", dx=22, dy=-4).replace('font-size="26"', 'font-size="17"') + st(112, 458, "Результат", "возвращается к модели", dx=22, dy=36) + st(24, 600, "Память", "факты между запусками") + \
        tri(50, 308, -45) + tri(174, 308, 45) + tri(174, 432, 135) + tri(50, 432, 225) + '</svg>'
    return wide + tall

def shell(d, title, top, body, cls, lang):
    nav = "".join(f'<a href="{d["home"] if cls else ""}{h}">{t}</a>' for t, h in d["nav"])
    return f'''<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>{title}</title><style>{CSS}</style></head><body class="{cls}"><a class="skip" href="#main">{d['skip']}</a>
<div class="field"><div class="wrap first"><header><b><a href="{d['home']}">{d['name']}</a> <a class="ds" href="#contact">{d['demo_s']}</a></b><nav>{nav}</nav>{lang}</header>{top}</div></div><main id="main"><div class="wrap">{body}</div></main>
<footer class="field end" id="contact"><div class="wrap last"><h2 class="stop">{d['contact']}</h2><div class="acts"><a href="https://mazurov.net/contact">{d['contact_addr']}</a><a href="{CV}">{d['cv']} ({d['cv_note']})</a></div><p class="demo">{d['demo']}</p></div></footer></body></html>'''

def projects(d):
    """The final five: gpu-homelab-use replaced the last row of the shared list after B was chosen."""
    new = ("AI-модель на старой видеокарте с 8 ГБ", "Языковая модель работает на домашнем компьютере. Тот же тест проходит за 175 секунд, а в Ollama — за 232.", "декабрь 2026", "Linux, llama.cpp") if d["lang"] == "ru" else \
          ("An AI model on an old 8 GB graphics card", "A language model runs on a home computer. The same test takes 175 seconds, against 232 in Ollama.", "December 2026", "Linux, llama.cpp")
    return [d["plist"][0], new, *d["plist"][1:4]]

def home(d):
    r = d["lang"] == "ru"
    s = [("#projects", DOWN, d["projects"], "Пять проектов 2026 года" if r else "Five projects from 2026", ""), ("#experience", DOWN, d["experience"], "Backend 10 лет, AI 4 года" if r else "Backend 10 years, AI 4 years", ""),
         (CV, SAVE, d["cv"], d["cv_note"], "go"), ("https://mazurov.net/contact", RIGHT, d["contact"], d["contact_addr"], "")]
    signs = "".join(f'<li class="{c}"><a href="{h}">{i}<span>{t}<small>{x}</small></span></a></li>' for h, i, t, x, c in s)
    top = f'''<div class="hero"><div><h1 class="stop">{d['role']}</h1><p class="lead">{d['lead']}</p><p class="meta">{d['status']}. {d['place']}.</p></div><ul class="signs">{signs}</ul></div>'''
    pr = "".join(f'<li class="halt"><a href="case.html">{t}</a><div>{x}</div><div><time>{w}</time><span>{k}</span></div></li>' for t, x, w, k in projects(d))
    jobs = "".join(f"<li class='halt'><b>{y}</b><div><strong>{t}</strong><span>{x}</span></div></li>" for _, _, y, t, x in d["jobs"])
    sk = "".join(f"<div><h3>{g}</h3><p>" + " ".join(f"<span>{n} <i>{y}</i></span>" for n, y in it) + "</p></div>" for g, it in d["sk"])
    sk += f"<div><h3>{d['languages']}</h3><p>{d['langs']}</p></div>"
    body = f'''<section id="projects"><h2 class="stop">{d['projects']}</h2><ul class="board">{pr}</ul></section>
<section id="experience"><h2 class="stop">{d['experience']}</h2><ul class="years">{jobs}</ul></section>
<section id="skills"><h2 class="stop">{d['skills']}</h2><p class="note">{d['skills_note']}. <a href="#">{d['more_skills']}</a></p><div class="skills">{sk}</div></section>'''
    return shell(d, f"{d['name']}, {d['role_plain']}", top, body, "", f'<a class="lang" href="{d["alt"]}" lang="{d["other"]}">{d["switch"]}</a>')

def study():
    c = case; h = c["h"]
    ul = lambda x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
    top = f'''<div class="hero"><div><h1 class="stop">{c['title']}</h1><p class="lead">{c['summary']}</p></div><div class="facts">{"".join(f"<div><small>{a}</small><b>{b}</b></div>" for a, b in c['facts'])}<a href="{REPO}">{c['code']}</a></div></div>'''
    res = "".join(f"<li><b>{b}</b><div>{a}<br>{x}</div></li>" for a, b, x in c["results"])
    body = f'''<section><h2 class="stop">{h[0]}</h2><div class="txt">{"".join(f"<p>{p}</p>" for p in c['problem'])}</div></section>
<section><h2 class="stop">{h[1]}</h2><div class="txt">{ul(c['approach'])}</div></section>
<section><h2 class="stop">{h[2]}</h2><figure class="ring">{ring(c['alt'])}</figure><ul class="parts">{"".join(f"<li><b>{a}</b>{b}</li>" for a, b in c['parts'])}</ul></section>
<section><h2 class="stop">{h[3]}</h2><p class="note">{c['results_note']}</p><ul class="res">{res}</ul></section>
<section><h2 class="stop">{h[4]}</h2><div class="txt">{ul(c['limits'])}</div></section>'''
    return shell(ru, f"{c['title']}: {ru['name']}", top, body, "case", '<a class="lang" href="#" lang="en">English</a>')
pages = {"home.html": lambda: home(ru), "home-en.html": lambda: home(en), "case.html": study}
