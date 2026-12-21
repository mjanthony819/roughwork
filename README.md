# roughwork

A CAT drill app: short lessons across QA, DILR and VARC, a worked explanation after every
answer, spaced review of what you miss, and a timed mental maths drill that generates fresh
problems on every run.

No account, no server, no build step at runtime. Progress lives in `localStorage`.

## What is in the repo

| path | what it is |
| --- | --- |
| `index.html` | the shell: header, one `<main>`, script tags |
| `app.css` | the whole design: paper palette, rules, type scale, dark mode |
| `app.js` | state, storage, spaced review, router, dashboard views |
| `practice.js` | the question runner (lesson, review, bank, checkpoint, placement) |
| `drill.js` | mental maths generator and the timed drill |
| `bank.js` | **generated** question bank (do not edit by hand) |
| `build/` | the source of every question, plus the verifier that writes `bank.js` |
| `test/` | headless checks (`node test/run.js`) and screenshot helpers |
| `fonts/` | Geist and Geist Mono, latin subsets, self-hosted |

## The bank is generated, not hand-edited

Every question lives in `build/*.py` with its answer. Numerical answers carry a `calc`
expression, and `build/build.py` recomputes it and **fails the build** if the value disagrees
with the marked option. DILR puzzles are solved by brute force at build time: a puzzle whose
clues allow more than one arrangement stops the build.

```sh
cd build && python3 build.py     # rewrites ../bank.js, prints counts and answer spread
```

The build also checks: four distinct options per question, an explanation of substance on
every question, valid answer index, existing stimulus for set-based questions, and a balanced
spread of answer positions.

## Tests

```sh
npm install jsdom     # once
node test/run.js      # 61 checks: bank integrity, lesson flow, persistence, drill, placement
```

The runner boots the real `index.html` in jsdom with the real scripts, answers a lesson
(including getting one wrong to exercise the review queue), reloads from the stored
`localStorage` string to prove progress persists, and drives the drill and placement test.

## Design notes

- Palette: warm paper `#F6F3EC`, ink `#17150F`, a single marking-pen red `#A82E26`, muted
  green for correct. Dark mode follows `prefers-color-scheme`.
- No cards, no shadows, no rounded pills, no icons, no emoji. Hierarchy comes from rules,
  whitespace, small-caps mono labels and tabular numerals.
- Type: Geist for UI, Geist Mono for numbers, levels and labels. Self-hosted so the page works
  offline and never waits on a font CDN.
- Keyboard: `A`–`D` / `1`–`4` to answer, `Enter` to continue; digits and `Enter` in the drill.

## Deploy

Static. Push to `main` and let GitHub Pages serve the repository root.
