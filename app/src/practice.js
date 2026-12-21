// roughwork — the question runner and the mental maths drill
import React, { useMemo, useRef, useState, useEffect } from 'react';
import { View, Text, Pressable, TextInput, ScrollView } from 'react-native';
import { C, T } from './theme';
import { Screen, PageHead, Label, Rule, Meter, Btn, Stat, styles } from './ui';
import { recordAnswer, award, gradeSrs } from './store';

const KEYS = ['A', 'B', 'C', 'D'];
const clone = (o) => JSON.parse(JSON.stringify(o));

function Stimulus({ bank, q }) {
  if (!q.set) return null;
  const s = bank.sets[q.set];
  if (!s) return null;
  if (s.passage) {
    return (
      <View style={{ borderLeftWidth: 2, borderLeftColor: C.rule2, paddingLeft: 14, marginBottom: 18 }}>
        <Label style={{ marginBottom: 8 }}>{s.title}</Label>
        {s.passage.map((p, i) => (
          <Text key={i} style={{ fontSize: 15, lineHeight: 24, color: C.ink2, marginBottom: 10 }}>{p}</Text>
        ))}
      </View>
    );
  }
  if (s.stimulus) {
    // stimulus is small HTML built at build time; strip tags for native text
    const plain = s.stimulus
      .replace(/<span class="label">([\s\S]*?)<\/span>/g, '\n$1\n')
      .replace(/<tr>|<\/tr>/g, '\n')
      .replace(/<\/t[dh]>/g, '  ')
      .replace(/<[^>]+>/g, '')
      .replace(/\n{2,}/g, '\n')
      .trim();
    return (
      <View style={{ borderLeftWidth: 2, borderLeftColor: C.rule2, paddingLeft: 14, marginBottom: 18 }}>
        <Text style={{ fontSize: 13.5, lineHeight: 22, color: C.ink2, fontVariant: ['tabular-nums'] }}>{plain}</Text>
      </View>
    );
  }
  return null;
}

