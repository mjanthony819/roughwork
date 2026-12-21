# -*- coding: utf-8 -*-
"""QA · Rates (TSD, work) and Algebra."""
from qbank import q, lesson

L = "rates"

# ---------------------------------------------------------------- lesson 5
lesson("qa-5")
q(L, 1, "A car covers 240 km in 4 hours. What is its average speed?",
  "60 km/h", ["50 km/h", "70 km/h", "80 km/h"],
  "Speed is distance over time: 240/4 = 60 km/h. Nothing more complicated than the definition is needed here.",
  calc=lambda: 240 / 4)

q(L, 1, "A train runs at 72 km/h. How far does it travel in 25 minutes?",
  "30 km", ["24 km", "32 km", "36 km"],
  "25 minutes is 25/60 of an hour, so distance = 72 × 25/60 = 30 km. Converting the time to hours first keeps the units straight.",
  "24 km comes from treating 25 minutes as a third of an hour.",
  calc=lambda: 72 * 25 / 60)

q(L, 2, "A man walking at 5 km/h reaches his office 10 minutes late. At 6 km/h he arrives 5 minutes early. How far is the office?",
  "7.5 km", ["5 km", "6 km", "9 km"],
  "The two arrival times differ by 15 minutes = 1/4 hour. With distance d, d/5 − d/6 = 1/4, so d/30 = 1/4 and d = 7.5 km.",
  "6 km uses only the 10-minute lateness and ignores the 5 minutes of slack on the fast trip.",
  calc=lambda: 0.25 / (1 / 5 - 1 / 6))

q(L, 2, "A boat covers 30 km downstream in 2 hours and returns the same distance in 3 hours. What is the speed of the stream?",
  "2.5 km/h", ["2 km/h", "3 km/h", "5 km/h"],
  "Downstream speed is 15 km/h and upstream is 10 km/h. Stream speed is half the difference: (15 − 10)/2 = 2.5 km/h; the boat in still water would be 12.5 km/h.",
  "5 km/h is the whole difference, which is twice the stream's contribution.",
  calc=lambda: (15 - 10) / 2)

q(L, 3, "Two trains, 120 m and 180 m long, run towards each other at 54 km/h and 36 km/h. How long do they take to cross each other completely?",
  "12 seconds", ["10 seconds", "14 seconds", "15 seconds"],
  "Opposite directions add the speeds: 54 + 36 = 90 km/h = 25 m/s. They must clear the sum of their lengths, 300 m, so the time is 300/25 = 12 seconds.",
  "10 seconds uses only one train's length; both trains have to clear each other.",
  calc=lambda: 300 / 25)

q(L, 3, "A train 200 m long crosses a 300 m platform in 25 seconds. What is its speed?",
  "72 km/h", ["60 km/h", "75 km/h", "80 km/h"],
  "The front of the train must travel its own length plus the platform: 500 m in 25 s = 20 m/s. Multiply by 3.6 to get 72 km/h.",
  "60 km/h uses only the platform length and forgets the train itself.",
  calc=lambda: (200 + 300) / 25 * 3.6)

q(L, 4, "A man covers the first half of a journey at 30 km/h and the second half at 20 km/h. What is his average speed for the whole journey?",
  "24 km/h", ["25 km/h", "26 km/h", "27 km/h"],
  "Equal distances, so use the harmonic mean: 2 × 30 × 20/(30 + 20) = 1,200/50 = 24 km/h. The slower half takes longer, which is why the answer sits below the simple average of 25.",
  "25 km/h is the arithmetic mean, correct only for equal times, not equal distances.",
  calc=lambda: 2 * 30 * 20 / 50)

q(L, 4, "Two cars start at the same moment from towns 300 km apart and drive towards each other at 40 km/h and 60 km/h. After how long do they meet?",
  "3 hours", ["2.5 hours", "3.5 hours", "4 hours"],
  "They close the gap at 40 + 60 = 100 km/h, so 300 km takes 3 hours. Each has covered 120 km and 180 km respectively at that point.",
  calc=lambda: 300 / 100)

