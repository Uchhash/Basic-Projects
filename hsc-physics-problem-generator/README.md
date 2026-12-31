# HSC Physics Problem Generator

**Endless practice problems for HSC physics, each with a full step-by-step solution, in English and Bengali.** Print a worksheet with an answer key, take a quiz in the terminal, or use it as a Python library.

```text
$ python -m physgen generate -t projectile_incline -n 1 -d 2 -s 4

Problem 1  [Projectile up a slope  ★★]
A ball is projected up a hill that slopes at 20° to the horizontal. It leaves the slope at 17 m/s at 20° to the slope's surface. Find the time of flight and the distance up the slope at which it lands. What launch angle would give the greatest range up the slope, and what is that range? (g = 9.8 m/s²)

Solution:
  1. Take x′ along the slope and y′ perpendicular to it. Then a_x′ = −g sin α, a_y′ = −g cos α.
  2. Lands when y′ = 0: T = 2u sin θ / (g cos α) = 2 × 17 × sin 20° / (9.8 × cos 20°) = 1.26 s
  3. R = x′(T) = u²[sin(2θ + α) − sin α]/(g cos²α) = 17²[sin 60° − sin 20°]/(9.8 cos²20°) = 17.5 m
  4. R is greatest when sin(2θ + α) = 1: θ = 45° − α/2 = 35°,  R_max = u²/(g(1 + sin α)) = 22.0 m
Answer: Time of flight: T = 1.26 s; Range up the slope: R = 17.5 m; Best launch angle: θ_best = 35°; Greatest range: R_max = 22.0 m
```

> বাংলা সারাংশ নিচে আছে।

## Features

- **12 topics, 3 levels each** (★ to ★★★), with fresh numbers every time.
- **Worked solutions** written the way an examiner wants: resolve, apply the law, substitute, answer with units.
- **English and Bengali** for every question, step and answer (`--lang bn`).
- **Printable worksheets** (HTML): questions with working space, then the answer key on a new page.
- **Same seed, same worksheet**: give each student a different seed, or share a worksheet by its code.
- **Terminal quiz** that marks your answers (within 2%) and then shows the working.
- **No dependencies**: plain Python 3.9+.
- **Physics-checked**: every generator is tested against an independent method for hundreds of random cases (see below).

| Topic key | Topic | Levels |
|---|---|---|
| `kinematics` | Motion in a straight line (SUVAT, two-stage journeys) | ★ ★★ ★★★ |
| `free_fall` | Free fall and vertical throws, from a cliff | ★ ★★ ★★★ |
| `projectile` | Projectiles on level ground and from a cliff | ★ ★★ ★★★ |
| `projectile_incline` | Projectile on an inclined plane, best angle | ★ ★★ ★★★ |
| `friction` | Newton's second law with friction, angled pulls | ★ ★★ ★★★ |
| `incline` | Block on a slope, does it slide? | ★ ★★ ★★★ |
| `connected` | Atwood machine, block on a table with a hanging mass | ★ ★★ ★★★ |
| `work_energy` | Work, power, energy on a rough slope | ★ ★★ ★★★ |
| `circular` | Bends, banked roads, vertical circles | ★ ★★ ★★★ |
| `momentum` | Coupling trolleys, elastic collisions | ★ ★★ ★★★ |
| `gravitation` | g at a height, satellites, escape velocity | ★ ★★ ★★★ |
| `shm` | Pendulums, mass on a spring, energy in SHM | ★ ★★ ★★★ |

## Install and run

```bash
git clone https://github.com/Uchhash/Basic-Projects.git
cd Basic-Projects/hsc-physics-problem-generator
pip install -e .          # optional: gives you the `physgen` command

python -m physgen list                                   # topics
python -m physgen generate -t friction -n 5 -d 2         # 5 problems with solutions
python -m physgen generate -n 10 -d 3 -l bn -f html -o worksheet.html   # Bengali worksheet
python -m physgen generate -t momentum -n 3 --no-solutions -f md        # questions only, Markdown
python -m physgen quiz -t projectile -n 3                # get marked in the terminal
```

Options: `-t/--topic` (a key above or `mixed`), `-n` (how many), `-d/--difficulty` (1, 2, 3), `-s/--seed`, `-l/--lang` (`en`, `bn`), `-f/--format` (`text`, `md`, `html`, `json`), `-o/--out`.

See [`examples/`](examples/) for a ready-made worksheet in [English](examples/worksheet_en.html) and [Bengali](examples/worksheet_bn.html), sample problems in Markdown, and [`use_as_library.py`](examples/use_as_library.py).

### As a library

```python
from physgen import generate, to_html

problems = generate("mixed", n=6, difficulty=2, seed=101)
open("worksheet.html", "w", encoding="utf-8").write(to_html(problems, lang="bn", seed=101))

p = generate("connected", n=1, difficulty=1, seed=5)[0]
p.check("a", 0.75)          # True if within 2% of the answer
```

## The physics and the maths

The generators use the standard HSC results, and each solution shows where they come from:

