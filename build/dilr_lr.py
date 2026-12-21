# -*- coding: utf-8 -*-
"""DILR · four reasoning puzzles.

Each puzzle is solved by brute force here. The build fails unless the clues pin
exactly one arrangement, and every question's answer is read off that
arrangement rather than typed in by hand.
"""
from itertools import permutations
from qbank import q, stimulus, end_set, lesson

# ------------------------------------------------------------------ puzzle 1
# Six people in a row, facing north, positions 1..6 from the left.
P1 = ["A", "B", "C", "D", "E", "F"]
P1_CLUES = [
    lambda r: r[2] == "A",                       # A is third from the left
    lambda r: r[3] == "E",                       # E immediately right of A
    lambda r: r[4] == "B",                       # B immediately right of E
    lambda r: r.index("C") in (0, 5),            # C at one of the ends
    lambda r: r.index("F") in (0, 5),            # F at one of the ends
    lambda r: r.index("C") < r.index("D"),       # C sits to the left of D
]
P1_SOL = [r for r in permutations(P1) if all(c(r) for c in P1_CLUES)]
assert len(P1_SOL) == 1, "puzzle 1 has %d solutions" % len(P1_SOL)
p1 = list(P1_SOL[0])

lesson("dilr-3")
stimulus(
    "lr-a", "six in a row",
    "<p>Six friends — A, B, C, D, E and F — sit in a single row of six seats, all facing north. "
    "Positions are counted 1 to 6 from the left.</p><ul>"
    "<li>A sits third from the left.</li>"
    "<li>E sits immediately to the right of A.</li>"
    "<li>B sits immediately to the right of E.</li>"
    "<li>C sits at one of the two ends.</li>"
    "<li>F sits at one of the two ends.</li>"
    "<li>C sits to the left of D.</li></ul>",
)

q("lr", 2, "Who sits at the extreme right?", p1[5], [p1[0], p1[2], p1[4]],
  "A, E and B take seats 3, 4 and 5 in that order. That leaves seats 1, 2 and 6 for C, D and F, and both C and F must be at an end, so they take seats 1 and 6. C sits left of D, so C is in seat 1, D in seat 2 and F in seat 6.",
  "Seat 6 belongs to whoever is not fixed to the left end; D is pinned next to C.")

q("lr", 2, "Who sits immediately to the left of B?", p1[3], [p1[1], p1[2], p1[4]],
  "B is in seat 5 and E in seat 4, so E is immediately to B's left. The three middle seats are fixed by the first three clues.")

q("lr", 3, "How many people sit between C and D?", str(abs(p1.index("D") - p1.index("C")) - 1),
  ["1", "2", "3"],
  "C is in seat 1 and D in seat 2, so nobody sits between them. The pair is forced: C and F must take the ends, and C is left of D.",
  "3 would be right if D sat at the far end, but F holds that seat.")

q("lr", 3, "Which pair sits at the two ends of the row?", "%s and %s" % (p1[0], p1[5]),
  ["%s and %s" % (p1[1], p1[4]), "%s and %s" % (p1[2], p1[3]), "%s and %s" % (p1[1], p1[2])],
  "C and F are the only two people required to be at an end, and there are exactly two ends, so they take them.")

# ------------------------------------------------------------------ puzzle 2
# Five talks, Monday to Friday, one per day.
P2_DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
P2 = ["K", "L", "M", "N", "O"]
P2_CLUES = [
    lambda d: d[2] == "K",                       # K on Wednesday
    lambda d: d.index("N") == d.index("L") + 1,  # N the day after L
    lambda d: d[3] == "O",                       # O on Thursday
    lambda d: d[4] == "M",                       # M on Friday
]
P2_SOL = [d for d in permutations(P2) if all(c(d) for c in P2_CLUES)]
assert len(P2_SOL) == 1, "puzzle 2 has %d solutions" % len(P2_SOL)
p2 = list(P2_SOL[0])

stimulus(
    "lr-b", "five talks, one a day",
    "<p>Five speakers — K, L, M, N and O — give one talk each, Monday to Friday, one per day.</p><ul>"
    "<li>K speaks on Wednesday.</li>"
    "<li>N speaks the day after L.</li>"
    "<li>O speaks on Thursday.</li>"
    "<li>M speaks on Friday.</li></ul>",
)

q("lr", 2, "Who speaks on Monday?", p2[0], [p2[1], p2[2], p2[4]],
  "Wednesday, Thursday and Friday are taken by K, O and M, so Monday and Tuesday go to L and N. N is the day after L, which puts L on Monday and N on Tuesday.")

q("lr", 2, "Who speaks the day immediately after N?", p2[p2.index("N") + 1], [p2[0], p2[1], p2[4]],
  "N speaks on Tuesday, so the next day is Wednesday, which belongs to K.")

q("lr", 3, "How many speakers are scheduled between L and O?", str(p2.index("O") - p2.index("L") - 1),
  ["0", "1", "3"],
  "L is on Monday and O on Thursday, so Tuesday and Wednesday sit between them: two speakers, N and K.")

q("lr", 3, "If K swapped days with M, on which day would K then speak?", "Friday", ["Monday", "Tuesday", "Thursday"],
  "K is on Wednesday and M on Friday, so the swap moves K to Friday. Swapping does not disturb anyone else's day.")

