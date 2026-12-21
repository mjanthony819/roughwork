// roughwork — Today, Sections, Learn, Progress
import React from 'react';
import { View, Text, Pressable, Linking, Alert } from 'react-native';
import { C, T } from './theme';
import { Screen, PageHead, Label, Rule, Meter, Btn, Stat, styles } from './ui';
import { RESOURCES, FORMULAS, CHECKED } from './resources';
import { dueIds, topicStats, sectionProgress, nextLesson, dayKey, defaults } from './store';

const Row = ({ title, sub, right, onPress }) => (
  <Pressable onPress={onPress} style={({ pressed }) => [styles.rowItem, { opacity: pressed ? 0.6 : 1 }]}>
    <View style={{ flexDirection: 'row', alignItems: 'flex-start' }}>
      <View style={{ flex: 1, paddingRight: 12 }}>
        <Text style={styles.rowTitle}>{title}</Text>
        {sub ? <Text style={styles.rowSub}>{sub}</Text> : null}
      </View>
      {right ? <Text style={{ fontSize: 12.5, color: C.muted, fontVariant: ['tabular-nums'] }}>{right}</Text> : null}
    </View>
  </Pressable>
);

export function Home({ bank, state, nav }) {
  const nl = nextLesson(state, bank);
  const due = dueIds(state, bank).length;
  const xpToday = (state.days[dayKey()] || {}).xp || 0;
  const done = bank.lessons.filter((l) => state.lessons[l.id] && state.lessons[l.id].done).length;
  const goalP = Math.min(100, Math.round((100 * xpToday) / state.goal));
  const d = new Date();
  const dateStr = d.toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long' });

  return (
    <Screen>
      <PageHead
        kicker={dateStr}
        title={'Four minutes a day\nbeats a weekend of panic.'}
        lede="Short lessons, a worked explanation after every answer, and the ones you miss come back until they stick."
      />
      <View style={{ flexDirection: 'row', flexWrap: 'wrap' }}>
        <Stat v={state.streak.n || 0} k="day streak" />
        <Stat v={xpToday} suffix={`/${state.goal}`} k="xp today" />
        <Stat v={done} suffix={`/${bank.lessons.length}`} k="lessons done" />
        <Stat v={due} k="due for review" />
      </View>
      <Meter p={goalP} />
      <Label style={{ marginTop: 8 }}>daily goal {state.goal} xp{goalP >= 100 ? ' — cleared' : ''}</Label>

      <Rule style={{ marginTop: 26, marginBottom: 22 }} />
      <Label>where you left off</Label>
      {nl ? (
        <>
          <Text style={[T.h2, { marginTop: 10 }]}>{nl.title}</Text>
          <Text style={styles.rowSub}>
            {bank.sections.find((s) => s.id === nl.sec).short} · {nl.qs.length} questions · about 4 minutes
          </Text>
          <Btn title="start lesson" kind="primary" style={{ marginTop: 16, alignSelf: 'flex-start' }} onPress={() => nav('lesson', { id: nl.id })} />
        </>
      ) : (
        <Text style={[T.body, { marginTop: 10 }]}>Every lesson is done. Keep it warm with review and the drill.</Text>
      )}

      <Rule style={{ marginTop: 28, marginBottom: 22 }} />
      <Label>the next three moves</Label>
      <View style={{ marginTop: 6 }}>
        {nl ? <Row title={`Lesson: ${nl.title}`} sub="the next unfinished lesson" right="→" onPress={() => nav('lesson', { id: nl.id })} /> : null}
        <Row title={`Review ${due} question${due === 1 ? '' : 's'}`} sub={due ? 'missed or due today' : 'nothing due — the queue refills as you practise'} right="→" onPress={() => nav('review')} />
        <Row title="8-minute drill, 80 problems" sub="typed answers, generated fresh every run" right="→" onPress={() => nav('drill')} />
        <Row title="Placement test" sub={state.placement.done ? 'retake it, or jump to a section' : 'fifteen questions, sets your starting point'} right="→" onPress={() => nav('placement')} />
      </View>

      <Rule style={{ marginTop: 28, marginBottom: 22 }} />
      <Label>mastery by topic</Label>
      <View style={{ marginTop: 10 }}>
        {bank.topics.map((t) => {
          const st = topicStats(state, t.id);
          return (
            <View key={t.id} style={{ paddingVertical: 10, borderBottomWidth: 1, borderBottomColor: C.rule }}>
              <View style={{ flexDirection: 'row', justifyContent: 'space-between' }}>
                <Text style={{ fontSize: 15, color: C.ink }}>{t.name}</Text>
                <Text style={{ fontSize: 13, color: C.muted, fontVariant: ['tabular-nums'] }}>
                  {st.t ? `${st.p}%` : '—'}
                </Text>
              </View>
              <View style={{ marginTop: 7 }}>
                <Meter p={st.p} thin good={st.p >= 70} />
              </View>
            </View>
          );
        })}
      </View>
    </Screen>
  );
}

