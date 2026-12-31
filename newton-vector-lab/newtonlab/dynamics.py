"""Newton's laws problems solved step by step.

Each function returns a :class:`~newtonlab.solution.Solution`: print it to see the
working, or read the numbers from it (``sol.a``, ``sol.T``, ...).

Conventions: SI units, angles in degrees, g = 9.8 m/s² unless you pass another value.
Bodies start at rest; friction is "static until it slips, then kinetic".
"""
from __future__ import annotations

import math

from .solution import Solution

G = 9.8


def _sin(d):
    return math.sin(math.radians(d))


def _cos(d):
    return math.cos(math.radians(d))


def block_on_incline(m: float, alpha: float, mu_s: float = 0.0, mu_k: float | None = None,
                     push: float = 0.0, push_angle: float = 0.0, g: float = G) -> Solution:
    """A block of mass ``m`` on a slope of angle ``alpha``.

    An optional force ``push`` acts up the slope at ``push_angle`` above the slope surface.
    Works out the normal reaction, whether the block moves, the friction and the acceleration.
    Positive acceleration means up the slope.
    """
    mu_k = mu_s if mu_k is None else mu_k
    s = Solution(f"Block of {m:g} kg on a {alpha:g}° slope (μs = {mu_s:g}, μk = {mu_k:g})")
    s.step("Take axes along the slope (up = +) and perpendicular to it.")
    W = m * g
    s.step(f"Weight W = mg = {m:g} × {g:g} = {W:.4g} N. Along the slope: W sin α = {W*_sin(alpha):.4g} N (down). Into the slope: W cos α = {W*_cos(alpha):.4g} N.")
    Pp, Pn = push * _cos(push_angle), push * _sin(push_angle)
    if push:
        s.step(f"Push P = {push:g} N at {push_angle:g}° to the slope: P cos φ = {Pp:.4g} N up the slope, P sin φ = {Pn:.4g} N away from the slope.")
    N = W * _cos(alpha) - Pn
    s.step(f"No motion perpendicular to the slope, so N = W cos α{' − P sin φ' if push else ''} = {N:.4g} N.")
    if N < 0:
        s.step("N would be negative: the push lifts the block off the slope, so the model no longer applies.")
        s.set("N", N, "N")
        s.set("lifts_off", True)
        return s
    s.set("N", N, "N")
    D = Pp - W * _sin(alpha)
    s.step(f"Net force along the slope without friction (up = +): D = {'P cos φ − ' if push else '−'}W sin α = {D:.4g} N.")
    FL = mu_s * N
    s.step(f"Limiting friction F_L = μs N = {mu_s:g} × {N:.4g} = {FL:.4g} N.")
    if abs(D) <= FL + 1e-12:
        s.step(f"|D| = {abs(D):.4g} N ≤ F_L, so static friction balances it: f = {abs(D):.4g} N and the block stays at rest.")
        s.set("moves", False)
        s.set("friction", abs(D), "N")
        s.set("a", 0.0, "m/s²")
        return s
    direction = 1 if D > 0 else -1
    fk = mu_k * N
    a = (D - direction * fk) / m
    s.step(f"|D| > F_L, so the block slides {'up' if direction > 0 else 'down'} the slope and kinetic friction f = μk N = {fk:.4g} N acts {'down' if direction > 0 else 'up'} the slope.")
    s.step(f"Newton's second law along the slope: a = (D ∓ f)/m = ({D:.4g} {'−' if direction > 0 else '+'} {fk:.4g}) / {m:g} = {a:.4g} m/s².")
    s.set("moves", True)
    s.set("friction", fk, "N")
    s.set("a", a, "m/s²")
    return s


def angle_of_repose(mu_s: float) -> Solution:
    """The steepest slope on which a block can rest: tan α = μs (mass cancels)."""
    s = Solution(f"Angle of repose for μs = {mu_s:g}")
    s.step("At the point of slipping: mg sin α = μs N = μs mg cos α.")
    s.step("Cancel mg: tan α = μs. The mass and g do not matter.")
    a = math.degrees(math.atan(mu_s))
    s.step(f"α = tan⁻¹({mu_s:g}) = {a:.4g}°")
    s.set("alpha", a, "°")
    return s


def atwood(m1: float, m2: float, g: float = G) -> Solution:
    """Atwood machine: two masses on a light string over a frictionless pulley.

    Positive ``a`` means m1 goes down.
    """
    s = Solution(f"Atwood machine with m1 = {m1:g} kg and m2 = {m2:g} kg")
    s.step("For m1 (down +): m1 g − T = m1 a.   For m2 (up +): T − m2 g = m2 a.")
    s.step("Add the two equations to remove T: (m1 − m2) g = (m1 + m2) a.")
    a = (m1 - m2) * g / (m1 + m2)
    s.step(f"a = (m1 − m2) g / (m1 + m2) = ({m1:g} − {m2:g}) × {g:g} / {m1 + m2:g} = {a:.4g} m/s²")
    T = 2 * m1 * m2 * g / (m1 + m2)
    s.step(f"T = m2(g + a) = 2 m1 m2 g / (m1 + m2) = {T:.4g} N")
    s.set("a", a, "m/s²")
    s.set("T", T, "N")
    return s


