import math

import pytest

from newtonlab import (Vector, add_forces, angle_of_repose, atwood, block_on_incline, incline_and_hanging,
                       kinematics, lami, lift, resolve, resultant, table_and_hanging, torque,
                       two_blocks_opposing_forces, two_strings, work_done)

approx = pytest.approx


# ---------------- vectors ----------------

def test_vector_basics():
    a, b = Vector(3, 4), Vector(1, 2, 2)
    assert abs(a) == 5
    assert abs(b) == 3
    assert a + Vector(1, 1) == Vector(4, 5)
    assert 2 * a == Vector(6, 8)
    assert a.dot(Vector(-4, 3)) == 0                 # perpendicular
    assert Vector(1, 0, 0).cross(Vector(0, 1, 0)) == Vector(0, 0, 1)
    assert Vector(1, 0).angle_with(Vector(0, 5)) == approx(90)
    assert a.unit() == Vector(0.6, 0.8)


def test_cross_product_is_perpendicular_and_area():
    a, b = Vector(2, -1, 3), Vector(0, 4, 1)
    c = a.cross(b)
    assert c.dot(a) == approx(0, abs=1e-12)
    assert c.dot(b) == approx(0, abs=1e-12)
    # |a × b| = |a||b| sin θ
    theta = math.radians(a.angle_with(b))
    assert abs(c) == approx(abs(a) * abs(b) * math.sin(theta))


def test_resultant_matches_component_addition():
    for P, Q, ang in [(3, 4, 90), (10, 10, 120), (5, 8, 37), (7, 2, 180)]:
        r = resultant(P, Q, ang)
        v = Vector(P, 0) + Vector.polar(Q, ang)
        assert r.R == approx(abs(v), abs=1e-9)
        if abs(v) > 1e-9:
            assert r.theta == approx(v.angle(), abs=1e-9)


def test_resolve_and_add_forces():
    r = resolve(10, 30)
    assert r.parallel == approx(10 * math.sqrt(3) / 2)
    assert r.perpendicular == approx(5)
    s = add_forces([(10, 0), (10, 90), (10 * math.sqrt(2), 225)])
    assert s.R == approx(0, abs=1e-9)


def test_work_and_torque():
    assert work_done(Vector(10, 0), Vector(3, 4)).W == approx(30)
    assert torque(Vector(2, 0, 0), Vector(0, 5, 0)).tau_z == approx(10)


# ---------------- dynamics ----------------

def test_class_problem_tension_example():
    # 5 kg and 3 kg pulled apart by 50 N at 30° and 30 N at 60° (frictionless)
    s = two_blocks_opposing_forces(5, 50, 30, 3, 30, 60)
    assert s.a == approx((25 * math.sqrt(3) - 15) / 8)
    assert s.T == approx(25 * math.sqrt(3) - 5 * s.a)
    assert s.a == approx(3.538, abs=1e-3)
    assert s.T == approx(25.61, abs=1e-2)


def test_two_blocks_tension_consistent_for_both_blocks():
    m1, F1, a1, m2, F2, a2, mu, g = 4, 60, 20, 6, 10, 45, 0.2, 9.8
    s = two_blocks_opposing_forces(m1, F1, a1, m2, F2, a2, mu=mu, g=g)
    # block 2 on its own: T − F2 cos θ2 − f2 = m2 a
    f2 = mu * (m2 * g - F2 * math.sin(math.radians(a2)))
    assert s.T - F2 * math.cos(math.radians(a2)) - f2 == approx(m2 * s.a)


def test_block_static_and_sliding():
    still = block_on_incline(3, 15, mu_s=0.5)
    assert not still.moves and still.a == 0
    assert still.friction == approx(3 * 9.8 * math.sin(math.radians(15)))
    slide = block_on_incline(3, 40, mu_s=0.5, mu_k=0.4)
    expected = -9.8 * (math.sin(math.radians(40)) - 0.4 * math.cos(math.radians(40)))
    assert slide.moves and slide.a == approx(expected)


def test_block_pushed_up_the_slope():
    s = block_on_incline(2, 30, mu_s=0.2, push=30, push_angle=0)
    N = 2 * 9.8 * math.cos(math.radians(30))
    assert s.a == approx((30 - 2 * 9.8 * 0.5 - 0.2 * N) / 2)


def test_frictionless_incline_is_g_sin_alpha():
    for alpha in (10, 30, 60):
        assert block_on_incline(5, alpha).a == approx(-9.8 * math.sin(math.radians(alpha)))


def test_angle_of_repose_is_where_slipping_starts():
    mu = 0.35
    rep = angle_of_repose(mu).alpha
    assert not block_on_incline(1, rep - 0.01, mu_s=mu).moves
    assert block_on_incline(1, rep + 0.01, mu_s=mu).moves


def test_atwood_energy_check():
    m1, m2, g, h = 5, 3, 9.8, 2.0
    s = atwood(m1, m2, g)
    v2_kinematics = 2 * s.a * h
    v2_energy = 2 * (m1 - m2) * g * h / (m1 + m2)  # loss of PE = gain of KE
    assert v2_kinematics == approx(v2_energy)
    assert s.T == approx(m2 * (g + s.a))


def test_table_and_hanging():
    assert not table_and_hanging(10, 2, mu_s=0.3).moves
    s = table_and_hanging(4, 2, mu_s=0.3, mu_k=0.25)
    assert s.a == approx((2 - 0.25 * 4) * 9.8 / 6)


def test_incline_and_hanging_both_directions():
    up = incline_and_hanging(2, 30, 3)
    assert up.a > 0
    down = incline_and_hanging(10, 30, 1)
    assert down.a < 0
    assert down.T == approx(1 * (9.8 - down.a))


def test_lift():
    assert lift(60, 2).R == approx(60 * 11.8)
    assert lift(60, -9.8).R == approx(0)


@pytest.mark.parametrize("given", [
    dict(u=2, a=3, t=4), dict(u=2, a=3, s=32), dict(u=2, v=14, t=4), dict(u=2, v=14, s=32),
    dict(v=14, a=3, t=4), dict(v=14, a=3, s=32), dict(v=14, t=4, s=32), dict(u=2, t=4, s=32),
    dict(u=2, v=14, a=3), dict(a=3, t=4, s=32),
])
def test_kinematics_every_combination(given):
    # the true motion: u = 2, a = 3, t = 4 → v = 14, s = 32
    s = kinematics(**given)
    for k, v in dict(u=2, v=14, a=3, t=4, s=32).items():
        assert s[k] == approx(v), k


def test_kinematics_needs_three():
    with pytest.raises(ValueError):
        kinematics(u=1, v=2)


# ---------------- statics ----------------

def test_two_strings_balance():
    for a1, a2 in [(30, 60), (45, 45), (20, 70), (10, 35)]:
        s = two_strings(100, a1, a2)
        net = Vector.polar(s.T1, 180 - a1) + Vector.polar(s.T2, a2) + Vector(0, -100)
        assert abs(net) == approx(0, abs=1e-9)


def test_lami_agrees_with_two_strings():
    # strings at 30° and 60° to the horizontal: angles between forces are 90°, 120°, 150°
    s = lami((150, 120, 90), known_force=100, known_index=2)   # R (opposite 90°) is the weight
    t = two_strings(100, 30, 60)
    assert sorted([s.P, s.Q]) == approx(sorted([t.T1, t.T2]))


def test_solution_printing():
    text = str(atwood(5, 3))
    assert "Answer:" in text and "a = 2.45" in text
