# roughwork

A CAT drill app for the phone: short lessons across QA, DILR and VARC with a worked explanation after
every answer, spaced review of what you miss, a placement test, checkpoints that let you skip a topic
you already own, streaks and XP, and a timed mental maths drill that generates fresh problems every run.
A Learn tab carries the official CAT site, two previous-year paper archives and a formula sheet per section.

Expo (React Native), opens in Expo Go. No login, no backend, no paid API. Progress lives in AsyncStorage
on the device.

## Run it

```sh
cd app
npm install
npx expo start
```

Install **Expo Go** on the phone, keep it on the same Wi-Fi as the laptop, and scan the QR code the
terminal prints (Camera app on iOS, the scanner inside Expo Go on Android). Different networks? Use
`npx expo start --tunnel`.

To check that the app's own code compiles and every local import resolves without installing Expo:

```sh
cd app && npm run check
```

**Status, honestly:** the question bank, the answer verification and the review logic were run and
tested. The Expo UI has not been run end to end yet — the first `npx expo start` is the real test.
Expect the failure, if any, to be a small one (an import path, a style prop), not a design problem.

## Layout

| path | what it is |
| --- | --- |
| `app/App.js` | shell, router, tab bar |
| `app/src/screens.js` | Today, Sections, section path, Learn, Progress |
| `app/src/practice.js` | the question runner and the mental maths drill |
| `app/src/store.js` | state, AsyncStorage, spaced review, streaks, mastery |
| `app/src/resources.js` | every Learn link with its check date, plus the formula sheets |
| `app/src/bank.js` | **generated** question bank — do not edit by hand |
| `build/` | the Python source of every question, the verifier, the manual generator |
| `docs/` | **the shipped app**: the static web build, served by GitHub Pages |
| `Roughwork_Project_Manual.docx` | the project manual: how it works, why, limitations, 26 interview Q&As |

## The bank is generated and verified

```sh
cd build && python3 build.py     # rewrites app/src/bank.js (and web/bank.js), prints counts
```

Every numerical answer is stored as a computation, not a typed number. The build recomputes it and
**fails** if the value disagrees with the marked option. Data-interpretation answers are computed from
the table data itself. Reasoning puzzles are brute-forced at build time and the build fails unless the
clues pin exactly one arrangement.

Shipped: 180 questions — 108 QA, 32 DILR (4 data sets, 4 puzzles), 40 VARC (6 passages, 16 verbal items)
— in 21 lessons, 10 checkpoints, a 15-question placement test.

## Tests

`docs/` carries the browser build of the same bank with 61 headless checks:

```sh
cd docs && npm install jsdom && node test/run.js
```

Bank integrity, a full lesson including a deliberately wrong answer, persistence across a reload, the
review queue, bank filters, the drill, the placement test and the checkpoint.

## Deploy

GitHub Pages serves `docs/` from `main` at https://mjanthony819.github.io/roughwork/ — no build step.
`app/` holds the Expo version of the same bank; it is kept for later, not the handover.
