# -*- coding: utf-8 -*-
"""Build the project manual (.docx) for roughwork."""
import json
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

_raw = open('app/src/bank.js', encoding='utf-8').read().split('const BANK = ', 1)[1]
BANK = json.loads(_raw.split(';\nexport default')[0])
QS = BANK['questions']
counts = {}
for q in QS.values():
    counts[q['sec']] = counts.get(q['sec'], 0) + 1
topic_counts = {}
for q in QS.values():
    topic_counts[q['topic']] = topic_counts.get(q['topic'], 0) + 1

doc = Document()
st = doc.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(10.5)
for s in ('Heading 1', 'Heading 2', 'Heading 3'):
    doc.styles[s].font.color.rgb = RGBColor(0x17, 0x15, 0x0F)
    doc.styles[s].font.name = 'Calibri'


def h(text, level=1):
    doc.add_heading(text, level=level)


def p(text, bold=False, italic=False):
    par = doc.add_paragraph()
    run = par.add_run(text)
    run.bold = bold
    run.italic = italic
    return par


def bullets(items):
    for it in items:
        doc.add_paragraph(it, style='List Bullet')


def numbered(items):
    # explicit numbers: python-docx keeps one shared sequence across the document
    for i, it in enumerate(items, 1):
        par = doc.add_paragraph()
        par.paragraph_format.left_indent = Inches(0.32)
        par.paragraph_format.first_line_indent = Inches(-0.32)
        par.paragraph_format.space_after = Pt(4)
        par.add_run('%d.  ' % i + it)


def qa(q, a):
    par = doc.add_paragraph()
    par.add_run('Q. ' + q).bold = True
    par2 = doc.add_paragraph()
    par2.add_run('A. ' + a)
    par2.paragraph_format.space_after = Pt(8)


# ---------------------------------------------------------------- title
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.LEFT
r = t.add_run('roughwork')
r.font.size = Pt(40)
r.bold = True
p('A CAT drill app — project manual', bold=True)
p('Moolayil Joseph Anthony · built 22 December 2026')
p('Static web app on GitHub Pages · localStorage · no backend, no account, no paid API', italic=True)
doc.add_paragraph()
p('This is the document I would want open in an interview about this project: what it does, how each '
  'part works, why it is built this way, where it falls short, and the questions someone will actually ask.')

# ---------------------------------------------------------------- 1
h('1. What it is', 1)
p('roughwork is a daily-drill app for CAT. You pick a section, work through a short lesson of eight or nine '
  'questions that ramp in difficulty, get a worked explanation after every answer, and the questions you miss '
  'come back until you get them right — then again on a spaced schedule so they stay learnt. There is a placement '
  'test so you do not start at the beginning of everything, checkpoints that let you skip a topic you already own, '
  'a streak and a daily XP goal, and a timed mental maths drill that generates fresh problems on every run.')
p('The whole app is one screen deep: a tab bar with today, sections, drill, learn and progress. There is no login, '
  'no server and no analytics. Progress lives in the browser\'s localStorage and dies with the browser data.')
p('Input → workflow → output, in one line each:', bold=True)
bullets([
    'Input: a section and a lesson, or the drill. Nothing else — no account, no syllabus to configure.',
    'Workflow: answer, read the explanation, miss and repeat, get the right answer and see it again in 1, 3, 7, 14 and 30 days.',
    'Output: a streak, XP against a daily goal, accuracy per topic, a review queue that reflects what you actually got wrong, and a drill score you can compare against the 80-in-8 target.',
])
p('Why it is different from the app it was modelled on (quant blitz): that one is built for quant-interview '
  'candidates — probability, market making, C++, Python. This is the same drill mechanic pointed at a different '
  'exam: the CAT pattern of QA, DILR and VARC, with Indian exam habits in mind (no calculator, 40 minutes a '
  'section, sectional time limits), a Learn tab holding the official mock, two archives of previous-year papers '
  'and a formula sheet per section, and a GMAT Focus track a toggle away for anyone sitting that instead.')

# ---------------------------------------------------------------- 2
h('2. Running it', 1)
p('Open https://mjanthony819.github.io/roughwork/ on any device. There is nothing to install and nothing to build: '
  'the whole app is four files and a question bank served by GitHub Pages.')
p('Progress is kept in the browser\'s localStorage under one key, roughwork.v1. That means it survives a reload and a '
  'restart, and it does not follow you to another browser or another phone — there is no account and no server, which '
  'was the point.')
