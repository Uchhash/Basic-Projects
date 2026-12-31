# newtonlab: Vectors and Newton's Laws, With the Working Shown

**A small Python library and two Jupyter notebooks that solve HSC / A-level mechanics problems step by step, the way you would write them in an exam, and then let you explore "what if" questions with graphs.**

```python
>>> from newtonlab import two_blocks_opposing_forces
>>> print(two_blocks_opposing_forces(m1=5, F1=50, angle1=30, m2=3, F2=30, angle2=60))
Blocks 5 kg and 3 kg pulled apart by 50 N at 30° and 30 N at 60°
================================================================
1. Horizontal components: F1 cos θ1 = 43.3 N, F2 cos θ2 = 15 N (opposite way).
2. Whole system: (F1 cos θ1 − F2 cos θ2 ∓ friction) = (m1 + m2) a  ⇒  a = 3.538 m/s²
3. Block 1 alone: F1 cos θ1 − T = m1 a  ⇒  T = 25.61 N
Answer: a = 3.538 m/s², T = 25.61 N
```

> বাংলা সারাংশ নিচে আছে।

## Why

Students often get the right formula and still lose marks, because they skip a step or mix up a sign. Every solver here returns the **answer and the working together**. Use it to check homework, to see where a solution went wrong, or to generate examples for class. The code is plain, readable Python, so it doubles as a model of how to set a problem up.

## What's inside

| Topic | Functions |
|---|---|
| Vectors | `Vector` (add, scale, dot, cross, unit, angle, projection), `resolve`, `resultant`, `add_forces` |
| Products in physics | `work_done` (W = F·s), `torque` (τ = r × F), `parallelogram_area` |
| Friction and slopes | `block_on_incline` (with an optional push), `angle_of_repose` |
| Connected bodies | `atwood`, `table_and_hanging`, `incline_and_hanging`, `two_blocks_opposing_forces` |
| Everyday dynamics | `lift` (apparent weight), `kinematics` (any 3 of u, v, a, t, s) |
| Equilibrium | `two_strings`, `lami` |
| Pictures | `newtonlab.plotting`: `vector_addition`, `free_body_incline`, `acceleration_vs_angle` |

<p align="center">
  <img src="docs/images/free_body_incline.png" width="45%" alt="Free-body diagram of a block on a slope">
  <img src="docs/images/acceleration_vs_angle.png" width="48%" alt="Acceleration against slope angle with the angle of repose marked">
</p>

## Install and run

Needs Python 3.9 or newer. The library itself has **no dependencies**; plots and notebooks need matplotlib and Jupyter.

```bash
git clone https://github.com/Uchhash/Basic-Projects.git
cd Basic-Projects/newton-vector-lab
pip install -e ".[notebooks]"      # or just: pip install matplotlib jupyter

python -m newtonlab                # a tour of worked examples
python examples/worked_examples.py # exam-style problems
jupyter notebook notebooks/        # open the notebooks
pytest                             # run the tests
```

You can also open the notebooks in **Google Colab** (File → Open notebook → GitHub) with nothing installed.

### Notebooks

1. [`01_vectors.ipynb`](notebooks/01_vectors.ipynb): components, the parallelogram law, adding many forces, dot product as work, cross product as torque, exercises.
2. [`02_newtons_laws.ipynb`](notebooks/02_newtons_laws.ipynb): slopes with friction, the angle of repose, connected blocks, the Atwood machine (and why a can never exceed g), the range of masses that keeps a system at rest, lifts, exercises.

## The physics and the maths

**Slopes.** Take axes along and perpendicular to the slope. Weight splits into $mg\sin\alpha$ down the slope and $mg\cos\alpha$ into it, so $N = mg\cos\alpha$ (less any upward push component). Friction is *static* (just enough to stop motion) until the net force reaches the limiting value $\mu_s N$; after that it is *kinetic*, $\mu_k N$, opposing the motion.

**Angle of repose.** At the point of slipping, $mg\sin\alpha = \mu_s mg\cos\alpha$, so $\tan\alpha = \mu_s$: the mass cancels.

**Connected bodies.** Write Newton's second law for each body along its own direction of motion; adding the equations removes the tension. For the Atwood machine:

$$a = \frac{(m_1-m_2)g}{m_1+m_2}, \qquad T = \frac{2m_1m_2g}{m_1+m_2}.$$

**Vectors.** $R^2 = P^2 + Q^2 + 2PQ\cos\alpha$; $\vec A\cdot\vec B = AB\cos\theta$ (work); $|\vec A\times\vec B| = AB\sin\theta$ (torque, area).

**Equilibrium.** For a weight on two strings at $\theta_1, \theta_2$ to the horizontal,
$T_1 = W\cos\theta_2/\sin(\theta_1+\theta_2)$ and $T_2 = W\cos\theta_1/\sin(\theta_1+\theta_2)$, which is Lami's theorem in disguise.

## How it is tested

`pytest` runs 30 checks, including: the Atwood result against energy conservation, every combination of the SUVAT equations against one known motion, the angle of repose as the exact point where slipping starts, equilibrium forces adding to zero, cross products being perpendicular to both vectors, and the tension example from class (a = 3.538 m/s², T = 25.61 N).

## Project layout

```
newtonlab/       the library (vectors.py, dynamics.py, statics.py, plotting.py)
notebooks/       two teaching notebooks with outputs
examples/        worked examples and the script that draws the README figures
tests/           pytest checks
```

## বাংলা সারাংশ

**newtonlab** একটি ছোট পাইথন লাইব্রেরি ও দুটি জুপিটার নোটবুক। এটি HSC বলবিদ্যার অঙ্ক (ভেক্টর, ঘর্ষণ, আনত তল, সুতা ও কপিকল, অ্যাটউড যন্ত্র, লিফট, সাম্যাবস্থা) ধাপে ধাপে সমাধান করে, ঠিক যেভাবে পরীক্ষার খাতায় লেখা হয়।

- প্রতিটি ফাংশন উত্তরের সাথে পুরো সমাধানও দেয়, তাই কোন ধাপে ভুল হচ্ছে তা সহজে ধরা যায়।
- নোটবুকে লেখচিত্র দিয়ে "যদি এমন হয়?" ধরনের প্রশ্ন খোঁজা যায়, যেমন: ঢালের কোণ বাড়ালে ত্বরণ কীভাবে বদলায়, বা অ্যাটউড যন্ত্রে ত্বরণ কেন কখনো g ছাড়ায় না।
- মূল লাইব্রেরির কোনো বাড়তি প্যাকেজ লাগে না; লেখচিত্রের জন্য matplotlib লাগে।
- ক্লাসের টান (tension) উদাহরণটিও আছে: a = 3.538 m/s², T = 25.61 N।

চালাতে: `pip install matplotlib jupyter`, তারপর `python -m newtonlab` বা `jupyter notebook notebooks/`।

## License

[MIT](LICENSE) © 2026 Md. Shoaib Alam Uchhash · [uchhash.com](https://www.uchhash.com)
