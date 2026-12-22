/* roughwork — core: state, storage, router, dashboard views */
(function () {
  "use strict";

  var RW = window.RW;
  var KEY = "roughwork.v1";
  var DAY = 86400000;

  /* ---------- helpers ---------- */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function pad(n) { return n < 10 ? "0" + n : "" + n; }
  function dayKey(d) {
    d = d || new Date();
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
  }
  function startOfDay(d) {
    d = d ? new Date(d) : new Date();
    return new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime();
  }
  function clamp(n, a, b) { return Math.max(a, Math.min(b, n)); }
  function pct(c, t) { return t ? Math.round((100 * c) / t) : 0; }
  function plural(n, one, many) { return n + " " + (n === 1 ? one : many || one + "s"); }
  function qs(sel, root) { return (root || document).querySelector(sel); }
  function qsa(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---------- state ---------- */
  function defaults() {
    return {
      v: 1, xp: 0, goal: 120,
      streak: { n: 0, last: null, best: 0 },
      days: {},
      lessons: {},
      topics: {},
      srs: {},
      misses: {},
      drill: { best: { "2": 0, "8": 0 }, runs: 0, last: null },
      placement: { done: false, at: null, start: {} },
      seen: {},
      track: "cat"
    };
  }
  /* Two exam tracks share one bank. CAT is the default; GMAT relabels the
     sections and says plainly what the shared bank does and does not cover. */
  var TRACKS = {
    cat: {
      label: "CAT",
      note: "",
      sections: {
        qa: { short: "QA", name: "Quantitative Aptitude" },
        dilr: { short: "DILR", name: "Data Interpretation & Logical Reasoning" },
        varc: { short: "VARC", name: "Verbal Ability & Reading Comprehension" }
      }
    },
    gmat: {
      label: "GMAT Focus",
      note: "GMAT Focus runs three sections of 45 minutes: Quant, Verbal and Data Insights. This bank is shared with the CAT path, so the arithmetic, algebra, data-interpretation and reading sets apply directly; GMAT-only item types (data sufficiency, critical reasoning, two-part analysis) are not in it yet.",
      sections: {
        qa: {
          short: "QUANT", name: "Quantitative Reasoning",
          blurb: "Arithmetic, algebra and number properties at GMAT pace. The on-screen calculator is allowed, but most of these are faster by hand."
        },
        dilr: {
          short: "DI", name: "Data Insights",
          blurb: "Tables, caselets and two-way grids: the arithmetic core of Data Insights."
        },
        varc: {
          short: "VERBAL", name: "Verbal Reasoning",
          blurb: "Reading for argument, inference and tone — the skill the Verbal section is actually testing."
        }
      }
    }
  };
  function track() { return TRACKS[S.track] || TRACKS.cat; }

  var S = defaults();
  function load() {
    var raw = null;
    try { raw = localStorage.getItem(KEY); } catch (e) { raw = null; }
    if (!raw) return;
    try {
      var o = JSON.parse(raw);
      if (!o || typeof o !== "object") return;
      var d = defaults();
      Object.keys(d).forEach(function (k) {
        if (o[k] !== undefined && o[k] !== null) d[k] = o[k];
      });
      d.drill = Object.assign({ best: { "2": 0, "8": 0 }, runs: 0, last: null }, d.drill);
      d.drill.best = Object.assign({ "2": 0, "8": 0 }, d.drill.best);
      S = d;
    } catch (e) { /* corrupt store: start fresh rather than crash */ }
  }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* private mode */ }
  }

  function dayRec(dk) {
    dk = dk || dayKey();
    if (!S.days[dk]) S.days[dk] = { q: 0, c: 0, xp: 0 };
    return S.days[dk];
  }
  function xpToday() { return dayRec().xp || 0; }

  function touchDay() {
    var t = dayKey();
    if (S.streak.last === t) return;
    var y = dayKey(new Date(Date.now() - DAY));
    S.streak.n = S.streak.last === y ? (S.streak.n || 0) + 1 : 1;
    S.streak.last = t;
    S.streak.best = Math.max(S.streak.best || 0, S.streak.n);
  }
  function award(n, quiet) {
    if (!n) return;
    touchDay();
    S.xp += n;
    dayRec().xp += n;
    save();
    renderStatus();
    if (!quiet) toast("+" + n + " xp");
  }
  function recordAnswer(q, correct, firstTry) {
    var d = dayRec();
    d.q += 1;
    if (correct) d.c += 1;
    S.seen[q.id] = 1;
    var tp = S.topics[q.topic] || (S.topics[q.topic] = { c: 0, t: 0 });
    tp.t += 1;
    if (correct) tp.c += 1;
    gradeSrs(q.id, correct, firstTry);
    // the day counts even when the answer was wrong and no XP was earned
    touchDay();
    save();
    renderStatus();
  }

  /* ---------- spaced review ---------- */
  var BOX_DAYS = [0, 1, 3, 7, 14, 30];
  function gradeSrs(qid, correct, firstTry) {
    var r = S.srs[qid] || (S.srs[qid] = { box: 0, due: 0, lapses: 0, seen: 0 });
    r.seen += 1;
    if (correct && firstTry) {
      r.box = clamp((r.box || 0) + 1, 0, 5);
      r.due = Date.now() + BOX_DAYS[r.box] * DAY;
      delete S.misses[qid];
    } else if (correct) {
      r.due = Date.now() + DAY / 2;
      delete S.misses[qid];
    } else {
      r.lapses += 1;
      r.box = 0;
      r.due = Date.now();
      S.misses[qid] = Date.now();
    }
    save();
  }
  function dueIds() {
    var now = Date.now(), out = [];
    Object.keys(S.srs).forEach(function (id) {
      var r = S.srs[id];
      if (r && r.due && r.due <= now && RW.questions[id]) out.push(id);
    });
    // misses first, then soonest due
    out.sort(function (a, b) { return (S.srs[a].due || 0) - (S.srs[b].due || 0); });
    return out;
  }

  /* ---------- curriculum helpers ---------- */
  function lessonsOf(secId) {
    return RW.lessons.filter(function (l) { return !secId || l.sec === secId; });
  }
  function topicName(id) {
    var t = RW.topics.filter(function (x) { return x.id === id; })[0];
    return t ? t.name : id;
  }
  function sectionOf(secId) {
    var base = RW.sections.filter(function (s) { return s.id === secId; })[0];
    if (!base) return base;
    var over = track().sections[secId];
    return over ? { id: base.id, short: over.short, name: over.name, blurb: over.blurb || base.blurb } : base;
  }
  function trackSwitch() {
    var t = S.track || "cat";
    var html = '<div class="row" style="gap:10px;align-items:center;margin-top:14px">';
    html += '<span class="label" style="margin:0">exam</span>';
    Object.keys(TRACKS).forEach(function (k) {
      var on = k === t;
      html += '<button class="btn ' + (on ? "primary" : "ghost") + ' sm" data-track="' + k + '">' + TRACKS[k].label + "</button>";
    });
    html += "</div>";
    if (track().note) html += '<p class="tiny muted" style="margin-top:10px;max-width:62ch">' + track().note + "</p>";
    return html;
  }
  function bindTrack(root) {
    qsa("[data-track]", root).forEach(function (b) {
      b.addEventListener("click", function () {
        S.track = b.getAttribute("data-track");
        save(); renderStatus(); route();
      });
    });
  }
  function lessonDone(l) { return !!(S.lessons[l.id] && S.lessons[l.id].done); }
  function nextLesson() {
    var all = RW.lessons;
    for (var i = 0; i < all.length; i++) if (!lessonDone(all[i])) return all[i];
    return null;
  }
  function topicStats(tid) {
    var t = S.topics[tid] || { c: 0, t: 0 };
    return { c: t.c, t: t.t, p: pct(t.c, t.t) };
  }
  function sectionProgress(secId) {
    var ls = lessonsOf(secId), done = ls.filter(lessonDone).length;
    return { done: done, total: ls.length, p: pct(done, ls.length) };
  }
  function streakActive() {
    if (!S.streak.last) return false;
    return S.streak.last === dayKey() || S.streak.last === dayKey(new Date(Date.now() - DAY));
  }

  /* ---------- shell ---------- */
  var view = null;
  function toast(msg) {
    var t = qs("#toast");
    if (!t) { t = document.createElement("div"); t.id = "toast"; t.className = "toast"; document.body.appendChild(t); }
    t.textContent = msg;
    t.classList.add("on");
    clearTimeout(t._t);
    t._t = setTimeout(function () { t.classList.remove("on"); }, 1600);
  }
  function renderStatus() {
    var el = qs("#status");
    if (!el) return;
    var n = S.streak.n || 0;
    el.innerHTML = "<span style=\"color:var(--accent)\">" + track().label + "</span> &nbsp;·&nbsp; streak <b>" + n + "</b> &nbsp;·&nbsp; " + xpToday() + "/" + S.goal + " xp";
  }
  function setNav(route) {
    qsa("#nav a").forEach(function (a) {
      if (a.getAttribute("data-nav") === route) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
  }

  var routes = {};
  function route() {
    var h = location.hash.replace(/^#\/?/, "");
    var parts = h.split("/").filter(Boolean);
    var name = parts[0] || "today";
    var fn = routes[name] || (name === "section" ? routes.sections : routes.today);
    setNav(name === "lesson" || name === "checkpoint" || name === "placement" || name === "section" ? "sections" : name);
    if (name === "section") setNav("sections");
    view = qs("#view");
    view.innerHTML = "";
    fn(view, parts.slice(1));
    window.scrollTo(0, 0);
  }
  function go(h) { location.hash = h; }

  /* ---------- today ---------- */
  routes.today = function (root) {
    var nl = nextLesson();
    var due = dueIds().length;
    var d = new Date();
    var dateStr = d.toLocaleDateString("en-IN", { weekday: "long", day: "numeric", month: "long" });
    var xp = xpToday(), goalP = pct(Math.min(xp, S.goal), S.goal);
    var lessonCount = RW.lessons.length;
    var doneCount = RW.lessons.filter(lessonDone).length;
    var drillBest = S.drill.best["8"] || 0;

    var html = "";
    html += '<section class="today-top">';
    html += '<div>';
    html += '<div class="label">' + esc(dateStr) + "</div>";
    html += "<h1 style=\"margin-top:10px\">Four minutes a day<br>beats a weekend of panic.</h1>";
    html += '<p class="lede">Short lessons, a worked explanation after every answer, and the ones you miss come back until they stick. CAT pattern: QA, DILR, VARC.</p>';
    html += trackSwitch();
    html += '<div class="statline">';
    html += '<div class="stat"><div class="v">' + (S.streak.n || 0) + '</div><div class="k">day streak</div></div>';
    html += '<div class="stat"><div class="v">' + xp + '<span style="font-size:14px;color:var(--muted)">/' + S.goal + "</span></div><div class=\"k\">xp today</div></div>";
    html += '<div class="stat"><div class="v">' + doneCount + '<span style="font-size:14px;color:var(--muted)">/' + lessonCount + "</span></div><div class=\"k\">lessons done</div></div>";
    html += '<div class="stat"><div class="v">' + due + '</div><div class="k">due for review</div></div>';
    html += "</div>";
    html += '<div class="meter" style="margin-top:20px;max-width:320px"><i style="width:' + goalP + '%"></i></div>';
    html += '<div class="tiny muted" style="margin-top:6px">daily goal ' + S.goal + " xp" + (goalP >= 100 ? " — cleared" : "") + "</div>";
    html += "</div>";

    html += '<div>';
    html += '<div class="label">where you left off</div>';
    if (nl) {
      html += '<div style="margin-top:14px;font-size:20px;font-weight:500;line-height:1.35">' + esc(nl.title) + "</div>";
      html += '<div class="tiny muted" style="margin-top:6px">' + esc(sectionOf(nl.sec).short) + " · " + esc(topicName(nl.topic)) + " · " + nl.qs.length + " questions</div>";
      html += '<a class="btn primary" style="margin-top:16px" href="#/lesson/' + nl.id + '">start lesson</a>';
    } else {
      html += '<p style="margin-top:14px">Every lesson is done. Keep it warm with review and the drill.</p>';
    }
    html += '<hr class="rule">';
    html += '<div class="label">mental maths</div>';
    html += '<div class="tiny" style="margin-top:8px">best 8-minute drill: <span class="num">' + drillBest + "</span> correct</div>";
    html += '<a class="btn ghost sm" style="margin-top:10px" href="#/drill">open drill</a>';
    html += "</div></section>";

    /* next three moves */
    html += '<section style="margin-top:52px">';
    html += '<div class="spread"><div class="label">the next three moves</div><a class="tiny" href="#/sections">all sections</a></div>';
    html += '<div class="today-list">';
    var moves = [];
    if (nl) moves.push({ href: "#/lesson/" + nl.id, t: "Lesson: " + nl.title, d: sectionOf(nl.sec).name + " · " + nl.qs.length + " questions · about 4 minutes" });
    moves.push({ href: "#/review", t: "Review " + plural(due, "question"), d: due ? "missed or due today, in the order you are weakest" : "nothing due — the queue refills as you practise" });
    moves.push({ href: "#/drill", t: "8-minute drill, 80 problems", d: "typed answers, generated fresh every run" });
    moves.forEach(function (m, i) {
      html += '<a class="item" href="' + m.href + '"><span class="idx">' + pad(i + 1) + '</span><span><span class="t">' + esc(m.t) + '</span><span class="d" style="display:block">' + esc(m.d) + "</span></span><span class=\"a tiny muted\">→</span></a>";
    });
    html += "</div></section>";

    /* mastery strip */
    html += '<section style="margin-top:52px">';
    html += '<div class="spread"><div class="label">mastery by topic</div><a class="tiny" href="#/progress">full progress</a></div>';
    html += '<table class="data"><thead><tr><th>topic</th><th>answered</th><th>correct</th><th>accuracy</th><th style="width:120px">bar</th></tr></thead><tbody>';
    RW.topics.forEach(function (t) {
      var st = topicStats(t.id);
      html += "<tr><td>" + esc(t.name) + ' <span class="muted tiny">· ' + esc(sectionOf(t.sec).short) + "</span></td>";
      html += '<td class="num">' + st.t + '</td><td class="num">' + st.c + '</td><td class="num">' + (st.t ? st.p + "%" : "—") + "</td>";
      html += '<td><div class="meter thin"><i class="' + (st.p >= 70 ? "good" : "") + '" style="width:' + st.p + '%"></i></div></td></tr>';
    });
    html += "</tbody></table></section>";

    root.innerHTML = html;
    bindTrack(root);
  };

  /* ---------- sections ---------- */
  routes.sections = function (root, parts) {
    if (parts && parts[0]) return sectionView(root, parts[0]);
    var html = '<div class="sec-head"><div class="label">three sections, one paper</div><h1>Where to work</h1>';
    html += '<p class="lede">' + (S.track === "gmat" ? "GMAT Focus gives you 45 minutes per section and an on-screen calculator." : "CAT gives you 40 minutes per section and no calculator.") + ' Each section below is a path of short lessons; a checkpoint at the end of a topic lets you skip ahead if you already know it.</p>';
    html += trackSwitch() + "</div>";
    html += '<div class="today-list" style="margin-top:26px">';
    RW.sections.forEach(function (raw, i) {
      var s = sectionOf(raw.id);
      var pr = sectionProgress(s.id);
      var ls = lessonsOf(s.id);
      html += '<a class="item" href="#/section/' + s.id + '"><span class="idx">' + pad(i + 1) + "</span>";
      html += '<span><span class="t">' + esc(s.name) + '</span><span class="d" style="display:block">' + esc(s.blurb) + "</span></span>";
      html += '<span class="a tiny muted num">' + pr.done + "/" + ls.length + " lessons</span></a>";
    });
    html += "</div>";
    html += '<div class="note"><p style="margin:0"><strong>Placement test.</strong> Fifteen questions across all three sections, mixed difficulty. It sets where you start in each section and unlocks the checkpoints, so you are not grinding through percentages you already own.</p><a class="btn sm" style="margin-top:12px" href="#/placement">' + (S.placement.done ? "retake placement" : "take the placement test") + "</a></div>";
    root.innerHTML = html;
    bindTrack(root);
  };

  function sectionView(root, secId) {
    var s = sectionOf(secId);
    if (!s) return routes.sections(root, []);
    var topics = RW.topics.filter(function (t) { return t.sec === secId; });
    var pr = sectionProgress(secId);
    var html = '<div class="sec-head"><div class="label"><a href="#/sections" style="border:0">sections</a> / ' + esc(s.short) + "</div>";
    html += "<h1>" + esc(s.name) + "</h1><p class=\"lede\">" + esc(s.blurb) + "</p>";
    html += '<div class="tiny muted" style="margin-top:12px">' + pr.done + " of " + pr.total + " lessons done</div>";
    html += '<div class="meter" style="max-width:340px;margin-top:8px"><i style="width:' + pr.p + '%"></i></div></div>';

    topics.forEach(function (t) {
      var ls = RW.lessons.filter(function (l) { return l.topic === t.id; });
      var st = topicStats(t.id);
      html += '<div class="topic-head"><h3>' + esc(t.name) + '</h3><span class="m">' + (st.t ? st.p + "% · " + st.t + " answered" : "not started") + "</span></div>";
      html += '<div class="path">';
      ls.forEach(function (l, i) {
        var rec = S.lessons[l.id];
        var acc = rec && rec.best != null ? rec.best + "/" + l.qs.length : "—";
        html += '<a class="lesson-row" href="#/lesson/' + l.id + '">';
        html += '<span class="lr-n">' + pad(i + 1) + "</span>";
        html += '<span><span class="lr-t">' + esc(l.title) + '</span><span class="lr-d" style="display:block">' + esc(l.blurb) + " · " + l.qs.length + " questions</span></span>";
        html += '<span class="lr-acc">' + (lessonDone(l) ? '<span class="tag ok">done</span>' : acc) + "</span>";
        html += '<span class="lr-acc">' + (rec && rec.at ? new Date(rec.at).toLocaleDateString("en-IN", { day: "numeric", month: "short" }) : "") + "</span></a>";
      });
      html += "</div>";
      /* checkpoint */
      var cp = RW.checkpoints && RW.checkpoints[t.id];
      if (cp) {
        var passed = S.topics[t.id + ":cp"] && S.topics[t.id + ":cp"].passed;
        html += '<div class="row" style="margin-top:14px;justify-content:space-between">';
        html += '<span class="tiny muted">checkpoint · ' + cp.qs.length + " questions · 70% to skip this topic</span>";
        html += '<a class="btn ghost sm" href="#/checkpoint/' + t.id + '">' + (passed ? "retake checkpoint" : "take checkpoint") + "</a>";
        html += "</div>";
      }
    });
    html += '<div class="row" style="margin-top:40px"><a class="btn" href="#/section/' + secId + '">start from the top</a><a class="btn ghost" href="#/sections">all sections</a></div>';
    root.innerHTML = html;
  }

  /* ---------- progress ---------- */
  routes.progress = function (root) {
    var html = '<div class="sec-head"><div class="label">the long view</div><h1>Progress</h1>';
    html += '<p class="lede">Everything here lives in this browser. No account, nothing leaves the device.</p></div>';

    html += '<div class="grid2" style="margin-top:34px"><div>';
    html += '<div class="label">last 14 days</div>';
    var bars = "", labels = "";
    for (var i = 13; i >= 0; i--) {
      var dt = new Date(Date.now() - i * DAY), k = dayKey(dt);
      var rec = S.days[k] || { xp: 0 };
      var h = Math.min(100, Math.round((rec.xp / Math.max(S.goal, 1)) * 100));
      bars += '<i class="' + (rec.xp ? (i === 0 ? "today" : "on") : "") + '" style="height:' + Math.max(3, h) + '%" title="' + k + ": " + rec.xp + ' xp"></i>';
      labels += "<span>" + (i % 2 === 0 ? dt.getDate() : "") + "</span>";
    }
    html += '<div class="bars">' + bars + '</div><div class="days">' + labels + "</div>";
    html += '<dl class="kv"><dt>total xp</dt><dd>' + S.xp + "</dd><dt>longest streak</dt><dd>" + (S.streak.best || 0) + " days</dd>";
    html += "<dt>questions answered</dt><dd>" + Object.keys(S.seen).length + "</dd>";
    html += "<dt>in review</dt><dd>" + Object.keys(S.srs).length + "</dd></dl>";
    html += "</div><div>";
    html += '<div class="label">by section</div>';
    html += '<table class="data"><thead><tr><th>section</th><th>lessons</th><th>accuracy</th></tr></thead><tbody>';
    RW.sections.forEach(function (s) {
      var pr = sectionProgress(s.id), c = 0, t = 0;
      RW.topics.filter(function (x) { return x.sec === s.id; }).forEach(function (x) {
        var st = topicStats(x.id); c += st.c; t += st.t;
      });
      html += "<tr><td>" + esc(s.short) + '</td><td class="num">' + pr.done + "/" + pr.total + '</td><td class="num">' + (t ? pct(c, t) + "%" : "—") + "</td></tr>";
    });
    html += "</tbody></table>";
    html += '<div class="label" style="margin-top:30px">mental maths</div>';
    html += '<dl class="kv"><dt>best, 8 min</dt><dd>' + (S.drill.best["8"] || 0) + " correct</dd><dt>best, 2 min</dt><dd>" + (S.drill.best["2"] || 0) + " correct</dd><dt>runs</dt><dd>" + (S.drill.runs || 0) + "</dd></dl>";
    html += "</div></div>";

    html += '<hr class="rule" style="margin-top:44px">';
    html += '<div class="label">settings</div>';
    html += '<div class="row" style="margin-top:12px"><label class="tiny muted" for="goal">daily xp goal</label>';
    html += '<input type="text" id="goal" inputmode="numeric" value="' + S.goal + '" style="width:90px"></div>';
    html += '<div class="row" style="margin-top:18px"><button class="btn ghost sm" id="reset">reset all progress</button><span class="tiny muted">this clears the streak, xp and review queue</span></div>';
    root.innerHTML = html;

    qs("#goal").addEventListener("change", function () {
      var v = parseInt(this.value, 10);
      if (v > 0 && v < 2000) { S.goal = v; save(); renderStatus(); toast("goal set to " + v + " xp"); }
      else this.value = S.goal;
    });
    qs("#reset").addEventListener("click", function () {
      if (!confirm("Clear all progress in this browser? This cannot be undone.")) return;
      S = defaults(); save(); renderStatus(); route(); toast("progress cleared");
    });
  };

  /* ---------- about ---------- */
  routes.about = function (root) {
    var qn = Object.keys(RW.questions).length;
    root.innerHTML = '<div class="sec-head"><div class="label">about</div><h1>What this is, and what it is not</h1></div>' +
      '<div class="grid2" style="margin-top:30px"><div>' +
      '<p>roughwork is a CAT drill app. Twenty-one short lessons across QA, DILR and VARC, ' + qn + ' questions in the bank, each with a worked explanation, plus a timed mental maths drill that generates fresh problems on every run.</p>' +
      '<p>It is not a mock-test series and it is not a coaching course. It is the twenty minutes between other things: one lesson, the questions you missed, one drill.</p>' +
      '<h3 style="margin-top:26px">How the review works</h3>' +
      '<p>Answer a question wrong and it goes to the front of the review queue. Get it right and it comes back in 1 day, then 3, 7, 14 and 30 days. Get it wrong again and it drops to the front. The queue is ordered by when each question is due.</p>' +
      '<h3 style="margin-top:26px">How the answers are checked</h3>' +
      '<p>Every numerical answer in the bank is computed by the build script that generates the question file, and the build fails if the computed value disagrees with the marked option. Explanations are written by hand, then read against the computation.</p>' +
      '</div><div>' +
      '<dl class="kv"><dt>questions</dt><dd>' + qn + '</dd><dt>lessons</dt><dd>' + RW.lessons.length + '</dd><dt>sections</dt><dd>' + RW.sections.length + '</dd><dt>bank built</dt><dd>' + esc(RW.built) + '</dd><dt>storage</dt><dd>localStorage</dd><dt>server</dt><dd>none</dd></dl>' +
      '<div class="note" style="margin-top:30px"><p style="margin:0">Keyboard: <kbd>A</kbd>–<kbd>D</kbd> or <kbd>1</kbd>–<kbd>4</kbd> to answer, <kbd>Enter</kbd> to continue. In the drill, digits and <kbd>Enter</kbd>, <kbd>Backspace</kbd> to fix.</p></div>' +
      '<p class="tiny muted" style="margin-top:24px">Questions are written for this app. Nothing is copied from a coaching institute, a test-prep site or another app.</p>' +
      '</div></div>';
  };

  /* ---------- boot ---------- */
  function boot() {
    load();
    if (!RW || !RW.questions) {
      qs("#view").innerHTML = '<p style="margin-top:60px">The question bank did not load. Reload the page.</p>';
      return;
    }
    if (window.RWRegister) window.RWRegister(routes);
    renderStatus();
    window.addEventListener("hashchange", route);
    route();
  }

  window.RWApp = { S: function () { return S; }, save: save, award: award, toast: toast, go: go, route: route, routes: routes, renderStatus: renderStatus, recordAnswer: recordAnswer, dueIds: dueIds, helpers: { esc: esc, pad: pad, dayKey: dayKey, pct: pct, plural: plural, qs: qs, qsa: qsa, clamp: clamp, startOfDay: startOfDay, DAY: DAY, topicName: topicName, sectionOf: sectionOf, lessonDone: lessonDone, topicStats: topicStats, sectionProgress: sectionProgress, lessonsOf: lessonsOf, nextLesson: nextLesson, award: award, touchDay: touchDay, gradeSrs: gradeSrs, dayRec: dayRec, streakActive: streakActive } };
  document.addEventListener("DOMContentLoaded", boot);
})();