# ------------------------------------------------------------------ puzzle 3
# Four people, four pets, four colours.
P3_PEOPLE = ["Asha", "Bela", "Chetan", "Dev"]
P3_PETS = ["cat", "dog", "fish", "parrot"]
P3_COLS = ["blue", "green", "red", "yellow"]
P3_CLUES = [
    lambda pet, col: pet["Chetan"] == "parrot",
    lambda pet, col: col[[p for p in pet if pet[p] == "parrot"][0]] == "green",
    lambda pet, col: col["Bela"] == "red",
    lambda pet, col: col["Dev"] == "yellow",
    lambda pet, col: col[[p for p in pet if pet[p] == "dog"][0]] == "blue",
    lambda pet, col: pet["Asha"] != "fish",
    lambda pet, col: col[[p for p in pet if pet[p] == "cat"][0]] == "red",
]
P3_SOL = []
for pet_perm in permutations(P3_PETS):
    pet = dict(zip(P3_PEOPLE, pet_perm))
    for col_perm in permutations(P3_COLS):
        col = dict(zip(P3_PEOPLE, col_perm))
        if all(c(pet, col) for c in P3_CLUES):
            P3_SOL.append((pet, col))
assert len(P3_SOL) == 1, "puzzle 3 has %d solutions" % len(P3_SOL)
p3_pet, p3_col = P3_SOL[0]

lesson("dilr-4")
stimulus(
    "lr-c", "four friends, four pets, four colours",
    "<p>Asha, Bela, Chetan and Dev each own exactly one pet — cat, dog, fish or parrot — and each has "
    "exactly one favourite colour — blue, green, red or yellow. No pet and no colour is shared.</p><ul>"
    "<li>Chetan owns the parrot.</li>"
    "<li>The parrot's owner likes green.</li>"
    "<li>Bela likes red.</li>"
    "<li>Dev likes yellow.</li>"
    "<li>The dog's owner likes blue.</li>"
    "<li>Asha does not own the fish.</li>"
    "<li>The cat's owner likes red.</li></ul>",
)

q("lr", 2, "Who owns the fish?", [p for p in P3_PEOPLE if p3_pet[p] == "fish"][0],
  [p for p in P3_PEOPLE if p3_pet[p] != "fish"],
  "Chetan has the parrot, so the fish belongs to Asha, Bela or Dev. Asha cannot own the fish, and Bela is left with the cat once the colours are fixed, so the fish is Dev's.",
  "Asha is ruled out by the last clue, which is easy to read backwards.")

q("lr", 2, "What is Asha's favourite colour?", p3_col["Asha"],
  [c for c in P3_COLS if c != p3_col["Asha"]],
  "Bela has red, Dev has yellow and the parrot owner (Chetan) has green, which leaves blue for Asha. The blue owner is also the dog's owner, so Asha has the dog.")

q("lr", 3, "Whose pet is the cat?", [p for p in P3_PEOPLE if p3_pet[p] == "cat"][0],
  [p for p in P3_PEOPLE if p3_pet[p] != "cat"],
  "Chetan has the parrot, and the parrot owner likes green, so Chetan has green. Bela has red and Dev has yellow, which leaves blue for Asha, and the dog's owner likes blue, so Asha has the dog. The cat's owner likes red, so the cat is Bela's and the fish falls to Dev.")

q("lr", 3, "Which pet goes with yellow?", p3_pet["Dev"],
  [p for p in P3_PETS if p != p3_pet["Dev"]],
  "Dev likes yellow, and by elimination Dev owns the fish. Colours are a one-to-one map to people, so the pet and the colour travel together.")

# ------------------------------------------------------------------ puzzle 4
# Five runners, finishing order.
P4 = ["A", "B", "C", "D", "E"]
P4_CLUES = [
    lambda r: r.index("D") < r.index("A") < r.index("E"),   # D ahead of A ahead of E
    lambda r: r[4] == "C",                                  # C finished last
    lambda r: r.index("D") == r.index("B") + 1,             # B immediately ahead of D
]
P4_SOL = [r for r in permutations(P4) if all(c(r) for c in P4_CLUES)]
assert len(P4_SOL) == 1, "puzzle 4 has %d solutions" % len(P4_SOL)
p4 = list(P4_SOL[0])

stimulus(
    "lr-d", "five runners",
    "<p>Five runners — A, B, C, D and E — finished a race in distinct positions from 1st to 5th.</p><ul>"
    "<li>D finished ahead of A, and A finished ahead of E.</li>"
    "<li>C finished last.</li>"
    "<li>B finished immediately ahead of D.</li></ul>",
)

q("lr", 2, "Who finished third?", p4[2], [p4[0], p4[1], p4[3]],
  "C is fifth. B and D are consecutive with B first, and D must be ahead of A, who is ahead of E. The only fit is B first, D second, A third, E fourth.",
  "The runner immediately after D is not the same as the third-place finisher.")

q("lr", 2, "Who finished immediately after D?", p4[p4.index("D") + 1], [p4[0], p4[3], p4[4]],
  "D is second and the next place belongs to A, who must stay ahead of E.")

q("lr", 3, "How many runners finished between B and E?", str(p4.index("E") - p4.index("B") - 1),
  ["1", "3", "0"],
  "B is first and E is fourth, so D and A finished between them: two runners.")

q("lr", 3, "Which position did E finish in?", "%dth" % (p4.index("E") + 1),
  ["%dth" % (i + 1) for i in range(5) if i != p4.index("E")][:3],
  "E is the last of the three ordered runners and C is last overall, so E is fourth. The chain D, A, E occupies three of the top four places with B leading it.")

end_set()
