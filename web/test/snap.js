/* Render specific in-app states to standalone HTML for screenshotting. */
const fs = require("fs");
const { JSDOM } = require("jsdom");
const html = fs.readFileSync("index.html", "utf8").replace(/<script src="[^"]+"><\/script>/g, "");
const dom = new JSDOM(html, { url: "http://localhost:8765/", runScripts: "dangerously", pretendToBeVisual: true });
const w = dom.window;
w.scrollTo = () => {};
["bank.js", "app.js", "practice.js", "drill.js"].forEach((f) => w.eval(fs.readFileSync(f, "utf8")));
w.document.dispatchEvent(new w.Event("DOMContentLoaded", { bubbles: true }));

function dump(name) {
  const doc = w.document.documentElement.outerHTML
    .replace(/<script[\s\S]*?<\/script>/g, "")
    .replace("<head>", '<head><base href="http://localhost:8765/">');
  fs.writeFileSync("_snap-" + name + ".html", doc);
}

// answered question with feedback
w.location.hash = "#/lesson/qa-2";
w.dispatchEvent(new w.Event("hashchange"));
const q = w.RW.questions[w.RW.lessons.find((l) => l.id === "qa-2").qs[0]];
w.document.querySelectorAll(".opt")[q.ans === 0 ? 1 : 0].click();
dump("feedback");

// drill in progress
w.location.hash = "#/drill";
w.dispatchEvent(new w.Event("hashchange"));
w.document.getElementById("start").click();
dump("drill");

// placement result
w.location.hash = "#/placement";
w.dispatchEvent(new w.Event("hashchange"));
w.document.getElementById("plgo").click();
for (let i = 0; i < 20 && w.document.querySelector(".opt"); i++) {
  w.document.querySelectorAll(".opt")[0].click();
  const nb = w.document.getElementById("nextbtn");
  if (nb) nb.click();
}
dump("summary");
console.log("snaps written");
