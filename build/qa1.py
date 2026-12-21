# -*- coding: utf-8 -*-
"""QA · Arithmetic — percentages, ratio, averages, profit and loss."""
import math
from qbank import q, lesson

L = "arith"

# ---------------------------------------------------------------- lesson 1
lesson("qa-1")
# Percentages and successive change
q(L, 1, "A number is first increased by 25% and then decreased by 20%. What is the net change?",
  "No change", ["A 5% increase", "A 5% decrease", "A 1% decrease"],
  "Multiply the two changes rather than adding them: 1.25 × 0.80 = 1.00. A 25% rise followed by a 20% fall leaves the number exactly where it started. The two percentages look unequal, but they act on different bases — the 20% fall is taken on the larger, post-rise number.",
  "Adding +25 and −20 to get a 5% rise is the trap; percentages only add when they share the same base.")

q(L, 1, "In a class of 240 students, 45% are girls. How many boys are there?",
  "132", ["108", "128", "140"],
  "Boys are 100 − 45 = 55% of the class, and 55% of 240 = 0.55 × 240 = 132. The 108 in the options is the number of girls, which is the answer to a different question.",
  calc=lambda: 240 * 0.55)

q(L, 2, "A shirt marked ₹2,400 is sold after two successive discounts of 15% and 20%. What does it cost?",
  "₹1,632", ["₹1,560", "₹1,728", "₹1,700"],
  "Apply the discounts one after the other. 2,400 × 0.85 = 2,040; then 2,040 × 0.80 = 1,632. Equivalently the two discounts combine to 0.85 × 0.80 = 0.68, a single 32% discount. So 2,400 × 0.68 = 1,632.",
  "₹1,560 comes from adding the discounts to 35%, which over-discounts: the second discount never applies to the full ₹2,400.",
  calc=lambda: 2400 * 0.85 * 0.80)

q(L, 2, "A's salary is 25% more than B's. By what percentage is B's salary less than A's?",
  "20%", ["25%", "16.67%", "33.33%"],
  "Let B earn 100, so A earns 125. B is short by 25 on a base of 125: 25/125 = 20%. The percentage changes direction with the base, which is why the two answers differ.",
  "25% reuses the original figure with the wrong base — the comparison is now against A's salary, not B's.",
  calc=lambda: 25 / 125 * 100)

q(L, 3, "Petrol prices rise by 20%. By what percentage must a family cut consumption so that its petrol bill stays the same?",
  "16.67%", ["20%", "25%", "15%"],
  "If the bill is fixed, price × quantity is constant. A 20% rise multiplies price by 1.2, so quantity must be multiplied by 1/1.2 = 0.8333, a fall of 16.67%. The rule: a rise of 1/n needs a cut of 1/(n+1).",
  "Cutting 20% would leave the bill at 1.2 × 0.8 = 0.96 of the old one, i.e. a 4% saving rather than no change.",
  calc=lambda: 20 / 120 * 100)

q(L, 3, "A candidate who scores 40% fails by 30 marks. The same paper scored at 55% would give 30 marks more than the pass mark. What are the total marks?",
  "400", ["300", "450", "500"],
  "The two statements bracket the pass mark: 40% of the total is 30 short, 55% is 30 over. So the gap between 40% and 55% of the total is 60 marks. 15% of the total is 60, so the total is 60/0.15 = 400.",
  "300 comes from treating 60 marks as 20% of the total instead of 15%.",
  calc=lambda: 60 / 0.15)

q(L, 4, "A town of 50,000 people grows 10% in the first year, 20% in the second, then falls 25% in the third. What is its population at the end?",
  "49,500", ["50,000", "48,000", "51,000"],
  "Chain the factors: 50,000 × 1.10 × 1.20 × 0.75. 1.10 × 1.20 = 1.32, and 1.32 × 0.75 = 0.99, so the town ends at 99% of where it started: 49,500.",
  "The three changes nearly cancel, which makes 'no change' tempting; the product is 0.99, not 1.",
  calc=lambda: 50000 * 1.10 * 1.20 * 0.75)

q(L, 4, "A's income is 20% less than B's. By what percentage is B's income more than A's?",
  "25%", ["20%", "16.67%", "22%"],
  "Let B earn 100, so A earns 80. B is ahead by 20 on a base of 80: 20/80 = 25%. Going one way the base is B, coming back the base is A.",
  "20% assumes the two percentages are symmetric. They are not: a fall of 1/n is undone by a rise of 1/(n−1).",
  calc=lambda: 20 / 80 * 100)

