"""The problem generators. Each one picks textbook-style numbers, writes the question in
English and Bengali, solves it step by step, and stores the exact answers.

Add a topic by writing a function ``f(rng, difficulty) -> Problem`` and decorating it with
``@topic("key", "English name", "বাংলা নাম")``.
"""
from __future__ import annotations

import math

from .core import G, Problem, fmt, nice, topic

rad = math.radians
deg = math.degrees


# ---------------------------------------------------------------- kinematics
@topic("kinematics", "Motion in a straight line", "সরলরেখায় গতি")
def kinematics(rng, d):
    if d == 1:
        u = nice(rng, 0, 10); v = nice(rng, u + 6, 40); t = nice(rng, 3, 12)
        p = Problem("kinematics", d, {"en": "Accelerating car", "bn": "ত্বরিত গাড়ি"}, {
            "en": f"A car's velocity increases uniformly from {fmt(u)} m/s to {fmt(v)} m/s in {fmt(t)} s. Find its acceleration and the distance it covers in this time.",
            "bn": f"একটি গাড়ির বেগ সুষমভাবে {fmt(t)} s এ {fmt(u)} m/s থেকে {fmt(v)} m/s হয়। গাড়িটির ত্বরণ এবং এই সময়ে অতিক্রান্ত দূরত্ব নির্ণয় করো।"})
        a = (v - u) / t; s = (u + v) / 2 * t
        p.step(f"a = (v − u)/t = ({fmt(v)} − {fmt(u)})/{fmt(t)} = {fmt(a)} m/s²")
        p.step(f"s = ½(u + v)t = ½({fmt(u)} + {fmt(v)})({fmt(t)}) = {fmt(s)} m")
        p.answer("a", a, "m/s²", "Acceleration", "ত্বরণ"); p.answer("s", s, "m", "Distance", "দূরত্ব")
        p.data.update(u=u, v=v, t=t)
        return p
    if d == 2:
        u = nice(rng, 15, 35); a = nice(rng, 2, 8, 0.5)
        p = Problem("kinematics", d, {"en": "Braking distance", "bn": "থামার দূরত্ব"}, {
            "en": f"A driver moving at {fmt(u)} m/s applies the brakes and the car decelerates uniformly at {fmt(a)} m/s². How far does the car travel before it stops, and how long does it take?",
            "bn": f"{fmt(u)} m/s বেগে চলমান একটি গাড়ির চালক ব্রেক চাপলে গাড়িটি {fmt(a)} m/s² সুষম মন্দনে থামে। থামার আগে গাড়িটি কত দূর যাবে এবং কত সময় লাগবে?"})
        s = u * u / (2 * a); t = u / a
        p.step(f"v² = u² − 2as with v = 0  ⇒  s = u²/(2a) = {fmt(u)}²/(2 × {fmt(a)}) = {fmt(s)} m",
               f"v² = u² − 2as, এখানে v = 0  ⇒  s = u²/(2a) = {fmt(u)}²/(2 × {fmt(a)}) = {fmt(s)} m")
        p.step(f"v = u − at with v = 0  ⇒  t = u/a = {fmt(u)}/{fmt(a)} = {fmt(t)} s",
               f"v = u − at, এখানে v = 0  ⇒  t = u/a = {fmt(u)}/{fmt(a)} = {fmt(t)} s")
        p.answer("s", s, "m", "Stopping distance", "থামার দূরত্ব"); p.answer("t", t, "s", "Stopping time", "থামার সময়")
        p.data.update(u=u, a=a)
        return p
    a1 = nice(rng, 1, 4, 0.5); t1 = nice(rng, 5, 15); a2 = nice(rng, 2, 6, 0.5)
    p = Problem("kinematics", d, {"en": "Two-stage journey", "bn": "দুই ধাপের যাত্রা"}, {
        "en": f"A train starts from rest and accelerates at {fmt(a1)} m/s² for {fmt(t1)} s. It then brakes with a uniform deceleration of {fmt(a2)} m/s² until it stops. Find the greatest speed, the total time and the total distance.",
        "bn": f"একটি ট্রেন স্থির অবস্থা থেকে {fmt(a1)} m/s² ত্বরণে {fmt(t1)} s চলে। এরপর {fmt(a2)} m/s² সুষম মন্দনে থেমে যায়। সর্বোচ্চ বেগ, মোট সময় এবং মোট দূরত্ব নির্ণয় করো।"})
    vmax = a1 * t1; t2 = vmax / a2; s1 = 0.5 * a1 * t1 ** 2; s2 = vmax ** 2 / (2 * a2)
    p.step(f"Stage 1: v = a₁t₁ = {fmt(a1)} × {fmt(t1)} = {fmt(vmax)} m/s,  s₁ = ½a₁t₁² = {fmt(s1)} m",
           f"ধাপ ১: v = a₁t₁ = {fmt(a1)} × {fmt(t1)} = {fmt(vmax)} m/s,  s₁ = ½a₁t₁² = {fmt(s1)} m")
    p.step(f"Stage 2: t₂ = v/a₂ = {fmt(t2)} s,  s₂ = v²/(2a₂) = {fmt(s2)} m",
           f"ধাপ ২: t₂ = v/a₂ = {fmt(t2)} s,  s₂ = v²/(2a₂) = {fmt(s2)} m")
    p.step(f"Total: t = t₁ + t₂ = {fmt(t1 + t2)} s,  s = s₁ + s₂ = {fmt(s1 + s2)} m",
           f"মোট: t = t₁ + t₂ = {fmt(t1 + t2)} s,  s = s₁ + s₂ = {fmt(s1 + s2)} m")
    p.step("Check: the area under the v–t graph (a triangle) = ½ × total time × v_max = "
           f"{fmt(0.5 * (t1 + t2) * vmax)} m ✓",
           "যাচাই: v–t লেখের নিচের ক্ষেত্রফল (ত্রিভুজ) = ½ × মোট সময় × v_max = "
           f"{fmt(0.5 * (t1 + t2) * vmax)} m ✓")
    p.answer("v", vmax, "m/s", "Greatest speed", "সর্বোচ্চ বেগ")
    p.answer("t", t1 + t2, "s", "Total time", "মোট সময়")
    p.answer("s", s1 + s2, "m", "Total distance", "মোট দূরত্ব")
    p.data.update(a1=a1, t1=t1, a2=a2)
    return p


