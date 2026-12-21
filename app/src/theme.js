// roughwork — palette and type. Paper and ink, one marking-pen red.
export const C = {
  paper: '#F6F3EC',
  card: '#FFFDF8',
  sunk: '#EFEBE0',
  ink: '#17150F',
  ink2: '#3B372D',
  muted: '#6E6A5E',
  rule: '#DBD5C6',
  rule2: '#C6BFA9',
  accent: '#A82E26',
  good: '#2C6A49',
  goodBg: '#E7F0E8',
  bad: '#A82E26',
  badBg: '#F8E7E4',
};

export const T = {
  label: { fontSize: 11, letterSpacing: 1.3, textTransform: 'uppercase', color: C.muted, fontWeight: '600' },
  h1: { fontSize: 32, lineHeight: 38, color: C.ink, fontWeight: '700', letterSpacing: -0.6 },
  h2: { fontSize: 21, lineHeight: 27, color: C.ink, fontWeight: '700', letterSpacing: -0.3 },
  body: { fontSize: 16.5, lineHeight: 25, color: C.ink2 },
  prompt: { fontSize: 18, lineHeight: 27, color: C.ink },
  mono: { fontVariant: ['tabular-nums'], color: C.ink },
};