q(L, 5, "A price is increased by x%, then decreased by x%, and ends 4% below where it started. What is x?",
  "20", ["10", "25", "40"],
  "Two equal and opposite percentage changes always leave a loss of x²/100 per cent, because (1 + x/100)(1 − x/100) = 1 − x²/10000. Here x²/100 = 4, so x² = 400 and x = 20.",
  "The loss is quadratic in x, so it is small for small x and easy to underestimate; only x = 20 gives exactly 4%.",
  calc=lambda: math.sqrt(0.04) * 100)

# ---------------------------------------------------------------- lesson 2
lesson("qa-2")
# Ratio, proportion and partnership
q(L, 1, "If a : b = 3 : 4 and b : c = 6 : 7, what is a : c?",
  "9 : 14", ["3 : 7", "2 : 3", "7 : 9"],
  "Make the shared letter match. a : b = 3 : 4 = 9 : 12, and b : c = 6 : 7 = 12 : 14. Now b is 12 in both, so a : b : c = 9 : 12 : 14 and a : c = 9 : 14.",
  "3 : 7 just drops b and pairs the two outer numbers, which ignores the scaling needed to match b.")

q(L, 2, "₹4,200 is divided between A and B in the ratio 3 : 4. How much does B get?",
  "₹2,400", ["₹1,800", "₹2,100", "₹2,800"],
  "The ratio has 3 + 4 = 7 parts, so one part is 4,200/7 = 600. B takes 4 parts: 4 × 600 = 2,400.",
  "₹1,800 is A's share — the question asks for B.",
  calc=lambda: 4200 * 4 / 7)

q(L, 2, "Two numbers are in the ratio 5 : 8. Adding 6 to each makes the ratio 2 : 3. What is the smaller number?",
  "30", ["24", "36", "40"],
  "Write the numbers as 5x and 8x. Then (5x + 6)/(8x + 6) = 2/3, so 15x + 18 = 16x + 12 and x = 6. The numbers are 30 and 48, and 36/54 does reduce to 2/3.",
  "36 comes from adding 6 to 30 instead of solving for x; check the new ratio before committing.",
  calc=lambda: 5 * 6)

q(L, 3, "A, B and C invest ₹20,000, ₹30,000 and ₹50,000 in a business. At the end of the year the profit is ₹1,20,000. What is C's share?",
  "₹60,000", ["₹36,000", "₹24,000", "₹50,000"],
  "Profit is shared in the ratio of capital when the money is invested for the same time: 20 : 30 : 50, i.e. 2 : 3 : 5. Ten parts make ₹1,20,000, so one part is ₹12,000 and C takes 5 parts: ₹60,000.",
  "₹50,000 is C's capital, not C's share of the profit.",
  calc=lambda: 120000 * 50 / 100)

q(L, 3, "A sum is divided among P, Q and R in the ratio 2 : 3 : 5. If R gets ₹1,200 more than Q, what is the total sum?",
  "₹6,000", ["₹4,800", "₹6,600", "₹7,200"],
  "R has 5 parts and Q has 3, so the ₹1,200 difference is 2 parts. One part is ₹600 and the whole is 10 parts: ₹6,000.",
  "₹4,800 uses the difference as a single part; the difference spans 5 − 3 = 2 parts.",
  calc=lambda: 1200 / 2 * 10)

q(L, 3, "If A : B = 2 : 3, B : C = 4 : 5 and C : D = 3 : 2, what is A : D?",
  "4 : 5", ["2 : 5", "8 : 15", "3 : 4"],
  "Multiply the ratios through the chain: A/D = (A/B)(B/C)(C/D) = (2/3)(4/5)(3/2) = 24/30 = 4/5. Checking with numbers: A = 8, B = 12, C = 15, D = 10.",
  "8 : 15 comes from multiplying the numerators and the denominators separately without cancelling the 3s.")

q(L, 4, "Two numbers are in the ratio 7 : 9. If 4 is subtracted from each, the ratio becomes 5 : 7. What is the larger number?",
  "18", ["14", "21", "24"],
  "With numbers 7x and 9x, (7x − 4)/(9x − 4) = 5/7 gives 49x − 28 = 45x − 20, so 4x = 8 and x = 2. The numbers are 14 and 18, and 10/14 does equal 5/7.",
  "14 is the smaller number; the question asks for the larger.",
  calc=lambda: 9 * 2)

q(L, 4, "In 60 litres of a milk-water mixture, milk and water are in the ratio 7 : 3. How much water must be added to make the ratio 3 : 2?",
  "10 litres", ["6 litres", "8 litres", "12 litres"],
  "Milk is 7/10 of 60 = 42 litres and water is 18. Adding water leaves the milk alone, so the milk must be 3/5 of the new total: 42/(3/5) = 70 litres. The mixture grows by 70 − 60 = 10 litres, all water.",
  "8 litres comes from balancing the ratio against the old total instead of the new one.",
  calc=lambda: 42 * 5 / 3 - 60)

