/* Incline Projectile Lab: drawing, animation and the user interface.
   All physics comes from window.InclinePhysics (src/physics.js). */
(function () {
  "use strict";
  const P = window.InclinePhysics;
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 2) => (Number.isFinite(x) ? x.toFixed(d) : "–");

  let lang = "en";
  const t = (k) => window.I18N[lang][k] ?? window.I18N.en[k] ?? k;

  const state = {
    anim: null,        // {start, T} while the ball is flying
    tNow: 0,
    flag: null,        // distance along the slope for the challenge, or null
    lastShotR: null,
  };

  // ---------- reading inputs ----------
  function params() {
    return {
      u: +$("u").value,
      theta: P.rad(+$("theta").value),
      alpha: P.rad(+$("alpha").value),
      g: +$("planet").value,
      direction: document.querySelector('input[name="dir"]:checked').value,
    };
  }

  // ---------- scene drawing ----------
  const scene = $("scene"), ctx = scene.getContext("2d");
  const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();

  function fitCanvas(c) {
    const ratio = window.devicePixelRatio || 1;
    const w = c.clientWidth, h = Math.round((w * c.height) / c.width) || c.height;
    if (c._w !== w) { c._w = w; c._h = h; c.width = w * ratio; c.height = h * ratio; c.getContext("2d").setTransform(ratio, 0, 0, ratio, 0, 0); }
    return { w: c._w, h: c._h };
  }

  /** Choose a world-to-pixel mapping that fits the path, the slope and the flag. */
  function makeView(p, a, w, h) {
    const pts = P.trajectory(p, 120);
    if ($("showBest").checked) pts.push(...P.trajectory({ ...p, theta: a.thetaBest }, 60));
    const reach = Math.max(Math.abs(a.R), a.Rmax * ($("showBest").checked ? 1 : 0), state.flag ?? 0, 1);
    for (const s of [-0.12 * reach, 1.12 * reach]) pts.push(P.toWorld(p, { x: s, y: 0 }));
    let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
    for (const q of pts) { minX = Math.min(minX, q.X); maxX = Math.max(maxX, q.X); minY = Math.min(minY, q.Y); maxY = Math.max(maxY, q.Y); }
    const pad = 36;
    const s = Math.min((w - 2 * pad) / (maxX - minX || 1), (h - 2 * pad) / (maxY - minY || 1));
    const ox = pad + ((w - 2 * pad) - s * (maxX - minX)) / 2 - s * minX;
    const oy = h - pad - ((h - 2 * pad) - s * (maxY - minY)) / 2 + s * minY;
    return { s, px: (q) => [ox + s * q.X, oy - s * q.Y], reach };
  }

  function arrow(x1, y1, x2, y2, color, label) {
    const ang = Math.atan2(y2 - y1, x2 - x1), L = Math.hypot(x2 - x1, y2 - y1);
    if (L < 2) return;
    ctx.strokeStyle = ctx.fillStyle = color; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - 9 * Math.cos(ang - 0.4), y2 - 9 * Math.sin(ang - 0.4));
    ctx.lineTo(x2 - 9 * Math.cos(ang + 0.4), y2 - 9 * Math.sin(ang + 0.4));
    ctx.closePath(); ctx.fill();
    if (label) { ctx.font = "13px sans-serif"; ctx.fillText(label, x2 + 6, y2 - 6); }
  }

  function drawScene() {
    const { w, h } = fitCanvas(scene);
    const p = params(), a = P.analyse(p), v = makeView(p, a, w, h);
    ctx.clearRect(0, 0, w, h);

    // slope (filled ground below the line)
    const s0 = P.toWorld(p, { x: -0.3 * v.reach, y: 0 }), s1 = P.toWorld(p, { x: 1.4 * v.reach, y: 0 });
    const [x0, y0] = v.px(s0), [x1, y1] = v.px(s1);
    ctx.fillStyle = css("--slope") + "33"; ctx.strokeStyle = css("--slope"); ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.lineTo(x1, h + 10); ctx.lineTo(x0, h + 10); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();

    // angle markers at the launch point
    const [lx, ly] = v.px({ X: 0, Y: 0 });
    const dirSign = p.direction === "down" ? -1 : 1;
    ctx.strokeStyle = css("--muted"); ctx.setLineDash([4, 4]); ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(lx + dirSign * 70, ly); ctx.stroke(); ctx.setLineDash([]);
    ctx.font = "13px sans-serif"; ctx.fillStyle = css("--muted");
    ctx.fillText("α", lx + dirSign * 60 - 4, ly + (p.direction === "down" ? 16 : -6));

    // best-angle ghost path
    if ($("showBest").checked && Math.abs(a.thetaBest - p.theta) > 1e-3) {
      ctx.strokeStyle = css("--best"); ctx.setLineDash([6, 6]); ctx.lineWidth = 1.5;
      ctx.beginPath();
      P.trajectory({ ...p, theta: a.thetaBest }, 120).forEach((q, i) => { const [x, y] = v.px(q); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); });
      ctx.stroke(); ctx.setLineDash([]);
    }

    // predicted path
    ctx.strokeStyle = css("--accent"); ctx.lineWidth = 2; ctx.globalAlpha = state.anim ? 0.35 : 1;
    ctx.beginPath();
    P.trajectory(p, 200).forEach((q, i) => { const [x, y] = v.px(q); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); });
    ctx.stroke(); ctx.globalAlpha = 1;

    // greatest height above the slope (at T/2): perpendicular dashed line
    const top = P.toWorld(p, P.positionIncline(p, a.T / 2)), foot = P.toWorld(p, { x: P.positionIncline(p, a.T / 2).x, y: 0 });
    const [tx, ty] = v.px(top), [fx, fy] = v.px(foot);
    ctx.strokeStyle = css("--muted"); ctx.setLineDash([3, 4]);
    ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(tx, ty); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = css("--muted"); ctx.fillText("H", (tx + fx) / 2 + 6, (ty + fy) / 2);

    // flag for the challenge
    if (state.flag != null) {
      const [gx, gy] = v.px(P.toWorld(p, { x: state.flag, y: 0 }));
      ctx.strokeStyle = css("--ink"); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx, gy - 34); ctx.stroke();
      ctx.fillStyle = css("--accent2");
      ctx.beginPath(); ctx.moveTo(gx, gy - 34); ctx.lineTo(gx + 18, gy - 28); ctx.lineTo(gx, gy - 22); ctx.closePath(); ctx.fill();
    }

    // the ball and its velocity components at time tNow
    const tb = Math.min(state.tNow, a.T);
    const pos = P.toWorld(p, P.positionIncline(p, tb));
    const [bx, by] = v.px(pos);
    if ($("showVectors").checked) {
      const vel = P.velocityIncline(p, tb), k = 40 / p.u; // pixels per (m/s)
      const along = P.toWorld(p, { x: vel.x, y: 0 }), perp = P.toWorld(p, { x: 0, y: vel.y }), full = P.toWorld(p, vel);
      arrow(bx, by, bx + k * along.X, by - k * along.Y, css("--good"), "vₓ′");
      arrow(bx, by, bx + k * perp.X, by - k * perp.Y, css("--accent2"), "v_y′");
      arrow(bx, by, bx + k * full.X, by - k * full.Y, css("--ink"), "v");
    }
    ctx.fillStyle = css("--accent");
    ctx.beginPath(); ctx.arc(bx, by, 7, 0, 2 * Math.PI); ctx.fill();

    $("clock").textContent = `t = ${fmt(tb)} s  /  T = ${fmt(a.T)} s`;
  }

  // ---------- R vs theta graph ----------
  const graph = $("graph"), gtx = graph.getContext("2d");
  function drawGraph() {
    const { w, h } = fitCanvas(graph);
    const p = params(), a = P.analyse(p), curve = P.rangeCurve(p, 180);
    gtx.clearRect(0, 0, w, h);
    const L = 48, B = 34, T = 14, Rt = 14;
    const maxR = Math.max(a.Rmax, 1e-9);
    const X = (th) => L + ((w - L - Rt) * th) / (Math.PI / 2);
    const Y = (r) => h - B - ((h - B - T) * Math.max(r, 0)) / maxR;
    gtx.strokeStyle = css("--line"); gtx.fillStyle = css("--muted"); gtx.font = "12px sans-serif"; gtx.lineWidth = 1;
    for (let d = 0; d <= 90; d += 15) {
      gtx.beginPath(); gtx.moveTo(X(P.rad(d)), T); gtx.lineTo(X(P.rad(d)), h - B); gtx.stroke();
      gtx.fillText(d + "°", X(P.rad(d)) - 8, h - B + 16);
    }
    for (let i = 0; i <= 4; i++) {
      const r = (maxR * i) / 4;
      gtx.beginPath(); gtx.moveTo(L, Y(r)); gtx.lineTo(w - Rt, Y(r)); gtx.stroke();
      gtx.fillText(fmt(r, 1), 4, Y(r) + 4);
    }
    gtx.fillText("θ", w - Rt - 8, h - 4); gtx.fillText("R (m)", 4, T - 2);
    gtx.strokeStyle = css("--accent"); gtx.lineWidth = 2; gtx.beginPath();
    let started = false;
    for (const c of curve) { if (c.R < 0) continue; started ? gtx.lineTo(X(c.theta), Y(c.R)) : gtx.moveTo(X(c.theta), Y(c.R)); started = true; }
    gtx.stroke();
    gtx.fillStyle = css("--best"); gtx.beginPath(); gtx.arc(X(a.thetaBest), Y(a.Rmax), 5, 0, 2 * Math.PI); gtx.fill();
    if (state.flag != null) {
      gtx.strokeStyle = css("--accent2"); gtx.setLineDash([5, 5]);
      gtx.beginPath(); gtx.moveTo(L, Y(state.flag)); gtx.lineTo(w - Rt, Y(state.flag)); gtx.stroke(); gtx.setLineDash([]);
    }
    if (a.R >= 0) { gtx.fillStyle = css("--accent"); gtx.beginPath(); gtx.arc(X(p.theta), Y(a.R), 6, 0, 2 * Math.PI); gtx.fill(); }
  }

  // ---------- results with working ----------
  function row(name, val, work) {
    return `<div class="row"><span class="name">${name}</span><span class="val">${val}</span>${work ? `<span class="work">${work}</span>` : ""}</div>`;
  }

  function drawResults() {
    const p = params(), a = P.analyse(p);
    const A = p.direction === "down" ? -p.alpha : p.alpha; // signed alpha used in the formulas
    const aStr = p.direction === "down" ? `(−${fmt(P.deg(p.alpha), 1)}°)` : `${fmt(P.deg(p.alpha), 1)}°`;
    const th = fmt(P.deg(p.theta), 1) + "°";
    let html = "";
    html += row(t("rT"), `${fmt(a.T)} s`,
      `T = 2u sinθ / (g cosα) = 2×${p.u}×sin${th} / (${p.g}×cos${aStr})`);
    html += row(t("rR"), `${fmt(a.R)} m`,
      `R = u²[sin(2θ+α) − sinα] / (g cos²α) = ${p.u}²[sin${fmt(P.deg(2 * p.theta + A), 1)}° − sin${aStr}] / (${p.g}×cos²${aStr})`);
    html += row(t("rH"), `${fmt(a.H)} m`, `H = u² sin²θ / (2g cosα)`);
    html += row(t("rBest"), `${fmt(P.deg(a.thetaBest), 1)}°`,
      p.direction === "down" ? `θ = 45° + α/2` : `θ = 45° − α/2`);
    html += row(t("rRmax"), `${fmt(a.Rmax)} m`,
      p.direction === "down" ? `Rmax = u² / (g(1 − sinα))` : `Rmax = u² / (g(1 + sinα))`);
    html += row(t("rV"), `${fmt(a.vLand)} m/s`, `v = √(vₓ′² + v_y′²) = √(${fmt(a.vx)}² + ${fmt(a.vy)}²)`);
    html += row(t("rHit"), `${fmt(P.deg(a.landingAngle), 1)}°`, "");
    if (p.alpha > 0) {
      const hgt = a.landingHeight;
      html += row(t("rDrop"), `${fmt(Math.abs(hgt))} m`, hgt >= 0 ? t("above") : t("below"));
    }
    if (a.perpendicularTheta != null)
      html += row("⟂", `${fmt(P.deg(a.perpendicularTheta), 1)}°`, `${t("perp")} ${fmt(P.deg(a.perpendicularTheta), 1)}°`);
    $("results").innerHTML = html;

    const warn = $("warning");
    if (a.R < 0) { warn.hidden = false; warn.textContent = t("behind"); } else warn.hidden = true;

    $("uOut").textContent = `${p.u} m/s`;
    $("thetaOut").textContent = th;
    $("alphaOut").textContent = `${fmt(P.deg(p.alpha), 1)}°`;
  }

  // ---------- challenge ----------
  function newChallenge() {
    const p = params(), a = P.analyse(p);
    state.flag = +(a.Rmax * (0.35 + 0.6 * Math.random())).toFixed(2);
    $("solution").hidden = true;
    $("challengeStatus").className = "status";
    $("challengeStatus").textContent = `${t("flagAt")}: ${fmt(state.flag)} m. ${t("tryIt")}`;
    redraw();
  }

  function judgeShot() {
    if (state.flag == null) return;
    const p = params(), a = P.analyse(p), st = $("challengeStatus");
    if (a.Rmax < state.flag) { st.className = "status bad"; st.textContent = t("unreachable"); return; }
    const err = a.R - state.flag;
    if (Math.abs(err) <= 0.02 * state.flag) {
      st.className = "status good"; st.textContent = `${t("hit")} ${fmt(state.flag)} m, θ = ${fmt(P.deg(p.theta), 1)}°.`;
    } else {
      st.className = "status bad"; st.textContent = `${t("miss")} ${fmt(Math.abs(err))} m (${err < 0 ? t("tooShort") : t("tooLong")}).`;
    }
  }

  function showSolution() {
    if (state.flag == null) newChallenge();
    const p = params(), D = state.flag;
    const A = p.direction === "down" ? -p.alpha : p.alpha;
    const k = (D * p.g * Math.cos(A) ** 2) / (p.u * p.u) + Math.sin(A);
    const angles = P.anglesForTarget(p, D);
    const box = $("solution");
    box.hidden = false;
    if (!angles.length) { box.innerHTML = `<p>${t("unreachable")}</p>`; return; }
    box.innerHTML = `
      <p class="m">D = u²[sin(2θ + α) − sin α] / (g cos²α)</p>
      <p class="m">⇒ sin(2θ + α) = Dg cos²α / u² + sin α = ${fmt(k, 4)}</p>
      <p class="m">⇒ 2θ + α = ${fmt(P.deg(Math.asin(Math.min(1, k))), 2)}° ${angles.length > 1 ? `or ${fmt(180 - P.deg(Math.asin(Math.min(1, k))), 2)}°` : ""}</p>
      <p><b>θ = ${angles.map((x) => fmt(P.deg(x), 2) + "°").join(" , ")}</b></p>
      <p>${angles.length > 1 ? t("twoShots") : t("oneShot")}</p>`;
  }

  // ---------- animation ----------
  function fire() {
    const a = P.analyse(params());
    if (!(a.T > 0)) return;
    state.anim = { start: performance.now(), T: a.T };
    requestAnimationFrame(step);
  }
  function step(now) {
    if (!state.anim) return;
    const speed = +$("playback").value;
    state.tNow = ((now - state.anim.start) / 1000) * speed;
    if (state.tNow >= state.anim.T) { state.tNow = state.anim.T; state.anim = null; drawScene(); judgeShot(); return; }
    drawScene();
    requestAnimationFrame(step);
  }
  function reset() { state.anim = null; state.tNow = 0; drawScene(); }

  // ---------- language ----------
  function applyLang() {
    document.documentElement.lang = lang === "bn" ? "bn" : "en";
    document.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
    $("langBtn").textContent = t("langBtn");
    $("theory").innerHTML = t("theory");
    document.title = t("title");
    redraw();
  }

  function redraw() { drawScene(); drawGraph(); drawResults(); }

  // ---------- wiring ----------
  ["u", "theta", "alpha", "planet", "showVectors", "showBest"].forEach((id) =>
    $(id).addEventListener("input", () => { state.anim = null; state.tNow = 0; redraw(); }));
  document.querySelectorAll('input[name="dir"]').forEach((r) => r.addEventListener("change", () => { state.tNow = 0; state.flag = null; $("challengeStatus").textContent = ""; $("solution").hidden = true; redraw(); }));
  ["u", "alpha", "planet"].forEach((id) => $(id).addEventListener("input", () => { if (state.flag != null) { state.flag = null; $("challengeStatus").textContent = ""; $("solution").hidden = true; } }));
  $("fireBtn").addEventListener("click", fire);
  $("resetBtn").addEventListener("click", reset);
  $("newChallenge").addEventListener("click", newChallenge);
  $("showSolution").addEventListener("click", showSolution);
  $("langBtn").addEventListener("click", () => { lang = lang === "en" ? "bn" : "en"; applyLang(); });
  window.addEventListener("resize", redraw);
  window.matchMedia("(prefers-color-scheme: dark)").addEventListener?.("change", redraw);

  applyLang();
})();
