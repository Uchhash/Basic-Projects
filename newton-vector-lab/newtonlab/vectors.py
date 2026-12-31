"""Vectors for physics, with the working shown.

Everything here is plain Python (no NumPy needed) so students can read the code.
Angles are in degrees at the user level, because that is how textbook problems are set.
"""
from __future__ import annotations

import math
from typing import Iterable, Sequence

from .solution import Solution


class Vector:
    """A 2D or 3D vector.

    >>> a = Vector(3, 4)
    >>> abs(a)
    5.0
    >>> a + Vector(1, -1)
    Vector(4, 3)
    """

    __slots__ = ("c",)

    def __init__(self, *components: float):
        if len(components) == 1 and isinstance(components[0], (list, tuple)):
            components = tuple(components[0])
        if len(components) not in (2, 3):
            raise ValueError("a Vector needs 2 or 3 components")
        self.c = tuple(float(x) for x in components)

    # ----- construction -----
    @classmethod
    def polar(cls, magnitude: float, angle_deg: float) -> "Vector":
        """2D vector of given magnitude at ``angle_deg`` measured anticlockwise from +x."""
        t = math.radians(angle_deg)
        return cls(magnitude * math.cos(t), magnitude * math.sin(t))

    # ----- basics -----
    @property
    def x(self) -> float:
        return self.c[0]

    @property
    def y(self) -> float:
        return self.c[1]

    @property
    def z(self) -> float:
        return self.c[2] if len(self.c) == 3 else 0.0

    def _match(self, other: "Vector"):
        a, b = self.c, other.c
        n = max(len(a), len(b))
        return a + (0.0,) * (n - len(a)), b + (0.0,) * (n - len(b))

    def __add__(self, other):
        a, b = self._match(other)
        return Vector(*(p + q for p, q in zip(a, b)))

    def __sub__(self, other):
        a, b = self._match(other)
        return Vector(*(p - q for p, q in zip(a, b)))

    def __mul__(self, k: float):
        return Vector(*(k * p for p in self.c))

    __rmul__ = __mul__

    def __truediv__(self, k: float):
        return Vector(*(p / k for p in self.c))

    def __neg__(self):
        return self * -1

    def __abs__(self) -> float:
        return math.sqrt(sum(p * p for p in self.c))

    magnitude = property(__abs__)

    def __eq__(self, other) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        a, b = self._match(other)
        return all(math.isclose(p, q, rel_tol=1e-9, abs_tol=1e-12) for p, q in zip(a, b))

    def __iter__(self):
        return iter(self.c)

    def __repr__(self) -> str:
        nums = ", ".join(f"{p:.6g}" for p in self.c)
        return f"Vector({nums})"

    # ----- products -----
    def dot(self, other: "Vector") -> float:
        a, b = self._match(other)
        return sum(p * q for p, q in zip(a, b))

    def cross(self, other: "Vector") -> "Vector":
        ax, ay, az = self.x, self.y, self.z
        bx, by, bz = other.x, other.y, other.z
        return Vector(ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx)

    # ----- derived quantities -----
    def unit(self) -> "Vector":
        m = abs(self)
        if m == 0:
            raise ZeroDivisionError("the zero vector has no direction")
        return self / m

    def angle(self) -> float:
        """Direction of a 2D vector in degrees, anticlockwise from +x, in (-180, 180]."""
        return math.degrees(math.atan2(self.y, self.x))

    def angle_with(self, other: "Vector") -> float:
        """Angle between two vectors in degrees, from cos θ = A·B / (|A||B|)."""
        cos_t = self.dot(other) / (abs(self) * abs(other))
        return math.degrees(math.acos(max(-1.0, min(1.0, cos_t))))

    def component_along(self, direction: "Vector") -> float:
        """Scalar projection of this vector on ``direction``: A cos θ = A·B̂."""
        return self.dot(direction.unit())

    def projection_on(self, direction: "Vector") -> "Vector":
        """Vector projection of this vector on ``direction``."""
        u = direction.unit()
        return u * self.dot(u)


# ---------------------------------------------------------------------------
# Worked-solution helpers
# ---------------------------------------------------------------------------