export function LessonRunner({ bank, state, setState, save, params, nav, mode = 'lesson' }) {
  const lesson = mode === 'lesson' || mode === 'checkpoint'
    ? bank.lessons.find((l) => l.id === params.id) || null
    : null;
  const initialIds = useMemo(() => {
    if (mode === 'lesson') return lesson.qs;
    if (mode === 'review') return params.ids || [];
    if (mode === 'checkpoint') return (bank.checkpoints[params.id] || {}).qs || [];
    if (mode === 'placement') return bank.placement;
    return params.ids || [];
  }, []);

  const [queue, setQueue] = useState(initialIds);
  const [idx, setIdx] = useState(0);
  const [picked, setPicked] = useState(-1);
  const [answered, setAnswered] = useState(false);
  const [firstCorrect, setFirstCorrect] = useState(0);
  const [attempted, setAttempted] = useState(0);
  const [missed, setMissed] = useState({});
  const [finished, setFinished] = useState(false);
  const doneIds = useRef({});

  const q = bank.questions[queue[idx]];
  const total = Math.max(queue.length, initialIds.length);

  const finish = (finalMissed) => {
    setFinished(true);
    if (mode === 'lesson' && lesson) {
      const s = clone(state);
      const rec = s.lessons[lesson.id] || {};
      const wasDone = !!rec.done;
      s.lessons[lesson.id] = {
        best: Math.max(rec.best || 0, firstCorrect),
        done: true,
        at: Date.now(),
        attempts: (rec.attempts || 0) + 1,
      };
      if (!wasDone) award(s, 30);
      setState(s); save(s);
    }
    if (mode === 'checkpoint') {
      const acc = attempted ? Math.round((100 * firstCorrect) / attempted) : 0;
      const s = clone(state);
      const st = s.topics[params.id + ':cp'] || {};
      st.passed = st.passed || acc >= 70;
      st.best = Math.max(st.best || 0, acc);
      st.at = Date.now();
      s.topics[params.id + ':cp'] = st;
      if (acc >= 70) {
        bank.lessons.filter((l) => l.topic === params.id).forEach((l) => {
          const rec = s.lessons[l.id] || {};
          s.lessons[l.id] = { best: rec.best || 0, done: true, at: rec.at || Date.now(), skipped: true };
        });
        award(s, 50);
      }
      setState(s); save(s);
    }
    if (mode === 'placement') {
      const bySec = {};
      Object.keys(doneIds.current).forEach((id) => {
        const qq = bank.questions[id];
        const b = bySec[qq.sec] || (bySec[qq.sec] = { c: 0, t: 0 });
        b.t += 1;
      });
      const s = clone(state);
      s.placement.done = true;
      s.placement.at = Date.now();
      bank.sections.forEach((sec) => {
        const ls = bank.lessons.filter((l) => l.sec === sec.id);
        const answeredHere = Object.keys(doneIds.current).filter((id) => bank.questions[id].sec === sec.id);
        const right = answeredHere.filter((id) => !finalMissed[id]).length;
        const acc = answeredHere.length ? right / answeredHere.length : 0;
        const i = acc >= 0.8 ? Math.min(ls.length - 1, 3) : acc >= 0.6 ? 1 : 0;
        s.placement.start[sec.id] = ls[i].id;
      });
      setState(s); save(s);
    }
  };

  const answer = (k) => {
    if (answered || !q) return;
    const first = !doneIds.current[q.id];
    const correct = k === q.ans;
    doneIds.current[q.id] = 1;
    setAnswered(true);
    setPicked(k);
    setAttempted((a) => a + 1);
    if (correct && first) setFirstCorrect((c) => c + 1);
    const nextMissed = correct ? missed : { ...missed, [q.id]: 1 };
    if (!correct) setMissed(nextMissed);
    const s = clone(state);
    recordAnswer(s, q, correct, first);
    award(s, correct ? (first ? 10 : 4) : 0);
    setState(s); save(s);
    if (!correct && (mode === 'lesson' || mode === 'review')) setQueue((qq) => [...qq, q.id]);
  };

  const next = () => {
    const newIdx = idx + 1;
    if (newIdx >= queue.length) return finish(missed);
    setIdx(newIdx);
    setAnswered(false);
    setPicked(-1);
  };

  if (finished) {
    const acc = attempted ? Math.round((100 * firstCorrect) / attempted) : 0;
    const missedIds = Object.keys(missed);
    const pass = mode === 'checkpoint' ? acc >= 70 : null;
    return (
      <Screen>
        <Label style={{ paddingTop: 22 }}>{lesson ? lesson.title : mode}</Label>
        <Text style={{ fontSize: 54, color: C.ink, fontVariant: ['tabular-nums'], marginTop: 12 }}>
          {firstCorrect}<Text style={{ fontSize: 22, color: C.muted }}>/{attempted}</Text>
        </Text>
        <Text style={styles.rowSub}>first-attempt accuracy {acc}%{mode === 'checkpoint' ? ' · pass mark 70%' : ''}</Text>
        {mode === 'checkpoint' ? (
          <View style={{ borderLeftWidth: 2, borderLeftColor: C.accent, paddingLeft: 14, marginTop: 20 }}>
            <Text style={T.body}>{pass ? 'Checkpoint passed. The lessons in this topic are marked done — move on.' : 'Not passed yet. Work the topic lessons and come back; a checkpoint can be retaken any time.'}</Text>
          </View>
        ) : null}
        {missedIds.length ? (
          <>
            <Rule style={{ marginTop: 24, marginBottom: 12 }} />
            <Label>{missedIds.length} to revisit</Label>
            {missedIds.slice(0, 12).map((id) => (
              <Text key={id} style={{ fontSize: 13, color: C.muted, paddingVertical: 6, borderBottomWidth: 1, borderBottomColor: C.rule }}>
                {bank.questions[id].prompt.replace(/<[^>]+>/g, ' ').slice(0, 90)}…
              </Text>
            ))}
          </>
        ) : null}
        <View style={{ flexDirection: 'row', gap: 10, marginTop: 26, flexWrap: 'wrap' }}>
          {missedIds.length ? (
            <Btn title={`redo the ${missedIds.length} missed`} kind="primary" onPress={() => nav('lesson', { ids: missedIds, review: true })} />
          ) : null}
          <Btn title="review queue" onPress={() => nav('review')} />
          <Btn title="back" kind="ghost" onPress={() => nav('sections')} />
        </View>
      </Screen>
    );
  }

  return (
    <Screen>
      <View style={{ flexDirection: 'row', alignItems: 'center', paddingTop: 20, gap: 12 }}>
        <Pressable onPress={() => nav('sections')}><Text style={{ fontSize: 13, color: C.muted }}>← back</Text></Pressable>
        <View style={{ flex: 1 }}><Meter p={Math.round((100 * idx) / total)} /></View>
        <Text style={{ fontSize: 12.5, color: C.muted, fontVariant: ['tabular-nums'] }}>{idx + 1} / {total}</Text>
      </View>

      <Label style={{ marginTop: 18 }}>
        {bank.sections.find((s) => s.id === q.sec).short} · {q.topic.toUpperCase()} · level {q.diff}/5
      </Label>
      <View style={{ marginTop: 14 }}>
        <Stimulus bank={bank} q={q} />
        <Text style={T.prompt}>{q.prompt.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim()}</Text>
      </View>

      <View style={{ marginTop: 20, borderTopWidth: 1, borderTopColor: C.rule }}>
        {q.opts.map((o, i) => {
          const isCorrect = answered && i === q.ans;
          const isWrong = answered && i === picked && picked !== q.ans;
          return (
            <Pressable
              key={i}
              onPress={() => answer(i)}
              style={{
                flexDirection: 'row',
                paddingVertical: 14,
                paddingRight: 10,
                borderBottomWidth: 1,
                borderBottomColor: C.rule,
                borderLeftWidth: 2,
                borderLeftColor: isCorrect ? C.good : isWrong ? C.bad : 'transparent',
                backgroundColor: isCorrect ? C.goodBg : isWrong ? C.badBg : 'transparent',
              }}
            >
              <Text style={{ width: 30, fontSize: 12, color: C.muted, paddingTop: 3 }}>{KEYS[i]}</Text>
              <Text style={{ flex: 1, fontSize: 16, color: C.ink }}>{o}</Text>
            </Pressable>
          );
        })}
      </View>

      {answered ? (
        <View style={{ marginTop: 20, paddingTop: 16, borderTopWidth: 1, borderTopColor: C.rule2 }}>
          <Text style={{ fontSize: 12, letterSpacing: 1.2, color: picked === q.ans ? C.good : C.accent, fontWeight: '600' }}>
            {picked === q.ans ? 'CORRECT' : `NOT QUITE — ANSWER IS ${KEYS[q.ans]}`}
          </Text>
          <Text style={[T.body, { marginTop: 8 }]}>{q.exp}</Text>
          {q.why ? <Text style={{ fontSize: 14.5, lineHeight: 22, color: C.muted, marginTop: 10 }}>{q.why}</Text> : null}
          <Btn title={idx + 1 >= queue.length ? 'finish' : 'next'} kind="primary" style={{ marginTop: 18 }} onPress={next} />
        </View>
      ) : null}
    </Screen>
  );
}

