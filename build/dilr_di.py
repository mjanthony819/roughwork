# -*- coding: utf-8 -*-
"""DILR · the four data sets. Every answer is computed from the data below."""
from qbank import q, html_table, stimulus, end_set, lesson

# ------------------------------------------------------------------ set A
A_ROWS = [
    ("Fiction", [4200, 4800, 5100, 5400]),
    ("Non-fiction", [3600, 3900, 4600, 5200]),
    ("Children", [2800, 3100, 3200, 3800]),
    ("Academic", [2400, 2600, 2700, 2900]),
]
A_YEARS = ["2021", "2022", "2023", "2024"]
A = {r[0]: r[1] for r in A_ROWS}
A_TOT = [sum(A[g][i] for g in A) for i in range(4)]

lesson("dilr-1")
stimulus(
    "di-a", "copies sold by genre, 2021 to 2024",
    html_table(["genre"] + A_YEARS, [[g] + [format(v, ",") for v in A[g]] for g in A]),
    note="A city bookshop's annual sales, in copies, for four genres.",
)

q("di", 1,
  "In 2024, how many copies did the bookshop sell in total?",
  format(A_TOT[3], ","), [format(A_TOT[3] - 500, ","), format(A_TOT[3] + 500, ","), format(A_TOT[3] + 900, ",")],
  "Add the four 2024 columns: 5,400 + 5,200 + 3,800 + 2,900 = 17,300. With a table this small, adding the column directly beats any shortcut.",
  calc=lambda: sum(A[g][3] for g in A))

q("di", 2,
  "By what percentage did Non-fiction sales grow between 2021 and 2024? (nearest 0.1%)",
  "44.4%", ["40.0%", "46.2%", "48.0%"],
  "Growth is measured against the starting year: (5,200 − 3,600)/3,600 = 1,600/3,600 = 0.444, so 44.4%. Always divide by the earlier figure, not the later one.",
  "40.0% divides the same 1,600 by 4,000, a figure that appears nowhere in the table.",
  calc=lambda: (5200 - 3600) / 3600 * 100)

q("di", 3,
  "Which genre grew fastest in percentage terms over the four years?",
  "Non-fiction", ["Fiction", "Children", "Academic"],
  "Compute each: Fiction 1,200/4,200 = 28.6%; Non-fiction 1,600/3,600 = 44.4%; Children 1,000/2,800 = 35.7%; Academic 500/2,400 = 20.8%. Non-fiction wins. The largest absolute growth is not automatically the largest percentage growth.",
  "Fiction adds the most copies (1,200) but on a bigger base, so its percentage is smaller.")

q("di", 2,
  "Children's books were what percentage of total sales in 2023?",
  "20.5%", ["19.2%", "21.4%", "23.1%"],
  "Total sales in 2023 are 5,100 + 4,600 + 3,200 + 2,700 = 15,600, and Children's share is 3,200/15,600 = 0.2051, i.e. 20.5%.",
  "23.1% divides by the 2022 total, the wrong year's base.",
  calc=lambda: 3200 / 15600 * 100)

# ------------------------------------------------------------------ set B
B_UNITS = 2000
B_SHARE = {"Shift 1": 0.40, "Shift 2": 0.35, "Shift 3": 0.25}
B_DEFECT = {"Shift 1": 0.02, "Shift 2": 0.04, "Shift 3": 0.05}
B_UNITS_BY = {k: int(B_UNITS * v) for k, v in B_SHARE.items()}
B_DEF_BY = {k: B_UNITS_BY[k] * B_DEFECT[k] for k in B_SHARE}

stimulus(
    "di-b", "factory output and defects", "",
    note="A factory made 2,000 units last week across three shifts. Shift 1 produced 40% of the units, "
         "Shift 2 produced 35% and Shift 3 produced the rest. Of each shift's output, 2%, 4% and 5% "
         "respectively were defective.",
)

q("di", 2,
  "How many defective units did the factory produce in total?",
  "69", ["55", "62", "75"],
  "Turn shares into units first: Shift 1 makes 800, Shift 2 makes 700, Shift 3 makes 500. Defects are 2% of 800 = 16, 4% of 700 = 28, and 5% of 500 = 25. Total 69.",
  "62 comes from taking percentages of the total output instead of each shift's own output.",
  calc=lambda: sum(B_DEF_BY.values()))

q("di", 3,
  "What share of all defective units came from Shift 3? (nearest 0.1%)",
  "36.2%", ["25.0%", "33.3%", "40.0%"],
  "Shift 3 contributed 25 defects out of 69, which is 36.2%. Its 25% share of output is not its share of defects, because its defect rate is the highest.",
  "25.0% confuses share of production with share of defects.",
  calc=lambda: B_DEF_BY["Shift 3"] / sum(B_DEF_BY.values()) * 100)

q("di", 3,
  "If Shift 2's defect rate were halved and nothing else changed, how many defective units would there have been?",
  "55", ["48", "62", "65"],
  "Shift 2's defects fall from 4% of 700 = 28 to 2% of 700 = 14. Everything else is unchanged, so the total is 16 + 14 + 25 = 55.",
  "48 halves the total defects rather than Shift 2's share of them.",
  calc=lambda: B_DEF_BY["Shift 1"] + B_DEF_BY["Shift 2"] / 2 + B_DEF_BY["Shift 3"])