export function Sections({ bank, state, nav }) {
  return (
    <Screen>
      <PageHead kicker="three sections, one paper" title="Where to work" lede="Each section is a path of short lessons. A checkpoint at the end of a topic lets you skip ahead if you already know it." />
      <View>
        {bank.sections.map((s) => {
          const pr = sectionProgress(state, bank, s.id);
          return <Row key={s.id} title={s.name} sub={s.blurb} right={`${pr.done}/${pr.total}`} onPress={() => nav('section', { id: s.id })} />;
        })}
      </View>
      <View style={{ marginTop: 26, borderLeftWidth: 2, borderLeftColor: C.accent, paddingLeft: 16 }}>
        <Text style={[T.body, { fontSize: 15 }]}>
          The placement test is fifteen questions across all three sections. It sets where you start in each one.
        </Text>
        <Btn title={state.placement.done ? 'retake placement' : 'take the placement test'} kind="ghost" small style={{ marginTop: 12, alignSelf: 'flex-start' }} onPress={() => nav('placement')} />
      </View>
    </Screen>
  );
}

export function SectionPath({ bank, state, nav, params }) {
  const s = bank.sections.find((x) => x.id === params.id);
  if (!s) return null;
  const topics = bank.topics.filter((t) => t.sec === s.id);
  const pr = sectionProgress(state, bank, s.id);
  return (
    <Screen>
      <Pressable onPress={() => nav('sections')}>
        <Label style={{ paddingTop: 22 }}>sections / {s.short}</Label>
      </Pressable>
      <Text style={[T.h1, { marginTop: 10 }]}>{s.name}</Text>
      <Text style={[T.body, { marginTop: 10 }]}>{s.blurb}</Text>
      <Label style={{ marginTop: 12 }}>{pr.done} of {pr.total} lessons done</Label>
      <View style={{ marginTop: 8 }}><Meter p={pr.p} /></View>

      {topics.map((t) => {
        const ls = bank.lessons.filter((l) => l.topic === t.id);
        const st = topicStats(state, t.id);
        const cp = bank.checkpoints[t.id];
        return (
          <View key={t.id}>
            <View style={{ marginTop: 32, paddingBottom: 8, borderBottomWidth: 2, borderBottomColor: C.ink, flexDirection: 'row', justifyContent: 'space-between', alignItems: 'baseline' }}>
              <Text style={{ fontSize: 16, fontWeight: '700', color: C.ink }}>{t.name}</Text>
              <Text style={{ fontSize: 12, color: C.muted, fontVariant: ['tabular-nums'] }}>{st.t ? `${st.p}%` : 'not started'}</Text>
            </View>
            {ls.map((l, i) => {
              const rec = state.lessons[l.id];
              const done = rec && rec.done;
              return (
                <Pressable key={l.id} onPress={() => nav('lesson', { id: l.id })} style={({ pressed }) => [styles.rowItem, { opacity: pressed ? 0.6 : 1 }]}>
                  <View style={{ flexDirection: 'row' }}>
                    <Text style={{ width: 28, fontSize: 12, color: C.muted, fontVariant: ['tabular-nums'], paddingTop: 3 }}>{String(i + 1).padStart(2, '0')}</Text>
                    <View style={{ flex: 1 }}>
                      <Text style={styles.rowTitle}>{l.title}</Text>
                      <Text style={styles.rowSub}>{l.blurb} · {l.qs.length} questions</Text>
                    </View>
                    <Text style={{ fontSize: 11, color: done ? C.good : C.muted, paddingTop: 4, letterSpacing: 0.8 }}>
                      {done ? 'DONE' : rec && rec.best != null ? `${rec.best}/${l.qs.length}` : ''}
                    </Text>
                  </View>
                </Pressable>
              );
            })}
            {cp ? (
              <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', paddingVertical: 12 }}>
                <Text style={{ fontSize: 12.5, color: C.muted }}>checkpoint · {cp.qs.length} questions · 70% to skip</Text>
                <Btn title="take checkpoint" kind="ghost" small onPress={() => nav('checkpoint', { id: t.id })} />
              </View>
            ) : null}
          </View>
        );
      })}
    </Screen>
  );
}