# ---------------------------------------------------------------- free fall
@topic("free_fall", "Free fall and vertical throws", "মুক্তভাবে পড়ন্ত বস্তু")
def free_fall(rng, d):
    u = 0.0 if d == 1 else nice(rng, 5, 25)
    h = nice(rng, 10, 80, 5) if d != 2 else 0.0
    if d == 1:
        q_en = f"A stone is dropped from the top of a building {fmt(h)} m high. How long does it take to reach the ground, and how fast is it moving when it lands? (g = 9.8 m/s²)"
        q_bn = f"{fmt(h)} m উঁচু একটি দালানের ছাদ থেকে একটি পাথর ছেড়ে দেওয়া হলো। মাটিতে পৌঁছাতে কত সময় লাগবে এবং মাটি স্পর্শের মুহূর্তে বেগ কত? (g = 9.8 m/s²)"
    elif d == 2:
        q_en = f"A ball is thrown straight up at {fmt(u)} m/s from the ground. Find the greatest height it reaches and the total time before it returns to the ground. (g = 9.8 m/s²)"
        q_bn = f"ভূমি থেকে একটি বল {fmt(u)} m/s বেগে খাড়া উপরের দিকে ছোড়া হলো। বলটির সর্বোচ্চ উচ্চতা এবং ভূমিতে ফিরে আসতে মোট সময় নির্ণয় করো। (g = 9.8 m/s²)"
    else:
        q_en = f"A ball is thrown straight up at {fmt(u)} m/s from the edge of a cliff {fmt(h)} m above the sea. Find the greatest height above the sea, the time until it hits the water, and its speed as it hits the water. (g = 9.8 m/s²)"
        q_bn = f"সমুদ্র থেকে {fmt(h)} m উঁচু একটি খাড়া পাহাড়ের কিনারা থেকে একটি বল {fmt(u)} m/s বেগে খাড়া উপরে ছোড়া হলো। সমুদ্র থেকে সর্বোচ্চ উচ্চতা, পানিতে পড়তে মোট সময় এবং পানি স্পর্শের মুহূর্তে বেগ নির্ণয় করো। (g = 9.8 m/s²)"
    p = Problem("free_fall", d, {"en": "Vertical motion", "bn": "উল্লম্ব গতি"}, {"en": q_en, "bn": q_bn})
    p.step("Take upward as positive, so a = −g = −9.8 m/s².", "উপরের দিক ধনাত্মক ধরি, তাই a = −g = −9.8 m/s²।")
    Hrise = u * u / (2 * G)
    if u:
        p.step(f"At the top v = 0: h_rise = u²/(2g) = {fmt(u)}²/(2 × 9.8) = {fmt(Hrise)} m",
               f"সর্বোচ্চ বিন্দুতে v = 0: h_rise = u²/(2g) = {fmt(u)}²/(2 × 9.8) = {fmt(Hrise)} m")
    # time to reach the level −h: −h = ut − ½gt²  ⇒  ½gt² − ut − h = 0
    T = (u + math.sqrt(u * u + 2 * G * h)) / G
    v_land = math.sqrt(u * u + 2 * G * h)
    if d == 2:
        p.step(f"Back at the start the displacement is 0: 0 = ut − ½gt²  ⇒  t = 2u/g = {fmt(T)} s",
               f"শুরুর বিন্দুতে ফিরে এলে সরণ শূন্য: 0 = ut − ½gt²  ⇒  t = 2u/g = {fmt(T)} s")
        p.answer("H", Hrise, "m", "Greatest height", "সর্বোচ্চ উচ্চতা")
        p.answer("T", T, "s", "Total time", "মোট সময়")
    else:
        p.step(f"Landing: displacement = −{fmt(h)} m, so −{fmt(h)} = {fmt(u)}t − 4.9t²  ⇒  4.9t² − {fmt(u)}t − {fmt(h)} = 0",
               f"পতন: সরণ = −{fmt(h)} m, তাই −{fmt(h)} = {fmt(u)}t − 4.9t²  ⇒  4.9t² − {fmt(u)}t − {fmt(h)} = 0")
        p.step(f"Positive root: t = [u + √(u² + 2gh)]/g = {fmt(T)} s",
               f"ধনাত্মক মূল: t = [u + √(u² + 2gh)]/g = {fmt(T)} s")
        p.step(f"v² = u² + 2gh  ⇒  v = √({fmt(u)}² + 2 × 9.8 × {fmt(h)}) = {fmt(v_land)} m/s")
        if d == 3:
            p.answer("H", h + Hrise, "m", "Greatest height above the sea", "সমুদ্র থেকে সর্বোচ্চ উচ্চতা")
            p.step(f"Greatest height above the sea = {fmt(h)} + {fmt(Hrise)} = {fmt(h + Hrise)} m",
                   f"সমুদ্র থেকে সর্বোচ্চ উচ্চতা = {fmt(h)} + {fmt(Hrise)} = {fmt(h + Hrise)} m")
        p.answer("T", T, "s", "Time to land", "পতনের সময়")
        p.answer("v", v_land, "m/s", "Landing speed", "পতনের বেগ")
    p.data.update(u=u, h=h)
    return p


# ---------------------------------------------------------------- projectile
@topic("projectile", "Projectile motion", "প্রক্ষেপকের গতি")
def projectile(rng, d):
    if d == 3:
        v0 = nice(rng, 8, 30); h = nice(rng, 20, 120, 5)
        p = Problem("projectile", d, {"en": "Thrown horizontally from a cliff", "bn": "পাহাড় থেকে অনুভূমিকভাবে নিক্ষেপ"}, {
            "en": f"A stone is thrown horizontally at {fmt(v0)} m/s from the top of a cliff {fmt(h)} m high. Find the time of flight, how far from the foot of the cliff it lands, and its speed and direction just before landing. (g = 9.8 m/s²)",
            "bn": f"{fmt(h)} m উঁচু একটি পাহাড়ের চূড়া থেকে একটি পাথর {fmt(v0)} m/s বেগে অনুভূমিকভাবে ছোড়া হলো। উড্ডয়নকাল, পাহাড়ের পাদদেশ থেকে পতন বিন্দুর দূরত্ব এবং পতনের ঠিক আগে বেগের মান ও দিক নির্ণয় করো। (g = 9.8 m/s²)"})
        T = math.sqrt(2 * h / G); R = v0 * T; vy = G * T; v = math.hypot(v0, vy); ang = deg(math.atan2(vy, v0))
        p.step(f"Vertical: starts with zero vertical velocity, so h = ½gT²  ⇒  T = √(2h/g) = {fmt(T)} s",
               f"উল্লম্ব: উল্লম্ব আদিবেগ শূন্য, তাই h = ½gT²  ⇒  T = √(2h/g) = {fmt(T)} s")
        p.step(f"Horizontal: constant velocity, so R = v₀T = {fmt(v0)} × {fmt(T)} = {fmt(R)} m",
               f"অনুভূমিক: বেগ ধ্রুব, তাই R = v₀T = {fmt(v0)} × {fmt(T)} = {fmt(R)} m")
        p.step(f"At landing: vₓ = {fmt(v0)} m/s, v_y = gT = {fmt(vy)} m/s, v = √(vₓ² + v_y²) = {fmt(v)} m/s")
        p.step(f"Direction: tan β = v_y/vₓ  ⇒  β = {fmt(ang)}° below the horizontal",
               f"দিক: tan β = v_y/vₓ  ⇒  অনুভূমিকের সাথে নিচের দিকে β = {fmt(ang)}°")
        p.answer("T", T, "s", "Time of flight", "উড্ডয়নকাল"); p.answer("R", R, "m", "Distance from the cliff", "পাদদেশ থেকে দূরত্ব")
        p.answer("v", v, "m/s", "Landing speed", "পতনের বেগ"); p.answer("β", ang, "°", "Angle below horizontal", "অনুভূমিকের সাথে কোণ")
        p.data.update(v0=v0, h=h)
        return p
    u = nice(rng, 10, 40); th = nice(rng, 20, 70, 5)
    p = Problem("projectile", d, {"en": "Projectile on level ground", "bn": "সমতলে প্রক্ষেপক"}, {
        "en": f"A ball is kicked from level ground at {fmt(u)} m/s at {fmt(th)}° above the horizontal. Find the time of flight, the greatest height and the horizontal range. (g = 9.8 m/s²)",
        "bn": f"সমতল ভূমি থেকে একটি বল অনুভূমিকের সাথে {fmt(th)}° কোণে {fmt(u)} m/s বেগে কিক করা হলো। উড্ডয়নকাল, সর্বোচ্চ উচ্চতা ও অনুভূমিক পাল্লা নির্ণয় করো। (g = 9.8 m/s²)"})
    ux, uy = u * math.cos(rad(th)), u * math.sin(rad(th))
    T = 2 * uy / G; H = uy * uy / (2 * G); R = ux * T
    p.step(f"Components: uₓ = u cos θ = {fmt(ux)} m/s, u_y = u sin θ = {fmt(uy)} m/s",
           f"উপাংশ: uₓ = u cos θ = {fmt(ux)} m/s, u_y = u sin θ = {fmt(uy)} m/s")
    p.step(f"T = 2u_y/g = 2 × {fmt(uy)}/9.8 = {fmt(T)} s")
    p.step(f"H = u_y²/(2g) = {fmt(uy)}²/(2 × 9.8) = {fmt(H)} m")
    p.step(f"R = uₓT = u² sin 2θ / g = {fmt(R)} m")
    p.answer("T", T, "s", "Time of flight", "উড্ডয়নকাল"); p.answer("H", H, "m", "Greatest height", "সর্বোচ্চ উচ্চতা")
    p.answer("R", R, "m", "Range", "অনুভূমিক পাল্লা")
    if d == 2:
        other = 90 - th
        p.step(f"Note: θ = {fmt(other)}° gives the same range, because sin 2θ = sin(180° − 2θ).",
               f"লক্ষ করো: θ = {fmt(other)}° কোণেও একই পাল্লা পাওয়া যায়, কারণ sin 2θ = sin(180° − 2θ)।")
    p.data.update(u=u, theta=th)
    return p


