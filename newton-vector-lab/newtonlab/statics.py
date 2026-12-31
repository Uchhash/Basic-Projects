"""Equilibrium problems: forces that balance."""
from __future__ import annotations

import math

from .solution import Solution
from .vectors import Vector


def two_strings(weight: float, angle1: float, angle2: float) -> Solution:
    """A weight hanging from two strings that make ``angle1`` and ``angle2`` with the horizontal.

    Resolving horizontally and vertically (or Lami's theorem) gives
    T1 = W cos θ2 / sin(θ1 + θ2),  T2 = W cos θ1 / sin(θ1 + θ2).
    """
    s = Solution(f"Weight {weight:g} N held by strings at {angle1:g}° and {angle2:g}° to the horizontal")
    t1, t2 = math.radians(angle1), math.radians(angle2)
    s.step("Horizontal: T1 cos θ1 = T2 cos θ2.   Vertical: T1 sin θ1 + T2 sin θ2 = W.")
    s.step("Solve the pair: T1 = W cos θ2 / sin(θ1 + θ2), T2 = W cos θ1 / sin(θ1 + θ2).")
    den = math.sin(t1 + t2)
    T1, T2 = weight * math.cos(t2) / den, weight * math.cos(t1) / den
    s.step(f"T1 = {weight:g} cos {angle2:g}° / sin {angle1 + angle2:g}° = {T1:.4g} N")
    s.step(f"T2 = {weight:g} cos {angle1:g}° / sin {angle1 + angle2:g}° = {T2:.4g} N")
    net = Vector.polar(T1, 180 - angle1) + Vector.polar(T2, angle2) + Vector(0, -weight)
    s.step(f"Check: the three forces add to ({net.x:.2g}, {net.y:.2g}) ≈ 0 ✓")
    s.set("T1", T1, "N")
    s.set("T2", T2, "N")
    return s


def lami(forces_angles: tuple[float, float, float], known_force: float, known_index: int = 0) -> Solution:
    """Lami's theorem: for three forces in equilibrium, P/sin α = Q/sin β = R/sin γ,
    where each angle is the one *opposite* that force (between the other two forces).

    ``forces_angles`` = (α, β, γ) in degrees, which must add to 360°.
    """
    a = forces_angles
    if not math.isclose(sum(a), 360, abs_tol=1e-6):
        raise ValueError("the three angles between the forces must add to 360°")
    s = Solution("Lami's theorem")
    s.step("P / sin α = Q / sin β = R / sin γ")
    k = known_force / math.sin(math.radians(a[known_index]))
    s.step(f"Common ratio = {known_force:g} / sin {a[known_index]:g}° = {k:.4g}")
    names = ["P", "Q", "R"]
    for i, ang in enumerate(a):
        val = k * math.sin(math.radians(ang))
        s.step(f"{names[i]} = {k:.4g} × sin {ang:g}° = {val:.4g}")
        s.set(names[i], val)
    return s
