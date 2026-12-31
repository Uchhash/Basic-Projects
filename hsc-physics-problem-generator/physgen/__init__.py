"""physgen: an HSC physics problem generator with step-by-step solutions in English and Bengali.

    >>> from physgen import generate
    >>> p = generate("projectile", n=1, difficulty=2, seed=1)[0]
    >>> print(p.question["en"])
"""
from .core import Answer, Problem, generate, topic_names, fmt
from .render import to_html, to_json, to_markdown, to_text
from . import topics  # noqa: F401  (registers the generators)

__version__ = "1.0.0"
__all__ = ["Answer", "Problem", "generate", "topic_names", "fmt", "to_html", "to_json", "to_markdown", "to_text"]
