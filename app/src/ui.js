// roughwork — small shared UI pieces. Rules instead of cards.
import React from 'react';
import { View, Text, Pressable, ScrollView, StyleSheet } from 'react-native';
import { C, T } from './theme';

export const Label = ({ children, style }) => <Text style={[T.label, style]}>{children}</Text>;

export const Rule = ({ style }) => <View style={[{ height: 1, backgroundColor: C.rule }, style]} />;

export const Meter = ({ p, thin, good }) => (
  <View style={{ height: thin ? 2 : 3, backgroundColor: C.rule, overflow: 'hidden' }}>
    <View style={{ width: `${Math.max(0, Math.min(100, p))}%`, height: '100%', backgroundColor: good ? C.good : C.accent }} />
  </View>
);

export function Btn({ title, onPress, kind = 'default', small, style, disabled }) {
  const base = {
    paddingVertical: small ? 8 : 12,
    paddingHorizontal: small ? 12 : 18,
    borderWidth: 1,
    borderRadius: 2,
    alignItems: 'center',
    justifyContent: 'center',
  };
  const skin =
    kind === 'primary'
      ? { backgroundColor: C.ink, borderColor: C.ink }
      : kind === 'ghost'
      ? { backgroundColor: 'transparent', borderColor: C.rule2 }
      : { backgroundColor: 'transparent', borderColor: C.ink };
  const text = {
    fontSize: small ? 13.5 : 15.5,
    fontWeight: '600',
    color: kind === 'primary' ? C.paper : C.ink,
  };
  return (
    <Pressable
      onPress={disabled ? undefined : onPress}
      style={({ pressed }) => [base, skin, style, { opacity: disabled ? 0.4 : pressed ? 0.75 : 1 }]}
    >
      <Text style={text}>{title}</Text>
    </Pressable>
  );
}

export function Screen({ children, scroll = true, style }) {
  const inner = <View style={[{ paddingHorizontal: 22, paddingBottom: 40 }, style]}>{children}</View>;
  if (!scroll) return <View style={{ flex: 1, backgroundColor: C.paper, paddingTop: 8 }}>{inner}</View>;
  return (
    <ScrollView
      style={{ flex: 1, backgroundColor: C.paper }}
      contentContainerStyle={{ paddingTop: 8 }}
      keyboardShouldPersistTaps="handled"
    >
      {inner}
    </ScrollView>
  );
}

export function PageHead({ kicker, title, lede }) {
  return (
    <View style={{ paddingTop: 22, paddingBottom: 18 }}>
      {kicker ? <Label style={{ marginBottom: 10 }}>{kicker}</Label> : null}
      <Text style={T.h1}>{title}</Text>
      {lede ? <Text style={[T.body, { marginTop: 10 }]}>{lede}</Text> : null}
    </View>
  );
}

export function Stat({ v, k, suffix }) {
  return (
    <View style={{ minWidth: 78, marginRight: 26, marginBottom: 12 }}>
      <Text style={{ fontSize: 25, color: C.ink, fontVariant: ['tabular-nums'] }}>
        {v}
        {suffix ? <Text style={{ fontSize: 14, color: C.muted }}>{suffix}</Text> : null}
      </Text>
      <Text style={{ fontSize: 12, color: C.muted, marginTop: 3 }}>{k}</Text>
    </View>
  );
}

export const styles = StyleSheet.create({
  rowItem: { paddingVertical: 15, borderBottomWidth: 1, borderBottomColor: C.rule },
  rowTitle: { fontSize: 16.5, color: C.ink, fontWeight: '600' },
  rowSub: { fontSize: 13.5, color: C.muted, marginTop: 3 },
  mono: { fontVariant: ['tabular-nums'] },
});