p('To work on it locally, serve the docs/ folder as static files: python3 -m http.server from inside docs/, then open '
  'localhost:8000. Opening index.html straight off the disk mostly works but localStorage behaves differently on file://, '
  'so use the server.')

# ---------------------------------------------------------------- 3
h('3. Screen by screen', 1)
h('Today', 2)
p('The landing tab. A dated kicker, the line the app is built around, then four numbers: day streak, XP today '
  'against the daily goal, lessons done out of twenty-one, and how many questions are due for review. Under that, '
  '"where you left off" picks the first unfinished lesson in bank order and offers it as the primary button. Then '
  'the next three moves (next lesson, review queue, the 8-minute drill), then mastery by topic as a list of thin bars.')
h('Sections and the path', 2)
p('Three sections, each opening into its topics. Every lesson is a row: number, title, one-line description, '
  'question count, and either the best score or a DONE marker. At the end of each topic sits a checkpoint — six '
  'questions spread across the difficulty range, eight minutes, 70% to pass. Passing a checkpoint marks every '
  'lesson in that topic done, which is the skip-ahead mechanism.')
h('The lesson runner', 2)
p('One question at a time. A progress bar, the section and topic, the difficulty level, an optional shared stimulus '
  '(a table, a caselet or a reading passage), the question, four options. Answer, and the option turns green or red, '
  'the explanation appears, and a second line explains why the tempting wrong answer is wrong. Next. At the end: '
  'first-attempt accuracy, the list of what you missed, and a button to redo just those.')
h('Review', 2)
p('Everything whose next review date has passed, oldest due first, in the same runner. If nothing is due, the tab '
  'says so and explains how the queue fills.')
h('Drill', 2)
p('Three lengths: 2 minutes, 5 minutes or 50 problems, 8 minutes or 80 problems (test conditions). Pick a length, '
  'start, and the app throws generated problems at you: addition, subtraction, multiplication, division, percentages '
  'and squares. Type the answer on the number pad and submit. Correct answers score; a wrong answer shows the right '
  'value for half a second and moves on. At the end: score, accuracy, time used, and your best against the target.')
h('Learn', 2)
p('The resources tab, CAT-specific only: the official CAT site (where the free official mock lives, behind a login), '
  'two archives of previous-year papers — SATHEE at IIT Kanpur for 1991-2022 and the CUSAT library archive for '
  '2011-2025 — then a formula sheet for each section. Every link carries the date it was last checked. No paid '
  'mock, no coaching lead-capture form, no ad farm: if the only free version needed a signup, it was left out.')
h('The exam toggle', 2)
p('Today and Sections both carry a two-button toggle: CAT (the default) and GMAT Focus. Switching relabels the three '
  'sections — Quantitative Reasoning, Data Insights, Verbal Reasoning — rewrites their descriptions for GMAT pace, and '
  'states plainly that the bank is shared with the CAT path and that GMAT-only item types (data sufficiency, critical '
  'reasoning, two-part analysis) are not in it yet. The choice is stored with the rest of the state, so it survives a reload.')
h('Progress', 2)
p('Fourteen days of XP as a bar strip, lifetime totals, per-section lesson counts and accuracy, drill bests, and a '
  'reset button behind a confirmation.')

# ---------------------------------------------------------------- 4
h('4. The question bank', 1)
p('The bank is not typed into the app. It is generated from Python source files in build/, which are the single '
  'source of truth for every question, option, answer and explanation.')
p('Counts as shipped:', bold=True)
bullets([
    'Quantitative Aptitude: %d questions in 12 lessons across 6 topics.' % counts['qa'],
    'DILR: %d questions in 4 lessons across 2 topics — 4 data sets and 4 reasoning puzzles.' % counts['dilr'],
    'VARC: %d questions in 5 lessons — 6 reading passages with 4 questions each, plus 16 verbal-ability items.' % counts['varc'],
    'Total: %d questions, %d lessons, 10 checkpoints, a 15-question placement test.' % (len(QS), len(BANK['lessons'])),
])
p('Each lesson is 8 or 9 questions ordered by difficulty, so a lesson ramps rather than jumps. Topic counts:', bold=True)
for tid, n in sorted(topic_counts.items(), key=lambda kv: -kv[1]):
    p('%s: %d' % (tid, n), italic=True)

# ---------------------------------------------------------------- 5
h('5. How the answers are verified', 1)
p('This is the part I would defend hardest in an interview, because a prep app with a wrong answer is worse than '
  'no app at all.')
