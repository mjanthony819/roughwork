// roughwork — state, storage and spaced review.
// Pure functions plus one AsyncStorage read/write, so the logic can be tested in node.
import AsyncStorage from '@react-native-async-storage/async-storage';

const KEY = 'roughwork.v2';
const DAY = 86400000;
export const BOX_DAYS = [0, 1, 3, 7, 14, 30];

export function defaults() {
  return {
    v: 2, xp: 0, goal: 120,
    streak: { n: 0, last: null, best: 0 },
    days: {}, lessons: {}, topics: {}, srs: {}, misses: {},
    drill: { best: { '2': 0, '5': 0, '8': 0 }, runs: 0, last: null },
    placement: { done: false, at: null, start: {} },
    seen: {},
  };
}

export function merge(raw) {
  const d = defaults();
  if (!raw || typeof raw !== 'object') return d;
  Object.keys(d).forEach((k) => { if (raw[k] != null) d[k] = raw[k]; });
  d.drill = Object.assign({ best: { '2': 0, '5': 0, '8': 0 }, runs: 0, last: null }, d.drill);
  d.drill.best = Object.assign({ '2': 0, '5': 0, '8': 0 }, d.drill.best);
  return d;
}

export async function loadState() {
  try {
    const raw = await AsyncStorage.getItem(KEY);
    return merge(raw ? JSON.parse(raw) : null);
  } catch (e) {
    return defaults();
  }
}

export async function saveState(s) {
  try { await AsyncStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* ignore */ }
}

export const pad = (n) => (n < 10 ? '0' + n : '' + n);
export const dayKey = (d = new Date()) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
export const pct = (c, t) => (t ? Math.round((100 * c) / t) : 0);

export function dayRec(s, key = dayKey()) {
  if (!s.days[key]) s.days[key] = { q: 0, c: 0, xp: 0 };
  return s.days[key];
}

// Streak rules: first activity of the day either extends yesterday's run or starts a new one.
export function touchDay(s, now = new Date()) {
  const t = dayKey(now);
  if (s.streak.last === t) return false;
  const y = dayKey(new Date(now.getTime() - DAY));
  s.streak.n = s.streak.last === y ? (s.streak.n || 0) + 1 : 1;
  s.streak.last = t;
  s.streak.best = Math.max(s.streak.best || 0, s.streak.n);
  return true;
}

export function award(s, n, now = new Date()) {
  if (!n) return;
  touchDay(s, now);
  s.xp += n;
  dayRec(s, dayKey(now)).xp += n;
}

export function gradeSrs(s, qid, correct, firstTry, now = Date.now()) {
  const r = s.srs[qid] || (s.srs[qid] = { box: 0, due: 0, lapses: 0, seen: 0 });
  r.seen += 1;
  if (correct && firstTry) {
    r.box = Math.max(0, Math.min(5, (r.box || 0) + 1));
    r.due = now + BOX_DAYS[r.box] * DAY;
    delete s.misses[qid];
  } else if (correct) {
    r.due = now + DAY / 2;
    delete s.misses[qid];
  } else {
    r.lapses += 1;
    r.box = 0;
    r.due = now;
    s.misses[qid] = now;
  }
}

export function recordAnswer(s, q, correct, firstTry, now = Date.now()) {
  const d = dayRec(s, dayKey(new Date(now)));
  d.q += 1;
  if (correct) d.c += 1;
  s.seen[q.id] = 1;
  const tp = s.topics[q.topic] || (s.topics[q.topic] = { c: 0, t: 0 });
  tp.t += 1;
  if (correct) tp.c += 1;
  gradeSrs(s, q.id, correct, firstTry, now);
}

export function dueIds(s, bank, now = Date.now()) {
  return Object.keys(s.srs)
    .filter((id) => s.srs[id] && s.srs[id].due <= now && bank.questions[id])
    .sort((a, b) => (s.srs[a].due || 0) - (s.srs[b].due || 0));
}

export function topicStats(s, tid) {
  const t = s.topics[tid] || { c: 0, t: 0 };
  return { c: t.c, t: t.t, p: pct(t.c, t.t) };
}

export function nextLesson(s, bank) {
  return bank.lessons.find((l) => !(s.lessons[l.id] && s.lessons[l.id].done)) || null;
}

export function sectionProgress(s, bank, secId) {
  const ls = bank.lessons.filter((l) => l.sec === secId);
  const done = ls.filter((l) => s.lessons[l.id] && s.lessons[l.id].done).length;
  return { done, total: ls.length, p: pct(done, ls.length) };
}
