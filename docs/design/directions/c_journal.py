"""Direction C, «Журнал»: a popular-science magazine. Contents on the cover, terms explained in the margin."""
from content import CV, REPO, ru, en, case
CSS = """
@font-face{font-family:L;src:url(../fonts/Literata.woff2);font-weight:200 900}
:root{--bg:#FBF9FC;--ink:#2C1733;--soft:#66506E;--cover:#EFB93A;--cink:#2C1733;--rule:#D9CEDD;--deep:#4B2458;--dink:#FFFFFF;--fig:#EFE6F2;--link:#6A2C7E}
@media(prefers-color-scheme:dark){:root{--bg:#221127;--ink:#F4ECF6;--soft:#CDB9D4;--cover:#EFB93A;--cink:#2C1733;--rule:#543C5C;--deep:#EFB93A;--dink:#2C1733;--fig:#351D3D;--link:#F3C963}}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:400 19px/1.58 L,serif;font-optical-sizing:auto}
a{color:var(--link);text-underline-offset:.18em;text-decoration-thickness:1px}:focus-visible{outline:3px solid var(--link);outline-offset:3px}::selection{background:var(--cover);color:var(--cink)}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:var(--bg);padding:8px;z-index:9}
h1,h2,h3,p{margin:0}h1,h2,h3{text-wrap:balance;font-weight:700;line-height:1.08}
.cover{display:grid;grid-template-columns:minmax(0,1fr) 520px;min-height:700px}
.mast{background:var(--cover);color:var(--cink);padding:34px 56px 44px;display:flex;flex-direction:column}
.mast .nm{font-size:22px;font-weight:600}.mast h1{font-size:74px;letter-spacing:-.025em;margin:auto 0 0;padding-top:60px;font-weight:800;line-height:1.02}
.mast p{font-size:24px;line-height:1.42;margin-top:26px;max-width:31ch}.mast .st{font-size:19px;margin-top:18px}
.mast .cta{display:flex;gap:26px;align-items:center;margin-top:36px;flex-wrap:wrap}.mast a{color:var(--cink)}.btn{background:#2C1733;color:#fff!important;text-decoration:none;padding:14px 24px;font-weight:600}
.btn:focus-visible,.mast :focus-visible{outline-color:#2C1733}
.ds{font-size:16px;font-weight:400;margin-left:12px;text-decoration:underline!important}.toc{padding:0 56px 30px 48px;display:flex;flex-direction:column}
.bar{display:flex;gap:22px;align-items:center;min-height:92px;font-size:17px;justify-content:flex-end}.bar a{color:var(--ink);text-decoration:none;padding:9px 0}.bar a:hover{text-decoration:underline}
.toc h2{font-size:30px;margin-bottom:8px}.toc ol{list-style:none;margin:0;padding:0}.toc li{border-top:1px solid var(--rule);padding:14px 0 15px}.toc li a{font-size:21px;font-weight:600;line-height:1.3;color:var(--ink)}.toc li p{color:var(--soft);font-size:17px;line-height:1.45;margin-top:4px}
.page{max-width:1168px;margin:0 auto}
.row{display:grid;grid-template-columns:minmax(0,740px) 1fr;gap:72px;padding-top:80px}
h2{font-size:40px;letter-spacing:-.015em;margin-bottom:24px}
.big{font-size:25px;line-height:1.5}
aside{font-size:17px;line-height:1.5;color:var(--soft)}aside b{color:var(--ink);display:block;font-size:19px}aside p+p{margin-top:20px}
.jobs{margin:34px 0 0}.jobs div{display:grid;grid-template-columns:150px 1fr;gap:20px;padding:13px 0;border-top:1px solid var(--rule)}dt{font-weight:600}dd{margin:0}dd span{color:var(--soft);display:block}
.skills{columns:2;column-gap:56px}.skills div{break-inside:avoid;margin-bottom:28px}.skills h3{font-size:21px;margin-bottom:6px}.skills p{line-height:1.6}
footer{background:var(--deep);color:var(--dink);margin-top:96px}footer .page{padding:52px 0 44px;display:grid;grid-template-columns:1fr auto;gap:20px 48px;align-items:end}footer h2{margin:0 0 10px}footer a{color:inherit;font-size:21px}footer p{grid-column:1/-1;font-size:16px;max-width:75ch}footer .l{display:flex;gap:28px;flex-wrap:wrap}footer :focus-visible{outline-color:var(--dink)}
/* article */
.case .bar{max-width:1168px;margin:0 auto}.case .bar b{margin-right:auto;font-size:20px}
.open{background:var(--cover);color:var(--cink)}.open .page{padding:72px 0 60px;display:grid;grid-template-columns:minmax(0,740px) 1fr;gap:72px;align-items:end}.open h1{font-size:72px;font-weight:800;letter-spacing:-.025em;line-height:1.02}.open p{font-size:23px;line-height:1.45;margin-top:26px}
.open dl{margin:0;font-size:17px;line-height:1.4}.open dd{font-weight:600;margin:0 0 14px}.open dt{font-weight:400}.open .btn{display:inline-block;margin-top:6px}
.art p+p{margin-top:16px}.art ul{padding-left:22px;margin:0}.art li{margin-bottom:11px}
figure{margin:80px 0 0;background:var(--fig);padding:48px 0 40px}figure .page>h2{margin-bottom:34px}
.strip{list-style:none;display:grid;grid-template-columns:repeat(5,1fr);gap:26px;margin:0;padding:0;position:relative}.strip svg{width:100%;height:auto;display:block}.strip b{display:block;font-size:20px;line-height:1.25;margin:14px 0 6px}.strip span{font-size:17px;line-height:1.45;color:var(--soft);display:block}
.loop{margin:6px 0 0;display:block;width:100%;height:auto}figcaption{font-size:17px;color:var(--soft);margin-top:18px;max-width:75ch}
.res{width:100%;border-collapse:collapse}.res td{border-top:1px solid var(--rule);padding:14px 16px 14px 0;vertical-align:baseline}.res td:last-child{white-space:nowrap;font-weight:700;font-size:23px;padding-right:0;text-align:right}.res small{display:block;color:var(--soft);font-size:17px}.lead2{margin-bottom:20px}
.i{fill:none;stroke:var(--ink);stroke-width:4;stroke-linejoin:round;stroke-linecap:round}.f{fill:var(--cover)}.pp{fill:var(--bg)}svg text{font-family:L;fill:var(--ink)}.dk{fill:#2C1733}
@media(max-width:760px){body{font-size:18px}.cover{display:block}.mast{padding:20px 20px 32px}.mast h1{font-size:46px;padding-top:44px;margin:0}.mast p{font-size:20px;margin-top:18px}.mast .st{font-size:18px;margin-top:12px}.mast .cta{margin-top:24px;gap:18px}
.ds{font-size:16px;font-weight:400;margin-left:12px;text-decoration:underline!important}.toc{padding:0 20px}.bar{min-height:60px;gap:10px;justify-content:space-between;font-size:17px;flex-wrap:wrap}.page{padding-left:20px;padding-right:20px}.case .bar{padding:8px 20px}.case .bar b{flex:1 0 60%}.case .bar .n{order:3;width:100%;justify-content:space-between}
.row,.open .page,footer .page{grid-template-columns:1fr;gap:28px;padding-left:20px;padding-right:20px}.row{padding-top:56px;padding-left:20px;padding-right:20px}.page .row{padding-left:0;padding-right:0}h2{font-size:32px}.big{font-size:21px}.jobs div{grid-template-columns:1fr;gap:2px}.skills{columns:1}.open .page{padding-top:36px;padding-bottom:36px}.open h1{font-size:44px}.open p{font-size:20px;margin-top:18px}
aside{border-top:1px solid var(--rule);padding-top:18px}.strip{grid-template-columns:1fr;gap:22px}.strip li{display:grid;grid-template-columns:104px 1fr;gap:0 18px;align-items:start}.strip svg{grid-row:1/3}.strip b{margin:4px 0 4px}.loop{display:none}figure{margin-top:56px;padding:36px 0}footer{margin-top:64px}}
.n{display:flex;gap:22px}
"""
def pic(body): return f'<svg viewBox="0 0 200 150" aria-hidden="true">{body}</svg>'
PICS = [
    pic('<circle class="f" cx="66" cy="54" r="26"/><circle class="i" cx="66" cy="54" r="26"/><path class="i" d="M20 136c2-34 22-48 46-48s44 14 46 48"/><path class="pp" d="M112 18h74v44h-44l-14 14V62h-16z"/><path class="i" d="M112 18h74v44h-44l-14 14V62h-16zM126 34h46M126 47h30"/>'),
    pic('<circle class="f" cx="100" cy="75" r="60"/><path class="i" d="M52 46 100 75 148 46M52 104 100 75 148 104M100 16V75V134"/><g class="pp"><circle cx="52" cy="46" r="13"/><circle cx="148" cy="46" r="13"/><circle cx="52" cy="104" r="13"/><circle cx="148" cy="104" r="13"/><circle cx="100" cy="75" r="19"/></g><g class="i"><circle cx="52" cy="46" r="13"/><circle cx="148" cy="46" r="13"/><circle cx="52" cy="104" r="13"/><circle cx="148" cy="104" r="13"/><circle cx="100" cy="75" r="19"/></g>'),
    pic('<rect class="pp" x="16" y="18" width="168" height="114"/><path class="i" d="M16 18h168v114H16zM16 42h168M32 62h92M32 78h60"/><rect class="f" x="32" y="94" width="62" height="24"/><path class="i" d="M32 94h62v24H32zM106 94h62v24h-62zM54 106l7 6 12-13"/>'),
    pic('<rect class="dk" x="16" y="18" width="168" height="114"/><path class="i" d="M16 18h168v114H16z"/><path d="M34 52l18 15-18 15M62 86h36" fill="none" stroke="#EFB93A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'),
    pic('<path class="pp" d="M46 14h76l32 32v90H46z"/><path class="i" d="M46 14h76l32 32v90H46zM122 14v32h32M64 66h72M64 84h72"/><circle class="f" cx="146" cy="116" r="26"/><circle class="i" cx="146" cy="116" r="26"/><path class="i" d="M134 117l9 9 16-19"/>')]
