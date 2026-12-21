/* roughwork — mental maths drill: generated problems, typed answers, timed */
(function () {
  "use strict";
  var A = window.RWApp, H = A.helpers;
  var esc = H.esc, pad = H.pad;

  var MODES = {
    "2": { label: "2 minutes", ms: 120000, cap: 0, note: "warm-up sprint" },
    "5": { label: "5 minutes, 50 problems", ms: 300000, cap: 50, note: "sectional pace" },
    "8": { label: "8 minutes, 80 problems", ms: 480000, cap: 80, note: "test conditions" }
  };

  var OPS = [
    { id: "add", label: "addition" },
    { id: "sub", label: "subtraction" },
    { id: "mul", label: "multiplication" },
    { id: "div", label: "division" },
    { id: "pct", label: "percentages" },
    { id: "sq", label: "squares" }
  ];

  var cfg = { mode: "8", ops: { add: 1, sub: 1, mul: 1, div: 1, pct: 1, sq: 1 } };

  function rnd(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }

  function gen(op) {
    var a, b, q;
    switch (op) {
      case "add":
        if (Math.random() < 0.5) { a = rnd(19, 99); b = rnd(19, 99); }
        else { a = rnd(120, 899); b = rnd(120, 899); }
        return { op: op, text: a + " + " + b, ans: a + b };
      case "sub":
        a = rnd(60, 400); b = rnd(11, a - 10);
        return { op: op, text: a + " − " + b, ans: a - b };
      case "mul":
        if (Math.random() < 0.55) { a = rnd(13, 99); b = rnd(3, 12); }
        else { a = rnd(12, 39); b = rnd(11, 29); }
        return { op: op, text: a + " × " + b, ans: a * b };
      case "div":
        b = rnd(3, 19); q = rnd(4, 29); a = b * q;
        return { op: op, text: a + " ÷ " + b, ans: q };
      case "pct":
        a = rnd(2, 40) * 20; b = pick([5, 10, 15, 20, 25, 30, 40, 50]);
        return { op: op, text: b + "% of " + a, ans: (a * b) / 100 };
      case "sq":
        a = rnd(12, 49);
        return { op: op, text: a + "²", ans: a * a };
    }
  }

  function nextProblem(prev) {
    var on = OPS.filter(function (o) { return cfg.ops[o.id]; }).map(function (o) { return o.id; });
    if (!on.length) on = ["add"];
    var p, guard = 0;
    do { p = gen(pick(on)); guard++; } while (prev && p.text === prev.text && guard < 20);
    return p;
  }

  function drillRoute(root) {
    if (window.RWClearTimers) window.RWClearTimers();
    var best = A.S().drill.best;
    var html = '<div class="sec-head"><div class="label">mental maths</div><h1>Type the answer, next problem.</h1>';
    html += '<p class="lede">Generated fresh on every run, so nothing is memorised. CAT gives you no calculator; this is the part that buys you minutes in DILR.</p></div>';
    html += '<div class="grid2" style="margin-top:30px"><div>';
    html += '<div class="label">length</div><div class="opts-grid" id="modes">';
    Object.keys(MODES).forEach(function (k) {
      html += '<label class="chk"><input type="radio" name="mode" value="' + k + '"' + (cfg.mode === k ? " checked" : "") + ">" + esc(MODES[k].label) + "</label>";
    });
    html += "</div>";
    html += '<div class="label" style="margin-top:26px">what comes up</div><div class="opts-grid" id="ops">';
    OPS.forEach(function (o) {
      html += '<label class="chk"><input type="checkbox" value="' + o.id + '"' + (cfg.ops[o.id] ? " checked" : "") + ">" + esc(o.label) + "</label>";
    });
    html += "</div>";
    html += '<div class="row" style="margin-top:26px"><button class="btn primary" id="start">start drill</button><span class="tiny muted" id="modenote"></span></div>';
    html += "</div><div>";
    html += '<div class="label">your best</div><dl class="kv">';
    html += "<dt>2 minutes</dt><dd>" + (best["2"] || 0) + " correct</dd>";
    html += "<dt>8 minutes / 80</dt><dd>" + (best["8"] || 0) + " correct</dd>";
    html += "<dt>runs</dt><dd>" + (A.S().drill.runs || 0) + "</dd></dl>";
    html += '<div class="note" style="margin-top:26px"><p style="margin:0">Zetamac-style scoring: only correct answers count, a wrong answer moves on immediately. 80 in 8 minutes is the test-condition target; 40 is a solid start.</p></div>';
    html += "</div></div>";
    root.innerHTML = html;

    H.qsa('input[name=mode]').forEach(function (r) {
      r.addEventListener("change", function () { cfg.mode = this.value; H.qs("#modenote").textContent = MODES[cfg.mode].note; });
    });
    H.qsa('#ops input').forEach(function (c) {
      c.addEventListener("change", function () { cfg.ops[this.value] = this.checked ? 1 : 0; });
    });
    H.qs("#modenote").textContent = MODES[cfg.mode].note;
    H.qs("#start").addEventListener("click", function () { run(root); });
  }

  function run(root) {
    var mode = MODES[cfg.mode];
    var st = {
      score: 0, wrong: 0, attempts: 0, typed: "", p: null,
      byOp: {}, missed: [], startedAt: Date.now(), limit: mode.ms, cap: mode.cap, over: false
    };
    root.innerHTML = '<div class="qbar"><span class="tiny muted">drill · ' + esc(mode.label) + '</span><div class="meter"><i id="bar" style="width:100%"></i></div><span class="tiny num" id="clock">--:--</span></div>' +
      '<div class="drill-stage"><div class="problem" id="problem">—</div><div class="answerbox empty" id="answer">0</div>' +
      '<div class="drill-hud"><span id="scoreline">score 0</span><span id="leftline"></span></div></div>' +
      '<div class="keypad" id="keypad"></div>' +
      '<div class="row" style="margin-top:22px;justify-content:space-between"><span class="hint">digits and <kbd>Enter</kbd> · <kbd>Backspace</kbd> to fix · <kbd>Esc</kbd> to stop</span><button class="btn ghost sm" id="stop">stop</button></div>';

    var answerEl = H.qs("#answer"), problemEl = H.qs("#problem"), scoreEl = H.qs("#scoreline"), clockEl = H.qs("#clock"), barEl = H.qs("#bar");

    /* keypad for touch */
    var kp = H.qs("#keypad"), kpHtml = "";
    ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "del", "ok"].forEach(function (k) {
      kpHtml += '<button data-k="' + k + '"' + (k === "del" ? ' class="wide"' : "") + ">" + (k === "del" ? "⌫" : k === "ok" ? "↵" : k) + "</button>";
    });
    kp.innerHTML = kpHtml;
    H.qsa("#keypad button").forEach(function (b) {
      b.addEventListener("click", function (e) { e.preventDefault(); press(b.getAttribute("data-k")); });
    });

    function paint() {
      problemEl.textContent = st.p.text;
      answerEl.textContent = st.typed || "0";
      answerEl.className = "answerbox" + (st.typed ? "" : " empty");
      scoreEl.textContent = "score " + st.score + (st.wrong ? " · " + st.wrong + " wrong" : "");
      if (st.cap) H.qs("#leftline").textContent = Math.max(0, st.cap - st.attempts) + " left";
    }
    function newProblem() {
      st.p = nextProblem(st.p);
      st.typed = "";
      paint();
    }
    function tick() {
      var left = Math.max(0, st.limit - (Date.now() - st.startedAt));
      var m = Math.floor(left / 60000), s = Math.floor((left % 60000) / 1000);
      clockEl.textContent = m + ":" + pad(s);
      barEl.style.width = (100 * left) / st.limit + "%";
      if (left <= 0) finish();
    }
    function submit() {
      if (st.over || !st.p) return;
      if (st.typed === "") return;
      var val = parseInt(st.typed, 10);
      st.attempts += 1;
      var ok = val === st.p.ans;
      if (ok) { st.score += 1; answerEl.classList.add("right"); }
      else {
        st.wrong += 1;
        st.missed.push(st.p.text + " = " + st.p.ans);
        answerEl.classList.add("wrong");
        answerEl.textContent = st.p.ans;
      }
      st.byOp[st.p.op] = st.byOp[st.p.op] || { c: 0, t: 0 };
      st.byOp[st.p.op].t += 1;
      if (ok) st.byOp[st.p.op].c += 1;
      if (st.cap && st.attempts >= st.cap) { clearTimers(); setTimeout(finish, 260); return; }
      clearTimers();
      timers.push(setTimeout(function () {
        newProblem();
        restartClock();
      }, ok ? 90 : 620));
      scoreEl.textContent = "score " + st.score + (st.wrong ? " · " + st.wrong + " wrong" : "");
    }
    var timers = [];
    function clearTimers() { timers.forEach(function (t) { clearTimeout(t); clearInterval(t); }); timers = []; }
    function restartClock() { timers.push(setInterval(tick, 250)); }

    function press(k) {
      if (st.over) return;
      if (k === "del") st.typed = st.typed.slice(0, -1);
      else if (k === "ok") return submit();
      else if (st.typed.length < 7) st.typed += k;
      answerEl.textContent = st.typed || "0";
      answerEl.className = "answerbox" + (st.typed ? "" : " empty");
    }

    function onKey(e) {
      if (st.over) return;
      if (/^[0-9]$/.test(e.key)) { e.preventDefault(); press(e.key); }
      else if (e.key === "Backspace") { e.preventDefault(); press("del"); }
      else if (e.key === "Enter") { e.preventDefault(); submit(); }
      else if (e.key === "Escape") { finish(); }
    }

    function finish() {
      if (st.over) return;
      st.over = true;
      clearTimers();
      document.removeEventListener("keydown", onKey);
      var S = A.S();
      S.drill.runs = (S.drill.runs || 0) + 1;
      var bestKey = cfg.mode === "2" ? "2" : "8";
      if (cfg.mode !== "5" && st.score > (S.drill.best[bestKey] || 0)) S.drill.best[bestKey] = st.score;
      S.drill.last = { at: Date.now(), score: st.score, mode: cfg.mode };
      A.save();
      var xp = Math.max(0, Math.round(st.score / 4));
      if (xp) H.award(xp);
      var used = Math.min(st.limit, Date.now() - st.startedAt);
      var acc = st.attempts ? Math.round((100 * st.score) / st.attempts) : 0;
      var rows = "";
      OPS.forEach(function (o) {
        var b = st.byOp[o.id];
        if (!b) return;
        rows += "<tr><td>" + esc(o.label) + '</td><td class="num">' + b.c + "/" + b.t + '</td><td class="num">' + Math.round((100 * b.c) / b.t) + "%</td></tr>";
      });
      var html = '<div class="qwrap"><div class="label">' + esc(MODES[cfg.mode].label) + "</div>";
      html += '<div class="bigscore" style="margin-top:16px">' + st.score + "<small> correct</small></div>";
      html += '<div class="tiny muted" style="margin-top:8px">' + st.attempts + " attempted · " + acc + "% right · " + Math.round(used / 1000) + "s of " + Math.round(st.limit / 1000) + "s · " + (st.attempts ? (Math.round((st.attempts / (used / 60000)) * 10) / 10) : 0) + " per minute</div>";
      html += '<table class="data"><thead><tr><th>operation</th><th>right</th><th>accuracy</th></tr></thead><tbody>' + rows + "</tbody></table>";
      if (st.missed.length) {
        html += '<hr class="rule"><div class="label">what to fix</div><div class="tiny mono" style="margin-top:8px;line-height:1.9;color:var(--ink2)">' + st.missed.slice(0, 14).map(esc).join(" &nbsp;·&nbsp; ") + "</div>";
      }
      html += '<div class="row" style="margin-top:28px"><button class="btn primary" id="again">run it again</button><a class="btn ghost" href="#/progress">progress</a></div></div>';
      root.innerHTML = html;
      H.qs("#again").addEventListener("click", function () { drillRoute(root); });
    }

    document.addEventListener("keydown", onKey);
    H.qs("#stop").addEventListener("click", function () { finish(); });
    newProblem();
    restartClock();
    tick();
  }

  window.RWApp.routes.drill = drillRoute;
  if (!window.RWClearTimers) window.RWClearTimers = function () { };
})();