numbered([
    'Every numerical question carries its answer as a computation, not as a typed number: calc=lambda: 2400 * 0.85 * 0.80.',
    'The build script recomputes that expression and parses the value out of the option marked correct. If they disagree, the build stops and prints the question. Nothing ships with an unverified number.',
    'The tolerance is derived from the precision of the option text: an option written to one decimal is allowed half of that last digit, an integer option is allowed essentially nothing.',
    'Data-interpretation answers are computed from the table data itself, so the table and the answer cannot drift apart. The stimulus HTML is generated from the same numbers.',
    'Reasoning puzzles are solved by brute force at build time: every permutation is checked against every clue, and the build fails unless exactly one arrangement satisfies them all. The questions are then read off that unique arrangement.',
    'A second pass checks the things a human misses: four distinct options, an answer index in range, an explanation of real length, a stimulus present wherever a question references one, and a balanced spread of which letter is correct.',
])
p('What this does not cover: reading-comprehension and verbal-ability answers are judgments, not computations. Those '
  'were written with an explanation for why each wrong option is wrong, and reviewed by reading, but they cannot be '
  'machine-verified. Saying so is more useful than pretending otherwise.')

# ---------------------------------------------------------------- 6
h('6. Spaced review', 1)
p('Six boxes. A question you get right on the first attempt moves up a box; its next review is 1, 3, 7, 14 or 30 '
  'days out depending on the box. A question you get right on a second attempt comes back in half a day. A question '
  'you get wrong drops to box zero, is due immediately, and is appended to the current lesson queue so you face it '
  'again before you leave.')
p('Why boxes rather than a full SM-2 implementation: with a bank this size and a phone-only store, the marginal '
  'benefit of per-item ease factors is small, and the box model is explainable in one sentence — which matters when '
  'the user is a student deciding whether to trust the app.')
p('The review queue is ordered by due time, so the most overdue question comes first. Because misses are due '
  'immediately, the queue naturally starts with what you just got wrong.')

# ---------------------------------------------------------------- 7
h('7. XP, streaks and mastery', 1)
bullets([
    '10 XP for a first-attempt correct answer, 4 XP for a correct answer on a retry, 30 XP for finishing a lesson for the first time, 50 XP for passing a checkpoint.',
    'The drill awards a quarter of your score in XP, rounded.',
    'The daily goal is 120 XP by default and can be changed on the progress tab. Today\'s XP against the goal is the progress bar on the home tab.',
    'The streak advances on the first activity of a day if the last activity was yesterday; otherwise it resets to one. It never counts a day you did not open the app.',
    'Mastery per topic is simply correct answers over answers given, which is honest but coarse: it does not weight by difficulty. That is a deliberate trade — it is the number a student can reproduce on paper.',
])

# ---------------------------------------------------------------- 8
h('8. The drill generator', 1)
p('Six operations, each with its own range so that the mental arithmetic stays in the useful band: two-digit '
  'addition up to three-digit; subtraction that never goes negative; one-by-two and two-by-two multiplication; '
  'division constructed backwards from an exact quotient so it never leaves a remainder; percentages that always '
  'resolve to a whole number; squares from 12 to 49.')
p('The generator avoids repeating the previous problem, which matters because the same prompt twice in a row '
  'reads as a bug even when it is chance. Scoring is Zetamac-style: only correct answers count, a wrong answer '
  'moves on, and the score is what you got right in the time.')

# ---------------------------------------------------------------- 9
h('9. Design decisions, and why', 1)
numbered([
    'Paper and ink, not a dashboard. The palette is warm paper (#F6F3EC), near-black ink, one marking-pen red for the accent and a muted green for correct. A study app should look like the thing it replaces.',
    'Rules instead of cards. No rounded cards, no shadows, no pill buttons, no icon tiles, no emoji. Hierarchy comes from hairlines, whitespace, small-caps mono labels and tabular numerals. This is also why the app has no icon set: labels do the work.',
    'Self-hosted Geist, not a font CDN. The two families are 213 KB of woff2 in the repo, so the page never waits on a third party and renders identically offline.',
    'A hash router, no framework. Six destinations and one level of depth do not justify a client-side router; a switch on location.hash is about forty lines and every screen is a link you can send someone.',
    'The bank ships inside the app. It is 117 KB of JSON, it never changes between requests, and it works offline on a train. Fetching it would add a backend and a failure mode for no benefit.',
    'localStorage, not a database. State is a few kilobytes of JSON: XP, streaks, per-topic counters, and one review record per question seen. Rewriting it wholesale is cheap and the format stays debuggable in devtools.',
    'Checkpoints rather than a skip button. Skipping has to be earned by evidence, or the path means nothing.',
    'Every link in Learn carries its check date. Prep resources rot; a dead link in a study app is a broken promise. The date is stored with the data so a future pass knows what to re-verify.',
])

