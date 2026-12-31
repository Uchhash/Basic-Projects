// Run with:  node --test tests/
const test = require("node:test");
const assert = require("node:assert/strict");
const P = require("../src/physics.js");

const close = (a, b, tol = 1e-3) =>
  assert.ok(Math.abs(a - b) <= tol * Math.max(1, Math.abs(b)), `${a} vs ${b}`);

/**
 * Completely independent check in ordinary (horizontal, vertical) coordinates:
 * fire at (theta + alpha) above the horizontal and find where the path crosses
 * the slope line Y = X tan(alpha). Nothing from the incline-frame maths is reused.
 */
function worldFrameLanding(u, theta, alpha, g, direction) {
  const phi = direction === "down" ? Math.PI - (theta - alpha) : theta + alpha; // launch angle from +X
  const vx = u * Math.cos(phi), vy = u * Math.sin(phi);
  // Y(t) = vy t - g t^2/2 ; slope: Y = X tan(alpha) with X = vx t
  const T = (2 * (vy - vx * Math.tan(alpha))) / g;
  const X = vx * T;
  // signed: positive means it landed further along the direction of firing
  return { T, R: (direction === "down" ? -X : X) / Math.cos(alpha) };
}

const cases = [];
for (const direction of ["up", "down"])
  for (const alphaDeg of [0, 10, 25, 40])
    for (const thetaDeg of [15, 30, 45, 60])
      cases.push({ u: 20, g: 9.8, alpha: P.rad(alphaDeg), theta: P.rad(thetaDeg), direction });

test("closed-form T and R match an independent horizontal/vertical calculation", () => {
  for (const p of cases) {
    const a = P.analyse(p);
    const w = worldFrameLanding(p.u, p.theta, p.alpha, p.g, p.direction);
    close(a.T, w.T, 1e-9);
    close(a.R, w.R, 1e-9);
  }
});

test("closed-form results match a step-by-step numerical simulation", () => {
  for (const p of cases) {
    const a = P.analyse(p);
    const s = P.simulate(p, 1e-5);
    close(s.T, a.T, 1e-4);
    close(s.R, a.R, 1e-4);
  }
});

test("flat ground reduces to the textbook formulas", () => {
  const p = { u: 30, g: 9.8, alpha: 0, theta: P.rad(35), direction: "up" };
  const a = P.analyse(p);
  close(a.R, (30 ** 2 * Math.sin(2 * p.theta)) / 9.8, 1e-12);
  close(a.T, (2 * 30 * Math.sin(p.theta)) / 9.8, 1e-12);
  close(a.H, (30 ** 2 * Math.sin(p.theta) ** 2) / (2 * 9.8), 1e-12);
  close(P.deg(a.thetaBest), 45, 1e-12);
});

test("best angle really gives the largest range (brute force search)", () => {
  for (const direction of ["up", "down"])
    for (const alphaDeg of [5, 20, 35]) {
      const p = { u: 15, g: 9.8, alpha: P.rad(alphaDeg), theta: 0, direction };
      let best = { R: -Infinity, theta: 0 };
      for (let d = 0.01; d < 90; d += 0.01) {
        const R = P.analyse({ ...p, theta: P.rad(d) }).R;
        if (R > best.R) best = { R, theta: P.rad(d) };
      }
      const a = P.analyse(p);
      close(best.theta, a.thetaBest, 1e-3);
      close(best.R, a.Rmax, 1e-6);
      const expectedDeg = direction === "up" ? 45 - alphaDeg / 2 : 45 + alphaDeg / 2;
      close(P.deg(a.thetaBest), expectedDeg, 1e-12);
    }
});

test("perpendicular-impact condition cot(theta) = 2 tan(alpha)", () => {
  const p = { u: 20, g: 9.8, alpha: P.rad(30), theta: 0, direction: "up" };
  p.theta = P.analyse(p).perpendicularTheta;
  const a = P.analyse(p);
  close(a.vx, 0, 1e-9); // no velocity along the slope at impact => hits at 90 degrees
});

test("anglesForTarget finds both shots and they hit the target", () => {
  const p = { u: 25, g: 9.8, alpha: P.rad(20), theta: 0, direction: "up" };
  const D = 0.7 * P.analyse(p).Rmax;
  const angles = P.anglesForTarget(p, D);
  assert.equal(angles.length, 2);
  for (const th of angles) close(P.analyse({ ...p, theta: th }).R, D, 1e-9);
  assert.deepEqual(P.anglesForTarget(p, 1.01 * P.analyse(p).Rmax), []);
});

test("trajectory starts at the origin and ends on the slope", () => {
  for (const p of cases) {
    const pts = P.trajectory(p, 100);
    close(pts[0].X, 0, 1e-12);
    close(pts[0].Y, 0, 1e-12);
    const end = pts[pts.length - 1];
    // landing point lies on the slope line Y = X tan(alpha)
    close(end.Y, end.X * Math.tan(p.alpha), 1e-9);
  }
});