q(L, 5, "A thief runs at 8 km/h. A policeman chases from the same point at 10 km/h, starting 5 minutes later. How long does the policeman take to catch him?",
  "20 minutes", ["15 minutes", "25 minutes", "30 minutes"],
  "In 5 minutes the thief gains 8 × 5/60 = 2/3 km. The policeman closes at 10 − 8 = 2 km/h, so the catch takes (2/3)/2 = 1/3 hour = 20 minutes.",
  "15 minutes forgets that the thief keeps moving while the gap closes.",
  calc=lambda: (8 * 5 / 60) / (10 - 8) * 60)

# ---------------------------------------------------------------- lesson 6
lesson("qa-6")
L = "rates"
q(L, 1, "A can finish a job in 12 days and B in 18 days. Working together, how long do they take?",
  "7.2 days", ["6 days", "7.5 days", "8 days"],
  "Work in rates: A does 1/12 and B does 1/18 per day. Together that is 3/36 + 2/36 = 5/36 per day, so the job takes 36/5 = 7.2 days.",
  "7.5 days averages 12 and 18, which is not how rates combine.",
  calc=lambda: 1 / (1 / 12 + 1 / 18))

q(L, 1, "A can complete a task in 10 days. What fraction of it does he finish in 4 days?",
  "40%", ["30%", "45%", "50%"],
  "Four days of a ten-day job is 4/10 = 40%. Work adds linearly when the rate is constant.",
  calc=lambda: 4 / 10 * 100)

q(L, 2, "A and B together finish a job in 6 days. A alone takes 10 days. How long would B alone take?",
  "15 days", ["12 days", "14 days", "16 days"],
  "Combined rate 1/6, A's rate 1/10, so B's rate is 1/6 − 1/10 = 5/30 − 3/30 = 2/30 = 1/15: fifteen days.",
  "14 days subtracts the days rather than the rates.",
  calc=lambda: 1 / (1 / 6 - 1 / 10))

q(L, 2, "Twelve men finish a piece of work in 15 days. How many days would eighteen men take?",
  "10 days", ["8 days", "9 days", "12 days"],
  "The work is 12 × 15 = 180 man-days. At 18 men that is 180/18 = 10 days. Men and days are inversely proportional at fixed work.",
  "12 days assumes the extra men help less than they do.",
  calc=lambda: 12 * 15 / 18)

q(L, 3, "A is twice as efficient as B. Together they finish a job in 8 days. How long would B take alone?",
  "24 days", ["12 days", "16 days", "20 days"],
  "Let B do b units a day, so A does 2b. Together 3b = 1/8 of the job per day, so b = 1/24 and B alone needs 24 days; A alone would need 12.",
  "12 days is A's time, not B's.",
  calc=lambda: 8 * 3)

q(L, 3, "One pipe fills a tank in 6 hours and another empties it in 9 hours. With both open, how long does the tank take to fill?",
  "18 hours", ["12 hours", "15 hours", "20 hours"],
  "Net rate is 1/6 − 1/9 = 3/18 − 2/18 = 1/18 of the tank per hour, so 18 hours. The emptying pipe removes a third of what the filling pipe adds.",
  "12 hours adds the rates instead of subtracting the outflow.",
  calc=lambda: 1 / (1 / 6 - 1 / 9))

q(L, 4, "A and B can do a job in 12 days, B and C in 15 days, and A and C in 20 days. How long would A take alone?",
  "30 days", ["20 days", "24 days", "36 days"],
  "Add all three pair rates: 1/12 + 1/15 + 1/20 = 5/60 + 4/60 + 3/60 = 12/60 = 1/5. That counts each man twice, so A + B + C = 1/10. Then A = 1/10 − 1/15 = 1/30: thirty days.",
  "20 days is the A + C pair, not A alone.",
  calc=lambda: 1 / (0.5 * (1 / 12 + 1 / 15 + 1 / 20) - 1 / 15))