def table_and_hanging(m_table: float, m_hang: float, mu_s: float = 0.0, mu_k: float | None = None,
                      g: float = G) -> Solution:
    """A block on a horizontal table tied over a pulley at the edge to a hanging mass."""
    mu_k = mu_s if mu_k is None else mu_k
    s = Solution(f"{m_table:g} kg on a table pulled by a hanging {m_hang:g} kg")
    pull, FL = m_hang * g, mu_s * m_table * g
    s.step(f"Pull of the hanging mass m_h g = {pull:.4g} N. Limiting friction μs m_t g = {FL:.4g} N.")
    if pull <= FL + 1e-12:
        s.step("The pull does not exceed limiting friction, so nothing moves: T = m_h g.")
        s.set("moves", False)
        s.set("a", 0.0, "m/s²")
        s.set("T", pull, "N")
        return s
    s.step("Table block: T − μk m_t g = m_t a.   Hanging block: m_h g − T = m_h a.")
    a = (m_hang - mu_k * m_table) * g / (m_table + m_hang)
    s.step(f"Add: a = (m_h − μk m_t) g / (m_t + m_h) = {a:.4g} m/s²")
    T = m_hang * (g - a)
    s.step(f"T = m_h (g − a) = {T:.4g} N")
    s.set("moves", True)
    s.set("a", a, "m/s²")
    s.set("T", T, "N")
    return s


def incline_and_hanging(m_slope: float, alpha: float, m_hang: float, mu_s: float = 0.0,
                        mu_k: float | None = None, g: float = G) -> Solution:
    """A block on a slope tied over a pulley at the top to a hanging mass.

    Positive ``a`` means the hanging mass goes down (the block moves up the slope).
    """
    mu_k = mu_s if mu_k is None else mu_k
    s = Solution(f"{m_slope:g} kg on a {alpha:g}° slope tied to a hanging {m_hang:g} kg")
    down_slope = m_slope * g * _sin(alpha)
    N = m_slope * g * _cos(alpha)
    D = m_hang * g - down_slope
    s.step(f"Driving force without friction: m_h g − m_s g sin α = {m_hang*g:.4g} − {down_slope:.4g} = {D:.4g} N.")
    FL = mu_s * N
    s.step(f"Normal reaction N = m_s g cos α = {N:.4g} N, limiting friction μs N = {FL:.4g} N.")
    if abs(D) <= FL + 1e-12:
        s.step("Friction can hold it: the system stays at rest.")
        s.set("moves", False)
        s.set("a", 0.0, "m/s²")
        s.set("T", m_hang * g, "N")
        return s
    d = 1 if D > 0 else -1
    a = (D - d * mu_k * N) / (m_slope + m_hang)
    s.step(f"It moves with the hanging mass going {'down' if d > 0 else 'up'}; kinetic friction μk N = {mu_k*N:.4g} N opposes.")
    s.step(f"a = (D ∓ μk N) / (m_s + m_h) = {a:.4g} m/s²")
    T = m_hang * (g - a)
    s.step(f"T = m_h (g − a) = {T:.4g} N")
    s.set("moves", True)
    s.set("a", a, "m/s²")
    s.set("T", T, "N")
    return s


def two_blocks_opposing_forces(m1: float, F1: float, angle1: float, m2: float, F2: float, angle2: float,
                               mu: float = 0.0, g: float = G) -> Solution:
    """Two blocks joined by a light string on a horizontal floor.

    F1 pulls m1 one way (angle1 above the horizontal) and F2 pulls m2 the other way
    (angle2 above the horizontal). Positive ``a`` is in the direction of F1.
    With ``mu`` > 0, kinetic friction acts on both (normal reactions are reduced by
    the upward components of the forces). Assumes the system moves.
    """
    s = Solution(f"Blocks {m1:g} kg and {m2:g} kg pulled apart by {F1:g} N at {angle1:g}° and {F2:g} N at {angle2:g}°")
    h1, h2 = F1 * _cos(angle1), F2 * _cos(angle2)
    s.step(f"Horizontal components: F1 cos θ1 = {h1:.4g} N, F2 cos θ2 = {h2:.4g} N (opposite way).")
    total = h1 - h2
    fr = 0.0
    if mu:
        N1 = m1 * g - F1 * _sin(angle1)
        N2 = m2 * g - F2 * _sin(angle2)
        fr = mu * (N1 + N2)
        s.step(f"Normal reactions N1 = m1 g − F1 sin θ1 = {N1:.4g} N, N2 = m2 g − F2 sin θ2 = {N2:.4g} N; total friction μ(N1+N2) = {fr:.4g} N.")
    d = 1 if total >= 0 else -1
    a = (total - d * fr) / (m1 + m2)
    s.step(f"Whole system: (F1 cos θ1 − F2 cos θ2 ∓ friction) = (m1 + m2) a  ⇒  a = {a:.4g} m/s²")
    f1 = mu * (m1 * g - F1 * _sin(angle1)) if mu else 0.0
    T = h1 - d * f1 - m1 * a
    s.step(f"Block 1 alone: F1 cos θ1 − T {'− f1 ' if mu else ''}= m1 a  ⇒  T = {T:.4g} N")
    s.set("a", a, "m/s²")
    s.set("T", T, "N")
    return s


