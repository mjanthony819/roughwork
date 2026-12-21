// roughwork — app shell, router and tab bar.
import React, { useEffect, useState } from 'react';
import { View, Text, Pressable, SafeAreaView, StatusBar, Platform } from 'react-native';
import BANK from './src/bank';
import { C } from './src/theme';
import { loadState, saveState, dueIds } from './src/store';
import { Home, Sections, SectionPath, Learn, Progress } from './src/screens';
import { LessonRunner, Drill } from './src/practice';

const TABS = [
  { id: 'home', label: 'today' },
  { id: 'sections', label: 'sections' },
  { id: 'drill', label: 'drill' },
  { id: 'learn', label: 'learn' },
  { id: 'progress', label: 'progress' },
];

export default function App() {
  const [state, setState] = useState(null);
  const [route, setRoute] = useState({ name: 'home', params: {} });

  useEffect(() => { loadState().then(setState); }, []);
  if (!state) return <View style={{ flex: 1, backgroundColor: C.paper }} />;

  const nav = (name, params = {}) => setRoute({ name, params });
  const save = (s) => saveState(s);
  const shared = { bank: BANK, state, setState, save, nav };

  let body;
  if (route.name === 'home') body = <Home {...shared} />;
  else if (route.name === 'sections') body = <Sections {...shared} />;
  else if (route.name === 'section') body = <SectionPath {...shared} params={route.params} />;
  else if (route.name === 'learn') body = <Learn />;
  else if (route.name === 'progress') body = <Progress {...shared} />;
  else if (route.name === 'drill') body = <Drill {...shared} />;
  else if (route.name === 'placement') body = <LessonRunner {...shared} params={{}} mode="placement" />;
  else if (route.name === 'checkpoint') body = <LessonRunner {...shared} params={route.params} mode="checkpoint" />;
  else if (route.name === 'review') {
    const ids = route.params.ids || dueIds(state, BANK);
    body = ids.length
      ? <LessonRunner {...shared} params={{ ids }} mode="review" />
      : <EmptyReview nav={nav} />;
  } else if (route.name === 'lesson') {
    body = route.params.ids
      ? <LessonRunner {...shared} params={route.params} mode="review" />
      : <LessonRunner {...shared} params={route.params} mode="lesson" />;
  }

  const active = route.name === 'section' || route.name === 'lesson' || route.name === 'checkpoint' || route.name === 'placement'
    ? 'sections'
    : route.name;

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: C.paper, paddingTop: Platform.OS === 'android' ? StatusBar.currentHeight : 0 }}>
      <StatusBar barStyle="dark-content" backgroundColor={C.paper} />
      <View style={{ flex: 1 }}>{body}</View>
      <View style={{ borderTopWidth: 1, borderTopColor: C.rule, flexDirection: 'row', backgroundColor: C.paper }}>
        {TABS.map((t) => {
          const on = active === t.id;
          return (
            <Pressable key={t.id} onPress={() => nav(t.id)} style={{ flex: 1, paddingVertical: 12, alignItems: 'center', borderTopWidth: 2, borderTopColor: on ? C.accent : 'transparent' }}>
              <Text style={{ fontSize: 12, letterSpacing: 0.4, color: on ? C.ink : C.muted, fontWeight: on ? '600' : '400' }}>{t.label}</Text>
            </Pressable>
          );
        })}
      </View>
    </SafeAreaView>
  );
}

function EmptyReview({ nav }) {
  return (
    <View style={{ flex: 1, paddingHorizontal: 22, paddingTop: 30 }}>
      <Text style={{ fontSize: 11, letterSpacing: 1.3, color: C.muted, fontWeight: '600' }}>REVIEW</Text>
      <Text style={{ fontSize: 30, fontWeight: '700', color: C.ink, marginTop: 10 }}>Nothing due</Text>
      <Text style={{ fontSize: 16, lineHeight: 25, color: C.ink2, marginTop: 12 }}>
        The queue fills as you practise: anything you miss comes back at once, then on a 1, 3, 7, 14 and 30 day schedule once you get it right.
      </Text>
      <Pressable onPress={() => nav('sections')} style={{ marginTop: 22, borderWidth: 1, borderColor: C.ink, paddingVertical: 12, alignItems: 'center', borderRadius: 2 }}>
        <Text style={{ fontSize: 15.5, fontWeight: '600', color: C.ink }}>start a lesson</Text>
      </Pressable>
    </View>
  );
}
