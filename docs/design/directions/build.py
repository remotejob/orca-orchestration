"""Writes the static mockups. Throwaway design files: python3 build.py"""
import importlib, pathlib, sys
here = pathlib.Path(__file__).parent
for mod, out in (("a_sheet", "a-chertezh"), ("b_route", "b-marshrut"), ("c_journal", "c-zhurnal")):
    if not (here / f"{mod}.py").exists(): continue
    m = importlib.import_module(mod); (here / out).mkdir(exist_ok=True)
    for name, page in m.pages.items(): (here / out / name).write_text(page(), encoding="utf-8")