export function Learn() {
  return (
    <Screen>
      <PageHead kicker="learn" title="Papers, mocks, formulas" lede="Free and current. Every link was opened and checked on 22 December 2026; the date travels with the data so it can be re-verified later." />
      {RESOURCES.map((g) => (
        <View key={g.group} style={{ marginTop: 26 }}>
          <Label>{g.group}</Label>
          <Text style={[T.body, { fontSize: 14.5, marginTop: 8, color: C.muted }]}>{g.note}</Text>
          <View style={{ marginTop: 6 }}>
            {g.items.map((it) => (
              <Pressable key={it.url} onPress={() => Linking.openURL(it.url)} style={({ pressed }) => [styles.rowItem, { opacity: pressed ? 0.6 : 1 }]}>
                <Text style={styles.rowTitle}>{it.title}</Text>
                <Text style={styles.rowSub}>{it.blurb}</Text>
                <Text style={{ fontSize: 11.5, color: C.accent, marginTop: 6 }} numberOfLines={1}>{it.url}</Text>
              </Pressable>
            ))}
          </View>
        </View>
      ))}

      <Rule style={{ marginTop: 30, marginBottom: 18 }} />
      <Label>formula sheet</Label>
      <Text style={[T.body, { fontSize: 14.5, marginTop: 8, color: C.muted }]}>
        The ones worth having in your head, section by section. Read a section before a drill, not during one.
      </Text>
      {FORMULAS.map((sec) => (
        <View key={sec.section} style={{ marginTop: 22 }}>
          <View style={{ borderBottomWidth: 2, borderBottomColor: C.ink, paddingBottom: 6 }}>
            <Text style={{ fontSize: 16, fontWeight: '700', color: C.ink }}>{sec.section}</Text>
          </View>
          {sec.groups.map((g) => (
            <View key={g.title} style={{ marginTop: 14 }}>
              <Text style={{ fontSize: 14.5, fontWeight: '600', color: C.ink }}>{g.title}</Text>
              {g.lines.map((l, i) => (
                <Text key={i} style={{ fontSize: 14, lineHeight: 21, color: C.ink2, marginTop: 5 }}>· {l}</Text>
              ))}
            </View>
          ))}
        </View>
      ))}
      <Text style={{ fontSize: 12, color: C.muted, marginTop: 26 }}>Links checked {CHECKED}. If one dies it gets replaced, not left broken.</Text>
    </Screen>
  );
}

export function Progress({ bank, state, setState, save }) {
  const days = [];
  for (let i = 13; i >= 0; i--) {
    const d = new Date(Date.now() - i * 86400000);
    const k = dayKey(d);
    days.push({ k, xp: (state.days[k] || {}).xp || 0 });
  }
  const max = Math.max(state.goal, ...days.map((d) => d.xp), 1);
  const reset = () =>
    Alert.alert('Reset progress?', 'This clears the streak, xp and review queue on this device.', [
      { text: 'cancel', style: 'cancel' },
      { text: 'reset', style: 'destructive', onPress: () => { const s = defaults(); setState(s); save(s); } },
    ]);

  return (
    <Screen>
      <PageHead kicker="the long view" title="Progress" lede="Everything here lives on this phone. No account, nothing leaves the device." />
      <Label>last 14 days</Label>
      <View style={{ flexDirection: 'row', alignItems: 'flex-end', height: 64, marginTop: 12 }}>
        {days.map((d) => (
          <View key={d.k} style={{ flex: 1, marginRight: 4, height: Math.max(3, (d.xp / max) * 64), backgroundColor: d.xp ? (d.k === dayKey() ? C.ink : C.accent) : C.rule2 }} />
        ))}
      </View>
      <View style={{ flexDirection: 'row', flexWrap: 'wrap', marginTop: 22 }}>
        <Stat v={state.xp} k="total xp" />
        <Stat v={state.streak.best || 0} k="longest streak" />
        <Stat v={Object.keys(state.seen).length} k="questions answered" />
        <Stat v={Object.keys(state.srs).length} k="in review" />
      </View>

      <Rule style={{ marginTop: 20, marginBottom: 18 }} />
      <Label>by section</Label>
      <View style={{ marginTop: 8 }}>
        {bank.sections.map((s) => {
          const pr = sectionProgress(state, bank, s.id);
          let c = 0, t = 0;
          bank.topics.filter((x) => x.sec === s.id).forEach((x) => { const st = topicStats(state, x.id); c += st.c; t += st.t; });
          return (
            <View key={s.id} style={{ flexDirection: 'row', justifyContent: 'space-between', paddingVertical: 10, borderBottomWidth: 1, borderBottomColor: C.rule }}>
              <Text style={{ fontSize: 15, color: C.ink }}>{s.short}</Text>
              <Text style={{ fontSize: 13, color: C.muted, fontVariant: ['tabular-nums'] }}>{pr.done}/{pr.total} lessons · {t ? `${Math.round((100 * c) / t)}%` : '—'}</Text>
            </View>
          );
        })}
      </View>

      <Rule style={{ marginTop: 22, marginBottom: 18 }} />
      <Label>mental maths</Label>
      <View style={{ flexDirection: 'row', flexWrap: 'wrap', marginTop: 10 }}>
        <Stat v={state.drill.best['8'] || 0} k="best, 8 min" />
        <Stat v={state.drill.best['2'] || 0} k="best, 2 min" />
        <Stat v={state.drill.runs || 0} k="runs" />
      </View>

      <Btn title="reset all progress" kind="ghost" small style={{ marginTop: 30, alignSelf: 'flex-start' }} onPress={reset} />
    </Screen>
  );
}
