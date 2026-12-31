"""Pictures for the ideas (needs matplotlib: ``pip install matplotlib``)."""
from __future__ import annotations

import math

from .dynamics import block_on_incline
from .vectors import Vector

try:
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Rectangle
except ImportError as exc:  # pragma: no cover
    raise ImportError("newtonlab.plotting needs matplotlib: pip install matplotlib") from exc


def _arrow(ax, start, vec, color, label=None, **kw):
    ax.annotate("", xy=(start[0] + vec.x, start[1] + vec.y), xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2, mutation_scale=16, **kw))
    if label:
        ax.text(start[0] + vec.x * 1.05, start[1] + vec.y * 1.05, label, color=color, fontsize=11,
                ha="left" if vec.x >= 0 else "right", va="bottom" if vec.y >= 0 else "top")


def vector_addition(a: Vector, b: Vector, ax=None, show_parallelogram: bool = True):
    """Draw A, B and A + B with the triangle (and parallelogram) law."""
    ax = ax or plt.subplots(figsize=(5, 5))[1]
    r = a + b
    _arrow(ax, (0, 0), a, "tab:blue", "A")
    _arrow(ax, (a.x, a.y), b, "tab:orange", "B")
    if show_parallelogram:
        _arrow(ax, (0, 0), b, "tab:orange", None, alpha=0.35, linestyle="--")
        _arrow(ax, (b.x, b.y), a, "tab:blue", None, alpha=0.35, linestyle="--")
    _arrow(ax, (0, 0), r, "tab:green", f"A + B  (|R| = {abs(r):.3g})")
    pts = [(0, 0), (a.x, a.y), (b.x, b.y), (r.x, r.y)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    pad = 0.15 * max(max(xs) - min(xs), max(ys) - min(ys), 1)
    ax.set_xlim(min(xs) - pad, max(xs) + pad)
    ax.set_ylim(min(ys) - pad, max(ys) + pad)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.axhline(0, color="k", lw=0.6)
    ax.axvline(0, color="k", lw=0.6)
    ax.set_title("Triangle and parallelogram law")
    return ax


def free_body_incline(m: float, alpha: float, mu_s: float = 0.0, mu_k: float | None = None,
                      push: float = 0.0, push_angle: float = 0.0, g: float = 9.8, ax=None):
    """Free-body diagram of a block on a slope, with arrows drawn to scale."""
    sol = block_on_incline(m, alpha, mu_s, mu_k, push, push_angle, g)
    ax = ax or plt.subplots(figsize=(6, 5))[1]
    t = math.radians(alpha)
    along, normal = Vector(math.cos(t), math.sin(t)), Vector(-math.sin(t), math.cos(t))
    L = 6.0
    ax.add_patch(Polygon([(0, 0), (L * math.cos(t), 0), (L * math.cos(t), L * math.sin(t))], closed=True,
                         color="tan", alpha=0.5))
    c = along * (L * 0.55) + normal * 0.45
    box = Rectangle((c.x - 0.45, c.y - 0.45), 0.9, 0.9, angle=alpha, rotation_point="center",
                    color="steelblue", alpha=0.8)
    ax.add_patch(box)
    W = m * g
    k = 2.2 / W  # metres of arrow per newton
    centre = (c.x, c.y)
    _arrow(ax, centre, Vector(0, -W * k), "black", f"W = {W:.3g} N")
    _arrow(ax, centre, normal * (sol.N * k), "tab:blue", f"N = {sol.N:.3g} N")
    f = sol.values.get("friction", 0.0)
    if f > 1e-9:
        # friction opposes the motion (or the tendency to move)
        d = 1 if (push * math.cos(math.radians(push_angle)) - W * math.sin(t)) > 0 else -1
        _arrow(ax, centre, along * (-d * f * k), "tab:red", f"f = {f:.3g} N")
    if push:
        p = along * math.cos(math.radians(push_angle)) + normal * math.sin(math.radians(push_angle))
        _arrow(ax, centre, p * (push * k), "tab:green", f"P = {push:.3g} N")
    ax.set_aspect("equal")
    ax.set_xlim(-1, L * math.cos(t) + 2.5)
    ax.set_ylim(-2.8, L * math.sin(t) + 2.5)
    ax.axis("off")
    if sol.values.get("moves"):
        state = f"slides {'up' if sol.a > 0 else 'down'} the slope, |a| = {abs(sol.a):.3g} m/s²"
    else:
        state = "stays at rest"
    ax.set_title(f"{m:g} kg on a {alpha:g}° slope (μs = {mu_s:g}): {state}")
    return ax


def acceleration_vs_angle(mu_s: float, mu_k: float | None = None, g: float = 9.8, ax=None):
    """How the acceleration of a block released on a slope depends on the angle.

    It is zero until tan α = μs (the angle of repose), then jumps up because
    kinetic friction is smaller than limiting friction.
    """
    mu_k = mu_s if mu_k is None else mu_k
    ax = ax or plt.subplots(figsize=(6, 4))[1]
    angles = [i * 0.25 for i in range(0, 361)]
    acc = [-block_on_incline(1, a, mu_s, mu_k, g=g).a for a in angles]  # down the slope = +
    ax.plot(angles, acc, lw=2, label="a down the slope")
    ax.plot(angles, [g * math.sin(math.radians(a)) for a in angles], "--", alpha=0.6, label="no friction: g sin α")
    rep = math.degrees(math.atan(mu_s))
    ax.axvline(rep, color="tab:red", ls=":", label=f"angle of repose {rep:.1f}°")
    ax.set_xlabel("slope angle α (°)")
    ax.set_ylabel("acceleration (m/s²)")
    ax.set_title(f"Block released on a slope, μs = {mu_s:g}, μk = {mu_k:g}")
    ax.grid(alpha=0.3)
    ax.legend()
    return ax
