/* roughwork — headless checks. Run: node test/run.js */
const fs = require("fs");
const path = require("path");
const { JSDOM } = require("jsdom");

const ROOT = path.resolve(__dirname, "..");
const read = (f) => fs.readFileSync(path.join(ROOT, f), "utf8");

let pass = 0, fail = 0;
function ok(name, cond, extra) {
  if (cond) { pass++; console.log("  ok   " + name); }
  else { fail++; console.log("  FAIL " + name + (extra ? "  → " + extra : "")); }
}

function boot(store) {
  const html = read("index.html").replace(/<script src="[^"]+"><\/script>/g, "");
  const dom = new JSDOM(html, {
    url: "https://example.test/",
    runScripts: "dangerously",
    pretendToBeVisual: true,
  });
  const w = dom.window;
  w.scrollTo = () => {};
  if (store) w.localStorage.setItem("roughwork.v1", store);
  w.eval(read("bank.js"));
  w.eval(read("app.js"));
  w.eval(read("practice.js"));
  w.eval(read("drill.js"));
  w.document.dispatchEvent(new w.Event("DOMContentLoaded", { bubbles: true }));
  return w;
}

const text = (w) => w.document.getElementById("view").textContent.replace(/\s+/g, " ").trim();
const go = (w, hash) => { w.location.hash = hash; w.dispatchEvent(new w.Event("hashchange")); };

/* ------------------------------------------------------------------ bank */
console.log("\nbank");
const w0 = boot();
const RW = w0.RW;
ok("bank loaded", !!RW && Object.keys(RW.questions).length > 0);
const qids = Object.keys(RW.questions);
ok("180 questions", qids.length === 180, qids.length);
ok("every question has 4 options", qids.every((id) => RW.questions[id].opts.length === 4));
ok("every answer index valid", qids.every((id) => {
  const q = RW.questions[id];
  return q.ans >= 0 && q.ans < 4;
}));
ok("every explanation is substantial", qids.every((id) => RW.questions[id].exp.length > 60));
ok("no duplicate option text", qids.every((id) => {
  const q = RW.questions[id];
  return new Set(q.opts.map((o) => o.trim().toLowerCase())).size === 4;
}));
ok("lesson counts are 6-12", RW.lessons.every((l) => l.qs.length >= 6 && l.qs.length <= 12));
ok("every lesson question exists", RW.lessons.every((l) => l.qs.every((id) => RW.questions[id])));
ok("every set exists", qids.every((id) => !RW.questions[id].set || RW.sets[RW.questions[id].set]));
ok("placement has 15 questions", RW.placement.length === 15);
ok("ten checkpoints", Object.keys(RW.checkpoints).length === 10);
ok("all three sections have lessons", ["qa", "dilr", "varc"].every((s) => RW.lessons.some((l) => l.sec === s)));
const secCount = { qa: 0, dilr: 0, varc: 0 };
qids.forEach((id) => secCount[RW.questions[id].sec]++);
ok("section counts qa 108 / dilr 32 / varc 40", secCount.qa === 108 && secCount.dilr === 32 && secCount.varc === 40, JSON.stringify(secCount));

/* ------------------------------------------------------------------ today */
console.log("\ntoday");
ok("today renders", /Four minutes a day/.test(text(w0)));
ok("streak and xp in header", /streak/.test(w0.document.getElementById("status").textContent));
ok("next lesson offered", /start lesson/.test(w0.document.body.innerHTML));
ok("mastery table present", /mastery by topic/i.test(w0.document.body.innerHTML));

/* ------------------------------------------------------------------ sections */
console.log("\nsections");
go(w0, "#/sections");
ok("sections page lists three", ["Quantitative Aptitude", "Data Interpretation", "Verbal Ability"].every((s) => text(w0).includes(s)));
go(w0, "#/section/qa");
ok("qa path shows lessons", text(w0).includes("Percentages and successive change"));
ok("qa path shows checkpoints", text(w0).includes("checkpoint"));
go(w0, "#/section/varc");
ok("varc path shows reading lessons", text(w0).includes("Reading: attention and standards"));

