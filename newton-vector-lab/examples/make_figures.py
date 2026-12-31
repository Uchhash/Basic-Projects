"""Regenerate the pictures used in the README:  python examples/make_figures.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

from newtonlab import Vector
from newtonlab.plotting import acceleration_vs_angle, free_body_incline, vector_addition

out = Path(__file__).resolve().parent.parent / "docs" / "images"
out.mkdir(parents=True, exist_ok=True)
for name, ax in {
    "vector_addition.png": vector_addition(Vector(4, 1), Vector(1.5, 3)),
    "free_body_incline.png": free_body_incline(2, 30, mu_s=0.4, mu_k=0.3),
    "acceleration_vs_angle.png": acceleration_vs_angle(0.5, 0.4),
}.items():
    ax.figure.tight_layout()
    ax.figure.savefig(out / name, dpi=130)
    print("wrote", out / name)