# ---------------------------------------------------------------- 10
h('10. Limitations', 1)
bullets([
    'No full-length sectional mock with per-section timing. That is a different product and a bad one to fake; the app drills, it does not simulate the exam.',
    'No DILR chart images. Charts are rendered as tables so they stay readable on a phone and verifiable in the build; a real DILR set often needs a bar chart, which is the next thing to add.',
    'Mastery is not difficulty-weighted, so a topic can look strong from easy questions alone.',
    'The bank is 180 questions. That is a few weeks of daily drilling, not a season; the drill is unlimited but the lessons are finite.',
    'No synchronisation between devices, by design. Clearing browser data loses progress.',
    'Explanations are written for the method, not for the shortcut. A student who already knows the topic may find them slow.',
])

# ---------------------------------------------------------------- 11
h('11. Interview questions', 1)
QA_PAIRS = [
    ('What is roughwork, in one sentence?',
     'A CAT drill app: short lessons with a worked explanation after every answer, spaced review of what you miss, and a generated mental maths drill — on the phone, with no account.'),
    ('Why build this instead of using an existing prep app?',
     'The mechanic that works in quant blitz — a four-minute lesson, an explanation every time, misses coming back — is not what Indian CAT apps do; they sell mock series. I wanted the drill layer, without the account and the course around it.'),
    ('Why a static site rather than an app?',
     'It opens from a link on any phone, installs nothing, and has no build step to break. A URL beats an install for a student who wants to drill between lectures, and it means there is no app-store review, no version to update and no crash on an old phone.'),
    ('Why is there no backend?',
     'Nothing in the product needs one. The bank ships with the page and progress is per-browser. A backend would add login, cost and a failure mode for a feature nobody asked for.'),
    ('How do you know the answers are right?',
     'Numerical answers are stored as computations, not numbers, and the build recomputes them and fails if the marked option disagrees. DI answers are computed from the table data itself. Reasoning puzzles are brute-forced at build time and the build fails unless the clues have exactly one solution.'),
    ('What is not machine-verified?',
     'Reading comprehension and verbal ability. Those are judgments; they carry written explanations for why each wrong option is wrong, but they are not checkable by computation.'),
    ('Explain the spaced repetition model.',
     'Six boxes with intervals of 1, 3, 7, 14 and 30 days. First-attempt correct moves up a box; a correct retry comes back in half a day; a miss drops to box zero and is re-queued inside the current lesson.'),
    ('Why not a full SM-2 or FSRS implementation?',
     'With 180 items and a phone-only store, per-item ease factors add little and are hard to explain. The box model gets most of the retention benefit and fits in one sentence.'),
    ('How is the streak computed?',
     'On the first activity of a day: if the last activity was yesterday the streak increments, otherwise it resets to one. Missing a day never counts as a day.'),
    ('How does the placement test work?',
     'Fifteen questions, five per section, spread across the difficulty range. Per-section accuracy maps to a starting lesson: below 60% start at the beginning, 60-80% at the second lesson, above 80% at the fourth.'),
    ('What does a checkpoint do?',
     'Six questions across the topic, eight minutes, 70% to pass. Passing marks every lesson in the topic done, which is the only way to skip ahead.'),
    ('How is the mental maths drill generated?',
     'Six operation types with hand-tuned ranges, division built backwards from an exact quotient, percentages restricted to values that resolve to whole numbers. The previous problem is never repeated back to back.'),
    ('Why Zetamac-style scoring?',
     'Because the skill being trained is speed under accuracy pressure. Counting only correct answers punishes guessing, which is exactly what a timed exam rewards wrongly.'),
    ('What is in the bank, exactly?',
     '180 questions: 108 QA across 12 lessons, 32 DILR across 4 lessons (4 data sets, 4 puzzles), 40 VARC across 5 lessons (6 passages plus 16 verbal items), 21 lessons, 10 checkpoints.'),
    ('How long does a lesson take?',
     'Eight or nine questions at roughly 25-30 seconds each with reading, so about four minutes. That is the design constraint the whole app is built around.'),
    ('Walk me through the data model.',
     'One state object in localStorage: xp, goal, streak, a per-day record, per-lesson results, per-topic correct and total counters, an SRS record per question seen, the miss set, drill bests, and the placement result. The question bank is a separate read-only module.'),
    ('Why store the bank as a generated JS module?',
     'It is a build artefact: generated from the Python sources, verified, and shipped as a plain module so the app has no parsing step and no network dependency. Editing it by hand is the thing the README tells you not to do.'),
    ('What happens if the user clears browser data?',
     'Progress is gone. That is the cost of no account; the alternative is a login and a server, which the brief ruled out. The state is one JSON key, so an export button would be a two-line addition.'),
    ('How would you add cross-device sync?',
     'Add an auth provider and a small KV store keyed by user, then make the state merge on open: last-write-wins per field, with SRS records merged by taking the later due date. The state shape was designed to be merged field by field for exactly this.'),
    ('What would you do with the DILR charts?',
     'Render real charts — a small SVG bar and line component rather than images — and generate the question text from the same series that draws the chart, so the picture and the answer cannot disagree.'),
    ('How is the UI built without a component library?',
     'About two hundred lines of shared primitives: Screen, Label, Rule, Meter, Btn, Stat, plus a palette and a type scale. Everything else is composition. It keeps the visual language consistent and the bundle small.'),
    ('Why no icons or emoji anywhere?',
     'They read as template output and they compete with the numbers, which are the actual content. Labels in small caps do the same job with less noise.'),
    ('What was the hardest part?',
     'The reasoning puzzles. A hand-written puzzle can look fine and still have two solutions, which silently makes a question wrong. Brute-forcing every permutation against every clue at build time was the fix, and it caught two puzzles that were not unique.'),
    ('What would you do next?',
     'A full-length sectional mock with per-section timing, chart-based DILR sets, and a proper review dashboard showing which topics the misses cluster in. After that, more questions per topic.'),
    ('How did you test it?',
     'Two layers. A headless suite boots the real index.html with the real scripts in jsdom and runs 72 checks: bank integrity, a full lesson including a deliberately wrong answer, persistence across a reload, the review queue, filters, the drill, the placement test, the exam toggle. Then the deployed page was driven by hand — lesson, wrong answer, finish, reload, progress still there — with screenshots at desktop and at 390 px.'),
    ('Why is GMAT a toggle and not a second app?',
     'Because the two exams share most of the arithmetic, data interpretation and reading skill, and he has not said which one he is sitting. A toggle costs nothing and states its own limits; a second bank would have doubled the work for a decision he has not made.'),
    ('What would break first at scale?',
     'The single JSON state write on every answer. It is fine at a few kilobytes; at a few thousand review records it should become an append-only log with periodic compaction.'),
]
for a, b in QA_PAIRS:
    qa(a, b)