def lift(m: float, a: float, g: float = G) -> Solution:
    """Apparent weight (scale reading) in a lift accelerating upward at ``a`` (negative = downward)."""
    s = Solution(f"Person of {m:g} kg in a lift with acceleration {a:g} m/s² (up +)")
    s.step("Forces on the person: R up, mg down. Newton's second law: R − mg = ma.")
    R = m * (g + a)
    s.step(f"R = m(g + a) = {m:g}({g:g} + {a:g}) = {R:.4g} N  (scale reads {R/g:.4g} kg)")
    if R <= 0:
        s.step("R ≤ 0: the person is in free fall (weightless) or would leave the floor.")
    s.set("R", R, "N")
    s.set("reading_kg", R / g, "kg")
    return s


def _first_positive_root(a: float, b: float, c: float) -> float:
    """Smallest positive root of a t² + b t + c = 0 (linear if a = 0)."""
    if abs(a) < 1e-15:
        if b == 0:
            raise ValueError("no solution")
        roots = [-c / b]
    else:
        disc = b * b - 4 * a * c
        if disc < 0:
            raise ValueError("this motion never reaches that position")
        r = math.sqrt(disc)
        roots = [(-b - r) / (2 * a), (-b + r) / (2 * a)]
    pos = sorted(x for x in roots if x > 1e-12)
    if not pos:
        raise ValueError("no positive time solves this")
    return pos[0]


def kinematics(u: float | None = None, v: float | None = None, a: float | None = None,
               t: float | None = None, s: float | None = None) -> Solution:
    """Solve the SUVAT equations given any three of u, v, a, t, s."""
    known = {k: val for k, val in dict(u=u, v=v, a=a, t=t, s=s).items() if val is not None}
    if len(known) != 3:
        raise ValueError("give exactly three of u, v, a, t, s")
    sol = Solution("Equations of motion with " + ", ".join(f"{k} = {val:g}" for k, val in known.items()))
    sol.step("v = u + at,   s = ut + ½at²,   v² = u² + 2as,   s = ½(u + v)t")
    U, V, A, T, S = u, v, a, t, s
    missing = set("uvats") - set(known)
    if missing == {"v", "s"}:
        V = U + A * T; S = U * T + 0.5 * A * T * T
        sol.step(f"v = u + at = {V:.4g};  s = ut + ½at² = {S:.4g}")
    elif missing == {"v", "t"}:
        T = _first_positive_root(0.5 * A, U, -S)
        V = U + A * T
        sol.step(f"s = ut + ½at² is a quadratic in t; its first positive root is t = {T:.4g};  v = u + at = {V:.4g}")
    elif missing == {"a", "s"}:
        A = (V - U) / T; S = 0.5 * (U + V) * T
        sol.step(f"a = (v − u)/t = {A:.4g};  s = ½(u + v)t = {S:.4g}")
    elif missing == {"a", "t"}:
        T = 2 * S / (U + V); A = (V - U) / T
        sol.step(f"t = 2s/(u + v) = {T:.4g};  a = (v − u)/t = {A:.4g}")
    elif missing == {"u", "s"}:
        U = V - A * T; S = 0.5 * (U + V) * T
        sol.step(f"u = v − at = {U:.4g};  s = ½(u + v)t = {S:.4g}")
    elif missing == {"u", "t"}:
        T = _first_positive_root(0.5 * A, -V, S)
        U = V - A * T
        sol.step(f"Put u = v − at into s = ut + ½at²: s = vt − ½at², first positive root t = {T:.4g};  u = v − at = {U:.4g}")
    elif missing == {"u", "a"}:
        U = 2 * S / T - V; A = (V - U) / T
        sol.step(f"u = 2s/t − v = {U:.4g};  a = (v − u)/t = {A:.4g}")
    elif missing == {"v", "a"}:
        A = 2 * (S - U * T) / (T * T); V = U + A * T
        sol.step(f"a = 2(s − ut)/t² = {A:.4g};  v = u + at = {V:.4g}")
    elif missing == {"t", "s"}:
        T = (V - U) / A; S = (V * V - U * U) / (2 * A)
        sol.step(f"t = (v − u)/a = {T:.4g};  s = (v² − u²)/(2a) = {S:.4g}")
    elif missing == {"u", "v"}:
        U = (S - 0.5 * A * T * T) / T; V = U + A * T
        sol.step(f"u = (s − ½at²)/t = {U:.4g};  v = u + at = {V:.4g}")
    for k, val in zip("uvats", (U, V, A, T, S)):
        sol.set(k, val)
    return sol
