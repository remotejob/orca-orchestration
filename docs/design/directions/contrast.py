"""Prints WCAG 2.2 contrast ratios for every text/background pair in the mockups."""
import re
from a_sheet import CSS as A
from b_route import CSS as B
from c_journal import CSS as C
def lum(h):
    v = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)
def themes(css):
    r = [dict(re.findall(r"--(\w+):(#[0-9A-F]{6})", m)) for m in re.findall(r":root\{([^}]*)\}", css)]
    r = [x for x in r if x]
    return [("light", r[0])] + ([("dark", {**r[0], **r[1]})] if len(r) > 1 else [])
P = {"A": (A, [("ink", "bg", "text"), ("soft", "bg", "secondary text"), ("line", "bg", "role, numbers, lines"), ("ink", "fill", "diagram text"), ("soft", "fill", "diagram notes"), ("btnink", "btn", "buttons")]),
     "B": (B, [("w", "g", "text on green"), ("mint", "g", "secondary on green"), ("w", "g2", "signs"), ("mint", "g2", "sign notes"), ("ink", "y", "CV and contact buttons"), ("ink", "w", "text"), ("soft", "w", "secondary text"), ("ink", "mist", "skill years"), ("y", "g", "line on green")]),
     "C": (C, [("ink", "bg", "text"), ("soft", "bg", "secondary text"), ("link", "bg", "links"), ("cink", "cover", "text on yellow"), ("ink", "fig", "diagram text"), ("soft", "fig", "diagram notes"), ("dink", "deep", "footer")])}
for k, (css, pairs) in P.items():
    for t, v in themes(css):
        for f, b, use in pairs:
            r = ratio(v[f], v[b]); print(f"| {k} {t} | {use} | `{v[f]}` | `{v[b]}` | {r:.1f}:1 |{'' if r >= 4.5 else ' FAIL'}")