@topic("projectile_incline", "Projectile on an inclined plane", "আনত তলে প্রক্ষেপক")
def projectile_incline(rng, d):
    u = nice(rng, 10, 30); a = nice(rng, 10, 30, 5); th = nice(rng, 15, 50, 5)
    while th + a >= 85:
        th -= 5
    p = Problem("projectile_incline", d, {"en": "Projectile up a slope", "bn": "ঢাল বেয়ে উপরে প্রক্ষেপক"}, {
        "en": f"A ball is projected up a hill that slopes at {fmt(a)}° to the horizontal. It leaves the slope at {fmt(u)} m/s at {fmt(th)}° to the slope's surface. Find the time of flight and the distance up the slope at which it lands."
              + (" What launch angle would give the greatest range up the slope, and what is that range?" if d >= 2 else "") + " (g = 9.8 m/s²)",
        "bn": f"অনুভূমিকের সাথে {fmt(a)}° কোণে আনত একটি ঢালে একটি বল ঢালের তলের সাথে {fmt(th)}° কোণে {fmt(u)} m/s বেগে উপরের দিকে ছোড়া হলো। উড্ডয়নকাল এবং ঢাল বরাবর কত দূরে বলটি পড়বে তা নির্ণয় করো।"
              + (" কোন কোণে ছুড়লে ঢাল বরাবর পাল্লা সর্বোচ্চ হবে এবং সেই পাল্লা কত?" if d >= 2 else "") + " (g = 9.8 m/s²)"})
    A, TH = rad(a), rad(th)
    T = 2 * u * math.sin(TH) / (G * math.cos(A))
    R = u * u * (math.sin(2 * TH + A) - math.sin(A)) / (G * math.cos(A) ** 2)
    p.step("Take x′ along the slope and y′ perpendicular to it. Then a_x′ = −g sin α, a_y′ = −g cos α.",
           "x′ অক্ষ ঢাল বরাবর ও y′ অক্ষ ঢালের লম্ব বরাবর নিই। তখন a_x′ = −g sin α, a_y′ = −g cos α।")
    p.step(f"Lands when y′ = 0: T = 2u sin θ / (g cos α) = 2 × {fmt(u)} × sin {fmt(th)}° / (9.8 × cos {fmt(a)}°) = {fmt(T)} s",
           f"y′ = 0 হলে পতন: T = 2u sin θ / (g cos α) = 2 × {fmt(u)} × sin {fmt(th)}° / (9.8 × cos {fmt(a)}°) = {fmt(T)} s")
    p.step(f"R = x′(T) = u²[sin(2θ + α) − sin α]/(g cos²α) = {fmt(u)}²[sin {fmt(2 * th + a)}° − sin {fmt(a)}°]/(9.8 cos²{fmt(a)}°) = {fmt(R)} m")
    p.answer("T", T, "s", "Time of flight", "উড্ডয়নকাল"); p.answer("R", R, "m", "Range up the slope", "ঢাল বরাবর পাল্লা")
    if d >= 2:
        best = 45 - a / 2; Rmax = u * u / (G * (1 + math.sin(A)))
        p.step(f"R is greatest when sin(2θ + α) = 1: θ = 45° − α/2 = {fmt(best)}°,  R_max = u²/(g(1 + sin α)) = {fmt(Rmax)} m",
               f"sin(2θ + α) = 1 হলে R সর্বোচ্চ: θ = 45° − α/2 = {fmt(best)}°,  R_max = u²/(g(1 + sin α)) = {fmt(Rmax)} m")
        p.answer("θ_best", best, "°", "Best launch angle", "সর্বোচ্চ পাল্লার কোণ")
        p.answer("R_max", Rmax, "m", "Greatest range", "সর্বোচ্চ পাল্লা")
    p.data.update(u=u, alpha=a, theta=th)
    return p