q(L, 5, "A and B start a business with ₹15,000 and ₹20,000. After 4 months A withdraws half his capital. In what ratio is the year's profit shared?",
  "1 : 2", ["3 : 4", "1 : 3", "2 : 3"],
  "Profit follows capital × time. A: ₹15,000 for 4 months then ₹7,500 for 8 months = 60,000 + 60,000 = 1,20,000 unit-months. B: ₹20,000 for 12 months = 2,40,000. The ratio is 1 : 2.",
  "3 : 4 uses the starting capitals and ignores A's withdrawal.")

# ---------------------------------------------------------------- lesson 3
lesson("qa-3")
# Averages, mixtures and alligation
q(L, 1, "What is the average of 12, 18, 24, 30 and 36?",
  "24", ["20", "22", "26"],
  "The numbers are equally spaced, so the average is the middle one: 24. Adding them gives 120 and 120/5 = 24, which confirms it.",
  calc=lambda: (12 + 18 + 24 + 30 + 36) / 5)

q(L, 2, "The average age of 30 students is 14 years. Including the teacher, the average becomes 15. What is the teacher's age?",
  "45", ["40", "42", "48"],
  "Total age of the class is 30 × 14 = 420. With the teacher the total is 31 × 15 = 465. The teacher is 465 − 420 = 45 years old.",
  "42 comes from adding the rise in average (1 year) to the old average — the average moves by 1 but the total moves by 31.",
  calc=lambda: 31 * 15 - 30 * 14)

q(L, 2, "A batsman averages 42 after 20 innings. He scores 63 in his 21st innings. What is his average now?",
  "43", ["42.5", "44", "45"],
  "Runs so far: 20 × 42 = 840. Add 63 to get 903 over 21 innings: 903/21 = 43. The new innings beat the old average by 21 runs, which lifts the average by exactly 1.",
  calc=lambda: (20 * 42 + 63) / 21)

q(L, 3, "The average of 11 numbers is 36. The average of the first six is 34 and of the last six is 39. What is the sixth number?",
  "42", ["36", "40", "44"],
  "The sixth number is counted in both groups. Sum of all eleven = 396; first six = 204; last six = 234. 204 + 234 = 438 counts the sixth number twice, so it is 438 − 396 = 42.",
  "40 comes from averaging 34 and 39 without accounting for the double count.",
  calc=lambda: 6 * 34 + 6 * 39 - 11 * 36)

q(L, 3, "In what ratio must rice at ₹42/kg be mixed with rice at ₹54/kg so that the mixture costs ₹46/kg?",
  "2 : 1", ["1 : 2", "3 : 1", "1 : 3"],
  "Alligation: the cheap rice is ₹4 below the mean and the dear rice is ₹8 above it, so the ratio of cheap to dear is 8 : 4 = 2 : 1. Check: 2 kg at 42 plus 1 kg at 54 gives 138/3 = ₹46.",
  "1 : 2 is the ratio upside down — the cheaper rice must be the larger part to pull the price down to ₹46.")

q(L, 3, "A vessel holds 40 litres of milk. 8 litres are drawn out and replaced with water. The same is done once more. How much milk is left?",
  "25.6 litres", ["24 litres", "26 litres", "30 litres"],
  "Each operation leaves 32/40 = 0.8 of the milk behind. After two operations the milk is 40 × 0.8² = 40 × 0.64 = 25.6 litres. Nothing in the second operation touches the 8 litres of water already added.",
  "24 litres assumes the second draw is 8 litres of pure milk, but the vessel is now a mixture.",
  calc=lambda: 40 * 0.8 ** 2)

q(L, 4, "The average weight of 8 people is 64 kg. Two of them, weighing 72 kg and 80 kg, leave. What is the average weight of the remaining six?",
  "60", ["58", "61", "62"],
  "Total weight was 8 × 64 = 512 kg. Removing 152 kg leaves 360 kg across six people: 360/6 = 60 kg.",
  "58 comes from subtracting the two weights from the average rather than from the total.",
  calc=lambda: (8 * 64 - 72 - 80) / 6)

q(L, 4, "A shopkeeper mixes 20 kg of tea at ₹300/kg with 30 kg at ₹400/kg. At what price per kg must he sell the mixture to earn 20%?",
  "₹432", ["₹420", "₹440", "₹450"],
  "Cost is 20 × 300 + 30 × 400 = 6,000 + 12,000 = ₹18,000 for 50 kg, i.e. ₹360/kg. A 20% profit needs 360 × 1.2 = ₹432/kg.",
  "₹420 is a 16.7% mark-up, not 20%.",
  calc=lambda: (20 * 300 + 30 * 400) / 50 * 1.2)

