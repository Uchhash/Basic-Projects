"""A small container that keeps the answer *and* the working together."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Solution:
    """Result of a solver: named values plus the step-by-step working.

    Values can be read like attributes (``sol.a``) or like a dict (``sol["a"]``).
    ``print(sol)`` shows the full working, the way it would be written in an exam script.
    """

    title: str
    values: dict = field(default_factory=dict)
    steps: list = field(default_factory=list)
    units: dict = field(default_factory=dict)

    def step(self, text: str) -> None:
        self.steps.append(text)

    def set(self, name: str, value: float, unit: str = "") -> float:
        self.values[name] = value
        if unit:
            self.units[name] = unit
        return value

    def __getattr__(self, name):
        values = self.__dict__.get("values", {})
        if name in values:
            return values[name]
        raise AttributeError(name)

    def __getitem__(self, name):
        return self.values[name]

    def answer(self) -> str:
        parts = []
        for k, v in self.values.items():
            if isinstance(v, bool) or isinstance(v, str):
                parts.append(f"{k} = {v}")
            else:
                unit = self.units.get(k, "")
                sep = "" if unit in ("°", "") else " "
                parts.append(f"{k} = {v:.4g}{sep}{unit}")
        return ", ".join(parts)

    def explain(self) -> str:
        lines = [self.title, "=" * len(self.title)]
        lines += [f"{i}. {s}" for i, s in enumerate(self.steps, 1)]
        lines.append("Answer: " + self.answer())
        return "\n".join(lines)

    __str__ = explain

    def _repr_markdown_(self) -> str:  # pretty output in Jupyter
        body = "\n".join(f"{i}. {s}" for i, s in enumerate(self.steps, 1))
        return f"**{self.title}**\n\n{body}\n\n**Answer:** {self.answer()}"