# ---------------------------------------------------------------- Newton's laws
@topic("friction", "Newton's second law with friction", "ঘর্ষণসহ নিউটনের দ্বিতীয় সূত্র")
def friction(rng, d):
    m = nice(rng, 2, 20); mu = nice(rng, 0.1, 0.4, 0.05)
    phi = 0.0 if d == 1 else nice(rng, 15, 40, 5)
    F = math.ceil((mu * m * G / (math.cos(rad(phi)) + mu * math.sin(rad(phi)))) * 1.3 / 5) * 5 + nice(rng, 0, 20, 5)
    while F * math.sin(rad(phi)) > 0.7 * m * G:  # keep the box on the floor
        m += 1
        F = math.ceil((mu * m * G / (math.cos(rad(phi)) + mu * math.sin(rad(phi)))) * 1.3 / 5) * 5
    if d == 1:
        q_en = f"A {fmt(m)} kg box is pulled along a rough horizontal floor by a horizontal force of {fmt(F)} N. The coefficient of kinetic friction is {fmt(mu)}. Find the friction force and the acceleration. (g = 9.8 m/s²)"
        q_bn = f"{fmt(m)} kg ভরের একটি বাক্সকে অমসৃণ অনুভূমিক মেঝের উপর দিয়ে {fmt(F)} N অনুভূমিক বল দিয়ে টানা হচ্ছে। গতীয় ঘর্ষণ সহগ {fmt(mu)}। ঘর্ষণ বল ও ত্বরণ নির্ণয় করো। (g = 9.8 m/s²)"
    else:
        q_en = f"A {fmt(m)} kg box is pulled along a rough horizontal floor by a rope that pulls with {fmt(F)} N at {fmt(phi)}° above the horizontal. The coefficient of kinetic friction is {fmt(mu)}. Find the normal reaction, the friction force and the acceleration. (g = 9.8 m/s²)"
        q_bn = f"{fmt(m)} kg ভরের একটি বাক্সকে অমসৃণ অনুভূমিক মেঝের উপর দিয়ে অনুভূমিকের সাথে {fmt(phi)}° কোণে {fmt(F)} N বলে একটি দড়ি দিয়ে টানা হচ্ছে। গতীয় ঘর্ষণ সহগ {fmt(mu)}। অভিলম্ব প্রতিক্রিয়া, ঘর্ষণ বল ও ত্বরণ নির্ণয় করো। (g = 9.8 m/s²)"
    p = Problem("friction", d, {"en": "Pulling a box", "bn": "বাক্স টানা"}, {"en": q_en, "bn": q_bn})
    N = m * G - F * math.sin(rad(phi)); f = mu * N; a = (F * math.cos(rad(phi)) - f) / m
    if phi:
        p.step(f"Resolve the pull: horizontal F cos φ = {fmt(F * math.cos(rad(phi)))} N, vertical F sin φ = {fmt(F * math.sin(rad(phi)))} N",
               f"টানকে বিভাজন করি: অনুভূমিক F cos φ = {fmt(F * math.cos(rad(phi)))} N, উল্লম্ব F sin φ = {fmt(F * math.sin(rad(phi)))} N")
        p.step(f"Vertical balance: N + F sin φ = mg  ⇒  N = {fmt(m * G)} − {fmt(F * math.sin(rad(phi)))} = {fmt(N)} N",
               f"উল্লম্ব সাম্য: N + F sin φ = mg  ⇒  N = {fmt(m * G)} − {fmt(F * math.sin(rad(phi)))} = {fmt(N)} N")
    else:
        p.step(f"Vertical balance: N = mg = {fmt(m)} × 9.8 = {fmt(N)} N", f"উল্লম্ব সাম্য: N = mg = {fmt(m)} × 9.8 = {fmt(N)} N")
    p.step(f"Kinetic friction f = μN = {fmt(mu)} × {fmt(N)} = {fmt(f)} N", f"গতীয় ঘর্ষণ f = μN = {fmt(mu)} × {fmt(N)} = {fmt(f)} N")
    p.step(f"Newton's second law: F cos φ − f = ma  ⇒  a = ({fmt(F * math.cos(rad(phi)))} − {fmt(f)})/{fmt(m)} = {fmt(a)} m/s²",
           f"নিউটনের দ্বিতীয় সূত্র: F cos φ − f = ma  ⇒  a = ({fmt(F * math.cos(rad(phi)))} − {fmt(f)})/{fmt(m)} = {fmt(a)} m/s²")
    if phi:
        p.answer("N", N, "N", "Normal reaction", "অভিলম্ব প্রতিক্রিয়া")
    p.answer("f", f, "N", "Friction force", "ঘর্ষণ বল"); p.answer("a", a, "m/s²", "Acceleration", "ত্বরণ")
    p.data.update(m=m, mu=mu, F=F, phi=phi)
    return p


@topic("incline", "Block on an inclined plane", "আনত তলে ব্লক")
def incline(rng, d):
    m = nice(rng, 1, 10); a_deg = nice(rng, 20, 45, 5)
    mu_s = nice(rng, 0.1, min(0.9, math.tan(rad(a_deg)) - 0.05), 0.05) if d >= 2 else 0.0
    mu_k = round(max(0.05, mu_s - 0.05), 2) if d >= 2 else 0.0
    L = nice(rng, 2, 10)
    fr_en = f" The coefficients of friction are μs = {fmt(mu_s)} and μk = {fmt(mu_k)}." if d >= 2 else " The slope is smooth (no friction)."
    fr_bn = f" স্থিতি ঘর্ষণ সহগ μs = {fmt(mu_s)} এবং গতীয় ঘর্ষণ সহগ μk = {fmt(mu_k)}।" if d >= 2 else " তলটি মসৃণ (ঘর্ষণ নেই)।"
    p = Problem("incline", d, {"en": "Sliding down a slope", "bn": "ঢাল বেয়ে নেমে আসা"}, {
        "en": f"A {fmt(m)} kg block is released from rest on a slope inclined at {fmt(a_deg)}° to the horizontal.{fr_en} Show whether it slides, then find its acceleration and its speed after it has slid {fmt(L)} m. (g = 9.8 m/s²)",
        "bn": f"অনুভূমিকের সাথে {fmt(a_deg)}° কোণে আনত একটি তলে {fmt(m)} kg ভরের একটি ব্লক স্থির অবস্থা থেকে ছেড়ে দেওয়া হলো।{fr_bn} ব্লকটি পিছলে নামবে কি না দেখাও, তারপর এর ত্বরণ এবং {fmt(L)} m নামার পর বেগ নির্ণয় করো। (g = 9.8 m/s²)"})
    A = rad(a_deg)
    down, N = m * G * math.sin(A), m * G * math.cos(A)
    p.step(f"Along the slope: mg sin α = {fmt(down)} N. Normal reaction N = mg cos α = {fmt(N)} N.",
           f"ঢাল বরাবর: mg sin α = {fmt(down)} N। অভিলম্ব প্রতিক্রিয়া N = mg cos α = {fmt(N)} N।")
    if d >= 2:
        p.step(f"Limiting friction μs N = {fmt(mu_s * N)} N < mg sin α, so the block slides (equivalently tan α = {fmt(math.tan(A))} > μs).",
               f"সীমাস্থ ঘর্ষণ μs N = {fmt(mu_s * N)} N < mg sin α, তাই ব্লকটি পিছলে নামবে (অর্থাৎ tan α = {fmt(math.tan(A))} > μs)।")
    acc = G * (math.sin(A) - mu_k * math.cos(A))
    p.step(f"ma = mg sin α − μk mg cos α  ⇒  a = g(sin α − μk cos α) = {fmt(acc)} m/s²  (the mass cancels)",
           f"ma = mg sin α − μk mg cos α  ⇒  a = g(sin α − μk cos α) = {fmt(acc)} m/s²  (ভর বাদ পড়ে যায়)")
    v = math.sqrt(2 * acc * L)
    p.step(f"v² = u² + 2as = 0 + 2 × {fmt(acc)} × {fmt(L)}  ⇒  v = {fmt(v)} m/s")
    p.answer("a", acc, "m/s²", "Acceleration", "ত্বরণ"); p.answer("v", v, "m/s", "Speed", "বেগ")
    p.data.update(m=m, alpha=a_deg, mu_s=mu_s, mu_k=mu_k, L=L)
    return p