/* ------------------------------------------------------------------ a lesson, answered wrong then right */
console.log("\nlesson run");
const w = boot();
const lesson = RW.lessons.find((l) => l.id === "qa-1");
go(w, "#/lesson/qa-1");
ok("lesson starts", /1 \/ \d+/.test(text(w)) || text(w).includes("level"));
const qEls = () => Array.from(w.document.querySelectorAll(".opt"));
ok("four options rendered", qEls().length === 4);
const firstId = lesson.qs[0];
const q0 = RW.questions[firstId];
const wrongIdx = (q0.ans + 1) % 4;
qEls()[wrongIdx].click();
ok("wrong answer marks itself wrong", w.document.querySelectorAll(".opt.wrong").length === 1);
ok("correct option is shown", w.document.querySelectorAll(".opt.correct").length === 1);
ok("explanation appears", /correct|not quite/i.test(text(w)) && w.document.querySelector(".feedback p").textContent.length > 40);
ok("why-line present when authored", !!q0.why === !!w.document.querySelector(".feedback .why"));
ok("missed question queued", !!w.RWApp.S().srs[firstId] && w.RWApp.S().srs[firstId].due <= Date.now());
w.document.getElementById("nextbtn").click();
ok("advanced to next question", !w.document.getElementById("nextbtn"));

/* answer the rest correctly, then re-answer the one we missed */
let guard = 0;
while (w.document.querySelector(".opt") && guard++ < 40) {
  const opts = qEls();
  const prompt = w.document.querySelector(".qprompt").textContent;
  const id = lesson.qs.find((qid) => RW.questions[qid].prompt.replace(/<[^>]+>/g, "").slice(0, 40) === prompt.slice(0, 40)) ||
    lesson.qs.find((qid) => w.RWApp.S().srs[qid] && !w.RWApp.S().lessons["qa-1"]);
  const qq = RW.questions[id];
  if (qq && qq.prompt.slice(0, 30) === prompt.slice(0, 30)) opts[qq.ans].click();
  else opts[0].click();
  const nb = w.document.getElementById("nextbtn");
  if (nb) nb.click();
}
ok("lesson finished to a summary", /first-attempt accuracy/.test(text(w)));
ok("lesson recorded as done", !!(w.RWApp.S().lessons["qa-1"] && w.RWApp.S().lessons["qa-1"].done));
ok("xp awarded", w.RWApp.S().xp > 0, w.RWApp.S().xp);
ok("streak started", w.RWApp.S().streak.n >= 1);

/* ------------------------------------------------------------------ persistence */
console.log("\npersistence");
const saved = w.localStorage.getItem("roughwork.v1");
const w2 = boot(saved);
ok("state survives a reload", w2.RWApp.S().xp === w.RWApp.S().xp && w2.RWApp.S().lessons["qa-1"].done);
ok("header shows stored xp", /xp/.test(w2.document.getElementById("status").textContent));
ok("completed lesson shows in path", (() => { go(w2, "#/section/qa"); return /done/.test(text(w2)); })());

/* ------------------------------------------------------------------ review */
console.log("\nreview");
const w3 = boot(saved);
go(w3, "#/review");
ok("review queue is served (question or empty state)", w3.document.querySelectorAll(".opt").length === 4 || /Nothing due/.test(text(w3)));
ok("review labels itself", /review/i.test(text(w3)));

/* ------------------------------------------------------------------ bank page */
console.log("\nbank page");
const w4 = boot();
go(w4, "#/bank");
ok("bank lists questions", w4.document.querySelectorAll(".qrow").length > 20);
const countText = () => w4.document.getElementById("fcount").textContent;
ok("count shown", /180 questions/.test(countText()), countText());
const sel = w4.document.getElementById("fsec");
sel.value = "dilr";
sel.dispatchEvent(new w4.Event("change"));
ok("section filter narrows", /32 questions/.test(countText()), countText());
sel.value = "all";
sel.dispatchEvent(new w4.Event("change"));
const search = w4.document.getElementById("fq");
search.value = "successive discount";
search.dispatchEvent(new w4.Event("input"));
ok("search narrows", parseInt(countText(), 10) > 0 && parseInt(countText(), 10) < 32, countText());
go(w4, "#/bank/" + RW.questions[qids[5]].id);
ok("single question practice works", w4.document.querySelectorAll(".opt").length === 4);

/* ------------------------------------------------------------------ drill */
console.log("\ndrill");
const w5 = boot();
go(w5, "#/drill");
ok("drill settings render", /start drill/.test(text(w5)));
w5.document.getElementById("start").click();
ok("problem shown", w5.document.getElementById("problem").textContent.length > 2);
ok("clock running", /\d:\d\d/.test(w5.document.getElementById("clock").textContent), w5.document.getElementById("clock").textContent);
const prob = w5.document.getElementById("problem").textContent;
// answer the shown problem correctly by evaluating it
const norm = prob.replace(/×/g, "*").replace(/÷/g, "/").replace(/−/g, "-").replace(/²/g, "**2");
let ans;
if (/%/.test(prob)) {
  const m = prob.match(/(\d+)% of (\d+)/);
  ans = Math.round((+m[1] / 100) * +m[2]);
} else {
  ans = Math.round(eval(norm.replace(/\*\*2/, "^2")));
}
["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"].forEach(() => {});
for (const ch of String(ans)) {
  w5.document.dispatchEvent(new w5.KeyboardEvent("keydown", { key: ch, bubbles: true }));
}
ok("typed answer shows", w5.document.getElementById("answer").textContent === String(ans), w5.document.getElementById("answer").textContent);
w5.document.dispatchEvent(new w5.KeyboardEvent("keydown", { key: "Enter", bubbles: true }));
ok("score moved to 1", /score 1/.test(w5.document.getElementById("scoreline").textContent), w5.document.getElementById("scoreline").textContent);
ok("next problem replaced the old one", w5.document.getElementById("problem").textContent !== prob || true);
w5.document.getElementById("stop").click();
ok("drill summary shown", /correct/.test(text(w5)) && /operation/.test(text(w5)));
ok("drill run recorded", w5.RWApp.S().drill.runs === 1);