q(L, 4, "Twenty-four workers, working 8 hours a day, finish a job in 15 days. How many days will 18 workers take at 10 hours a day?",
  "16 days", ["14 days", "15 days", "18 days"],
  "Total effort is 24 × 8 × 15 = 2,880 man-hours. The new crew supplies 18 × 10 = 180 man-hours a day, so 2,880/180 = 16 days.",
  "15 days keeps the original day count, which ignores both changes in the crew.",
  calc=lambda: 24 * 8 * 15 / (18 * 10))

q(L, 5, "A can do a job in 12 days and B in 18. They work together for 4 days, then A leaves. In how many more days does B finish the job?",
  "8 days", ["6 days", "9 days", "10 days"],
  "In 4 days they complete 4 × (1/12 + 1/18) = 4 × 5/36 = 5/9 of the work. B has 4/9 left at 1/18 a day: 4/9 × 18 = 8 days.",
  "9 days assumes half the work remains, but a little more than half does.",
  calc=lambda: (1 - 4 * (1 / 12 + 1 / 18)) * 18)

# ---------------------------------------------------------------- lesson 7
lesson("qa-7")
L = "algebra"
q(L, 1, "If 3x + 7 = 22, what is x?",
  "5", ["3", "4", "6"],
  "Subtract 7 from both sides: 3x = 15, so x = 5. Substitute back to check: 3(5) + 7 = 22.",
  calc=lambda: (22 - 7) / 3)

q(L, 1, "What are the roots of x² − 7x + 12 = 0?",
  "3 and 4", ["2 and 6", "−3 and −4", "1 and 12"],
  "You need two numbers that multiply to +12 and add to +7: 3 and 4. So (x − 3)(x − 4) = 0 and x = 3 or 4.",
  "2 and 6 multiply to 12 but add to 8, so they fail the sum condition.")

q(L, 2, "What is the sum of the roots of 2x² − 8x + 6 = 0?",
  "4", ["−4", "3", "8"],
  "For ax² + bx + c, the sum of roots is −b/a = 8/2 = 4. The roots themselves are 1 and 3, and they do add to 4.",
  "8 forgets to divide by a.",
  calc=lambda: 8 / 2)

q(L, 2, "If x + 1/x = 3, what is x² + 1/x²?",
  "7", ["6", "9", "11"],
  "Square the given equation: (x + 1/x)² = x² + 2 + 1/x² = 9, so x² + 1/x² = 7. The cross term is always exactly 2.",
  "9 is the square of 3; it still contains the +2 from the cross term.",
  calc=lambda: 9 - 2)

q(L, 3, "For what value of k does 2x² + kx + 8 = 0 have equal roots?",
  "±8", ["±4", "±16", "8 only"],
  "Equal roots need a zero discriminant: k² − 4(2)(8) = 0, so k² = 64 and k = ±8. Both signs work because the middle term is squared in the discriminant.",
  "±4 forgets the factor of 2 in front of x².")

q(L, 3, "If x² − 5x + 6 < 0, then x lies in which interval?",
  "2 < x < 3", ["x > 3", "x < 2", "2 ≤ x ≤ 3"],
  "Factor: (x − 2)(x − 3) < 0. A product of two factors is negative only between the roots, so 2 < x < 3. The inequality is strict, so the endpoints are excluded.",
  "The closed interval includes 2 and 3, where the expression equals zero, not less than zero.")

q(L, 4, "How many integers satisfy |2x − 5| ≤ 7?",
  "8", ["6", "7", "9"],
  "The inequality means −7 ≤ 2x − 5 ≤ 7, so −2 ≤ 2x ≤ 12 and −1 ≤ x ≤ 6. The integers are −1 through 6, which is 8 of them.",
  "7 counts only 0 to 6 and forgets the negative end.",
  calc=lambda: 6 - (-1) + 1)

q(L, 4, "If f(x) = 2x + 3 and g(x) = x², what is f(g(2))?",
  "11", ["7", "14", "9"],
  "Work inside out: g(2) = 4, then f(4) = 2(4) + 3 = 11. Composition order matters; g(f(2)) would give 49.",
  "7 is f(2) = 7, the wrong order of composition.",
  calc=lambda: 2 * (2 ** 2) + 3)