/* ------------------------------------------------------------------ drill */
const MODES = {
  '2': { label: '2 minutes', ms: 120000, cap: 0 },
  '5': { label: '5 minutes, 50 problems', ms: 300000, cap: 50 },
  '8': { label: '8 minutes, 80 problems', ms: 480000, cap: 80 },
};
const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const pick = (a) => a[Math.floor(Math.random() * a.length)];

function gen(op) {
  let a, b, q;
  switch (op) {
    case 'add': if (Math.random() < 0.5) { a = rnd(19, 99); b = rnd(19, 99); } else { a = rnd(120, 899); b = rnd(120, 899); } return { op, text: `${a} + ${b}`, ans: a + b };
    case 'sub': a = rnd(60, 400); b = rnd(11, a - 10); return { op, text: `${a} − ${b}`, ans: a - b };
    case 'mul': if (Math.random() < 0.55) { a = rnd(13, 99); b = rnd(3, 12); } else { a = rnd(12, 39); b = rnd(11, 29); } return { op, text: `${a} × ${b}`, ans: a * b };
    case 'div': b = rnd(3, 19); q = rnd(4, 29); return { op, text: `${b * q} ÷ ${b}`, ans: q };
    case 'pct': a = rnd(2, 40) * 20; b = pick([5, 10, 15, 20, 25, 30, 40, 50]); return { op, text: `${b}% of ${a}`, ans: (a * b) / 100 };
    default: a = rnd(12, 49); return { op: 'sq', text: `${a}²`, ans: a * a };
  }
}