q("di", 2,
  "Which shift produced the most defective units?",
  "Shift 3", ["Shift 1", "Shift 2", "Shift 1 and Shift 2 together"],
  "Defects by shift are 16, 28 and 25. Shift 2 has the most defects even though it makes fewer units than Shift 1, because its rate is double. Shift 3 is close behind on the highest rate.",
  "Shift 1 produces the most units but the lowest defect rate, so it contributes least.")

# ------------------------------------------------------------------ set C
C_ROWS = [
    ("Boys", [140, 90, 30]),
    ("Girls", [120, 80, 20]),
]
C_ONLINE = 140 + 120
C_OFF_B, C_OFF_G = 90, 80
C_NONE = 30 + 20
C_TOTAL = 260 + 220

lesson("dilr-2")
stimulus(
    "di-c", "480 students, preferred mode of study",
    html_table(["", "prefer online", "prefer offline", "no preference"],
               [[r[0]] + [str(v) for v in r[1]] for r in C_ROWS]),
    note="Every student answered exactly one option.",
)

q("di", 1,
  "What percentage of the 480 students prefer to study online?",
  "54.2%", ["50.0%", "52.1%", "56.3%"],
  "Online students are 140 + 120 = 260 out of 480, so 260/480 = 54.2%. The row totals are 260 boys and 220 girls.",
  "50.0% assumes the split is even because the rows look similar.",
  calc=lambda: C_ONLINE / C_TOTAL * 100)

q("di", 2,
  "What is the ratio of boys who prefer offline study to girls who prefer offline study?",
  "9 : 8", ["8 : 9", "3 : 2", "7 : 6"],
  "Boys offline 90, girls offline 80: the ratio is 90 : 80 = 9 : 8. Divide both by 10 and the numbers are already coprime.",
  "8 : 9 reverses the order the question asks for.")

q("di", 3,
  "Among girls, what percentage prefer online study?",
  "54.5%", ["52.4%", "56.0%", "60.0%"],
  "Girls total 120 + 80 + 20 = 220, of whom 120 prefer online: 120/220 = 54.5%. The denominator is the girls' total, not the 480 total.",
  "52.4% uses 480 as the denominator, which answers a different question.",
  calc=lambda: 120 / 220 * 100)

q("di", 4,
  "If the same survey were run with 600 students in exactly these proportions, how many would be expected to prefer online study?",
  "325", ["312", "330", "340"],
  "The online proportion is 260/480 = 13/24. Scaling to 600: 600 × 13/24 = 325. Equivalently, 600 is 1.25 times 480 and 260 × 1.25 = 325.",
  "312 comes from scaling only the boys' online figure.",
  calc=lambda: 600 * C_ONLINE / C_TOTAL)

# ------------------------------------------------------------------ set D
D_PRICE = [180, 200, 220, 200]
D_TICKETS = [2400, 2100, 2500, 2800]
D_REV = [p * t for p, t in zip(D_PRICE, D_TICKETS)]

stimulus(
    "di-d", "cinema, four weeks",
    html_table(["week", "average ticket price (₹)", "tickets sold"],
               [["Week %d" % (i + 1), format(D_PRICE[i], ","), format(D_TICKETS[i], ",")] for i in range(4)]),
    note="Revenue for a week is the average ticket price multiplied by tickets sold.",
)

q("di", 1,
  "What was the cinema's revenue in Week 3?",
  "₹5,50,000", ["₹5,00,000", "₹5,60,000", "₹4,50,000"],
  "Revenue is price × tickets: 220 × 2,500 = ₹5,50,000. Two zeroes per thousand keep this quick: 220 × 25 = 5,500, then add two zeroes.",
  calc=lambda: D_REV[2])

q("di", 2,
  "Which week earned the most?",
  "Week 4", ["Week 1", "Week 2", "Week 3"],
  "Revenues are 180 × 2,400 = 4,32,000; 200 × 2,100 = 4,20,000; 220 × 2,500 = 5,50,000; 200 × 2,800 = 5,60,000. Week 4 wins on volume despite a lower price than Week 3.",
  "Week 3 has the highest price, but not the highest revenue.")

q("di", 3,
  "By what percentage did ticket sales rise from Week 1 to Week 4?",
  "16.7%", ["14.3%", "18.5%", "20.0%"],
  "Tickets went from 2,400 to 2,800, a rise of 400 on a base of 2,400: 400/2,400 = 16.7%.",
  "14.3% divides the 400 by the later figure, 2,800.",
  calc=lambda: (2800 - 2400) / 2400 * 100)

q("di", 3,
  "What was the average weekly revenue across the four weeks?",
  "₹4,90,500", ["₹4,75,000", "₹4,90,000", "₹5,05,000"],
  "Total revenue is 4,32,000 + 4,20,000 + 5,50,000 + 5,60,000 = 19,62,000. Divided by four weeks that is ₹4,90,500. An average can sit between the weekly figures, not on one of them.",
  calc=lambda: sum(D_REV) / 4)

end_set()