@topic("connected", "Connected bodies and pulleys", "সংযুক্ত বস্তু ও কপিকল")
def connected(rng, d):
    if d == 1:
        m1 = nice(rng, 3, 10); m2 = nice(rng, 1, m1 - 1)
        p = Problem("connected", d, {"en": "Atwood machine", "bn": "অ্যাটউড যন্ত্র"}, {
            "en": f"Masses of {fmt(m1)} kg and {fmt(m2)} kg hang on either side of a smooth, light pulley, joined by a light string. Find the acceleration of the masses and the tension in the string. (g = 9.8 m/s²)",
            "bn": f"একটি মসৃণ ও হালকা কপিকলের দুই পাশে হালকা সুতা দিয়ে {fmt(m1)} kg ও {fmt(m2)} kg ভর ঝুলানো আছে। ভরগুলোর ত্বরণ ও সুতার টান নির্ণয় করো। (g = 9.8 m/s²)"})
        a = (m1 - m2) * G / (m1 + m2); T = 2 * m1 * m2 * G / (m1 + m2)
        p.step(f"Heavier mass: m₁g − T = m₁a.  Lighter mass: T − m₂g = m₂a.", f"ভারী ভর: m₁g − T = m₁a।  হালকা ভর: T − m₂g = m₂a।")
        p.step(f"Add: a = (m₁ − m₂)g/(m₁ + m₂) = ({fmt(m1)} − {fmt(m2)}) × 9.8/{fmt(m1 + m2)} = {fmt(a)} m/s²",
               f"যোগ করে: a = (m₁ − m₂)g/(m₁ + m₂) = ({fmt(m1)} − {fmt(m2)}) × 9.8/{fmt(m1 + m2)} = {fmt(a)} m/s²")
        p.step(f"T = m₂(g + a) = {fmt(m2)}(9.8 + {fmt(a)}) = {fmt(T)} N")
        p.data.update(m1=m1, m2=m2)
    else:
        mt = nice(rng, 2, 10); mh = nice(rng, 1, 8); mu = nice(rng, 0, 0.3, 0.05) if d == 3 else 0.0
        while mh <= mu * mt:
            mh += 1
        fr_en = f" The coefficient of kinetic friction between the block and the table is {fmt(mu)}." if mu else " The table is smooth."
        fr_bn = f" ব্লক ও টেবিলের মধ্যে গতীয় ঘর্ষণ সহগ {fmt(mu)}।" if mu else " টেবিলটি মসৃণ।"
        p = Problem("connected", d, {"en": "Block on a table and a hanging mass", "bn": "টেবিলের উপর ব্লক ও ঝুলন্ত ভর"}, {
            "en": f"A {fmt(mt)} kg block on a horizontal table is tied by a light string, passing over a smooth pulley at the edge, to a {fmt(mh)} kg mass hanging freely.{fr_en} Find the acceleration and the tension in the string. (g = 9.8 m/s²)",
            "bn": f"অনুভূমিক টেবিলের উপর রাখা {fmt(mt)} kg ভরের একটি ব্লককে টেবিলের কিনারায় একটি মসৃণ কপিকলের উপর দিয়ে হালকা সুতা দ্বারা {fmt(mh)} kg ভরের একটি ঝুলন্ত বস্তুর সাথে যুক্ত করা হয়েছে।{fr_bn} ত্বরণ ও সুতার টান নির্ণয় করো। (g = 9.8 m/s²)"})
        a = (mh - mu * mt) * G / (mt + mh); T = mh * (G - a)
        p.step(f"Table block: T − μm_t g = m_t a.  Hanging mass: m_h g − T = m_h a.",
               f"টেবিলের ব্লক: T − μm_t g = m_t a।  ঝুলন্ত ভর: m_h g − T = m_h a।")
        p.step(f"Add: a = (m_h − μm_t)g/(m_t + m_h) = ({fmt(mh)} − {fmt(mu * mt)}) × 9.8/{fmt(mt + mh)} = {fmt(a)} m/s²",
               f"যোগ করে: a = (m_h − μm_t)g/(m_t + m_h) = ({fmt(mh)} − {fmt(mu * mt)}) × 9.8/{fmt(mt + mh)} = {fmt(a)} m/s²")
        p.step(f"T = m_h(g − a) = {fmt(mh)}(9.8 − {fmt(a)}) = {fmt(T)} N")
        p.data.update(mt=mt, mh=mh, mu=mu)
    p.answer("a", a, "m/s²", "Acceleration", "ত্বরণ"); p.answer("T", T, "N", "Tension", "টান")
    return p


# ---------------------------------------------------------------- energy
@topic("work_energy", "Work, energy and power", "কাজ, শক্তি ও ক্ষমতা")
def work_energy(rng, d):
    if d == 1:
        m = nice(rng, 50, 500, 10); h = nice(rng, 5, 30); t = nice(rng, 10, 60, 5)
        p = Problem("work_energy", d, {"en": "Power of a motor", "bn": "মোটরের ক্ষমতা"}, {
            "en": f"A motor lifts a {fmt(m)} kg load through a height of {fmt(h)} m at a steady speed in {fmt(t)} s. Find the work done against gravity and the power of the motor. (g = 9.8 m/s²)",
            "bn": f"একটি মোটর {fmt(m)} kg ভরের একটি বোঝাকে সমবেগে {fmt(t)} s এ {fmt(h)} m উচ্চতায় তোলে। অভিকর্ষের বিরুদ্ধে কৃতকাজ ও মোটরের ক্ষমতা নির্ণয় করো। (g = 9.8 m/s²)"})
        W = m * G * h; P = W / t
        p.step(f"W = mgh = {fmt(m)} × 9.8 × {fmt(h)} = {fmt(W)} J")
        p.step(f"P = W/t = {fmt(W)}/{fmt(t)} = {fmt(P)} W")
        p.answer("W", W, "J", "Work done", "কৃতকাজ"); p.answer("P", P, "W", "Power", "ক্ষমতা")
        p.data.update(m=m, h=h, t=t)
        return p
    m = nice(rng, 1, 10); a_deg = nice(rng, 20, 40, 5); L = nice(rng, 2, 12)
    mu = nice(rng, 0.1, 0.3, 0.05) if d == 3 else 0.0
    A = rad(a_deg)
    fr_en = f" The coefficient of kinetic friction is {fmt(mu)}." if mu else " Ignore friction."
    fr_bn = f" গতীয় ঘর্ষণ সহগ {fmt(mu)}।" if mu else " ঘর্ষণ উপেক্ষা করো।"
    p = Problem("work_energy", d, {"en": "Energy down a slope", "bn": "ঢালে শক্তির রূপান্তর"}, {
        "en": f"A {fmt(m)} kg block slides {fmt(L)} m down a slope inclined at {fmt(a_deg)}°, starting from rest.{fr_en} Use energy to find the loss of potential energy"
              + (", the work done against friction" if mu else "") + " and the speed at the bottom. (g = 9.8 m/s²)",
        "bn": f"{fmt(a_deg)}° কোণে আনত একটি ঢাল বেয়ে {fmt(m)} kg ভরের একটি ব্লক স্থির অবস্থা থেকে {fmt(L)} m নেমে আসে।{fr_bn} শক্তির ধারণা ব্যবহার করে বিভবশক্তির হ্রাস"
              + (", ঘর্ষণের বিরুদ্ধে কৃতকাজ" if mu else "") + " এবং নিচে পৌঁছানোর বেগ নির্ণয় করো। (g = 9.8 m/s²)"})
    h = L * math.sin(A); dPE = m * G * h; Wf = mu * m * G * math.cos(A) * L; KE = dPE - Wf; v = math.sqrt(2 * KE / m)
    p.step(f"Height dropped h = L sin α = {fmt(L)} sin {fmt(a_deg)}° = {fmt(h)} m;  loss of PE = mgh = {fmt(dPE)} J",
           f"উচ্চতা হ্রাস h = L sin α = {fmt(L)} sin {fmt(a_deg)}° = {fmt(h)} m;  বিভবশক্তির হ্রাস = mgh = {fmt(dPE)} J")
    if mu:
        p.step(f"Friction f = μmg cos α = {fmt(mu * m * G * math.cos(A))} N;  work against friction = fL = {fmt(Wf)} J",
               f"ঘর্ষণ f = μmg cos α = {fmt(mu * m * G * math.cos(A))} N;  ঘর্ষণের বিরুদ্ধে কাজ = fL = {fmt(Wf)} J")
    p.step(f"Energy: ½mv² = loss of PE − work against friction = {fmt(KE)} J  ⇒  v = √(2 × {fmt(KE)}/{fmt(m)}) = {fmt(v)} m/s",
           f"শক্তির সংরক্ষণ: ½mv² = বিভবশক্তির হ্রাস − ঘর্ষণের বিরুদ্ধে কাজ = {fmt(KE)} J  ⇒  v = √(2 × {fmt(KE)}/{fmt(m)}) = {fmt(v)} m/s")
    p.answer("ΔPE", dPE, "J", "Loss of potential energy", "বিভবশক্তির হ্রাস")
    if mu:
        p.answer("W_f", Wf, "J", "Work against friction", "ঘর্ষণের বিরুদ্ধে কাজ")
    p.answer("v", v, "m/s", "Speed at the bottom", "নিচে বেগ")
    p.data.update(m=m, alpha=a_deg, L=L, mu=mu)
    return p


