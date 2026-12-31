// Interface text in English and Bengali. Physics symbols stay the same in both.
window.I18N = {
  en: {
    title: "Incline Projectile Lab",
    subtitle: "Projectile motion on an inclined plane, with the maths working live",
    fire: "Fire", reset: "Reset", showVectors: "Velocity components", showBest: "Best-angle path", speed: "Playback",
    inputs: "Inputs", u: "Launch speed u", theta: "Angle above the incline θ", alpha: "Incline angle α",
    gravity: "Gravity g", earth: "Earth (9.8 m/s²)", moon: "Moon (1.62 m/s²)", mars: "Mars (3.71 m/s²)", jupiter: "Jupiter (24.79 m/s²)",
    direction: "Fire", upSlope: "Up the slope", downSlope: "Down the slope",
    results: "Results and working",
    graphTitle: "Range along the slope R vs launch angle θ",
    graphHint: "The dot is your current angle. The peak is the best angle, θ = 45° ∓ α/2.",
    challengeTitle: "Challenge: hit the flag",
    challengeText: "A flag is placed on the slope. Keep u, α and g as they are and find a launch angle θ that hits it (within 2% of the distance).",
    newChallenge: "New flag", showSolution: "Show the solution",
    theoryTitle: "The idea in one picture",
    footer: "Open source (MIT). All the maths lives in src/physics.js and is checked by tests.",
    langBtn: "বাংলা",
    // results
    rT: "Time of flight", rR: "Range along the slope", rH: "Greatest height above the slope",
    rBest: "Best angle for this slope", rRmax: "Largest possible range", rV: "Landing speed", rHit: "Landing angle with the slope",
    rDrop: "Landing point is", above: "above the launch point", below: "below the launch point",
    behind: "Your θ is so steep that the body goes over the top and lands behind the launch point (R < 0).",
    perp: "It hits the slope at right angles when cot θ = 2 tan α, that is θ =",
    hit: "Hit! The flag is", miss: "Missed by", tooShort: "short", tooLong: "too far", unreachable: "This flag is out of reach for this u, α and g. Make a new flag.",
    twoShots: "Two angles work: a low, fast shot and a high, slow one.",
    oneShot: "Only one angle works (the flag is right at the maximum range).",
    flagAt: "Flag distance along the slope", tryIt: "Set θ and press Fire.",
    theory: `<ol>
      <li>Tilt your axes: take x′ along the slope and y′ at right angles to it.</li>
      <li>Gravity splits into <b>g sin α</b> down the slope and <b>g cos α</b> into the slope.</li>
      <li>Both are constant, so each axis is just <i>s = ut + ½at²</i>.</li>
      <li>Landing means y′ = 0: <span class="m">T = 2u sin θ / (g cos α)</span>.</li>
      <li>Put T into x′(t) and tidy up with sin A − sin B to get
        <span class="m">R = u²[sin(2θ + α) − sin α] / (g cos²α)</span>.</li>
      <li>R is largest when sin(2θ + α) = 1, so <span class="m">θ<sub>best</sub> = 45° − α/2</span> and
        <span class="m">R<sub>max</sub> = u² / (g(1 + sin α))</span>. Down the slope, replace α with −α.</li>
    </ol>`,
  },
  bn: {
    title: "আনত তলে প্রক্ষেপক ল্যাব",
    subtitle: "আনত তলে প্রক্ষেপকের গতি, সাথে সাথে পুরো গণিত",
    fire: "ছোড়ো", reset: "আবার শুরু", showVectors: "বেগের উপাংশ", showBest: "সেরা কোণের পথ", speed: "গতি",
    inputs: "ইনপুট", u: "নিক্ষেপ বেগ u", theta: "তলের সাথে কোণ θ", alpha: "আনত তলের কোণ α",
    gravity: "অভিকর্ষজ ত্বরণ g", earth: "পৃথিবী (9.8 m/s²)", moon: "চাঁদ (1.62 m/s²)", mars: "মঙ্গল (3.71 m/s²)", jupiter: "বৃহস্পতি (24.79 m/s²)",
    direction: "দিক", upSlope: "ঢাল বেয়ে উপরে", downSlope: "ঢাল বেয়ে নিচে",
    results: "ফলাফল ও সমাধান",
    graphTitle: "ঢাল বরাবর পাল্লা R বনাম নিক্ষেপ কোণ θ",
    graphHint: "বিন্দুটি তোমার বর্তমান কোণ। চূড়াটি সেরা কোণ, θ = 45° ∓ α/2।",
    challengeTitle: "চ্যালেঞ্জ: পতাকায় লাগাও",
    challengeText: "ঢালের উপর একটি পতাকা আছে। u, α ও g না বদলে এমন একটি কোণ θ বের করো যাতে বস্তুটি পতাকায় পড়ে (দূরত্বের 2% এর মধ্যে)।",
    newChallenge: "নতুন পতাকা", showSolution: "সমাধান দেখাও",
    theoryTitle: "মূল ধারণা",
    footer: "ওপেন সোর্স (MIT)। সব গণিত src/physics.js ফাইলে আছে এবং টেস্ট দিয়ে যাচাই করা।",
    langBtn: "English",
    rT: "উড্ডয়নকাল", rR: "ঢাল বরাবর পাল্লা", rH: "তল থেকে সর্বোচ্চ উচ্চতা",
    rBest: "এই ঢালের জন্য সেরা কোণ", rRmax: "সর্বোচ্চ পাল্লা", rV: "পতনের বেগ", rHit: "পতনের সময় তলের সাথে কোণ",
    rDrop: "পতন বিন্দু", above: "নিক্ষেপ বিন্দু থেকে উপরে", below: "নিক্ষেপ বিন্দু থেকে নিচে",
    behind: "θ এত বড় যে বস্তুটি পেছনে গিয়ে নিক্ষেপ বিন্দুর পেছনে পড়ে (R < 0)।",
    perp: "cot θ = 2 tan α হলে বস্তুটি তলে লম্বভাবে পড়ে, অর্থাৎ θ =",
    hit: "লেগেছে! পতাকা", miss: "লাগেনি, ব্যবধান", tooShort: "কম", tooLong: "বেশি", unreachable: "এই u, α ও g দিয়ে পতাকায় পৌঁছানো যাবে না। নতুন পতাকা নাও।",
    twoShots: "দুটি কোণই কাজ করে: একটি নিচু ও দ্রুত, অন্যটি উঁচু ও ধীর।",
    oneShot: "শুধু একটি কোণ কাজ করে (পতাকা ঠিক সর্বোচ্চ পাল্লায়)।",
    flagAt: "ঢাল বরাবর পতাকার দূরত্ব", tryIt: "θ ঠিক করে ছোড়ো চাপো।",
    theory: `<ol>
      <li>অক্ষ ঘুরিয়ে নাও: x′ ঢাল বরাবর, y′ ঢালের লম্ব বরাবর।</li>
      <li>অভিকর্ষ দুই ভাগ হয়: ঢাল বরাবর নিচে <b>g sin α</b> এবং তলের দিকে <b>g cos α</b>।</li>
      <li>দুটিই ধ্রুব, তাই প্রতিটি অক্ষে <i>s = ut + ½at²</i>।</li>
      <li>তলে পড়া মানে y′ = 0: <span class="m">T = 2u sin θ / (g cos α)</span>।</li>
      <li>T কে x′(t) তে বসিয়ে sin A − sin B সূত্রে সাজালে
        <span class="m">R = u²[sin(2θ + α) − sin α] / (g cos²α)</span>।</li>
      <li>sin(2θ + α) = 1 হলে R সর্বোচ্চ, তাই <span class="m">θ<sub>best</sub> = 45° − α/2</span> এবং
        <span class="m">R<sub>max</sub> = u² / (g(1 + sin α))</span>। ঢাল বেয়ে নিচে ছুড়লে α এর জায়গায় −α বসাও।</li>
    </ol>`,
  },
};