STEPS = [("Вы даёте задачу", "Обычным текстом, в чате."), ("Модель выбирает действие", "Агент спрашивает у неё, что делать дальше."), ("Агент спрашивает разрешение", "В чате, пока вы не разрешите все команды."), ("Команда выполняется", "В командной строке bash."), ("Результат возвращается", "Модель читает его и решает, что дальше.")]

def end(d): return f'''<footer id="contact"><div class="page"><div><h2>{d['contact']}</h2><div class="l"><a href="https://mazurov.net/contact">{d['contact_addr']}</a><a href="{CV}">{d['cv']} ({d['cv_note']})</a></div></div><p>{d['demo']}</p></div></footer>'''
def doc(d, title, body, cls): return f'''<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>{title}</title><style>{CSS}</style></head><body class="{cls}"><a class="skip" href="#main">{d['skip']}</a>{body}{end(d)}</body></html>'''

def home(d):
    r = d["lang"] == "ru"; low = lambda s: s
    nav = "".join(f'<a href="{h}">{t}</a>' for t, h in d["nav"][1:]) + f'<a href="{d["alt"]}" lang="{d["other"]}"><u>{d["switch"]}</u></a>'
    toc = "".join(f'<li><a href="case.html">{t}</a><p>{x} {k}, {w}.</p></li>' for t, x, w, k in d["plist"])
    jobs = "".join(f"<div><dt>{y}</dt><dd>{t}<span>{x}</span></dd></div>" for _, _, y, t, x in d["jobs"])
    yrs = (lambda n: f"{n}&nbsp;" + ("год" if n == 1 else "года" if n < 5 else "лет")) if r else (lambda n: f"{n}&nbsp;" + ("year" if n == 1 else "years"))
    sk = "".join(f"<div><h3>{g}</h3><p>" + ", ".join(f"{n} ({yrs(y)})" for n, y in it) + "</p></div>" for g, it in d["sk"])
    terms = [("AI-агент", "Программа, в которой языковая модель не только отвечает текстом, но и выполняет действия."), ("Fine-tuning", "Дообучение готовой модели на своих данных."), ("Backend", "Часть сервиса, которая работает на сервере и не видна пользователю.")] if r else \
            [("AI agent", "A program in which a language model does not only answer in text but also takes actions."), ("Fine-tuning", "Further training of an existing model on your own data."), ("Backend", "The part of a service that runs on a server, out of the user's sight.")]
    t = "".join(f"<p><b>{a}</b>{b}</p>" for a, b in terms)
    body = f'''<main id="main"><div class="cover"><div class="mast"><p class="nm" style="margin:0">{d['name']} <a class="ds" href="#contact">{d['demo_s']}</a></p><h1>{d['role']}</h1><p>{d['lead']}</p><p class="st">{d['status']}. {d['place']}.</p><div class="cta"><a class="btn" href="{CV}">{d['cv']} ({d['cv_note']})</a><a href="https://mazurov.net/contact">{d['contact']}</a></div></div>
<div class="toc" id="projects"><nav class="bar">{nav}</nav><h2>{d['projects']}</h2><ol>{toc}</ol></div></div>
<div class="page"><section class="row" id="experience"><div><h2>{d['experience']}</h2><p class="big">{d['about']}</p><dl class="jobs">{jobs}</dl></div><aside>{t}</aside></section>
<section class="row" id="skills"><div><h2>{d['skills']}</h2><div class="skills">{sk}</div><p><a href="#">{d['more_skills']}</a></p></div><aside><p><b>{d['languages']}</b>{d['langs']}</p></aside></section></div></main>'''
    return doc(d, f"{d['name']}, {d['role_plain']}", body, "")