# ---------------------------------------------------------------- circular motion
@topic("circular", "Circular motion", "বৃত্তীয় গতি")
def circular(rng, d):
    r = nice(rng, 20, 200, 10)
    if d == 1:
        m = nice(rng, 800, 2000, 100); v = nice(rng, 10, 30)
        p = Problem("circular", d, {"en": "Car on a bend", "bn": "বাঁকে গাড়ি"}, {
            "en": f"A {fmt(m)} kg car goes round a flat circular bend of radius {fmt(r)} m at {fmt(v)} m/s. Find its centripetal acceleration and the friction force needed to keep it on the road.",
            "bn": f"{fmt(m)} kg ভরের একটি গাড়ি {fmt(r)} m ব্যাসার্ধের সমতল বৃত্তাকার বাঁকে {fmt(v)} m/s বেগে ঘুরছে। কেন্দ্রমুখী ত্বরণ এবং গাড়িকে রাস্তায় রাখতে প্রয়োজনীয় ঘর্ষণ বল নির্ণয় করো।"})
        ac = v * v / r; F = m * ac
        p.step(f"a_c = v²/r = {fmt(v)}²/{fmt(r)} = {fmt(ac)} m/s²")
        p.step(f"Friction provides the centripetal force: F = mv²/r = {fmt(m)} × {fmt(ac)} = {fmt(F)} N",
               f"ঘর্ষণ বলই কেন্দ্রমুখী বল জোগায়: F = mv²/r = {fmt(m)} × {fmt(ac)} = {fmt(F)} N")
        p.answer("a_c", ac, "m/s²", "Centripetal acceleration", "কেন্দ্রমুখী ত্বরণ"); p.answer("F", F, "N", "Friction force", "ঘর্ষণ বল")
        p.data.update(m=m, v=v, r=r)
        return p
    if d == 2:
        v = nice(rng, 10, 30)
        p = Problem("circular", d, {"en": "Banked road", "bn": "ব্যাংকিং করা রাস্তা"}, {
            "en": f"A curved road of radius {fmt(r)} m is to be banked so that cars travelling at {fmt(v)} m/s need no friction to go round it. Find the angle of banking. Also find the greatest speed on the same bend if it were flat and μ = 0.5. (g = 9.8 m/s²)",
            "bn": f"{fmt(r)} m ব্যাসার্ধের একটি বাঁকা রাস্তাকে এমনভাবে ব্যাংকিং করতে হবে যাতে {fmt(v)} m/s বেগের গাড়ির ঘুরতে কোনো ঘর্ষণ না লাগে। ব্যাংকিং কোণ নির্ণয় করো। রাস্তাটি সমতল হলে এবং μ = 0.5 হলে ঐ বাঁকে সর্বোচ্চ নিরাপদ বেগ কত? (g = 9.8 m/s²)"})
        th = deg(math.atan(v * v / (r * G))); vmax = math.sqrt(0.5 * G * r)
        p.step("N cos θ = mg and N sin θ = mv²/r, so tan θ = v²/(rg)", "N cos θ = mg এবং N sin θ = mv²/r, তাই tan θ = v²/(rg)")
        p.step(f"tan θ = {fmt(v)}²/({fmt(r)} × 9.8) = {fmt(v * v / (r * G))}  ⇒  θ = {fmt(th)}°")
        p.step(f"Flat road: μmg = mv²/r  ⇒  v_max = √(μgr) = √(0.5 × 9.8 × {fmt(r)}) = {fmt(vmax)} m/s",
               f"সমতল রাস্তা: μmg = mv²/r  ⇒  v_max = √(μgr) = √(0.5 × 9.8 × {fmt(r)}) = {fmt(vmax)} m/s")
        p.answer("θ", th, "°", "Banking angle", "ব্যাংকিং কোণ"); p.answer("v_max", vmax, "m/s", "Greatest speed on a flat road", "সমতল রাস্তায় সর্বোচ্চ বেগ")
        p.data.update(v=v, r=r)
        return p
    R = nice(rng, 0.5, 2, 0.1); m = nice(rng, 0.1, 1, 0.1)
    p = Problem("circular", d, {"en": "Vertical circle", "bn": "উল্লম্ব বৃত্ত"}, {
        "en": f"A {fmt(m)} kg ball on a string of length {fmt(R)} m is whirled in a vertical circle. Find the least speed at the top for the string to stay taut, the speed at the bottom in that case, and the tension at the bottom. (g = 9.8 m/s²)",
        "bn": f"{fmt(R)} m দৈর্ঘ্যের একটি সুতায় বাঁধা {fmt(m)} kg ভরের একটি বলকে উল্লম্ব বৃত্তে ঘোরানো হচ্ছে। সুতা টানটান থাকার জন্য শীর্ষবিন্দুতে সর্বনিম্ন বেগ, সেক্ষেত্রে সর্বনিম্ন বিন্দুতে বেগ এবং সর্বনিম্ন বিন্দুতে সুতার টান নির্ণয় করো। (g = 9.8 m/s²)"})
    vt = math.sqrt(G * R); vb = math.sqrt(5 * G * R); Tb = m * vb * vb / R + m * G
    p.step(f"At the top with T = 0: mg = mv²/R  ⇒  v_top = √(gR) = {fmt(vt)} m/s",
           f"শীর্ষে T = 0 হলে: mg = mv²/R  ⇒  v_top = √(gR) = {fmt(vt)} m/s")
    p.step(f"Energy from top to bottom (drop 2R): v_b² = v_top² + 4gR = 5gR  ⇒  v_b = {fmt(vb)} m/s",
           f"শীর্ষ থেকে তলদেশে শক্তির সংরক্ষণ (2R নিচে): v_b² = v_top² + 4gR = 5gR  ⇒  v_b = {fmt(vb)} m/s")
    p.step(f"At the bottom: T − mg = mv_b²/R  ⇒  T = 6mg = {fmt(Tb)} N", f"তলদেশে: T − mg = mv_b²/R  ⇒  T = 6mg = {fmt(Tb)} N")
    p.answer("v_top", vt, "m/s", "Least speed at the top", "শীর্ষে সর্বনিম্ন বেগ")
    p.answer("v_bottom", vb, "m/s", "Speed at the bottom", "তলদেশে বেগ")
    p.answer("T", Tb, "N", "Tension at the bottom", "তলদেশে টান")
    p.data.update(m=m, R=R)
    return p