# ---------------------------------------------------------------- 12
h('12. Glossary', 1)
terms = [
    ('CAT', 'Common Admission Test — the entrance exam for the Indian Institutes of Management. Three sections of 40 minutes: QA, DILR, VARC.'),
    ('QA', 'Quantitative Aptitude: arithmetic, algebra, geometry, number system, counting and probability.'),
    ('DILR', 'Data Interpretation and Logical Reasoning: sets of tables, charts and puzzles, five questions per set.'),
    ('VARC', 'Verbal Ability and Reading Comprehension: passages with inference questions, plus summary, odd-sentence and para-jumble items.'),
    ('SRS', 'Spaced repetition system — here, six boxes with intervals of 1, 3, 7, 14 and 30 days.'),
    ('XP', 'Experience points, awarded per correct answer, lesson and checkpoint, measured against a daily goal.'),
    ('Checkpoint', 'A six-question timed quiz at the end of a topic; 70% marks the topic done and lets you skip it.'),
    ('Placement test', 'Fifteen mixed questions that set the starting lesson for each section.'),
    ('localStorage', 'The browser\'s key-value store; here it holds one JSON object under the key roughwork.v1.'),
    ('GitHub Pages', 'Static hosting from a repository; here it serves the docs/ folder on every push to main.'),
]
for term, definition in terms:
    par = doc.add_paragraph()
    par.add_run(term + ': ').bold = True
    par.add_run(definition)

doc.add_page_break()
p('Built for M J Anthony. Questions are original to this app; no question text is taken from a coaching '
  'institute, a prep site or another app.', italic=True)

out = 'Roughwork_Project_Manual.docx'
doc.save(out)
print('saved', out)
