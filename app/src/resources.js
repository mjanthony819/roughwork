// roughwork — the Learn tab. CAT resources only, every link checked by hand.
// `checked` travels with the data so a later pass knows what to re-verify.
export const CHECKED = '2026-12-22';

export const RESOURCES = [
  {
    group: 'Official',
    note: 'The only sanctioned source. Registration, the information bulletin, answer keys, and the official mock test, which is free but sits behind a login.',
    items: [
      {
        title: 'CAT official website (iimcat.ac.in)',
        url: 'https://iimcat.ac.in/',
        blurb: 'Mock test link is under "Quick Tour" on the home page. Free, requires an account. Checked live on the CAT 2026 cycle.',
      },
    ],
  },
  {
    group: 'Previous year papers',
    note: 'Actual past papers, free, no signup. Work these timed and in section order — that is the closest thing to the real exam.',
    items: [
      {
        title: 'SATHEE (IIT Kanpur): CAT papers 1991-2022',
        url: 'https://sathee.iitk.ac.in/article/cat/cat_question_papers__download_cat_previous_year_paper_pdfs_1991_-_2022/',
        blurb: 'Three decades of papers as PDFs, hosted by IIT Kanpur. Government-backed, no login, no ads.',
      },
      {
        title: 'CUSAT library archive: papers 2011-2025',
        url: 'http://library.cusat.ac.in/cat/',
        blurb: 'Year-by-year PDFs including the recent papers (2025, 2024, 2023, 2022, 2021, 2019). Plain archive page, no signup.',
      },
    ],
  },
  {
    group: 'Mocks',
    note: 'The official mock above is the only free full-length mock I could verify. Everything else I checked was either paywalled, a coaching lead-capture form, or an ad page, so nothing else is listed here. Saying that is more useful than padding the list.',
    items: [],
  },
];

export const FORMULAS = [
  {
    section: 'QA',
    groups: [
      {
        title: 'Percentages and change',
        lines: [
          'Successive changes multiply: +a% then −b% gives (1 + a/100)(1 − b/100).',
          'A rise of 1/n needs a fall of 1/(n+1) to undo it; a fall of 1/n needs a rise of 1/(n−1).',
          'Equal rise and fall of x% always leaves a loss of x²/100 per cent.',
          'Net change of x% on a base: new = old × (1 ± x/100).',
        ],
      },
      {
        title: 'Ratio and proportion',
        lines: [
          'a : b = c : d means ad = bc.',
          'Chain ratios: make the shared term equal, then read off.',
          'Partnership profit ∝ capital × time.',
          'Alligation: ratio of cheap to dear = (dear − mean) : (mean − cheap).',
        ],
      },
      {
        title: 'Profit, loss, discount',
        lines: [
          'Profit% = (SP − CP)/CP × 100 — always on cost price.',
          'Two successive discounts d1, d2 = one discount of d1 + d2 − d1d2/100.',
          'Marked price with discount d: SP = MP(1 − d).',
          'Selling at cost with a false weight w for 1 kg: gain% = (1000 − w)/w × 100.',
        ],
      },
      {
        title: 'Speed, distance, time',
        lines: [
          'Speed = distance/time. Convert km/h to m/s by × 5/18.',
          'Trains crossing: total length / relative speed.',
          'Equal distances at a and b: average speed = 2ab/(a + b).',
          'Upstream/downstream: boat = (d + u)/2, stream = (d − u)/2.',
        ],
      },
      {
        title: 'Work and pipes',
        lines: [
          'Rates add: 1/A + 1/B = 1/together.',
          'Man-days = men × days; hold the work constant and invert.',
          'A fills in a, B empties in b: net rate 1/a − 1/b.',
        ],
      },
      {
        title: 'Counting and probability',
        lines: [
          'nPr = n!/(n−r)!; nCr = n!/(r!(n−r)!).',
          'Arrangements with repeats: n!/(p! q! …).',
          'P(A or B) = P(A) + P(B) − P(A and B).',
          'Two dice: 36 outcomes; sums cluster at 7 (six ways).',
        ],
      },
      {
        title: 'Geometry and mensuration',
        lines: [
          'Triangle area = ½ × base × height; Heron: √(s(s−a)(s−b)(s−c)).',
          'Equilateral: area (√3/4)a², height (√3/2)a.',
          'Circle: area πr², circumference 2πr; chord = 2√(r² − d²).',
          'Angle at centre = 2 × angle at circumference.',
          'Cylinder πr²h; cone (1/3)πr²h, slant √(r² + h²); sphere (4/3)πr³, surface 4πr².',
        ],
      },
    ],
  },
  {
    section: 'DILR',
    groups: [
      {
        title: 'Working a set',
        lines: [
          'Read all five questions before calculating anything; two are often answerable from a single derived number.',
          'Build the table you wish you had been given: one row per entity, one column per attribute.',
          'Percentage change = (new − old)/old × 100; the base is the earlier figure, always.',
          'Ratios cancel: convert everything to one unit before comparing.',
          'If a set needs more than three minutes of setup, it is a skip. Three sets, five questions each — you need two of them clean.',
        ],
      },
      {
        title: 'Puzzles',
        lines: [
          'Write the fixed facts first, then the negatives; "not X" eliminates faster than "is Y" confirms.',
          'Two cases, not five: when a clue allows two arrangements, branch and let the next clue kill one.',
          'Count what is left, not what is placed — the last entity usually has one home.',
        ],
      },
    ],
  },
  {
    section: 'VARC',
    groups: [
      {
        title: 'Reading comprehension',
        lines: [
          'Read the passage once for the argument, not the facts: what is the author claiming, and against what?',
          'The right answer is supported by the text; the wrong answer is usually true in the world but not in the passage.',
          'Extreme words (always, never, only) are a warning on both sides: in the passage they matter, in an option they usually disqualify it.',
          'Main-idea questions: the answer covers the whole passage, not the most interesting paragraph.',
          'Inference questions: the answer must follow from the text alone, without a further assumption.',
        ],
      },
      {
        title: 'Verbal ability',
        lines: [
          'Para summary: the summary carries the argument\'s direction, not its examples.',
          'Odd sentence: the intruder changes the subject or the level of abstraction, not the topic.',
          'Para jumble: find the opener (no back-references), then hunt pronouns and connectors — "this", "that", "so", "however".',
          'Para completion: the blank follows from the last stated idea, so match its logic before its tone.',
        ],
      },
    ],
  },
];
