const app = document.getElementById("app");
const PACE = 95; // seconds per question, about the real SAT Math pace
const KEY = "satFocusMissed";
let S = null, timer = null;

const loadMissed = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch { return []; } };
const saveMissed = ids => { try { localStorage.setItem(KEY, JSON.stringify(ids)); } catch {} };
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
const show = s => esc(s).replace(/^-/, "−");
const clock = sec => `${Math.floor(sec / 60)}:${String(sec % 60).padStart(2, "0")}`;
const shuffle = list => {
  const a = [...list];
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
};

// Accepts integers, decimals and fractions, following the SAT's rule for long decimals.
function isCorrectInput(text, answer) {
  const t = text.trim().replace(/−/g, "-").replace(/\s/g, "");
  if (!/^-?(\d+(\.\d*)?|\.\d+)(\/\d+)?$/.test(t)) return false;
  const value = s => { const [p, q] = s.split("/"); return q ? Number(p) / Number(q) : Number(p); };
  const want = value(answer), got = value(t);
  if (Math.abs(got - want) < 1e-9) return true;
  // A rounded or cut-off decimal counts only if it fills the answer box (5 characters, 6 if negative).
  if (t.includes("/") || !t.includes(".") || t.length < (t.startsWith("-") ? 6 : 5)) return false;
  const places = t.split(".")[1].length, f = 10 ** places;
  const cut = Math.trunc(want * f) / f, rounded = Math.round(want * f) / f;
  return Math.abs(got - cut) < 1e-9 || Math.abs(got - rounded) < 1e-9;
}

function home() {
  clearInterval(timer);
  S = null;
  const missed = loadMissed().filter(id => QUESTIONS.some(q => q.id === id));
  const skills = [...new Set(QUESTIONS.map(q => q.skill))];
  app.innerHTML = `<div class="card">
    <h1>SAT Focus</h1>
    <p class="mute">Hard algebra, one question at a time.</p>
    <label>Skill <select id="skill"><option value="">All skills</option>${skills.map(s => `<option>${s}</option>`).join("")}</select></label>
    <label>Questions <select id="count"><option value="5">5</option><option value="10" selected>10</option><option value="30">All</option></select></label>
    <div class="row">
      <button class="primary" id="start">Start session</button>
      ${missed.length ? `<button id="retry">Retry missed (${missed.length})</button>` : ""}
    </div></div>`;
  document.getElementById("start").onclick = () => {
    const skill = document.getElementById("skill").value;
    const pool = QUESTIONS.filter(q => !skill || q.skill === skill);
    start(shuffle(pool).slice(0, Number(document.getElementById("count").value)));
  };
  const r = document.getElementById("retry");
  if (r) r.onclick = () => start(shuffle(QUESTIONS.filter(q => missed.includes(q.id))));
}

function start(list) {
  S = { list, i: 0, right: 0, seconds: 0, away: 0 };
  timer = setInterval(() => { S.seconds++; const el = document.getElementById("time"); if (el) el.textContent = clock(S.seconds); }, 1000);
  question();
}

document.addEventListener("visibilitychange", () => { if (S && document.hidden) S.away++; });

function question() {
  const q = S.list[S.i];
  let picked = null;
  app.innerHTML = `<div class="bar mute"><span>Question ${S.i + 1} of ${S.list.length}</span>
    <span><span id="time">${clock(S.seconds)}</span> · target ${clock(S.list.length * PACE)}</span></div>
    <div class="card"><div class="mute">${q.skill}</div><div class="stem">${esc(q.stem)}</div>
    <form id="form">${q.type === "choice"
      ? q.choices.map((c, n) => `<button type="button" class="choice" data-n="${n}">${"ABCD"[n]}. ${show(c)}</button>`).join("")
      : `<label>Your answer <input id="typed" autocomplete="off" placeholder="e.g. 5, -3, 7/2"></label>`}
    <div id="result" aria-live="polite"></div>
    <div class="row"><button class="primary" id="go">Check</button><button type="button" id="quit">End session</button></div>
    </form></div>`;
  const buttons = [...app.querySelectorAll(".choice")];
  buttons.forEach(b => b.onclick = () => {
    if (b.getAttribute("aria-disabled")) return;
    picked = Number(b.dataset.n);
    buttons.forEach(o => { o.classList.toggle("picked", o === b); o.setAttribute("aria-pressed", o === b); });
  });
  let answered = false;
  document.getElementById("quit").onclick = () => summary(S.i + (answered ? 1 : 0));
  document.getElementById("form").onsubmit = e => {
    e.preventDefault();
    if (answered) { S.i++; return S.i < S.list.length ? question() : summary(S.i); }
    const typed = document.getElementById("typed");
    if (q.type === "choice" ? picked === null : !typed.value.trim()) return;
    const ok = q.type === "choice" ? picked === q.answer : isCorrectInput(typed.value, q.answer);
    answered = true;
    if (ok) S.right++;
    const missed = new Set(loadMissed());
    ok ? missed.delete(q.id) : missed.add(q.id);
    saveMissed([...missed]);
    buttons.forEach((b, n) => {
      b.setAttribute("aria-disabled", "true");
      if (n === q.answer) b.classList.add("right"); else if (n === picked) b.classList.add("wrong");
    });
    if (typed) typed.readOnly = true;
    const correct = q.type === "choice" ? "ABCD"[q.answer] : show(q.answer);
    document.getElementById("result").innerHTML =
      `<p class="${ok ? "good" : "bad"}">${ok ? "Correct" : "Not quite. Answer: " + correct}</p><p>${esc(q.explain)}</p>`;
    document.getElementById("go").textContent = S.i + 1 < S.list.length ? "Next" : "See results";
  };
}

function summary(done) {
  clearInterval(timer);
  const { right, seconds, away } = S;
  S = null;
  app.innerHTML = `<div class="card"><h1>${right} of ${done} correct</h1>
    <p>Time: ${clock(seconds)}${done ? ` (${Math.round(seconds / done)} s per question)` : ""}</p>
    <p>Times you left this tab: ${away}</p>
    <div class="row"><button class="primary" id="home">Back to start</button></div></div>`;
  document.getElementById("home").onclick = home;
}

home();