def study():
    c = case; d = ru; h = c["h"]
    ul = lambda x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
    nav = "".join(f'<a href="home.html{a}">{t}</a>' for t, a in d["nav"])
    strip = "".join(f"<li>{p}<b>{a}</b><span>{b}</span></li>" for p, (a, b) in zip(PICS, STEPS))
    res = "".join(f"<tr><td>{a}<small>{x}</small></td><td>{b}</td></tr>" for a, b, x in c["results"])
    body = f'''<div class="bar"><b>{d['name']} <a class="ds" href="#contact">{d['demo_s']}</a></b><nav class="n">{nav}</nav><a href="#" lang="en"><u>English</u></a></div><main id="main"><div class="open"><div class="page"><div><h1>{c['title']}</h1><p>{c['summary']}</p></div><div><dl>{"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in c['facts'])}</dl><a class="btn" href="{REPO}">{c['code']}</a></div></div></div>
<div class="page art"><section class="row"><div><h2>{h[0]}</h2><p class="big">{c['problem'][0]}</p></div><aside><p><b>AI-агент</b>{c['problem'][1].replace("AI-агент — это программа", "Программа")}</p></aside></section></div>
<figure><div class="page"><h2>{h[2]}</h2><ol class="strip">{strip}</ol><svg class="loop" viewBox="0 0 1168 60" aria-hidden="true"><path class="i" d="M1066 6V40H350V10M338 22 350 8 362 22"/></svg><figcaption>Шаги со второго по пятый повторяются по кругу, не больше 50 раз. Факты, которые нужны между запусками, агент хранит в отдельных файлах. Клиент модели работает с OpenAI и Anthropic API.</figcaption></div></figure>
<div class="page art"><section class="row"><div><h2>{h[1]}</h2>{ul(c['approach'])}</div><aside><p><b>Контекст</b>Объём текста, который модель видит сразу.</p><p><b>bash</b>Командная строка Linux и macOS.</p></aside></section>
<section class="row"><div><h2>{h[3]}</h2><p class="lead2">{c['results_note']}</p><table class="res"><tbody>{res}</tbody></table></div><aside><p><b>Бенчмарк</b>Сравнение по одинаковым правилам с большим числом повторов.</p></aside></section>
<section class="row"><div><h2>{h[4]}</h2>{ul(c['limits'])}</div><aside><p><b>Песочница</b>Изолированная среда, где программа не может повредить остальную систему.</p></aside></section></div></main>'''
    return doc(d, f"{c['title']}: {d['name']}", body, "case")
pages = {"home.html": lambda: home(ru), "home-en.html": lambda: home(en), "case.html": study}
