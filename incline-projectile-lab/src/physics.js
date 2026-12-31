/**
 * physics.js — the maths behind Incline Projectile Lab.
 *
 * Coordinate system (the "incline frame"):
 *   x' runs ALONG the incline (positive up the slope)
 *   y' runs PERPENDICULAR to the incline (positive away from the surface)
 *
 * Gravity g points straight down. Resolving it into the incline frame:
 *   a_x' = -g sin(alpha)      (pulls the body down the slope)
 *   a_y' = -g cos(alpha)      (pulls the body back onto the slope)
 *
 * A body launched with speed u at angle theta ABOVE THE INCLINE SURFACE
 * therefore moves with constant acceleration in both directions, so the
 * ordinary equations of motion s = ut + (1/2)at^2 apply to each axis.
 *
 * Firing DOWN the slope is the same problem with alpha replaced by -alpha.
 *
 * All angles inside this module are in radians. Works in the browser
 * (window.InclinePhysics) and in Node (module.exports).
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.InclinePhysics = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  const deg = (r) => (r * 180) / Math.PI;
  const rad = (d) => (d * Math.PI) / 180;

  /** Signed incline angle: positive when firing up the slope, negative when firing down. */
  function signedAlpha(alpha, direction) {
    return direction === "down" ? -alpha : alpha;
  }

  /**
   * Closed-form results for a launch from the incline surface.
   * @param {object} p  {u, theta, alpha, g, direction: "up"|"down"}
   */
  function analyse(p) {
    const { u, theta, g } = p;
    const a = signedAlpha(p.alpha, p.direction);
    const ca = Math.cos(a);

    // Time of flight: y' = u sin(theta) t - (1/2) g cos(a) t^2 = 0
    const T = (2 * u * Math.sin(theta)) / (g * ca);

    // Range along the incline: x'(T)
    //   R = u^2 [sin(2 theta + a) - sin a] / (g cos^2 a)
    const R = (u * u * (Math.sin(2 * theta + a) - Math.sin(a))) / (g * ca * ca);

    // Greatest distance from the incline surface (at t = T/2)
    const H = (u * u * Math.sin(theta) ** 2) / (2 * g * ca);

    // Best launch angle and the largest range for this slope
    const thetaBest = Math.PI / 4 - a / 2;
    const Rmax = (u * u) / (g * (1 + Math.sin(a)));

    // Landing velocity in the incline frame
    const vx = u * Math.cos(theta) - g * Math.sin(a) * T;
    const vy = u * Math.sin(theta) - g * ca * T; // = -u sin(theta)
    const vLand = Math.hypot(vx, vy);

    // Angle the landing velocity makes with the incline surface
    const landingAngle = Math.atan2(-vy, vx); // > 90 deg means it lands "moving backwards"

    // Height above the launch point when it lands (real-world vertical drop/rise)
    const landingHeight = R * Math.sin(a);

    return {
      T, R, H, thetaBest, Rmax, vx, vy, vLand, landingAngle, landingHeight,
      // Special cases students are often asked about:
      // hits the incline at right angles when cot(theta) = 2 tan(alpha) (firing up)
      perpendicularTheta: a > 0 ? Math.atan(1 / (2 * Math.tan(a))) : null,
    };
  }

  /** Position in the incline frame at time t. */
  function positionIncline(p, t) {
    const a = signedAlpha(p.alpha, p.direction);
    return {
      x: p.u * Math.cos(p.theta) * t - 0.5 * p.g * Math.sin(a) * t * t,
      y: p.u * Math.sin(p.theta) * t - 0.5 * p.g * Math.cos(a) * t * t,
    };
  }

  /** Velocity in the incline frame at time t. */
  function velocityIncline(p, t) {
    const a = signedAlpha(p.alpha, p.direction);
    return {
      x: p.u * Math.cos(p.theta) - p.g * Math.sin(a) * t,
      y: p.u * Math.sin(p.theta) - p.g * Math.cos(a) * t,
    };
  }

  /**
   * Convert incline-frame coordinates to ordinary horizontal/vertical ones.
   * The launch point is the origin; the slope rises to the right.
   * When firing down the slope the body moves to the LEFT, down the same slope.
   */
  function toWorld(p, pt) {
    const ca = Math.cos(p.alpha), sa = Math.sin(p.alpha);
    // unit vector along the motion's slope direction, and the outward normal
    const ex = p.direction === "down" ? [-ca, -sa] : [ca, sa];
    const ey = [-sa, ca];
    return { X: pt.x * ex[0] + pt.y * ey[0], Y: pt.x * ex[1] + pt.y * ey[1] };
  }

  /** Sample the trajectory (world coordinates) for drawing. */
  function trajectory(p, n = 200) {
    const { T } = analyse(p);
    const pts = [];
    for (let i = 0; i <= n; i++) {
      const t = (T * i) / n;
      pts.push({ t, ...toWorld(p, positionIncline(p, t)) });
    }
    return pts;
  }

  /** Range along the incline as a function of theta (for the R-theta graph). */
  function rangeCurve(p, n = 180) {
    const a = signedAlpha(p.alpha, p.direction);
    const out = [];
    const thetaMax = Math.PI / 2 - a; // beyond this the launch points into/behind the slope
    for (let i = 0; i <= n; i++) {
      const th = (Math.min(Math.PI / 2, thetaMax) * i) / n;
      out.push({ theta: th, R: analyse({ ...p, theta: th }).R });
    }
    return out;
  }

  /**
   * Inverse problem: which launch angles land the body exactly at distance D along the slope?
   * Solves u^2 [sin(2 theta + a) - sin a] = D g cos^2 a  for theta.
   * Returns 0, 1 or 2 angles (the "low" and "high" shots).
   */
  function anglesForTarget(p, D) {
    const a = signedAlpha(p.alpha, p.direction);
    const k = (D * p.g * Math.cos(a) ** 2) / (p.u * p.u) + Math.sin(a);
    if (k > 1 + 1e-12) return []; // out of reach
    const base = Math.asin(Math.min(1, k));
    const candidates = [(base - a) / 2, (Math.PI - base - a) / 2];
    const valid = candidates.filter((th) => th > 0 && th < Math.PI / 2 - a + 1e-12);
    // remove duplicates (when the target is exactly at R_max)
    return valid.filter((th, i) => valid.findIndex((o) => Math.abs(o - th) < 1e-9) === i);
  }

  /**
   * Numerical check: step the motion forward with small time steps (velocity Verlet)
   * until the body comes back to the incline. Used by the tests and the "verify" panel
   * to show that the formulas really match the motion.
   */
  function simulate(p, dt = 1e-5) {
    const a = signedAlpha(p.alpha, p.direction);
    const ax = -p.g * Math.sin(a), ay = -p.g * Math.cos(a);
    let x = 0, y = 0, vx = p.u * Math.cos(p.theta), vy = p.u * Math.sin(p.theta), t = 0;
    while (true) {
      const nx = x + vx * dt + 0.5 * ax * dt * dt;
      const ny = y + vy * dt + 0.5 * ay * dt * dt;
      vx += ax * dt; vy += ay * dt; t += dt;
      if (ny < 0 && t > dt * 2) {
        // linear interpolation back to y = 0
        const f = y / (y - ny);
        return { T: t - dt + f * dt, R: x + f * (nx - x) };
      }
      x = nx; y = ny;
      if (t > 1e4) return null;
    }
  }

  return { deg, rad, analyse, positionIncline, velocityIncline, toWorld, trajectory, rangeCurve, anglesForTarget, simulate };
});
