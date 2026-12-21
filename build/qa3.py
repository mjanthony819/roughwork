# -*- coding: utf-8 -*-
"""QA · Number system, geometry, mensuration, P&C and probability."""
import math
from qbank import q, lesson

# ---------------------------------------------------------------- lesson 9
lesson("qa-9")
L = "number"
q(L, 1, "What is the remainder when 7¹⁰⁰ is divided by 5?",
  "1", ["2", "3", "4"],
  "Work with remainders: 7 leaves 2 on division by 5, so track powers of 2. They cycle 2, 4, 3, 1 with period 4, and 100 is a multiple of 4, so 7¹⁰⁰ leaves the last of the cycle: 1.",
  "2 is the remainder of 7 itself, the start of the cycle rather than its 100th step.",
  calc=lambda: pow(7, 100, 5))

q(L, 1, "How many factors does 72 have?",
  "12", ["10", "14", "16"],
  "Prime factorise: 72 = 2³ × 3². The number of factors is (3 + 1)(2 + 1) = 12, from choosing how many of each prime to include.",
  "16 assumes 2⁴ × 3², one power of 2 too many.",
  calc=lambda: 4 * 3)

q(L, 2, "What is the smallest number that must be added to 2,491 to make it divisible by 9?",
  "2", ["1", "3", "5"],
  "A number is divisible by 9 when its digits sum to a multiple of 9. 2 + 4 + 9 + 1 = 16, and the next multiple is 18, so add 2. (2,493 sums to 18.)",
  calc=lambda: (9 - 16 % 9) % 9)

q(L, 2, "The HCF of two numbers is 12 and their LCM is 336. If one number is 84, what is the other?",
  "48", ["36", "42", "56"],
  "For any two numbers, HCF × LCM = product. So the other number is (12 × 336)/84 = 4,032/84 = 48. Check: HCF(84, 48) = 12 and LCM = 336.",
  "42 comes from dividing the LCM by 8 instead of by 84/12 = 7.",
  calc=lambda: 12 * 336 / 84)

q(L, 3, "What is the units digit of 3⁴⁷?",
  "7", ["1", "3", "9"],
  "Units digits of powers of 3 cycle 3, 9, 7, 1 with period 4. Since 47 = 4 × 11 + 3, the digit is the third in the cycle: 7.",
  "1 is the fourth in the cycle and would need an exponent divisible by 4.",
  calc=lambda: pow(3, 47, 10))

q(L, 3, "Which of these numbers is divisible by 11?",
  "6,28,413", ["5,72,819", "4,73,264", "3,14,159"],
  "The alternating-sum test: add alternate digits and subtract the rest. For 6,28,413: (3 + 4 + 8) − (1 + 8 + 6) = 15 − 15 = 0, and 0 is a multiple of 11. The other three give 16, −8 and 7.")

q(L, 4, "What is the remainder when 1! + 2! + 3! + … + 20! is divided by 15?",
  "3", ["0", "1", "6"],
  "Every factorial from 5! upward contains 3 × 5 = 15, so those terms vanish modulo 15. Only 1 + 2 + 6 + 24 = 33 matters, and 33 leaves 3.",
  "0 assumes all terms are divisible by 15, but the first four are not.",
  calc=lambda: (1 + 2 + 6 + 24) % 15)

q(L, 4, "Simplify: √50 + √18 − √8",
  "6√2", ["4√2", "6√3", "8√2"],
  "Pull out the largest square from each: √50 = 5√2, √18 = 3√2, √8 = 2√2. Then 5 + 3 − 2 = 6, so 6√2.",
  "8√2 adds instead of subtracting the last term.")

