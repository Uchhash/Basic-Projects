# Incline Projectile Lab

**An interactive, no-install simulation of projectile motion on an inclined plane, with every equation worked out live.**

Built for HSC / A-level physics students and teachers. Move the sliders and watch the trajectory, the velocity components, the range-vs-angle graph and the full working update instantly. Then try the challenge: find the launch angle that lands on the flag.

> বাংলা সারাংশ নিচে আছে।

## Features

- 🎯 **Live simulation**: launch speed *u*, angle above the slope *θ*, incline angle *α*, gravity (Earth, Moon, Mars, Jupiter), and up-slope or down-slope firing.
- ➗ **Working shown, not just answers**: time of flight, range along the slope, greatest height, best angle, maximum range and landing speed, each with the formula and your numbers substituted.
- 🧭 **Velocity components along and perpendicular to the slope**, drawn on the moving ball, so students *see* why tilting the axes makes the problem easy.
- 📈 **R–θ graph** with the maximum marked, showing θ_best = 45° ∓ α/2.
- 🚩 **Challenge mode**: a random flag on the slope; find θ yourself, then reveal the step-by-step inverse solution (usually two angles).
- 🌐 **English and Bengali interface** (one click).
- ✅ **Tested maths**: the formulas are checked against an independent horizontal/vertical calculation, a numerical simulation and a brute-force search for the best angle.

## Run it

No installation. Download or clone the repository and open `index.html` in any modern browser.

```bash
git clone https://github.com/Uchhash/Basic-Projects.git
cd Basic-Projects/incline-projectile-lab
# then double-click index.html, or serve it:
npx serve .
```

Run the tests (Node 18+):

```bash
npm test
```

To publish it as a website, turn on **GitHub Pages** for the `main` branch in the repository settings; the simulator will then be at `https://uchhash.github.io/Basic-Projects/incline-projectile-lab/`.

## The physics and the maths

### 1. Tilt the axes

Take **x′ along the slope** (up the slope positive) and **y′ perpendicular to it**. Gravity *g* acts straight down, so its components are

$$a_{x'} = -g\sin\alpha, \qquad a_{y'} = -g\cos\alpha .$$

Both are constant, so each axis obeys $s = ut + \tfrac12 at^2$:

$$x'(t) = u\cos\theta\,t - \tfrac12 g\sin\alpha\,t^2, \qquad y'(t) = u\sin\theta\,t - \tfrac12 g\cos\alpha\,t^2 .$$

### 2. Time of flight

The body is back on the slope when $y' = 0$:

$$T = \frac{2u\sin\theta}{g\cos\alpha}.$$

### 3. Range along the slope

Substitute $T$ into $x'(t)$ and use $2\sin\theta\cos(\theta+\alpha) = \sin(2\theta+\alpha) - \sin\alpha$:

$$R = \frac{u^2\left[\sin(2\theta+\alpha) - \sin\alpha\right]}{g\cos^2\alpha}.$$

### 4. Best angle and maximum range

$R$ is largest when $\sin(2\theta+\alpha) = 1$:

$$\theta_{\text{best}} = 45^\circ - \frac{\alpha}{2}, \qquad R_{\max} = \frac{u^2}{g(1+\sin\alpha)}.$$

**Down the slope**, replace $\alpha$ with $-\alpha$: $\theta_{\text{best}} = 45^\circ + \alpha/2$ and $R_{\max} = u^2 / \big(g(1-\sin\alpha)\big)$.

### 5. Other results

| Quantity | Formula |
|---|---|
| Greatest height above the slope | $H = \dfrac{u^2\sin^2\theta}{2g\cos\alpha}$ |
| Hits the slope at right angles when | $\cot\theta = 2\tan\alpha$ |
| Angles that land at distance $D$ | $\sin(2\theta+\alpha) = \dfrac{Dg\cos^2\alpha}{u^2} + \sin\alpha$ |

Set $\alpha = 0$ and everything reduces to the familiar flat-ground results $T = 2u\sin\theta/g$, $R = u^2\sin2\theta/g$, $\theta_{\text{best}} = 45^\circ$.

## For teachers

[`docs/worksheet.md`](docs/worksheet.md) has eight guided questions (with answers) that use the simulation in class or as homework.

## Project layout

```
index.html          the page
src/physics.js      all the maths (works in the browser and in Node)
src/app.js          drawing, animation and controls
src/i18n.js         English and Bengali text
src/style.css       layout (light and dark mode)
tests/              node:test checks of the physics
docs/worksheet.md   classroom worksheet
```

## বাংলা সারাংশ

**আনত তলে প্রক্ষেপক ল্যাব** একটি ইন্টারেক্টিভ সিমুলেশন, যা কোনো ইনস্টল ছাড়াই ব্রাউজারে চলে। নিক্ষেপ বেগ (u), তলের সাথে কোণ (θ), আনত তলের কোণ (α) এবং অভিকর্ষজ ত্বরণ (g) বদলালে সাথে সাথে গতিপথ, বেগের উপাংশ, পাল্লা বনাম কোণের লেখচিত্র এবং সংখ্যা বসানো পূর্ণ সমাধান দেখা যায়।

- অক্ষ ঘুরিয়ে x′ ঢাল বরাবর ও y′ ঢালের লম্ব বরাবর নিলে অভিকর্ষ দুই ভাগ হয়: g sin α ও g cos α।
- উড্ডয়নকাল T = 2u sin θ / (g cos α), ঢাল বরাবর পাল্লা R = u²[sin(2θ + α) − sin α] / (g cos²α)।
- সর্বোচ্চ পাল্লার জন্য θ = 45° − α/2 (ঢাল বেয়ে নিচে ছুড়লে 45° + α/2)।
- চ্যালেঞ্জ মোডে ঢালের উপর রাখা পতাকায় লাগানোর জন্য কোণ খুঁজে বের করতে হয়, তারপর ধাপে ধাপে সমাধান দেখা যায়।
- ইন্টারফেস ইংরেজি ও বাংলা দুই ভাষাতেই।

চালাতে শুধু `index.html` ফাইলটি ব্রাউজারে খোলো।

## License

[MIT](LICENSE) © 2026 Md. Shoaib Alam Uchhash · [uchhash.com](https://www.uchhash.com)
