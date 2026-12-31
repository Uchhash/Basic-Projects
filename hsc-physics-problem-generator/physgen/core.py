"""Core pieces: the Problem record, number formatting and the topic registry."""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field
from typing import Callable, Dict, List

LANGS = ("en", "bn")
G = 9.8



def fmt(x: float, sig: int = 3) -> str:
    """Format a number for a problem or its working.

    Numbers with a short exact decimal form (the givens, like 2.5 or 30) are printed as they are.
    Anything else is rounded to ``sig`` significant figures, keeping zeros that are significant
    (17.97 → "18.0"). Very large or small numbers use powers of ten (6.9 × 10⁶).
    """
    if x == 0 or not math.isfinite(x):
        return "0" if x == 0 else str(x)
    if abs(x) >= 1e5 or abs(x) < 1e-3:
        m, e = f"{x:.{sig - 1}e}".split("e")
        if "." in m:
            m = m.rstrip("0").rstrip(".")
        sup = str(int(e)).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
        return f"{m} × 10{sup}"
    if abs(round(x, 2) - x) < 1e-12:  # an exact, short number (at most 2 decimals): show it as it is
        s = f"{x:.2f}".rstrip("0").rstrip(".")
        return "0" if s in ("-0", "") else s
    digits = max(sig - int(math.floor(math.log10(abs(x)))) - 1, 0)
    s = f"{x:.{digits}f}"
    return "0" if s.strip("-0.") == "" else s


@dataclass
class Answer:
    symbol: str
    value: float
    unit: str
    name: Dict[str, str]

    def text(self, lang: str = "en") -> str:
        sep = "" if self.unit in ("°", "") else " "
        return f"{self.name[lang]}: {self.symbol} = {fmt(self.value)}{sep}{self.unit}"


@dataclass
class Problem:
    topic: str
    difficulty: int
    title: Dict[str, str]
    question: Dict[str, str]
    steps: List[Dict[str, str]] = field(default_factory=list)
    answers: List[Answer] = field(default_factory=list)
    data: Dict[str, float] = field(default_factory=dict)  # the raw numbers, for checking

    def step(self, en: str, bn: str | None = None) -> None:
        """Add a step of working. Equations are the same in both languages, so ``bn`` defaults to ``en``."""
        self.steps.append({"en": en, "bn": bn if bn is not None else en})

    def answer(self, symbol: str, value: float, unit: str, en: str, bn: str) -> None:
        self.answers.append(Answer(symbol, value, unit, {"en": en, "bn": bn}))

    def check(self, symbol: str, value: float, tolerance: float = 0.02) -> bool:
        """Is ``value`` within ``tolerance`` (relative) of the answer called ``symbol``?"""
        for a in self.answers:
            if a.symbol == symbol:
                ref = a.value
                return abs(value - ref) <= tolerance * max(abs(ref), 1e-9)
        raise KeyError(symbol)

    def to_dict(self) -> dict:
        return {
            "topic": self.topic, "difficulty": self.difficulty, "title": self.title, "question": self.question,
            "steps": self.steps,
            "answers": [{"symbol": a.symbol, "value": a.value, "unit": a.unit, "name": a.name} for a in self.answers],
        }


Generator = Callable[[random.Random, int], Problem]
REGISTRY: Dict[str, dict] = {}


def topic(key: str, en: str, bn: str):
    """Decorator that registers a generator under ``key``."""
    def wrap(fn: Generator) -> Generator:
        REGISTRY[key] = {"fn": fn, "name": {"en": en, "bn": bn}}
        return fn
    return wrap


def nice(rng: random.Random, lo: float, hi: float, step: float = 1.0) -> float:
    """A random 'textbook' number between lo and hi in multiples of ``step``."""
    n = rng.randint(math.ceil(lo / step), math.floor(hi / step))
    return round(n * step, 10)


def generate(topic_key: str | None = None, n: int = 1, difficulty: int = 2, seed: int | None = None) -> List[Problem]:
    """Make ``n`` problems. ``topic_key=None`` or ``"mixed"`` picks topics at random.

    The same seed always gives the same problems, so a teacher can share a worksheet by its seed.
    """
    from . import topics  # noqa: F401  (registers the generators)

    if difficulty not in (1, 2, 3):
        raise ValueError("difficulty must be 1, 2 or 3")
    rng = random.Random(seed)
    keys = sorted(REGISTRY)
    if topic_key not in (None, "mixed") and topic_key not in REGISTRY:
        raise KeyError(f"unknown topic {topic_key!r}; choose from {', '.join(keys)}")
    out = []
    for i in range(n):
        key = rng.choice(keys) if topic_key in (None, "mixed") else topic_key
        out.append(REGISTRY[key]["fn"](rng, difficulty))
    return out


def topic_names(lang: str = "en") -> Dict[str, str]:
    from . import topics  # noqa: F401
    return {k: v["name"][lang] for k, v in sorted(REGISTRY.items())}