q(L, 5, "The average of five consecutive odd numbers is 41. What is the largest of them?",
  "45", ["43", "44", "47"],
  "Consecutive odd numbers are symmetric about their average, so the five are 37, 39, 41, 43, 45. The largest is 45. In general the largest is the average plus twice the step.",
  "43 is the fourth number, not the fifth.",
  calc=lambda: 41 + 2 * 2)

# ---------------------------------------------------------------- lesson 4
lesson("qa-4")
# Profit, loss and discount
q(L, 1, "An article bought for ₹800 is sold for ₹920. What is the profit percentage?",
  "15%", ["12%", "13%", "20%"],
  "Profit is ₹120 on a cost of ₹800, and 120/800 = 15%. Profit percentage is always taken on the cost price unless the question says otherwise.",
  calc=lambda: 120 / 800 * 100)

q(L, 1, "A shopkeeper sells an article for ₹1,140 at a profit of 14%. What did it cost him?",
  "₹1,000", ["₹960", "₹980", "₹1,040"],
  "Selling price is cost × 1.14, so cost = 1,140/1.14 = ₹1,000. Taking 14% off ₹1,140 instead gives ₹980, which is the classic wrong base.",
  "₹980 subtracts 14% of the selling price, but the profit was calculated on the cost price.",
  calc=lambda: 1140 / 1.14)

q(L, 2, "By selling a chair for ₹720 a man loses 10%. At what price should he sell it to gain 10%?",
  "₹880", ["₹792", "₹800", "₹900"],
  "Cost = 720/0.9 = ₹800. A 10% gain on ₹800 is ₹880. The two selling prices are not symmetric about the cost because the percentages have different bases.",
  "₹792 adds 10% to ₹720 — that is 10% of the wrong number.",
  calc=lambda: 720 / 0.9 * 1.1)

q(L, 2, "Successive discounts of 20% and 10% are equivalent to a single discount of:",
  "28%", ["30%", "27%", "25%"],
  "0.80 × 0.90 = 0.72, so the buyer pays 72% and the discount is 28%. The shortfall from 30% is the discount on the discount, which is never given.",
  "30% simply adds the two discounts.",
  calc=lambda: (1 - 0.8 * 0.9) * 100)

q(L, 3, "A trader marks his goods 40% above cost and then allows a 25% discount. What is his profit percentage?",
  "5%", ["15%", "10%", "0%"],
  "Take cost as 100: marked price 140, selling price 140 × 0.75 = 105, profit 5%. A 40% mark-up survives a 25% discount with 5% to spare.",
  "15% subtracts the discount from the mark-up, which mixes two different bases.",
  calc=lambda: (1.4 * 0.75 - 1) * 100)

q(L, 3, "A sells a watch to B at 20% profit, and B sells it to C at 25% profit. If C pays ₹3,000, what did A pay?",
  "₹2,000", ["₹1,800", "₹2,200", "₹2,400"],
  "Work backwards by dividing: C's price = A's cost × 1.20 × 1.25 = A's cost × 1.5. So A paid 3,000/1.5 = ₹2,000.",
  "₹2,000 is right, but ₹1,800 comes from subtracting 20% and 25% successively instead of dividing.",
  calc=lambda: 3000 / (1.2 * 1.25))

q(L, 3, "The cost price of 20 articles equals the selling price of 16 articles. What is the profit percentage?",
  "25%", ["16%", "20%", "24%"],
  "Let each article cost ₹1, so 20 cost ₹20 and that equals the revenue from 16. Each article sells for 20/16 = ₹1.25, a profit of 25%.",
  "20% compares 20 and 16 the wrong way round: the gain is 4 on a cost of 16.",
  calc=lambda: (20 / 16 - 1) * 100)

q(L, 4, "A dishonest dealer sells his goods at cost price but uses a weight of 800 g for a 1 kg sale. What is his gain percentage?",
  "25%", ["20%", "12.5%", "30%"],
  "He charges for 1,000 g and hands over 800 g, so on goods worth ₹800 he takes ₹1,000: a gain of 200/800 = 25%. The gain is on the goods actually given, not on the full kilo.",
  "20% takes the gain against the price charged, which is the wrong base for a profit percentage.",
  calc=lambda: 200 / 800 * 100)

q(L, 5, "A man sells two articles at ₹990 each, one at 10% profit and the other at 10% loss. What is the net result?",
  "A loss of 1%", ["No profit, no loss", "A profit of 1%", "A loss of 2%"],
  "Costs are 990/1.1 = ₹900 and 990/0.9 = ₹1,100, so total cost is ₹2,000 against revenue of ₹1,980: a loss of ₹20, which is 1% of cost. Equal selling prices with equal and opposite percentages always give a loss of x²/100 per cent.",
  "'No profit, no loss' assumes the two percentages cancel; they act on different cost prices.")