- **Kinematics:** $v = u + at$, $s = ut + \tfrac12at^2$, $v^2 = u^2 + 2as$; distance as the area under a $v$–$t$ graph.
- **Projectiles:** split into $u\cos\theta$ (constant) and $u\sin\theta$ (accelerating at $-g$): $T = 2u\sin\theta/g$, $H = u^2\sin^2\theta/2g$, $R = u^2\sin2\theta/g$. On a slope, tilt the axes: $T = 2u\sin\theta/(g\cos\alpha)$, $R = u^2[\sin(2\theta+\alpha)-\sin\alpha]/(g\cos^2\alpha)$, best angle $45^\circ - \alpha/2$.
- **Friction:** $N$ from the perpendicular balance (reduced by an upward pull), $f = \mu N$, then $\sum F = ma$; a block slides when $\tan\alpha > \mu_s$.
- **Connected bodies:** one equation per body; adding them removes the tension.
- **Energy:** loss of PE − work against friction = gain of KE; $P = W/t$.
- **Circular motion:** $F = mv^2/r$; banking $\tan\theta = v^2/rg$; vertical circle $v_{top} = \sqrt{gR}$ and $T_{bottom} = 6mg$.
- **Momentum:** conserved in every collision; in an elastic collision the relative speed reverses.
- **Gravitation:** $g_h = GM/(R+h)^2$, $v = \sqrt{GM/r}$, $T = 2\pi r/v$, $v_e = \sqrt{2GM/R}$.
- **SHM:** $T = 2\pi\sqrt{L/g}$, $\omega = \sqrt{k/m}$, $v_{max} = \omega A$, $E = \tfrac12kA^2$.

Numbers are chosen to be realistic and "textbook friendly", and the generators guard against impossible set-ups (a box that would not move, a pull that would lift it off the floor, a block that would not slide).

## How it is tested

`pytest` runs 22 test functions that check hundreds of generated problems. The answers are **not** compared with the same formulas: they are checked by a different route, for example

- projectiles and free fall against a step-by-step numerical simulation,
- the incline projectile in ordinary horizontal/vertical axes, and the best angle by brute-force search,
- slopes and connected bodies by the work-energy theorem and by each body's own equation,
- collisions by conservation of momentum *and* kinetic energy,
- satellites by Kepler's third law,

plus checks that every problem is complete in both languages, that seeds are reproducible, and that every output format and the CLI work.

```bash
pip install pytest
pytest
```

## Add a topic

Write a function in `physgen/topics.py` and register it:

```python
@topic("ohm", "Ohm's law", "ওহমের সূত্র")
def ohm(rng, d):
    V = nice(rng, 2, 24); R = nice(rng, 2, 50)
    p = Problem("ohm", d, {"en": "Current in a resistor", "bn": "রোধে তড়িৎপ্রবাহ"},
                {"en": f"A {fmt(R)} Ω resistor is connected to {fmt(V)} V. Find the current.",
                 "bn": f"{fmt(V)} V উৎসের সাথে {fmt(R)} Ω রোধ যুক্ত। তড়িৎপ্রবাহ নির্ণয় করো।"})
    p.step(f"I = V/R = {fmt(V)}/{fmt(R)} = {fmt(V / R)} A")
    p.answer("I", V / R, "A", "Current", "তড়িৎপ্রবাহ")
    return p
```

Then add a test that checks it by another method.

## বাংলা সারাংশ

**HSC পদার্থবিজ্ঞান সমস্যা জেনারেটর** প্রতিবার নতুন সংখ্যা দিয়ে অনুশীলনের সমস্যা তৈরি করে, এবং প্রতিটির ধাপে ধাপে সমাধান দেয়। প্রশ্ন, সমাধান ও উত্তর সবকিছু **বাংলা ও ইংরেজি** দুই ভাষাতেই পাওয়া যায়।

- ১২টি অধ্যায়: সরলরেখায় গতি, মুক্তভাবে পড়ন্ত বস্তু, প্রক্ষেপক, আনত তলে প্রক্ষেপক, ঘর্ষণ, আনত তল, সংযুক্ত বস্তু ও কপিকল, কাজ-শক্তি-ক্ষমতা, বৃত্তীয় গতি, ভরবেগ ও সংঘর্ষ, মহাকর্ষ, সরল ছন্দিত গতি। প্রতিটিতে তিনটি স্তর (★ থেকে ★★★)।
- প্রিন্ট করার উপযোগী অনুশীলনী (HTML) তৈরি হয়: আগে প্রশ্ন ও লেখার জায়গা, পরের পাতায় উত্তরমালা ও পূর্ণ সমাধান।
- একই seed দিলে একই অনুশীলনী আসে, তাই প্রত্যেক শিক্ষার্থীকে আলাদা অনুশীলনী দেওয়া বা কোড দিয়ে শেয়ার করা যায়।
- টার্মিনালে কুইজ দিলে উত্তর যাচাই করে (২% এর মধ্যে) এবং সমাধান দেখায়।
- কোনো বাড়তি প্যাকেজ লাগে না, শুধু পাইথন ৩.৯ বা তার পরের সংস্করণ।

উদাহরণ: `python -m physgen generate -n 10 -d 2 -l bn -f html -o worksheet.html`

## License

[MIT](LICENSE) © 2026 Md. Shoaib Alam Uchhash · [uchhash.com](https://www.uchhash.com)
