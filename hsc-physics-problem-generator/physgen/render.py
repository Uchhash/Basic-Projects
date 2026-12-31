"""Turn problems into text, Markdown, a printable HTML worksheet, or JSON."""
from __future__ import annotations

import html
import json
from typing import List

from .core import Problem, fmt

LABELS = {
    "en": {"q": "Problem", "sol": "Solution", "ans": "Answer", "key": "Answer key", "ws": "Physics practice worksheet",
           "name": "Name", "date": "Date", "seed": "Worksheet code", "diff": "Level", "show": "Show the solution"},
    "bn": {"q": "সমস্যা", "sol": "সমাধান", "ans": "উত্তর", "key": "উত্তরমালা", "ws": "পদার্থবিজ্ঞান অনুশীলনী",
           "name": "নাম", "date": "তারিখ", "seed": "অনুশীলনী কোড", "diff": "স্তর", "show": "সমাধান দেখাও"},
}
STARS = {1: "★", 2: "★★", 3: "★★★"}


def to_text(problems: List[Problem], lang: str = "en", solutions: bool = True) -> str:
    L = LABELS[lang]
    out = []
    for i, p in enumerate(problems, 1):
        out.append(f"{L['q']} {i}  [{p.title[lang]}  {STARS[p.difficulty]}]")
        out.append(p.question[lang])
        if solutions:
            out.append(f"\n{L['sol']}:")
            out += [f"  {j}. {s[lang]}" for j, s in enumerate(p.steps, 1)]
            out.append(f"{L['ans']}: " + "; ".join(a.text(lang) for a in p.answers))
        out.append("")
    return "\n".join(out)


def to_markdown(problems: List[Problem], lang: str = "en", solutions: bool = True, title: str | None = None) -> str:
    L = LABELS[lang]
    out = [f"# {title or L['ws']}", ""]
    for i, p in enumerate(problems, 1):
        out += [f"## {L['q']} {i}: {p.title[lang]} {STARS[p.difficulty]}", "", p.question[lang], ""]
        if solutions:
            out += ["<details>", f"<summary>{L['show']}</summary>", ""]
            out += [f"{j}. {s[lang]}" for j, s in enumerate(p.steps, 1)]
            out += ["", f"**{L['ans']}:** " + "; ".join(a.text(lang) for a in p.answers), "", "</details>", ""]
    return "\n".join(out)


def to_html(problems: List[Problem], lang: str = "en", seed=None, title: str | None = None) -> str:
    """A printable worksheet: questions first, then the answer key with full working on a new page."""
    L = LABELS[lang]
    e = html.escape
    qs, key = [], []
    for i, p in enumerate(problems, 1):
        qs.append(f'<li class="q"><div class="tag">{e(p.title[lang])} <span>{STARS[p.difficulty]}</span></div>'
                  f'<p>{e(p.question[lang])}</p><div class="space"></div></li>')
        steps = "".join(f"<li>{e(s[lang])}</li>" for s in p.steps)
        ans = "<br>".join(e(a.text(lang)) for a in p.answers)
        key.append(f'<li class="k"><b>{L["q"]} {i}</b><ol>{steps}</ol><p class="ans">{ans}</p></li>')
    code = f'<span>{L["seed"]}: {e(str(seed))}</span>' if seed is not None else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{e(title or L['ws'])}</title>
<style>
 body {{ font-family: "Noto Sans", "Noto Sans Bengali", system-ui, sans-serif; max-width: 800px; margin: 32px auto; padding: 0 20px; color: #1b1f2a; line-height: 1.55; }}
 h1 {{ margin-bottom: 4px; }} .meta {{ display: flex; gap: 32px; color: #555; border-bottom: 2px solid #1b1f2a; padding-bottom: 10px; margin-bottom: 20px; }}
 .meta span.line {{ flex: 1; }} ol.problems > li {{ margin-bottom: 18px; }}
 .tag {{ font-size: .85rem; color: #2f6fde; font-weight: 600; }} .tag span {{ color: #e4a21b; }}
 .space {{ height: 110px; border-left: 3px solid #eef0f5; }}
 .key {{ page-break-before: always; }} .k {{ margin-bottom: 14px; }} .k ol {{ margin: 4px 0; }} .ans {{ font-weight: 600; margin: 4px 0; }}
 footer {{ margin-top: 40px; color: #888; font-size: .8rem; }}
 @media print {{ body {{ margin: 0 auto; }} }}
</style></head><body>
<h1>{e(title or L['ws'])}</h1>
<div class="meta"><span class="line">{L['name']}: ____________________</span><span>{L['date']}: __________</span>{code}</div>
<ol class="problems">{''.join(qs)}</ol>
<section class="key"><h2>{L['key']}</h2><ol class="answers" style="list-style:none;padding:0">{''.join(key)}</ol></section>
<footer>Generated with hsc-physics-problem-generator</footer>
</body></html>"""


def to_json(problems: List[Problem]) -> str:
    return json.dumps([p.to_dict() for p in problems], ensure_ascii=False, indent=2)