# ---------------------------------------------------------------- momentum
@topic("momentum", "Momentum and collisions", "ভরবেগ ও সংঘর্ষ")
def momentum(rng, d):
    m1 = nice(rng, 1, 8); m2 = nice(rng, 1, 8); u1 = nice(rng, 2, 12); u2 = -nice(rng, 1, 6) if d == 3 else 0.0
    if d <= 2:
        p = Problem("momentum", d, {"en": "Coupling trolleys", "bn": "জোড়া লাগা ট্রলি"}, {
            "en": f"A {fmt(m1)} kg trolley moving at {fmt(u1)} m/s hits a stationary {fmt(m2)} kg trolley and they stick together. Find their common velocity" + (" and the kinetic energy lost." if d == 2 else "."),
            "bn": f"{fmt(u1)} m/s বেগে চলমান {fmt(m1)} kg ভরের একটি ট্রলি স্থির {fmt(m2)} kg ভরের একটি ট্রলিকে ধাক্কা দিয়ে একসাথে জোড়া লেগে যায়। তাদের সাধারণ বেগ" + (" ও গতিশক্তির হ্রাস নির্ণয় করো।" if d == 2 else " নির্ণয় করো।")})
        v = (m1 * u1 + m2 * u2) / (m1 + m2)
        p.step(f"Momentum is conserved: m₁u₁ + m₂u₂ = (m₁ + m₂)v", f"ভরবেগের সংরক্ষণ: m₁u₁ + m₂u₂ = (m₁ + m₂)v")
        p.step(f"v = ({fmt(m1)} × {fmt(u1)})/{fmt(m1 + m2)} = {fmt(v)} m/s")
        p.answer("v", v, "m/s", "Common velocity", "সাধারণ বেগ")
        if d == 2:
            KE1 = 0.5 * m1 * u1 ** 2; KE2 = 0.5 * (m1 + m2) * v ** 2
            p.step(f"KE before = ½m₁u₁² = {fmt(KE1)} J, KE after = ½(m₁ + m₂)v² = {fmt(KE2)} J, lost = {fmt(KE1 - KE2)} J",
                   f"আগে গতিশক্তি = ½m₁u₁² = {fmt(KE1)} J, পরে = ½(m₁ + m₂)v² = {fmt(KE2)} J, হ্রাস = {fmt(KE1 - KE2)} J")
            p.answer("ΔKE", KE1 - KE2, "J", "Kinetic energy lost", "গতিশক্তির হ্রাস")
    else:
        p = Problem("momentum", d, {"en": "Elastic collision", "bn": "স্থিতিস্থাপক সংঘর্ষ"}, {
            "en": f"A {fmt(m1)} kg ball moving at {fmt(u1)} m/s collides head-on with a {fmt(m2)} kg ball moving at {fmt(-u2)} m/s in the opposite direction. The collision is perfectly elastic. Find the velocities of both balls after the collision.",
            "bn": f"{fmt(u1)} m/s বেগে চলমান {fmt(m1)} kg ভরের একটি বল বিপরীত দিক থেকে {fmt(-u2)} m/s বেগে আসা {fmt(m2)} kg ভরের একটি বলের সাথে মুখোমুখি সংঘর্ষে লিপ্ত হয়। সংঘর্ষটি পূর্ণ স্থিতিস্থাপক। সংঘর্ষের পর উভয় বলের বেগ নির্ণয় করো।"})
        v1 = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2); v2 = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
        p.step(f"Take the first ball's direction as positive: u₁ = {fmt(u1)} m/s, u₂ = {fmt(u2)} m/s.",
               f"প্রথম বলের গতির দিক ধনাত্মক ধরি: u₁ = {fmt(u1)} m/s, u₂ = {fmt(u2)} m/s।")
        p.step("Momentum: m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂.  Elastic: relative speed is reversed, v₂ − v₁ = u₁ − u₂.",
               "ভরবেগ: m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂।  স্থিতিস্থাপক: আপেক্ষিক বেগ উল্টে যায়, v₂ − v₁ = u₁ − u₂।")
        p.step(f"v₁ = [(m₁ − m₂)u₁ + 2m₂u₂]/(m₁ + m₂) = {fmt(v1)} m/s,  v₂ = [(m₂ − m₁)u₂ + 2m₁u₁]/(m₁ + m₂) = {fmt(v2)} m/s")
        p.step("A negative velocity means that ball moves back the other way.", "ঋণাত্মক বেগ মানে বলটি উল্টো দিকে ফিরে যায়।")
        p.answer("v1", v1, "m/s", "Velocity of the first ball", "প্রথম বলের বেগ")
        p.answer("v2", v2, "m/s", "Velocity of the second ball", "দ্বিতীয় বলের বেগ")
    p.data.update(m1=m1, m2=m2, u1=u1, u2=u2)
    return p


# ---------------------------------------------------------------- gravitation
GC, ME, RE = 6.67e-11, 6.0e24, 6.4e6