q(L, 5, "How many three-digit numbers are divisible by 7?",
  "128", ["126", "127", "130"],
  "The smallest is 105 = 7 × 15 and the largest is 994 = 7 × 142. Counting from the 15th to the 142nd multiple gives 142 − 15 + 1 = 128.",
  "127 forgets to count both endpoints.",
  calc=lambda: 994 // 7 - 105 // 7 + 1)

# ---------------------------------------------------------------- lesson 10
lesson("qa-10")
L = "geometry"
q(L, 1, "A triangle has sides 6, 8 and 10. What is its area?",
  "24", ["30", "40", "48"],
  "6² + 8² = 10², so it is right-angled with legs 6 and 8. Area = ½ × 6 × 8 = 24. Spotting the 3-4-5 family saves using Heron's formula.",
  "48 forgets the half in the triangle area formula.",
  calc=lambda: 0.5 * 6 * 8)

q(L, 1, "The angles of a triangle are in the ratio 2 : 3 : 4. What is the largest angle?",
  "80°", ["60°", "72°", "90°"],
  "Nine parts make 180°, so one part is 20° and the largest is 4 × 20 = 80°. The angles are 40°, 60° and 80°.",
  "72° is 4 × 18, which would need nine parts to sum to 162°.",
  calc=lambda: 180 * 4 / 9)

q(L, 2, "In a right triangle the legs are 9 and 12. What is the hypotenuse?",
  "15", ["13", "14", "16"],
  "Pythagoras: 81 + 144 = 225 and √225 = 15. This is the 3-4-5 triangle scaled by 3.",
  calc=lambda: math.hypot(9, 12))

q(L, 2, "Two angles of a triangle are 45° and 65°. What is the third?",
  "70°", ["60°", "65°", "75°"],
  "The angles of a triangle sum to 180°, so the third is 180 − 45 − 65 = 70°.",
  calc=lambda: 180 - 45 - 65)

q(L, 3, "The circumference of a circle is 44 cm. What is its area? (take π = 22/7)",
  "154 cm²", ["132 cm²", "144 cm²", "168 cm²"],
  "2πr = 44 gives r = 44 × 7/44 = 7 cm. Area = πr² = (22/7) × 49 = 154 cm².",
  "132 cm² mixes up the circumference formula with the area.",
  calc=lambda: (22 / 7) * 7 * 7)

q(L, 3, "What is the area of an equilateral triangle of side 6?",
  "9√3", ["6√3", "18√3", "36√3"],
  "The area of an equilateral triangle is (√3/4)a² = (√3/4) × 36 = 9√3. Dropping the altitude splits it into two 30-60-90 triangles of height 3√3.",
  "18√3 uses half the base times the height with the wrong height.")

q(L, 3, "In a circle of radius 10 cm, a chord is 6 cm from the centre. What is the length of the chord?",
  "16 cm", ["12 cm", "14 cm", "20 cm"],
  "The perpendicular from the centre bisects the chord. Each half is √(10² − 6²) = √64 = 8, so the chord is 16 cm.",
  "12 cm uses 6 as a half-chord rather than as the distance to the centre.",
  calc=lambda: 2 * math.sqrt(100 - 36))

q(L, 4, "A triangle has sides 13, 14 and 15. What is its area?",
  "84", ["80", "88", "91"],
  "Heron: s = 21, area = √(21 × 8 × 7 × 6) = √7,056 = 84. The 13-14-15 triangle is the classic integer-area case; its altitude to the side 14 is 12.",
  "91 is 13 × 14/2, which would need a right angle between those sides.",
  calc=lambda: math.sqrt(21 * 8 * 7 * 6))

q(L, 5, "An arc subtends 70° at a point on the remaining part of the circle. What angle does it subtend at the centre?",
  "140°", ["35°", "70°", "210°"],
  "The angle at the centre is twice the angle at the circumference standing on the same arc: 2 × 70 = 140°. This is why a diameter subtends 90° — half of 180°.",
  "35° halves instead of doubling; the centre is the larger angle.",
  calc=lambda: 2 * 70)

# ---------------------------------------------------------------- lesson 11
lesson("qa-11")
L = "geometry"
q(L, 1, "What is the area of a rectangle 12 cm by 8 cm?",
  "96 cm²", ["40 cm²", "48 cm²", "108 cm²"],
  "Area is length × breadth = 12 × 8 = 96 cm². The 40 in the options is the perimeter, which is a different question.",
  calc=lambda: 12 * 8)

q(L, 1, "What is the volume of a cube of side 5 cm?",
  "125 cm³", ["25 cm³", "75 cm³", "150 cm³"],
  "Volume of a cube is a³ = 5 × 5 × 5 = 125 cm³. Three dimensions multiply, which is why doubling a cube's side multiplies its volume by eight.",
  "25 is the area of one face; 150 is its surface area.",
  calc=lambda: 5 ** 3)

q(L, 2, "A cylinder has radius 7 cm and height 10 cm. What is its volume? (π = 22/7)",
  "1,540 cm³", ["770 cm³", "1,400 cm³", "2,200 cm³"],
  "V = πr²h. Take the base area first: (22/7) × 7² = 154 cm², then multiply by the height of 10 to get 1,540 cm³. Doing it in that order keeps the arithmetic in single steps.",
  "770 halves it as if it were a cone.",
  calc=lambda: (22 / 7) * 49 * 10)

q(L, 2, "The diagonal of a square is 8√2 cm. What is its area?",
  "64 cm²", ["32 cm²", "64√2 cm²", "128 cm²"],
  "For a square of side s the diagonal is s√2, so s = 8 and the area is 64 cm². Equivalently, area = d²/2 = 128/2.",
  "32 cm² takes d²/4, which would be the area of the square on half the diagonal.",
  calc=lambda: (8 * math.sqrt(2)) ** 2 / 2)

q(L, 3, "A cone has radius 3 cm and height 4 cm. What is its slant height?",
  "5 cm", ["3.5 cm", "6 cm", "7 cm"],
  "Slant height, radius and height form a right triangle: l = √(3² + 4²) = 5 cm. The slant is always longer than the height.",
  calc=lambda: math.hypot(3, 4))

q(L, 3, "A sphere has surface area 154 cm². What is its radius? (π = 22/7)",
  "3.5 cm", ["3 cm", "4 cm", "7 cm"],
  "4πr² = 154 gives r² = 154 × 7/(4 × 22) = 12.25, so r = 3.5 cm. Surface area grows with the square of the radius.",
  "7 cm is the diameter of the circle whose area would be 154.",
  calc=lambda: math.sqrt(154 / (4 * 22 / 7)))

q(L, 3, "What is the distance between the points (3, 4) and (0, 0)?",
  "5", ["4", "5.5", "7"],
  "Distance = √(3² + 4²) = √25 = 5. The distance formula is Pythagoras applied to the coordinate differences.",
  calc=lambda: math.hypot(3, 4))

q(L, 4, "A rectangular field 40 m by 30 m has a path 2 m wide running all the way round just inside its boundary. What is the area of the path?",
  "264 m²", ["236 m²", "280 m²", "300 m²"],
  "Outer area 40 × 30 = 1,200 m². The inner rectangle is (40 − 4) × (30 − 4) = 36 × 26 = 936 m². The path is 1,200 − 936 = 264 m². The 4 comes from shaving 2 m off both sides.",
  "236 m² subtracts 4 m from only one dimension of each side.",
  calc=lambda: 40 * 30 - 36 * 26)

q(L, 5, "A cone, a hemisphere and a cylinder all have the same radius, and the cone and cylinder have height equal to that radius. What is the ratio of their volumes?",
  "1 : 2 : 3", ["1 : 3 : 2", "1 : 2 : 4", "2 : 1 : 3"],
  "With height = radius: cone = (1/3)πr³, hemisphere = (2/3)πr³, cylinder = πr³. In thirds that is 1 : 2 : 3 — the classic result behind a cone filling a cylinder three times over.")

# ---------------------------------------------------------------- lesson 12
lesson("qa-12")
L = "modern"
q(L, 1, "In how many ways can 4 people be seated in a row?",
  "24", ["12", "16", "36"],
  "Arrange 4 distinct people: 4! = 4 × 3 × 2 × 1 = 24. The first seat has 4 choices, then 3, then 2, then 1.",
  "12 is 4!/2, which would count arrangements up to reversal — not what a row means.",
  calc=lambda: math.factorial(4))

q(L, 1, "In how many ways can 2 people be chosen from 6?",
  "15", ["12", "30", "36"],
  "Choosing, not arranging: 6C2 = 6 × 5/2 = 15. The order of the pair does not matter, so the 30 ordered pairs halve.",
  "30 is 6P2, which counts each pair twice.",
  calc=lambda: 6 * 5 / 2)

q(L, 2, "How many 3-letter arrangements without repetition can be made from the letters A, B, C, D, E?",
  "60", ["10", "20", "125"],
  "Order matters and repeats are banned: 5 × 4 × 3 = 60, or 5P3. Choosing the letters first and then arranging them gives 5C3 × 3! = 10 × 6.",
  "10 is 5C3, which forgets that the letters can be reordered.",
  calc=lambda: 5 * 4 * 3)

q(L, 2, "A bag has 3 red and 5 blue balls. One ball is drawn at random. What is the probability that it is red?",
  "3/8", ["1/3", "3/5", "5/8"],
  "Favourable outcomes over total: 3 red out of 8 balls, so 3/8. The 5 blue balls are the complement, 5/8.")

q(L, 2, "Two dice are thrown. What is the probability that the sum is 7?",
  "1/6", ["1/9", "1/12", "5/36"],
  "There are 36 equally likely outcomes. The six that sum to 7 are (1,6), (2,5), (3,4), (4,3), (5,2), (6,1), so the probability is 6/36 = 1/6.",
  "1/9 counts only four of the six ways, forgetting that (4,3) and (3,4) are different throws.",
  calc=lambda: 6 / 36)

q(L, 3, "In how many distinct ways can the letters of the word LEVEL be arranged?",
  "30", ["20", "60", "120"],
  "Five letters with L twice and E twice: 5!/(2! × 2!) = 120/4 = 30. Each repeat halves the count of arrangements that look identical.",
  "60 divides by only one of the two repeats.",
  calc=lambda: math.factorial(5) / (2 * 2))

q(L, 3, "A card is drawn from a standard pack of 52. What is the probability that it is a king or a heart?",
  "4/13", ["1/13", "5/13", "17/52"],
  "There are 4 kings and 13 hearts, but the king of hearts is in both counts: 4 + 13 − 1 = 16 favourable cards. 16/52 = 4/13.",
  "17/52 double counts the king of hearts.",
  calc=lambda: 16 / 52)

q(L, 4, "Two cards are drawn one after another without replacement from a standard pack. What is the probability that both are aces?",
  "1/221", ["1/169", "1/26", "2/221"],
  "The first ace has probability 4/52 = 1/13; with it gone, the second is 3/51 = 1/17. Multiply: 1/221.",
  "1/169 treats the second draw as independent, which would need replacement.",
  calc=lambda: 4 / 52 * 3 / 51)

q(L, 4, "How many 4-digit even numbers with no repeated digit can be formed from 1, 2, 3, 4, 5?",
  "48", ["24", "60", "72"],
  "Fix the last digit first: it must be 2 or 4, so 2 choices. Then fill the first three places from the remaining four digits: 4 × 3 × 2 = 24. Total 2 × 24 = 48.",
  "24 forgets that the last digit has two possibilities.",
  calc=lambda: 2 * 4 * 3 * 2)
