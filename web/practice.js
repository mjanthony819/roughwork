/* roughwork — the question runner: lessons, review, bank, checkpoints, placement */
(function () {
  "use strict";
  var A = window.RWApp, H = A.helpers, RW = window.RW;
  var esc = H.esc, pad = H.pad, pct = H.pct;
  var timers = [];
  var activeRunner = null;
  function clearTimers() {
    timers.forEach(function (t) { clearInterval(t); clearTimeout(t); });
    timers = [];
    if (activeRunner && activeRunner._kh) { document.removeEventListener("keydown", activeRunner._kh); activeRunner._kh = null; }
  }
  window.RWClearTimers = clearTimers;

  var KEYS = ["A", "B", "C", "D"];

  function qLabel(q) {
    return H.sectionOf(q.sec).short + " · " + H.topicName(q.topic);
  }

  function stimulusHtml(q) {
    if (!q.set) return "";
    var s = RW.sets[q.set];
    if (!s) return "";
    if (s.passage) {
      return '<div class="stimulus"><span class="label">' + esc(s.title || "passage") + "</span>" +
        s.passage.map(function (p) { return "<p>" + esc(p) + "</p>"; }).join("") + "</div>";
    }
    if (s.stimulus) {
      return '<div class="stimulus"><span class="label">' + esc(s.title || "data") + "</span>" + s.stimulus + "</div>";
    }
    return "";
  }

  /* ---------------- runner ---------------- */
  function Runner(opts) {
    this.ids = opts.ids.slice();
    this.mode = opts.mode || "lesson";
    this.title = opts.title || "";
    this.lesson = opts.lesson || null;
    this.queue = opts.ids.slice();
    this.idx = 0;
    this.attempted = 0;
    this.firstCorrect = 0;
    this.missed = {};
    this.answered = false;
    this.picked = -1;
    this.doneIds = {};
    this.results = [];
    this.limitMs = opts.limitMs || 0;
    this.startedAt = Date.now();
    this.onDone = opts.onDone;
  }
  Runner.prototype.cur = function () { return RW.questions[this.queue[this.idx]]; };
  Runner.prototype.progress = function () {
    var total = Math.max(this.queue.length, this.ids.length);
    return { i: Math.min(this.idx + 1, total), total: total, p: pct(this.idx, total) };
  };
  Runner.prototype.answer = function (k) {
    if (this.answered) return;
    var q = this.cur();
    if (!q) return;
    this.answered = true;
    this.picked = k;
    var first = !this.doneIds[q.id];
    var correct = k === q.ans;
    this.doneIds[q.id] = 1;
    this.attempted += 1;
    this.results.push({ id: q.id, ok: correct, first: first });
    if (correct) {
      if (first) this.firstCorrect += 1;
      H.award(first ? 10 : 4, true);
    } else {
      this.missed[q.id] = 1;
      if (this.mode === "lesson" || this.mode === "review") this.queue.push(q.id);
    }
    A.recordAnswer(q, correct, first);
  };
  Runner.prototype.next = function () {
    this.answered = false;
    this.picked = -1;
    this.idx += 1;
    if (this.idx >= this.queue.length) return this.finish();
    this.render();
  };
  Runner.prototype.finish = function () {
    var self = this;
    if (this.mode === "lesson" && this.lesson) {
      var rec = A.S().lessons[this.lesson.id] || {};
      var score = this.firstCorrect;
      var wasDone = !!rec.done;
      A.S().lessons[this.lesson.id] = {
        best: Math.max(rec.best || 0, score),
        done: true, at: Date.now(), attempts: (rec.attempts || 0) + 1
      };
      A.save();
      if (!wasDone) H.award(30);
    }
    if (this.mode === "checkpoint" && this.onDone) this.onDone(this);
    if (this.mode === "placement" && this.onDone) this.onDone(this);
    this.renderSummary();
  };
  Runner.prototype.render = function () {
    var q = this.cur();
    var root = H.qs("#view");
    activeRunner = this;
    if (!q) return this.finish();
    var pr = this.progress();
    var self = this;
    var html = "";
    html += '<div class="qbar"><a class="tiny muted" href="' + (this.lesson ? "#/section/" + this.lesson.sec : this.mode === "review" ? "#/review" : "#/bank") + '" style="border:0">← back</a>';
    html += '<div class="meter"><i style="width:' + pr.p + '%"></i></div>';
    html += '<span class="tiny muted num">' + pr.i + " / " + pr.total + "</span>";
    if (this.limitMs) html += '<span class="tiny num" id="clock" style="color:var(--accent)"></span>';
    html += "</div>";
    html += '<div class="qwrap">';
    html += '<div class="qmeta"><span>' + esc(qLabel(q)) + "</span><span>level " + q.diff + "/5</span>" + (this.mode === "review" ? "<span>review</span>" : "") + "</div>";
    html += stimulusHtml(q);
    html += '<div class="qprompt">' + q.prompt + "</div>";
    html += '<div class="opts" id="opts">';
    q.opts.forEach(function (o, i) {
      html += '<button class="opt" data-k="' + i + '"><span class="k">' + KEYS[i] + "</span><span>" + o + "</span></button>";
    });
    html += "</div>";
    html += '<div id="fb"></div>';
    html += '<div class="qfoot"><span class="hint"><kbd>A</kbd>–<kbd>D</kbd> to answer · <kbd>Enter</kbd> to continue</span><span id="nextslot"></span></div>';
    html += "</div>";
    root.innerHTML = html;

    H.qsa(".opt").forEach(function (b) {
      b.addEventListener("click", function () { self.answer(parseInt(b.getAttribute("data-k"), 10)); self.showFeedback(); });
    });

    if (this.limitMs) {
      var t0 = this.startedAt + this.limitMs;
      var clock = H.qs("#clock");
      var tick = function () {
        var left = Math.max(0, t0 - Date.now());
        var m = Math.floor(left / 60000), s = Math.floor((left % 60000) / 1000);
        if (clock) clock.textContent = m + ":" + pad(s);
        if (left <= 0) { clearTimers(); self.finish(); }
      };
      tick();
      timers.push(setInterval(tick, 500));
    }
    this.bindKeys();
  };
  Runner.prototype.bindKeys = function () {
    var self = this;
    if (this._kh) document.removeEventListener("keydown", this._kh);
    this._kh = function (e) {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      var k = e.key;
      if (!self.answered) {
        var idx = -1;
        if (/^[a-dA-D]$/.test(k)) idx = k.toLowerCase().charCodeAt(0) - 97;
        else if (/^[1-4]$/.test(k)) idx = parseInt(k, 10) - 1;
        if (idx >= 0 && idx < self.cur().opts.length) {
          e.preventDefault();
          self.answer(idx);
          self.showFeedback();
        }
      } else if (k === "Enter" || k === " ") {
        e.preventDefault();
        self.next();
      }
    };
    document.addEventListener("keydown", this._kh);
  };
  Runner.prototype.showFeedback = function () {
    var q = this.cur(), self = this;
    var opts = H.qsa(".opt");
    opts.forEach(function (b, i) {
      b.disabled = true;
      b.classList.remove("sel");
      if (i === q.ans) b.classList.add("correct");
      else if (i === self.picked) b.classList.add("wrong");
    });
    var ok = this.picked === q.ans;
    var fb = H.qs("#fb");
    fb.innerHTML = '<div class="feedback"><div class="verdict ' + (ok ? "ok" : "no") + '">' + (ok ? "correct" : "not quite — answer is " + KEYS[q.ans]) + "</div>" +
      "<p>" + q.exp + "</p>" +
      (q.why ? '<p class="why">' + q.why + "</p>" : "") +
      "</div>";
    var slot = H.qs("#nextslot");
    slot.innerHTML = '<button class="btn primary" id="nextbtn">' + (this.idx + 1 >= this.queue.length ? "finish" : "next") + "</button>";
    H.qs("#nextbtn").addEventListener("click", function () { self.next(); });
    H.qs("#nextbtn").focus();
  };
  Runner.prototype.renderSummary = function () {
    if (this._kh) document.removeEventListener("keydown", this._kh);
    var root = H.qs("#view");
    var n = this.attempted, c = this.firstCorrect;
    var acc = n ? Math.round((100 * c) / n) : 0;
    var missed = Object.keys(this.missed);
    var html = '<div class="qwrap"><div class="label">' + esc(this.title) + "</div>";
    html += '<div class="bigscore" style="margin-top:16px">' + c + "<small>/" + n + "</small></div>";
    html += '<div class="tiny muted" style="margin-top:6px">first-attempt accuracy ' + acc + "%" + (this.mode === "checkpoint" ? " · pass mark 70%" : "") + "</div>";
    if (this.mode === "checkpoint") {
      var pass = acc >= 70;
      html += '<div class="note" style="margin-top:22px"><p style="margin:0">' + (pass ? "Checkpoint passed. The lessons in this topic are marked done — move on." : "Not passed yet. Work the topic's lessons and come back; the checkpoint can be retaken any time.") + "</p></div>";
    }
    if (missed.length) {
      html += '<hr class="rule"><div class="label">' + missed.length + " to revisit</div><div class=\"stack\" style=\"margin-top:10px\">";
      missed.forEach(function (id) {
        var q = RW.questions[id];
        html += '<div class="tiny" style="padding:7px 0;border-bottom:1px solid var(--rule)">' + esc(qLabel(q)) + " — " + esc(q.prompt.replace(/<[^>]+>/g, "").slice(0, 96)) + "…</div>";
      });
      html += "</div>";
    }
    html += '<div class="row" style="margin-top:28px">';
    if (missed.length) html += '<button class="btn primary" id="redo">redo the ' + missed.length + " missed</button>";
    html += '<a class="btn" href="#/review">go to review</a>';
    html += '<a class="btn ghost" href="' + (this.lesson ? "#/section/" + this.lesson.sec : "#/sections") + '">back to the path</a></div>';
    html += "</div>";
    root.innerHTML = html;
    var self = this;
    if (missed.length) {
      H.qs("#redo").addEventListener("click", function () {
        new Runner({ ids: missed, mode: "review", title: "missed questions" }).render();
      });
    }
  };

  /* ---------------- routes ---------------- */
  var routes = {};
  window.RWRegister = function (r) {
    Object.keys(routes).forEach(function (k) { r[k] = routes[k]; });
    ["today", "sections", "progress", "about", "lesson", "review", "bank", "checkpoint", "placement"].forEach(function (k) {
      var fn = r[k];
      if (typeof fn === "function") r[k] = function (root, parts) { clearTimers(); return fn(root, parts); };
    });
    if (routes.drill) r.drill = routes.drill;
  };

  routes.lesson = function (root, parts) {
    clearTimers();
    var l = RW.lessons.filter(function (x) { return x.id === parts[0]; })[0];
    if (!l) { A.go("#/sections"); return; }
    new Runner({ ids: l.qs, mode: "lesson", lesson: l, title: l.title }).render();
  };

  routes.review = function (root, parts) {
    clearTimers();
    var due = A.dueIds();
    if (!due.length) {
      root.innerHTML = '<div class="sec-head"><div class="label">review</div><h1>Nothing due</h1>' +
        '<p class="lede">The queue fills as you practise: anything you miss comes back immediately, then on a 1, 3, 7, 14 and 30 day schedule once you get it right.</p></div>' +
        '<div class="row" style="margin-top:26px"><a class="btn primary" href="#/sections">start a lesson</a><a class="btn ghost" href="#/drill">drill instead</a></div>';
      return;
    }
    new Runner({ ids: due, mode: "review", title: "review queue" }).render();
  };

  routes.bank = function (root, parts) {
    clearTimers();
    if (parts && parts[0]) {
      var q = RW.questions[parts[0]];
      if (q) return new Runner({ ids: [q.id], mode: "bank", title: "one from the bank" }).render();
    }
    var state = { q: "", sec: "all", diff: "all", topic: "all" };
    var html = '<div class="sec-head"><div class="label">the bank</div><h1>Every question</h1>';
    html += '<p class="lede">Search the bank by wording, filter by section, topic or difficulty, and practise anything on its own.</p></div>';
    html += '<div class="filters"><input type="search" id="fq" placeholder="search wording, e.g. successive discount">';
    html += '<select id="fsec"><option value="all">all sections</option>';
    RW.sections.forEach(function (s) { html += '<option value="' + s.id + '">' + esc(s.short) + "</option>"; });
    html += "</select>";
    html += '<select id="ftopic"><option value="all">all topics</option>';
    RW.topics.forEach(function (t) { html += '<option value="' + t.id + '">' + esc(t.name) + "</option>"; });
    html += "</select>";
    html += '<select id="fdiff"><option value="all">any level</option>';
    for (var i = 1; i <= 5; i++) html += '<option value="' + i + '">level ' + i + "</option>";
    html += '</select><span class="tiny muted" id="fcount"></span></div>';
    html += '<div id="qlist"></div>';
    root.innerHTML = html;

    function draw() {
      var list = Object.keys(RW.questions).map(function (k) { return RW.questions[k]; });
      list = list.filter(function (q) {
        if (state.sec !== "all" && q.sec !== state.sec) return false;
        if (state.topic !== "all" && q.topic !== state.topic) return false;
        if (state.diff !== "all" && String(q.diff) !== state.diff) return false;
        if (state.q) {
          var hay = (q.prompt + " " + q.opts.join(" ") + " " + H.topicName(q.topic) + " " + qLabel(q)).toLowerCase();
          if (hay.indexOf(state.q.toLowerCase()) < 0) return false;
        }
        return true;
      });
      H.qs("#fcount").textContent = list.length + " questions";
      var out = "";
      list.slice(0, 400).forEach(function (q) {
        var rec = A.S().srs[q.id];
        var txt = q.prompt.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim();
        out += '<a class="qrow" href="#/bank/' + q.id + '"><span><span class="q-t">' + esc(txt.slice(0, 120)) + (txt.length > 120 ? "…" : "") + "</span>";
        out += '<span class="q-s" style="display:block">' + esc(H.topicName(q.topic)) + "</span></span>";
        out += '<span class="q-sec">' + esc(H.sectionOf(q.sec).short) + "</span>";
        out += '<span class="q-diff">level ' + q.diff + "</span>";
        out += '<span class="q-mk">' + (rec && rec.seen ? (rec.lapses ? '<span class="tag no">missed</span>' : '<span class="tag ok">seen</span>') : "") + "</span></a>";
      });
      H.qs("#qlist").innerHTML = out || '<div class="empty">nothing matches that filter</div>';
    }
    H.qs("#fq").addEventListener("input", function () { state.q = this.value; draw(); });
    H.qs("#fsec").addEventListener("change", function () { state.sec = this.value; draw(); });
    H.qs("#ftopic").addEventListener("change", function () { state.topic = this.value; draw(); });
    H.qs("#fdiff").addEventListener("change", function () { state.diff = this.value; draw(); });
    draw();
  };

  routes.checkpoint = function (root, parts) {
    clearTimers();
    var tid = parts[0];
    var cp = RW.checkpoints && RW.checkpoints[tid];
    if (!cp) { A.go("#/sections"); return; }
    var topic = RW.topics.filter(function (t) { return t.id === tid; })[0];
    var self = this;
    root.innerHTML = '<div class="sec-head"><div class="label">checkpoint</div><h1>' + esc(topic.name) + "</h1>" +
      '<p class="lede">' + cp.qs.length + " questions, mixed difficulty, 8 minutes. Score 70% and every lesson in this topic is marked done — you can go straight to what you do not know.</p>" +
      '<div class="row" style="margin-top:22px"><button class="btn primary" id="cpgo">start checkpoint</button><a class="btn ghost" href="#/section/' + topic.sec + '">back to the path</a></div></div>';
    H.qs("#cpgo").addEventListener("click", function () {
      new Runner({
        ids: cp.qs, mode: "checkpoint", title: topic.name + " checkpoint", limitMs: 8 * 60000,
        onDone: function (run) {
          var n = run.attempted, c = run.firstCorrect, acc = n ? Math.round((100 * c) / n) : 0;
          var st = A.S().topics[tid + ":cp"] || {};
          st.passed = st.passed || acc >= 70;
          st.best = Math.max(st.best || 0, acc);
          st.at = Date.now();
          A.S().topics[tid + ":cp"] = st;
          if (acc >= 70) {
            RW.lessons.filter(function (l) { return l.topic === tid; }).forEach(function (l) {
              var rec = A.S().lessons[l.id] || {};
              A.S().lessons[l.id] = { best: rec.best || 0, done: true, at: rec.at || Date.now(), skipped: true };
            });
            H.award(50);
          }
          A.save();
        }
      }).render();
    });
  };

  routes.placement = function (root) {
    clearTimers();
    var ids = RW.placement || [];
    var S = A.S();
    if (S.placement.done) {
      var rows = RW.sections.map(function (s) {
        var st = S.placement.start[s.id];
        var l = st ? RW.lessons.filter(function (x) { return x.id === st; })[0] : null;
        return "<tr><td>" + esc(s.name) + '</td><td class="num">' + (l ? "start at " + esc(l.title) : "—") + "</td></tr>";
      }).join("");
      root.innerHTML = '<div class="sec-head"><div class="label">placement</div><h1>Your last placement</h1>' +
        '<p class="lede">Taken ' + (S.placement.at ? new Date(S.placement.at).toLocaleDateString("en-IN", { day: "numeric", month: "long" }) : "earlier") + ". Retake it any time — it only sets where you start.</p>" +
        '<table class="data"><thead><tr><th>section</th><th>starting point</th></tr></thead><tbody>' + rows + "</tbody></table>" +
        '<div class="row" style="margin-top:26px"><button class="btn primary" id="plgo">retake the test</button><a class="btn ghost" href="#/sections">all sections</a></div></div>';
      H.qs("#plgo").addEventListener("click", function () { start(); });
    } else {
      root.innerHTML = '<div class="sec-head"><div class="label">placement</div><h1>Fifteen questions, no clock</h1>' +
        '<p class="lede">Five from each section, easy to hard. Answer honestly — guessing high only wastes your own time later. At the end you get a starting lesson per section, and the checkpoints unlock so you can skip topics outright.</p>' +
        '<div class="row" style="margin-top:22px"><button class="btn primary" id="plgo">begin</button><a class="btn ghost" href="#/sections">later</a></div></div>';
      H.qs("#plgo").addEventListener("click", function () { start(); });
    }

    function start() {
      new Runner({
        ids: ids, mode: "placement", title: "placement test",
        onDone: function (run) {
          var bySec = {};
          run.results.forEach(function (r) {
            var q = RW.questions[r.id];
            var b = bySec[q.sec] || (bySec[q.sec] = { c: 0, t: 0 });
            b.t += 1; if (r.ok) b.c += 1;
          });
          var S2 = A.S();
          S2.placement.done = true;
          S2.placement.at = Date.now();
          RW.sections.forEach(function (s) {
            var b = bySec[s.id] || { c: 0, t: 1 };
            var acc = b.c / Math.max(1, b.t);
            var ls = RW.lessons.filter(function (l) { return l.sec === s.id; });
            var idx = acc >= 0.8 ? Math.min(ls.length - 1, 3) : acc >= 0.6 ? 1 : 0;
            S2.placement.start[s.id] = ls[idx].id;
          });
          A.save();
        }
      }).render();
    }
  };

  window.RWRunner = Runner;
  window.RWStimulus = stimulusHtml;
})();