def resultant(magnitude_a: float, magnitude_b: float, angle_deg: float) -> Solution:
    """Resultant of two vectors P and Q with angle α between them (law of parallelogram).

    R² = P² + Q² + 2PQ cos α, and the resultant makes angle θ with P where
    tan θ = Q sin α / (P + Q cos α).
    """
    P, Q, a = magnitude_a, magnitude_b, math.radians(angle_deg)
    s = Solution(f"Resultant of P = {P:g} and Q = {Q:g} at {angle_deg:g}°")
    s.step("Parallelogram law: R² = P² + Q² + 2PQ cos α")
    R = math.sqrt(P * P + Q * Q + 2 * P * Q * math.cos(a))
    s.step(f"R² = {P:g}² + {Q:g}² + 2({P:g})({Q:g})cos {angle_deg:g}° = {R*R:.4g}, so R = {R:.4g}")
    theta = math.degrees(math.atan2(Q * math.sin(a), P + Q * math.cos(a)))
    s.step(f"Direction: tan θ = Q sin α / (P + Q cos α) = {Q*math.sin(a):.4g} / {P + Q*math.cos(a):.4g}, so θ = {theta:.4g}° from P")
    s.set("R", R)
    s.set("theta", theta, "°")
    return s


def resolve(magnitude: float, angle_deg: float, axis: str = "horizontal") -> Solution:
    """Split a force into two perpendicular components.

    ``axis="horizontal"``: angle measured from the horizontal, components (F cos θ, F sin θ).
    """
    t = math.radians(angle_deg)
    s = Solution(f"Resolving {magnitude:g} at {angle_deg:g}° to the {axis}")
    fx, fy = magnitude * math.cos(t), magnitude * math.sin(t)
    s.step(f"Component along the {axis}: F cos θ = {magnitude:g} cos {angle_deg:g}° = {fx:.4g}")
    s.step(f"Component perpendicular to it: F sin θ = {magnitude:g} sin {angle_deg:g}° = {fy:.4g}")
    s.step(f"Check: √({fx:.4g}² + {fy:.4g}²) = {math.hypot(fx, fy):.4g} = F")
    s.set("parallel", fx)
    s.set("perpendicular", fy)
    return s


def add_forces(forces: Iterable[tuple[float, float]]) -> Solution:
    """Net force from a list of (magnitude, angle_deg) pairs, by adding components."""
    forces = list(forces)
    s = Solution(f"Net force of {len(forces)} forces by components")
    total = Vector(0, 0)
    for i, (F, ang) in enumerate(forces, 1):
        v = Vector.polar(F, ang)
        s.step(f"F{i} = {F:g} at {ang:g}° → ({v.x:.4g}, {v.y:.4g})")
        total = total + v
    s.step(f"ΣFx = {total.x:.4g}, ΣFy = {total.y:.4g}")
    s.step(f"|R| = √(ΣFx² + ΣFy²) = {abs(total):.4g}, direction = atan2(ΣFy, ΣFx) = {total.angle():.4g}°")
    s.set("Rx", total.x)
    s.set("Ry", total.y)
    s.set("R", abs(total))
    s.set("angle", total.angle(), "°")
    return s


def work_done(force: Vector, displacement: Vector) -> Solution:
    """Work W = F · s, with the angle between them."""
    s = Solution("Work done by a constant force, W = F · s")
    W = force.dot(displacement)
    s.step(f"F = {force}, s = {displacement}")
    s.step("W = FxSx + FySy + FzSz = " + " + ".join(f"({p:g})({q:g})" for p, q in zip(*force._match(displacement))) + f" = {W:.4g} J")
    if abs(force) and abs(displacement):
        s.step(f"Equivalently W = Fs cos θ with θ = {force.angle_with(displacement):.4g}°")
    s.set("W", W, "J")
    return s


def torque(r: Vector, force: Vector) -> Solution:
    """Torque τ = r × F (3D cross product)."""
    s = Solution("Torque τ = r × F")
    t = r.cross(force)
    s.step(f"r = {r}, F = {force}")
    s.step("τ = (r_y F_z − r_z F_y, r_z F_x − r_x F_z, r_x F_y − r_y F_x)")
    s.step(f"τ = {t}, |τ| = {abs(t):.4g} N·m")
    s.set("tau_x", t.x)
    s.set("tau_y", t.y)
    s.set("tau_z", t.z)
    s.set("tau", abs(t), "N·m")
    return s


def parallelogram_area(a: Sequence[float], b: Sequence[float]) -> float:
    """Area of the parallelogram spanned by a and b, |a × b|."""
    return abs(Vector(*a).cross(Vector(*b)))
