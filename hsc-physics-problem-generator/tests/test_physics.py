"""Every generator is checked against an independent calculation or a physical law,
for many random seeds and all three difficulty levels."""
import math

import pytest

from physgen import generate, topic_names
from physgen.core import G

SEEDS = range(40)
LEVELS = (1, 2, 3)


def ans(p, sym):
    return next(a.value for a in p.answers if a.symbol == sym)


def problems(topic):
    for d in LEVELS:
        for s in SEEDS:
            yield generate(topic, 1, d, s)[0]


def simulate_vertical(u, h, dt=1e-5):
    """Step a vertical throw from height h until it reaches height 0."""
    y, v, t = h, u, 0.0
    while y > 0 or t == 0:
        y += v * dt - 0.5 * G * dt * dt
        v -= G * dt
        t += dt
    return t, abs(v)


def test_kinematics():
    for p in problems("kinematics"):
        D = p.data
        if p.difficulty == 1:
            assert D["u"] + ans(p, "a") * D["t"] == pytest.approx(D["v"])
            assert D["u"] * D["t"] + 0.5 * ans(p, "a") * D["t"] ** 2 == pytest.approx(ans(p, "s"))
        elif p.difficulty == 2:
            assert D["u"] - D["a"] * ans(p, "t") == pytest.approx(0, abs=1e-9)
            assert D["u"] * ans(p, "t") - 0.5 * D["a"] * ans(p, "t") ** 2 == pytest.approx(ans(p, "s"))
        else:
            # area under the v-t graph equals the distance
            assert 0.5 * ans(p, "t") * ans(p, "v") == pytest.approx(ans(p, "s"))


def test_free_fall_against_simulation():
    for p in list(problems("free_fall"))[::7]:
        u, h = p.data["u"], p.data["h"]
        t, v = simulate_vertical(u, h)
        assert ans(p, "T") == pytest.approx(t, rel=1e-3)
        if p.difficulty != 2:
            assert ans(p, "v") == pytest.approx(v, rel=1e-3)


def test_projectile_against_simulation():
    for p in list(problems("projectile"))[::5]:
        D, dt = p.data, 1e-5
        if p.difficulty == 3:
            x, y, vx, vy = 0.0, D["h"], D["v0"], 0.0
        else:
            th = math.radians(D["theta"])
            x, y, vx, vy = 0.0, 0.0, D["u"] * math.cos(th), D["u"] * math.sin(th)
        t, top = 0.0, y
        while y > 0 or t == 0:
            x += vx * dt; y += vy * dt - 0.5 * G * dt * dt; vy -= G * dt; t += dt
            top = max(top, y)
        assert ans(p, "T") == pytest.approx(t, rel=1e-3)
        assert ans(p, "R") == pytest.approx(x, rel=1e-3)
        if p.difficulty != 3:
            assert ans(p, "H") == pytest.approx(top, rel=1e-3)


def test_projectile_incline_in_horizontal_vertical_axes():
    for p in problems("projectile_incline"):
        a, th, u = math.radians(p.data["alpha"]), math.radians(p.data["theta"]), p.data["u"]
        vx, vy = u * math.cos(th + a), u * math.sin(th + a)
        T = 2 * (vy - vx * math.tan(a)) / G           # where the path meets Y = X tan α
        assert ans(p, "T") == pytest.approx(T)
        assert ans(p, "R") == pytest.approx(vx * T / math.cos(a))
        if p.difficulty >= 2:
            best = max(range(1, 900), key=lambda k: (math.sin(2 * math.radians(k / 10) + a) - math.sin(a)))
            assert ans(p, "θ_best") == pytest.approx(best / 10, abs=0.1)


def test_friction_newton_second_law_and_moves():
    for p in problems("friction"):
        D = p.data
        phi = math.radians(D["phi"])
        N = D["m"] * G - D["F"] * math.sin(phi)
        assert N > 0
        a = ans(p, "a")
        assert a > 0, "the box must actually move"
        assert D["F"] * math.cos(phi) - D["mu"] * N == pytest.approx(D["m"] * a)