q(L, 5, "If a + b = 10 and ab = 21, what is a³ + b³?",
  "370", ["343", "630", "1000"],
  "Use a³ + b³ = (a + b)³ − 3ab(a + b) = 1,000 − 3(21)(10) = 1,000 − 630 = 370. With a, b = 3, 7 this checks: 27 + 343 = 370.",
  "630 is the subtracted term alone; 1,000 is (a + b)³ before the correction.",
  calc=lambda: 10 ** 3 - 3 * 21 * 10)

# ---------------------------------------------------------------- lesson 8
lesson("qa-8")
L = "algebra"
q(L, 1, "What is the 7th term of the arithmetic progression 3, 7, 11, …?",
  "27", ["23", "25", "31"],
  "First term 3, common difference 4. The nth term is a + (n − 1)d = 3 + 6(4) = 27.",
  calc=lambda: 3 + 6 * 4)

q(L, 1, "What is the sum of the first 20 natural numbers?",
  "210", ["190", "200", "220"],
  "n(n + 1)/2 with n = 20 gives 20 × 21/2 = 210. Pairing 1 with 20, 2 with 19 and so on gives ten pairs of 21.",
  calc=lambda: 20 * 21 / 2)

q(L, 2, "What is the sum of the first 10 terms of an AP with first term 5 and common difference 3?",
  "185", ["175", "180", "190"],
  "S = n/2 [2a + (n − 1)d] = 5 × [10 + 27] = 185. The terms run 5, 8, …, 32 and average 18.5.",
  calc=lambda: 10 / 2 * (2 * 5 + 9 * 3))

q(L, 2, "What comes next: 2, 6, 18, 54, …?",
  "162", ["108", "144", "216"],
  "Each term is three times the one before, so the next is 54 × 3 = 162. This is a geometric progression with ratio 3.",
  "108 doubles rather than triples.",
  calc=lambda: 54 * 3)

q(L, 3, "The 5th term of an AP is 17 and the 9th term is 33. What is the first term?",
  "1", ["2", "3", "5"],
  "Four steps separate the two terms, so 4d = 16 and d = 4. Then a = 17 − 4(4) = 1.",
  "5 comes from subtracting d four times from 33 instead of from the 5th term.",
  calc=lambda: 17 - 4 * ((33 - 17) / 4))

q(L, 3, "What is the sum of the infinite geometric series 8 + 4 + 2 + 1 + …?",
  "16", ["12", "24", "32"],
  "For |r| < 1 the sum is a/(1 − r) = 8/(1 − 1/2) = 16. The series converges because each term halves.",
  "24 doubles the first term; the tail only adds up to one more first term.",
  calc=lambda: 8 / (1 - 0.5))

q(L, 3, "What is log₂ 32 + log₃ 27?",
  "8", ["6", "7", "9"],
  "32 is 2⁵ and 27 is 3³, so the logs are 5 and 3 and the sum is 8. A log answers 'what power gives this number'.",
  calc=lambda: 5 + 3)

q(L, 4, "If log₁₀ 2 = 0.3010, what is log₁₀ 8?",
  "0.903", ["0.602", "0.954", "0.9031"],
  "8 = 2³, and logarithms turn powers into multipliers: log 8 = 3 × log 2 = 3 × 0.3010 = 0.9030, which rounds to 0.903.",
  "0.602 is log 4, one power short.",
  calc=lambda: 3 * 0.3010)

q(L, 5, "What is the sum 1/(1×2) + 1/(2×3) + … + 1/(9×10)?",
  "9/10", ["1/10", "9/11", "10/11"],
  "Each term splits as 1/n − 1/(n+1), so the sum telescopes: (1 − 1/2) + (1/2 − 1/3) + … + (1/9 − 1/10) = 1 − 1/10 = 9/10. Everything in the middle cancels.")