export function Drill({ state, setState, save, nav }) {
  const [mode, setMode] = useState('8');
  const [running, setRunning] = useState(false);
  const [problem, setProblem] = useState(null);
  const [typed, setTyped] = useState('');
  const [score, setScore] = useState(0);
  const [wrong, setWrong] = useState(0);
  const [attempts, setAttempts] = useState(0);
  const [left, setLeft] = useState(MODES['8'].ms);
  const [result, setResult] = useState(null);
  const [flash, setFlash] = useState(null);
  const start = useRef(0);
  const timer = useRef(null);

  const ops = ['add', 'sub', 'mul', 'div', 'pct', 'sq'];

  useEffect(() => () => clearInterval(timer.current), []);

  const begin = () => {
    const m = MODES[mode];
    setRunning(true); setResult(null); setScore(0); setWrong(0); setAttempts(0); setTyped('');
    setProblem(gen(pick(ops))); setLeft(m.ms); start.current = Date.now();
    clearInterval(timer.current);
    timer.current = setInterval(() => {
      const msLeft = Math.max(0, m.ms - (Date.now() - start.current));
      setLeft(msLeft);
      if (msLeft <= 0) end(true);
    }, 200);
  };

  const end = (timedOut) => {
    clearInterval(timer.current);
    setRunning(false);
    setResult({ score, attempts, wrong, secs: Math.min(MODES[mode].ms, Date.now() - start.current) / 1000 });
    const s = clone(state);
    s.drill.runs = (s.drill.runs || 0) + 1;
    const key = mode === '5' ? null : mode;
    if (key && score > (s.drill.best[key] || 0)) s.drill.best[key] = score;
    s.drill.last = { at: Date.now(), score, mode };
    award(s, Math.max(0, Math.round(score / 4)));
    setState(s); save(s);
  };

  const submit = () => {
    if (!problem || typed === '') return;
    const ok = parseInt(typed, 10) === problem.ans;
    setAttempts((a) => a + 1);
    if (ok) setScore((s) => s + 1); else setWrong((w) => w + 1);
    setFlash(ok ? 'ok' : 'no');
    const nextProblem = gen(pick(ops));
    setTyped('');
    setTimeout(() => {
      setFlash(null);
      setProblem(nextProblem);
      if (MODES[mode].cap && attempts + 1 >= MODES[mode].cap) end();
    }, ok ? 110 : 520);
  };

  if (result) {
    const acc = result.attempts ? Math.round((100 * result.score) / result.attempts) : 0;
    return (
      <Screen>
        <Label style={{ paddingTop: 22 }}>{MODES[mode].label}</Label>
        <Text style={{ fontSize: 54, color: C.ink, fontVariant: ['tabular-nums'], marginTop: 12 }}>{result.score}<Text style={{ fontSize: 20, color: C.muted }}> correct</Text></Text>
        <Text style={styles.rowSub}>{result.attempts} attempted · {acc}% right · {Math.round(result.secs)}s</Text>
        <View style={{ flexDirection: 'row', flexWrap: 'wrap', marginTop: 20 }}>
          <Stat v={state.drill.best['8'] || 0} k="best, 8 min" />
          <Stat v={state.drill.best['2'] || 0} k="best, 2 min" />
        </View>
        <View style={{ flexDirection: 'row', gap: 10, marginTop: 22 }}>
          <Btn title="run it again" kind="primary" onPress={begin} />
          <Btn title="progress" kind="ghost" onPress={() => nav('progress')} />
        </View>
      </Screen>
    );
  }

  if (running) {
    const secs = Math.ceil(left / 1000);
    return (
      <View style={{ flex: 1, backgroundColor: C.paper, paddingHorizontal: 22 }}>
        <View style={{ flexDirection: 'row', alignItems: 'center', paddingTop: 20, gap: 12 }}>
          <Text style={{ fontSize: 12.5, color: C.muted }}>drill</Text>
          <View style={{ flex: 1 }}><Meter p={(100 * left) / MODES[mode].ms} /></View>
          <Text style={{ fontSize: 12.5, color: C.accent, fontVariant: ['tabular-nums'] }}>{Math.floor(secs / 60)}:{String(secs % 60).padStart(2, '0')}</Text>
        </View>

        <View style={{ alignItems: 'center', paddingVertical: 40, borderBottomWidth: 1, borderBottomColor: C.rule }}>
          <Text style={{ fontSize: 46, color: C.ink, fontVariant: ['tabular-nums'] }}>{problem ? problem.text : ''}</Text>
          <TextInput
            value={typed}
            onChangeText={setTyped}
            onSubmitEditing={submit}
            keyboardType="number-pad"
            autoFocus
            returnKeyType="done"
            style={{
              marginTop: 18,
              minWidth: 140,
              textAlign: 'center',
              fontSize: 30,
              color: flash === 'no' ? C.bad : flash === 'ok' ? C.good : C.ink,
              borderBottomWidth: 2,
              borderBottomColor: flash === 'no' ? C.bad : flash === 'ok' ? C.good : C.ink,
              paddingVertical: 6,
              fontVariant: ['tabular-nums'],
            }}
          />
          <Text style={{ marginTop: 14, fontSize: 13, color: C.muted, fontVariant: ['tabular-nums'] }}>
            score {score}{wrong ? ` · ${wrong} wrong` : ''}
          </Text>
        </View>
        <View style={{ flexDirection: 'row', gap: 10, marginTop: 18 }}>
          <Btn title="submit" kind="primary" onPress={submit} style={{ flex: 1 }} />
          <Btn title="stop" kind="ghost" onPress={() => end()} />
        </View>
      </View>
    );
  }

  return (
    <Screen>
      <PageHead kicker="mental maths" title="Type the answer, next problem." lede="Generated fresh every run, so nothing is memorised. CAT gives you no calculator; this is the part that buys you minutes in DILR." />
      <Label>length</Label>
      <View style={{ marginTop: 10 }}>
        {Object.keys(MODES).map((k) => (
          <Pressable key={k} onPress={() => setMode(k)} style={{ paddingVertical: 12, borderBottomWidth: 1, borderBottomColor: C.rule, flexDirection: 'row', justifyContent: 'space-between' }}>
            <Text style={{ fontSize: 15.5, color: C.ink }}>{MODES[k].label}</Text>
            <Text style={{ fontSize: 13, color: k === mode ? C.accent : C.muted }}>{k === mode ? 'selected' : ''}</Text>
          </Pressable>
        ))}
      </View>
      <Btn title="start drill" kind="primary" style={{ marginTop: 22, alignSelf: 'flex-start' }} onPress={begin} />
      <View style={{ flexDirection: 'row', flexWrap: 'wrap', marginTop: 26 }}>
        <Stat v={state.drill.best['8'] || 0} k="best, 8 min" />
        <Stat v={state.drill.best['2'] || 0} k="best, 2 min" />
        <Stat v={state.drill.runs || 0} k="runs" />
      </View>
      <Text style={{ fontSize: 12.5, color: C.muted, marginTop: 18 }}>Only correct answers count. 80 in 8 minutes is the test-condition target; 40 is a solid start.</Text>
    </Screen>
  );
}