def test_incline_energy_matches_kinematics():
    for p in problems("incline"):
        D = p.data
        A = math.radians(D["alpha"])
        assert math.tan(A) > D["mu_s"]           # it really does slide
        # work-energy: ½mv² = mgL sin α − μk mg cos α L
        v_energy = math.sqrt(2 * G * D["L"] * (math.sin(A) - D["mu_k"] * math.cos(A)))
        assert ans(p, "v") == pytest.approx(v_energy)


def test_connected_bodies_each_equation():
    for p in problems("connected"):
        a, T, D = ans(p, "a"), ans(p, "T"), p.data
        if p.difficulty == 1:
            assert D["m1"] * G - T == pytest.approx(D["m1"] * a)
            assert T - D["m2"] * G == pytest.approx(D["m2"] * a)
        else:
            assert T - D["mu"] * D["mt"] * G == pytest.approx(D["mt"] * a)
            assert D["mh"] * G - T == pytest.approx(D["mh"] * a)
            assert a > 0


def test_work_energy_against_newton():
    for p in problems("work_energy"):
        D = p.data
        if p.difficulty == 1:
            assert ans(p, "P") * D["t"] == pytest.approx(D["m"] * G * D["h"])
        else:
            A = math.radians(D["alpha"])
            acc = G * (math.sin(A) - D["mu"] * math.cos(A))
            assert ans(p, "v") == pytest.approx(math.sqrt(2 * acc * D["L"]))


def test_circular():
    for p in problems("circular"):
        D = p.data
        if p.difficulty == 1:
            assert ans(p, "F") == pytest.approx(D["m"] * D["v"] ** 2 / D["r"])
        elif p.difficulty == 2:
            th = math.radians(ans(p, "θ"))
            # with no friction, the horizontal part of N gives exactly mv²/r
            N = G / math.cos(th)                       # per unit mass
            assert N * math.sin(th) == pytest.approx(D["v"] ** 2 / D["r"])
        else:
            assert ans(p, "T") == pytest.approx(6 * D["m"] * G)


def test_momentum_conservation():
    for p in problems("momentum"):
        D = p.data
        before = D["m1"] * D["u1"] + D["m2"] * D["u2"]
        if p.difficulty <= 2:
            assert (D["m1"] + D["m2"]) * ans(p, "v") == pytest.approx(before)
        else:
            v1, v2 = ans(p, "v1"), ans(p, "v2")
            assert D["m1"] * v1 + D["m2"] * v2 == pytest.approx(before)
            ke_before = 0.5 * D["m1"] * D["u1"] ** 2 + 0.5 * D["m2"] * D["u2"] ** 2
            assert 0.5 * D["m1"] * v1 ** 2 + 0.5 * D["m2"] * v2 ** 2 == pytest.approx(ke_before)


def test_gravitation_kepler_third_law():
    GM, RE = 6.67e-11 * 6.0e24, 6.4e6
    for p in problems("gravitation"):
        r = RE + p.data["h"]
        if p.difficulty == 1:
            assert ans(p, "g_h") < 9.82
        else:
            T = ans(p, "T")
            assert T ** 2 == pytest.approx(4 * math.pi ** 2 * r ** 3 / GM)   # Kepler's third law


def test_shm():
    for p in problems("shm"):
        D = p.data
        if p.difficulty == 1:
            assert 2 * math.pi * math.sqrt(ans(p, "L") / G) == pytest.approx(D["T"])
        else:
            assert ans(p, "T") == pytest.approx(2 * math.pi * math.sqrt(D["m"] / D["k"]))
            if p.difficulty == 3:
                assert ans(p, "E") == pytest.approx(0.5 * D["m"] * ans(p, "v_max") ** 2)


def test_every_topic_is_tested():
    tested = {"kinematics", "free_fall", "projectile", "projectile_incline", "friction", "incline", "connected",
              "work_energy", "circular", "momentum", "gravitation", "shm"}
    assert set(topic_names()) == tested