@topic("gravitation", "Gravitation and satellites", "মহাকর্ষ ও কৃত্রিম উপগ্রহ")
def gravitation(rng, d):
    h_km = nice(rng, 200, 2000, 100) if d < 3 else nice(rng, 300, 1500, 100)
    h = h_km * 1000; r = RE + h
    consts_en = "(G = 6.67 × 10⁻¹¹ N m² kg⁻², Earth's mass = 6.0 × 10²⁴ kg, Earth's radius = 6400 km)"
    consts_bn = "(G = 6.67 × 10⁻¹¹ N m² kg⁻², পৃথিবীর ভর = 6.0 × 10²⁴ kg, পৃথিবীর ব্যাসার্ধ = 6400 km)"
    if d == 1:
        p = Problem("gravitation", d, {"en": "Gravity at a height", "bn": "উচ্চতায় অভিকর্ষজ ত্বরণ"}, {
            "en": f"Find the acceleration due to gravity at a height of {fmt(h_km)} km above the Earth's surface. {consts_en}",
            "bn": f"ভূপৃষ্ঠ থেকে {fmt(h_km)} km উচ্চতায় অভিকর্ষজ ত্বরণ নির্ণয় করো। {consts_bn}"})
        gh = GC * ME / r ** 2
        p.step(f"g_h = GM/(R + h)² with R + h = {fmt(r)} m")
        p.step(f"g_h = (6.67 × 10⁻¹¹ × 6.0 × 10²⁴)/({fmt(r)})² = {fmt(gh)} m/s²")
        p.answer("g_h", gh, "m/s²", "Gravity at that height", "ঐ উচ্চতায় অভিকর্ষজ ত্বরণ")
    else:
        p = Problem("gravitation", d, {"en": "Satellite in orbit", "bn": "কক্ষপথে কৃত্রিম উপগ্রহ"}, {
            "en": f"A satellite orbits the Earth in a circle {fmt(h_km)} km above the surface. Find its orbital speed and its period" + (", and compare with the escape velocity from the surface." if d == 3 else ".") + f" {consts_en}",
            "bn": f"একটি কৃত্রিম উপগ্রহ ভূপৃষ্ঠ থেকে {fmt(h_km)} km উচ্চতায় বৃত্তাকার কক্ষপথে পৃথিবীকে প্রদক্ষিণ করছে। এর কক্ষীয় বেগ ও পর্যায়কাল" + (" নির্ণয় করো, এবং ভূপৃষ্ঠ থেকে মুক্তিবেগের সাথে তুলনা করো।" if d == 3 else " নির্ণয় করো।") + f" {consts_bn}"})
        v = math.sqrt(GC * ME / r); T = 2 * math.pi * r / v
        p.step("Gravity provides the centripetal force: GMm/r² = mv²/r  ⇒  v = √(GM/r)",
               "মহাকর্ষ বলই কেন্দ্রমুখী বল জোগায়: GMm/r² = mv²/r  ⇒  v = √(GM/r)")
        p.step(f"r = R + h = {fmt(r)} m,  v = √(6.67 × 10⁻¹¹ × 6.0 × 10²⁴ / {fmt(r)}) = {fmt(v)} m/s")
        p.step(f"T = 2πr/v = {fmt(T)} s = {fmt(T / 60)} min")
        p.answer("v", v, "m/s", "Orbital speed", "কক্ষীয় বেগ"); p.answer("T", T, "s", "Period", "পর্যায়কাল")
        if d == 3:
            ve = math.sqrt(2 * GC * ME / RE)
            p.step(f"Escape velocity v_e = √(2GM/R) = {fmt(ve)} m/s, about {fmt(ve / v)} times the orbital speed.",
                   f"মুক্তিবেগ v_e = √(2GM/R) = {fmt(ve)} m/s, যা কক্ষীয় বেগের প্রায় {fmt(ve / v)} গুণ।")
            p.answer("v_e", ve, "m/s", "Escape velocity", "মুক্তিবেগ")
    p.data.update(h=h)
    return p


# ---------------------------------------------------------------- SHM
@topic("shm", "Simple harmonic motion", "সরল ছন্দিত গতি")
def shm(rng, d):
    if d == 1:
        T = nice(rng, 1, 4, 0.5)
        p = Problem("shm", d, {"en": "Simple pendulum", "bn": "সরল দোলক"}, {
            "en": f"What length of simple pendulum has a period of {fmt(T)} s? How would the period change on the Moon, where g = 1.62 m/s²? (g = 9.8 m/s²)",
            "bn": f"কত দৈর্ঘ্যের সরল দোলকের দোলনকাল {fmt(T)} s হবে? চাঁদে (g = 1.62 m/s²) একই দোলকের দোলনকাল কত হবে? (g = 9.8 m/s²)"})
        L = G * T * T / (4 * math.pi ** 2); Tm = 2 * math.pi * math.sqrt(L / 1.62)
        p.step(f"T = 2π√(L/g)  ⇒  L = gT²/(4π²) = 9.8 × {fmt(T)}²/(4π²) = {fmt(L)} m")
        p.step(f"On the Moon: T = 2π√(L/1.62) = {fmt(Tm)} s (longer, because g is smaller)",
               f"চাঁদে: T = 2π√(L/1.62) = {fmt(Tm)} s (বেশি, কারণ g কম)")
        p.answer("L", L, "m", "Length", "দৈর্ঘ্য"); p.answer("T_moon", Tm, "s", "Period on the Moon", "চাঁদে দোলনকাল")
        p.data.update(T=T)
        return p
    m = nice(rng, 0.2, 2, 0.1); k = nice(rng, 20, 200, 10); A = nice(rng, 0.02, 0.2, 0.01)
    p = Problem("shm", d, {"en": "Mass on a spring", "bn": "স্প্রিংয়ে ঝুলানো ভর"}, {
        "en": f"A {fmt(m)} kg mass on a spring of spring constant {fmt(k)} N/m oscillates with amplitude {fmt(A)} m. Find the period, the greatest speed" + (" and the greatest acceleration, and the total energy." if d == 3 else "."),
        "bn": f"{fmt(k)} N/m স্প্রিং ধ্রুবকের একটি স্প্রিংয়ে {fmt(m)} kg ভর {fmt(A)} m বিস্তারে দুলছে। পর্যায়কাল, সর্বোচ্চ বেগ" + (", সর্বোচ্চ ত্বরণ ও মোট শক্তি নির্ণয় করো।" if d == 3 else " নির্ণয় করো।")})
    w = math.sqrt(k / m); T = 2 * math.pi / w; vmax = w * A
    p.step(f"ω = √(k/m) = √({fmt(k)}/{fmt(m)}) = {fmt(w)} rad/s,  T = 2π/ω = {fmt(T)} s")
    p.step(f"v_max = ωA = {fmt(w)} × {fmt(A)} = {fmt(vmax)} m/s")
    p.answer("T", T, "s", "Period", "পর্যায়কাল"); p.answer("v_max", vmax, "m/s", "Greatest speed", "সর্বোচ্চ বেগ")
    if d == 3:
        amax = w * w * A; E = 0.5 * k * A * A
        p.step(f"a_max = ω²A = {fmt(amax)} m/s²,  E = ½kA² = {fmt(E)} J  (check: ½mv_max² = {fmt(0.5 * m * vmax ** 2)} J ✓)",
               f"a_max = ω²A = {fmt(amax)} m/s²,  E = ½kA² = {fmt(E)} J  (যাচাই: ½mv_max² = {fmt(0.5 * m * vmax ** 2)} J ✓)")
        p.answer("a_max", amax, "m/s²", "Greatest acceleration", "সর্বোচ্চ ত্বরণ"); p.answer("E", E, "J", "Total energy", "মোট শক্তি")
    p.data.update(m=m, k=k, A=A)
    return p