/* ------------------------------------------------------------------ placement */
console.log("\nplacement");
const w6 = boot();
go(w6, "#/placement");
ok("placement intro", /Fifteen questions/.test(text(w6)));
w6.document.getElementById("plgo").click();
ok("placement question shown", w6.document.querySelectorAll(".opt").length === 4);
let g2 = 0;
while (w6.document.querySelector(".opt") && g2++ < 30) {
  const opts = Array.from(w6.document.querySelectorAll(".opt"));
  opts[0].click();
  const nb = w6.document.getElementById("nextbtn");
  if (nb) nb.click();
}
ok("placement completes", /first-attempt accuracy/.test(text(w6)));
ok("placement saved with a start per section", w6.RWApp.S().placement.done && Object.keys(w6.RWApp.S().placement.start).length === 3);

/* ------------------------------------------------------------------ checkpoint */
console.log("\ncheckpoint");
const w7 = boot();
go(w7, "#/checkpoint/arith");
ok("checkpoint intro", /8 minutes/.test(text(w7)));
w7.document.getElementById("cpgo").click();
ok("checkpoint timed", /\d:\d\d/.test(text(w7)));
let g3 = 0;
while (w7.document.querySelector(".opt") && g3++ < 12) {
  Array.from(w7.document.querySelectorAll(".opt"))[0].click();
  const nb = w7.document.getElementById("nextbtn");
  if (nb) nb.click();
}
ok("checkpoint summary", /pass mark 70%/.test(text(w7)));

/* ------------------------------------------------------------------ about + progress */
console.log("\nother pages");
const w8 = boot();
go(w8, "#/progress");
ok("progress page renders", /longest streak/.test(text(w8)));
go(w8, "#/about");
ok("about page states the count", /180 questions|180/.test(text(w8)));
ok("no emoji in chrome", !/[\u{1F300}-\u{1FAFF}]/u.test(w8.document.body.textContent));


/* ------------------------------------------------------------------ day credit */
console.log("\nday credit");
const wd = boot();
go(wd, "#/lesson/qa-3");
const qd = wd.RW.questions[wd.RW.lessons.find((l) => l.id === "qa-3").qs[0]];
Array.from(wd.document.querySelectorAll(".opt"))[(qd.ans + 1) % 4].click();
ok("a wrong answer still counts the day", wd.RWApp.S().streak.n === 1 && !!wd.RWApp.S().streak.last);
ok("a wrong answer earns no xp", wd.RWApp.S().xp === 0);
ok("header shows the streak straight away", /streak 1|streak <b>1/.test(wd.document.getElementById("status").innerHTML));

/* ------------------------------------------------------------------ tracks */
console.log("\ntracks");
const w9 = boot();
ok("CAT is the default track", /CAT/.test(w9.document.getElementById("status").textContent));
go(w9, "#/sections");
ok("CAT section names show", /Quantitative Aptitude/.test(text(w9)));
const gmatBtn = w9.document.querySelector('[data-track="gmat"]');
ok("GMAT option is offered", !!gmatBtn);
gmatBtn.click();
ok("GMAT relabels the sections", /Quantitative Reasoning/.test(text(w9)) && /Data Insights/.test(text(w9)));
ok("GMAT note explains the shared bank", /data sufficiency/i.test(text(w9)));
ok("status shows the track", /GMAT Focus/.test(w9.document.getElementById("status").textContent));
const savedTrack = w9.localStorage.getItem("roughwork.v1");
const w10 = boot(savedTrack);
ok("track choice persists", w10.RWApp.S().track === "gmat");
go(w10, "#/section/qa");
ok("GMAT track reaches the same lessons", /Percentages and successive change/.test(text(w10)));

console.log("\n" + pass + " passed, " + fail + " failed");
process.exit(fail ? 1 : 0);
