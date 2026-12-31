"""Command line interface:  python -m physgen --help"""
from __future__ import annotations

import argparse
import random
import sys

from .core import generate, topic_names
from .render import LABELS, to_html, to_json, to_markdown, to_text


def _parse_number(text: str) -> float:
    text = text.strip().replace(",", "").translate(str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789"))
    return float(text)


def quiz(args) -> int:
    lang = args.lang
    probs = generate(args.topic, args.n, args.difficulty, args.seed)
    score = total = 0
    for i, p in enumerate(probs, 1):
        print(f"\n{LABELS[lang]['q']} {i}/{len(probs)}: {p.title[lang]}\n{p.question[lang]}\n")
        for a in p.answers:
            total += 1
            prompt = f"  {a.name[lang]} ({a.symbol}, {a.unit}) = " if a.unit else f"  {a.name[lang]} ({a.symbol}) = "
            try:
                reply = input(prompt)
            except EOFError:
                print()
                return 0
            try:
                ok = p.check(a.symbol, _parse_number(reply), args.tolerance)
            except ValueError:
                ok = False
            score += ok
            print("    ✓" if ok else f"    ✗  {a.symbol} = {a.value:.4g} {a.unit}")
        print("\n  " + "\n  ".join(f"{j}. {s[lang]}" for j, s in enumerate(p.steps, 1)))
    print(f"\nScore: {score}/{total}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="physgen", description="Generate HSC physics problems with step-by-step solutions.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("-t", "--topic", default="mixed", help="topic key (see 'list') or 'mixed'")
        p.add_argument("-n", type=int, default=5, help="number of problems (default 5)")
        p.add_argument("-d", "--difficulty", type=int, choices=(1, 2, 3), default=2)
        p.add_argument("-s", "--seed", type=int, default=None, help="same seed, same problems")
        p.add_argument("-l", "--lang", choices=("en", "bn"), default="en", help="English or Bengali")

    sub.add_parser("list", help="show the topics").add_argument("-l", "--lang", choices=("en", "bn"), default="en")
    g = sub.add_parser("generate", help="print problems")
    common(g)
    g.add_argument("-f", "--format", choices=("text", "md", "html", "json"), default="text")
    g.add_argument("--no-solutions", action="store_true", help="questions only (text and md)")
    g.add_argument("-o", "--out", help="write to this file instead of the screen")
    q = sub.add_parser("quiz", help="answer problems in the terminal and get marked")
    common(q)
    q.add_argument("--tolerance", type=float, default=0.02, help="relative tolerance (default 2%%)")

    args = ap.parse_args(argv)
    try:
        return _run(args)
    except KeyError as exc:
        print(f"error: {exc.args[0]}", file=sys.stderr)
        return 2


def _run(args) -> int:
    if args.cmd == "list":
        for k, name in topic_names(args.lang).items():
            print(f"  {k:<20} {name}")
        return 0
    if args.cmd == "quiz":
        return quiz(args)

    seed = args.seed if args.seed is not None else random.randrange(10000, 99999)
    probs = generate(args.topic, args.n, args.difficulty, seed)
    if args.format == "text":
        out = to_text(probs, args.lang, not args.no_solutions)
    elif args.format == "md":
        out = to_markdown(probs, args.lang, not args.no_solutions)
    elif args.format == "html":
        out = to_html(probs, args.lang, seed)
    else:
        out = to_json(probs)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(out)
        print(f"Wrote {len(probs)} problems to {args.out} (seed {seed})", file=sys.stderr)
    else:
        print(out)
    return 0
