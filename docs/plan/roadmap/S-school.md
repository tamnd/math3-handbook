# Shelf S: School

Shelf S holds the mathematics of school, from counting to precalculus, as one sequence of 24 volumes: 8 elementary volumes for school years 1 to 5, 6 middle volumes for years 6 to 8, and 10 high volumes for years 9 to 12. The codes follow the order of reading: a learner who reads S1, S2, S3 and so on always meets a volume after all of its prerequisites. Each volume has one milestone that the learner can feel at the end ("I can solve any linear equation"). The shelf ends at precalculus: the derivative and the integral have their home in N1 Calculus, and olympiad enrichment lives on the shelves G, T and D. This file decides the volumes, their prerequisites, budgets and chapters, how a learner finds the first volume, how the shelf maps to four national curricula, and the two anchors SCHOOL_MIDDLE and SCHOOL_HIGH that the other shelves use.

## How the shelf works for a self-learner

The design of a volume at each level (voice, figures, check-yourself questions, exercises, the note for adults) is in [levels.md](levels.md). This section adds what is special to shelf S.

1. **One sequence, many strands.** A school year mixes numbers, shapes, measures and data. The S volumes do the same: each volume has one milestone, and its chapters bring the other strands up to the same year. A learner who reads the volumes in code order covers every strand of a school curriculum.
2. **With a parent first, then by themselves and with friends.** S1 to S3 are read with an adult: the child looks, counts and answers aloud, and the adult reads the text. From S4 on the child can read by themselves, with the answers on the same page, and each chapter has a game or a puzzle to play with a friend or the family. Each chapter of S1 to S14 opens with a note for parents and teachers (levels.md), so that an adult who helps knows the goal and the usual errors.
3. **"Are you ready?" and "Milestone check".** Each volume opens with a short test of the prerequisites (10 to 15 questions, about 20 minutes, answers at the back). Each wrong answer points to the chapter of the earlier volume that teaches it. Each volume ends with a milestone check of the same size: a learner who passes it goes on.
4. **The same pictures in every country.** The volumes use the methods that the four curricula of the Standards table share: the bar model of Singapore, which Japanese books call the tape diagram and Vietnamese books the line segment diagram; the number line; arrays for multiplication; area models for fractions and for algebra. A child who meets the method in a national textbook meets the same picture here.
5. **Written for translation.** The English text is translated into Vietnamese, Chinese and Japanese (D18), so the S volumes follow these rules. Units are metric; US customary units appear only in a short box for US readers. Money problems use whole units with the coin values 1, 2, 5, 10, 20, 50 and 100 and no named currency, so that the numbers stay right in every language; decimals come from lengths, masses and times, not from cents. S1 says that the number words of Chinese, Japanese and Vietnamese show the tens ("ten-three" for 13) and that English "thirteen" hides them. S4 reads big numbers in groups of three digits (English and Vietnamese) and in groups of four digits (the 万 and 億 of Chinese and Japanese). The translation uses the decimal mark of its language (a comma in Vietnamese) and the division sign that its schools use (":" in Vietnamese primary books); the figures take both from the language settings.
6. **Lean stays hidden at first.** The rules that a volume states are proved in the hidden Lean layer from S1 on (levels.md). "A computer checked this" boxes start in the middle volumes, and Lean boxes for readers start with S16 Euclidean Geometry.

### Where to start

A learner of any age takes the first row whose question they cannot answer with confidence, and starts at that volume. Each question takes a few minutes with pencil and paper. An adult who wants to restart mathematics often starts at S5 or S9; the "Are you ready?" test of that volume confirms the choice in 20 minutes.

| Can you do this without help? | If not, start at |
| --- | --- |
| Count 37 objects, and say which is more, 58 or 85 | S1 Numbers to 100 |
| 347 + 285 and 503 − 168 on paper | S2 Adding and Subtracting |
| 7 × 8 and 9 × 6 at once; 47 ÷ 5 with its remainder | S3 Multiplying and Dividing |
| 4,836 × 27 and 9,072 ÷ 36; read 3,040,500 aloud | S4 Big Numbers |
| 2/3 + 3/4, 2/3 × 3/4 and 2/3 ÷ 3/4 | S5 Fractions |
| 2.4 × 0.35, 1/8 as a decimal, and 15% of 80 | S6 Decimals and Percent |
| The area of a triangle with base 6 cm and height 5 cm, and of a circle of radius 10 cm | S7 Shapes, Area and Volume |
| The rule of 4, 7, 10, 13, ... as "3 × n + 1", and its 100th number | S8 Patterns, Rules and Data |
| A price goes from 80 to 92: the percent increase; a car at 60 km/h: the time for 150 km | S9 Ratio and Rate |
| −7 − (−3) and (−2/3) × (−9/4); the least common multiple of 12 and 18 | S10 Integers and Rational Numbers |
| Solve 3(x − 4) = 5x + 2 | S11 Expressions and Equations |
| The diagonal of a rectangle of 5 cm by 12 cm; the volume of a cylinder | S12 Geometry and Transformations |
| The median of 3, 8, 1, 9, 4, 7; the probability of two sixes with two dice | S13 Data and Chance |
| The line through (1, 2) and (3, 8); solve x + 2y = 7 and 3x − y = 7 together | S14 Linear Functions |
| Solve 2x² + 3x − 1 = 0 and say where the formula comes from | S15 Polynomials and Quadratic Equations |
| Prove that the base angles of an isosceles triangle are equal | S16 Euclidean Geometry |
| Sketch y = (x − 1)(x + 2)²; find the inverse of y = (2x + 1)/(x − 3) | S17 Functions and Graphs |
| Solve 3 · 2ˣ = 50 | S18 Exponentials and Logarithms |
| Prove the formula for sin(a + b); find the third side of a triangle with sides 5 and 7 and an angle of 60° between them | S19 Trigonometry |
| 1 + 3 + 9 + ... + 3¹⁰; prove 1 + 2 + ... + n = n(n + 1)/2 by induction | S20 Sequences and Series |
| The number of 5-card hands with exactly two aces; a test problem with Bayes' rule | S21 Counting and Probability |
| All cube roots of 8i; the angle between the vectors (1, 2, 2) and (2, 1, −2) | S23 Vectors and Complex Numbers |
| Sketch y = x²e⁻ˣ and the ellipse x²/9 + y²/4 = 1, and estimate the slope of y = 2ˣ at x = 0 | S24 Precalculus |
| All of the above | N1 Calculus, A1 Linear Algebra or F1 Proofs |

S22 Statistics is not on this list: it is not needed for the university volumes, and a learner reads it at any time after S21.

## Summary

| Code | Title | Level | Grades | Prerequisites | Pages |
| --- | --- | --- | --- | --- | --- |
| S1 | Numbers to 100 | elementary | 1 | none | 150 |
| S2 | Adding and Subtracting | elementary | 1, 2 | S1 | 170 |
| S3 | Multiplying and Dividing | elementary | 2, 3 | S2 | 200 |
| S4 | Big Numbers | elementary | 3, 4 | S3 | 200 |
| S5 | Fractions | elementary | 3, 4, 5 | S4 | 220 |
| S6 | Decimals and Percent | elementary | 4, 5 | S5 | 200 |
| S7 | Shapes, Area and Volume | elementary | 3, 4, 5 | S6 | 226 |
| S8 | Patterns, Rules and Data | elementary | 5 | S7 | 180 |
| S9 | Ratio and Rate | middle | 6, 7 | S8 | 260 |
| S10 | Integers and Rational Numbers | middle | 6, 7 | S8 | 240 |
| S11 | Expressions and Equations | middle | 6, 7, 8 | S9, S10 | 300 |
| S12 | Geometry and Transformations | middle | 7, 8 | S11 | 300 |
| S13 | Data and Chance | middle | 6, 7, 8 | S9 | 240 |
| S14 | Linear Functions | middle | 8 | S12, S13 | 300 |
| S15 | Polynomials and Quadratic Equations | high | 9 | S14 | 360 |
| S16 | Euclidean Geometry | high | 9, 10 | S15 | 380 |
| S17 | Functions and Graphs | high | 10, 11 | S15 | 340 |
| S18 | Exponentials and Logarithms | high | 10, 11 | S17 | 280 |
| S19 | Trigonometry | high | 10, 11 | S16, S17 | 340 |
| S20 | Sequences and Series | high | 11 | S18 | 280 |
| S21 | Counting and Probability | high | 11, 12 | S20 | 320 |
| S22 | Statistics | high | 11, 12 | S21 | 300 |
| S23 | Vectors and Complex Numbers | high | 11, 12 | S19, S20 | 320 |
| S24 | Precalculus | high | 12 | S21, S23 | 340 |

Totals: 24 volumes, 6,446 pages; by level: elementary 8 volumes, 1,546 pages; middle 6 volumes, 1,640 pages; high 10 volumes, 3,260 pages.

The graph is a chain through the elementary years (S1 to S8). In the middle years it splits into number (S9, S10), algebra and geometry (S11, S12) and data (S13), and joins again at S14. In high school, S15 opens two lines, geometry (S16) and functions (S17, S18, S20), which meet in trigonometry (S19) and in vectors and complex numbers (S23); counting (S21) and S23 meet in S24. S22 branches off S21 and is not in the closure of S24.

## Elementary

### S1 Numbers to 100

```yaml
code: S1
title: Numbers to 100
slug: numbers-to-100
level: elementary
grades: [1]
prereqs: []
pages: 150
msc: [97F]
status: released
```

**Why read it.** You will learn to count anything you see, and to read and write numbers up to 100. You will add and subtract small numbers in your head. Every later book in this series builds on these skills.

**Milestone.** You can count, read, write and compare any number up to 100, and you know every sum and difference within 20 without counting on your fingers.

**Chapters.** 1 How many are there?; 2 Zero, one, two, up to ten; 3 Which group has more?; 4 Ways to make ten; 5 Putting together: adding; 6 Taking away: subtracting; 7 Ten and some more: the numbers to 20; 8 Tens and ones; 9 How many is a hundred?; 10 Shapes all around us; 11 Longer, shorter, earlier, later.

**For parents and teachers.** The volume builds counting by matching one object to one word, the number line, the facts within 20 from "make ten", and the place value of tens and ones. The usual difficulties are counting an object twice, reading 13 as 31 (the English "teen" words hide the ten that Chinese, Japanese and Vietnamese number words show), and subtraction done only by counting back one at a time.

**Sources.** Singapore, *Primary Mathematics* 1A and 1B (Marshall Cavendish); Tokyo Shoseki, *Mathematics for Elementary School*, grade 1 (English edition, Global Education Resources, 2006); Wu, *Understanding Numbers in Elementary School Mathematics* (AMS, 2011), Part 1; Ma, *Knowing and Teaching Elementary Mathematics* (1999), chapter 1.

**Mathlib.** `Mathlib/Data/Nat` (order and arithmetic of ℕ), `Mathlib/Data/Nat/Digits` (place value: `Nat.digits`, `Nat.ofDigits`).

### S2 Adding and Subtracting

```yaml
code: S2
title: Adding and Subtracting
slug: adding-and-subtracting
level: elementary
grades: [1, 2]
prereqs: [S1]
pages: 170
msc: [97F]
status: released
```

**Why read it.** You will add and subtract big numbers on paper, step by step, and check that your answer is right. You will also measure lengths, read a clock and count money.

**Milestone.** You can add and subtract any two numbers up to 1000 in columns, with carrying and borrowing, and check the answer with the opposite operation.

**Chapters.** 1 Hundreds, tens and ones; 2 Counting to 1000 by ones, tens and hundreds; 3 Adding in your head: making tens again; 4 What if there are more than nine ones? Carrying; 5 Subtracting by breaking a ten; 6 Adding and subtracting in columns; 7 Is my answer right? Checking and estimating; 8 Stories with numbers: the bar model; 9 Centimetres and metres; 10 Coins and notes; 11 What time is it?; 12 Pictures that count: picture graphs.

**For parents and teachers.** The volume builds place value to 1000 and the column methods as a short way to write regrouping. The usual difficulties are taking the smaller digit from the larger in each column (52 − 17 = 45), zeros in the middle of a number (403 − 168), and the choice of the operation in a word problem; the bar model helps with the last one.

**Sources.** Singapore, *Primary Mathematics* 1B to 2B; Ma, *Knowing and Teaching Elementary Mathematics* (1999), chapter 1 (subtraction with regrouping); Wu, *Understanding Numbers in Elementary School Mathematics* (2011), chapters on the standard algorithms; Van de Walle, Karp and Bay-Williams, *Elementary and Middle School Mathematics: Teaching Developmentally*.

**Mathlib.** `Mathlib/Data/Nat/Digits`, `Mathlib/Algebra/Group` (commutative and associative laws), `Mathlib/Algebra/Order/Sub` (subtraction on ℕ and its laws).

### S3 Multiplying and Dividing

```yaml
code: S3
title: Multiplying and Dividing
slug: multiplying-and-dividing
level: elementary
grades: [2, 3]
prereqs: [S2]
pages: 200
msc: [97F]
status: released
```

**Why read it.** Multiplying is a fast way to add equal groups. You will learn the times tables with their patterns, share things fairly, and solve stories with all four operations.

**Milestone.** You know the times tables up to 10 × 10, you can divide with a remainder, and you can solve a two-step word problem with a bar model.

**Chapters.** 1 Equal groups; 2 Rows and columns: arrays; 3 The tables of 2, 5 and 10; 4 Why is 3 × 7 the same as 7 × 3?; 5 The tables of 3, 4, 6, 7, 8 and 9; 6 Sharing fairly: division; 7 What is left over? Remainders; 8 Multiplying a big number by a small one; 9 Counting squares: area; 10 Bar graphs; 11 Two-step stories.

**For parents and teachers.** The volume builds the meaning of multiplication as equal groups and as arrays, the commutative and distributive laws as pictures of arrays, and division as the inverse of multiplication. The usual difficulties are tables learned without their patterns (Japanese and Chinese children learn them as a chant, 九九, and the volume gives the chant and the pattern together), the two meanings of division (sharing and grouping), and what to do with a remainder in a story.

**Sources.** Singapore, *Primary Mathematics* 2A to 3B; Tokyo Shoseki, *Mathematics for Elementary School*, grades 2 and 3 (English edition, 2006); Wu, *Understanding Numbers in Elementary School Mathematics* (2011); Art of Problem Solving, *Beast Academy* 2 and 3.

**Mathlib.** `Mathlib/Data/Nat` (division with remainder: `Nat.div_add_mod`), `Mathlib/Algebra/Ring` (the distributive law), `Mathlib/Data/Nat/Digits`.

### S4 Big Numbers

```yaml
code: S4
title: Big Numbers
slug: big-numbers
level: elementary
grades: [3, 4]
prereqs: [S3]
pages: 200
msc: [97F]
status: released
```

**Why read it.** How many people live in your city? How far is the Moon? You will read and write numbers that large, and multiply and divide any whole numbers on paper.

**Milestone.** You can read, write, round and compare any whole number up to a million and beyond, and multiply and divide whole numbers by the long methods.

**Chapters.** 1 How big is a thousand? How big is a million?; 2 Reading big numbers in groups of digits; 3 About how many? Rounding; 4 Multiplying by 10, 100 and 1000; 5 Long multiplication; 6 Long division; 7 Which comes first? The order of operations; 8 Factors and multiples; 9 Prime numbers: numbers that do not break up; 10 Kilograms, litres and kilometres; 11 Estimate first, then compute.

**For parents and teachers.** The volume builds place value as powers of ten and the standard methods of multiplication and division, with the reason for each step. The usual difficulties are zeros in the quotient (816 ÷ 8 = 102), partial products written in the wrong column, and rounding a number that ends in 5. Chapter 2 teaches the groups of three digits of English and Vietnamese and the groups of four digits of Chinese and Japanese (万, 億), so that a child can read a number in either system.

**Sources.** Singapore, *Primary Mathematics* 3A to 5A; Wu, *Understanding Numbers in Elementary School Mathematics* (2011), the chapters on place value and the algorithms; Ma, *Knowing and Teaching Elementary Mathematics* (1999), chapter 2 (multi-digit multiplication); Art of Problem Solving, *Beast Academy* 4.

**Mathlib.** `Mathlib/Data/Nat/Digits`, `Mathlib/Algebra/Order/Round.lean` (rounding), `Mathlib/Data/Nat/Prime` (primes, `Nat.Prime`), `Mathlib/Data/Nat/Factorization`.

### S5 Fractions

```yaml
code: S5
title: Fractions
slug: fractions
level: elementary
grades: [3, 4, 5]
prereqs: [S4]
pages: 220
msc: [97F]
status: released
```

**Why read it.** Half a cake, three quarters of an hour, two thirds of the class: fractions are numbers too, and they sit between the whole numbers. You will learn to compute with them and to see why each rule works.

**Milestone.** You can compare, add, subtract, multiply and divide any two fractions, and show with a picture why each rule works.

**Chapters.** 1 Equal parts of a whole; 2 Fractions on the number line; 3 Same amount, different names: equivalent fractions; 4 Which is bigger, 3/4 or 5/7?; 5 Adding and subtracting with the same denominator; 6 Different denominators: finding a common one; 7 More than one whole: mixed numbers; 8 A fraction of a number; 9 A part of a part: multiplying fractions; 10 How many halves are in three? Dividing fractions; 11 Fraction stories with bar models.

**For parents and teachers.** The volume builds the fraction as one number, a point on the number line, and derives each rule from that picture. The usual difficulties are adding the numerators and the denominators (1/2 + 1/3 = 2/5), the belief that a larger denominator gives a larger fraction, and "invert and multiply" used without a reason; Ma's chapter 3 shows how teachers explain 1¾ ÷ ½.

**Sources.** Wu, *Understanding Numbers in Elementary School Mathematics* (2011), Part 2 (fractions); Ma, *Knowing and Teaching Elementary Mathematics* (1999), chapter 3; Singapore, *Primary Mathematics* 3B to 6A; Art of Problem Solving, *Beast Academy* 4 and 5.

**Mathlib.** `Mathlib/Data/Rat` (the rationals: `Rat.add_def`, `Rat.mul_def`), `Mathlib/Algebra/Order/Field` (comparison of fractions).

### S6 Decimals and Percent

```yaml
code: S6
title: Decimals and Percent
slug: decimals-and-percent
level: elementary
grades: [4, 5]
prereqs: [S5]
pages: 200
msc: [97F]
status: released
```

**Why read it.** Heights, race times and the prices in a shop use decimals. Sales and test scores use percent. You will compute with both and change from one form to another.

**Milestone.** You can add, subtract, multiply and divide decimals, change any fraction to a decimal or a percent and back, and find a percent of any amount.

**Chapters.** 1 Tenths and hundredths; 2 Where does the point go? Decimal places; 3 Comparing and rounding decimals; 4 Adding and subtracting decimals; 5 Multiplying decimals; 6 Dividing decimals; 7 Why does 1/3 never end? Repeating decimals; 8 Metres, centimetres and millimetres: the metric system; 9 Out of a hundred: percent; 10 Percent of an amount: discounts and scores; 11 Line graphs.

**For parents and teachers.** The volume builds decimals as fractions with denominators 10, 100 and 1000, so that every rule for decimals comes from a rule for fractions in S5. The usual difficulties are reading 0.25 as larger than 0.3 "because 25 is larger than 3", the belief that multiplication always makes a number larger (0.5 × 8), and percents above 100.

**Sources.** Wu, *Understanding Numbers in Elementary School Mathematics* (2011), the chapters on decimals and percent; Singapore, *Primary Mathematics* 4A to 6A; Tokyo Shoseki, *Mathematics for Elementary School*, grades 4 and 5 (English edition, 2006).

**Mathlib.** `Mathlib/Data/Rat`, `Mathlib/Algebra/Order/Floor` (the digits of a decimal through `Int.floor` and `Int.fract`); percent and units of measure have little support.

### S7 Shapes, Area and Volume

```yaml
code: S7
title: Shapes, Area and Volume
slug: shapes-area-and-volume
level: elementary
grades: [3, 4, 5]
prereqs: [S6]
pages: 226
msc: [97G]
status: released
```

**Why read it.** How much fence goes around a garden? How much paint covers a wall? How much water fills a tank? You will measure angles and find the size of flat shapes and of boxes.

**Milestone.** You can find the perimeter and the area of any figure made of rectangles, triangles and circles, and the volume of any box.

**Chapters.** 1 Points, lines and angles; 2 Measuring angles with a protractor; 3 Triangles and quadrilaterals: a family tree of shapes; 4 Folding and turning: symmetry; 5 How far around? Perimeter; 6 How many squares cover it? The area of a rectangle; 7 Cut and move: parallelograms, triangles and trapezoids; 8 How far around a circle?; 9 How much paint for a circle?; 10 Cubes and boxes: volume; 11 Unfolding a box: nets and surface area.

**For parents and teachers.** The volume builds angle as an amount of turn and area as the number of unit squares, and finds each area formula by cutting a figure and moving the pieces. The usual difficulties are mixing up perimeter and area, a height that falls outside an obtuse triangle, and the units cm, cm² and cm³. Chapters 8 and 9 measure π with string and with squares; its proof waits for S12.

**Sources.** Singapore, *Primary Mathematics* 3B to 6B; Tokyo Shoseki, *Mathematics for Elementary School*, grades 4 to 6 (English edition, 2006); Lang, *Basic Mathematics* (1971), the chapters on area and volume, for the adult who helps.

**Mathlib.** `Mathlib/Geometry/Euclidean/Angle/Unoriented`, `Mathlib/Geometry/Euclidean/Volume` (the area of a triangle: `Affine.Triangle.volume_eq_height_mul`), `Mathlib/MeasureTheory/Measure/Lebesgue` (the area of a rectangle and the volume of a box: `Real.volume_Icc`; the area of a disc in `VolumeOfBalls.lean`).

### S8 Patterns, Rules and Data

```yaml
code: S8
title: Patterns, Rules and Data
slug: patterns-rules-and-data
level: elementary
grades: [5]
prereqs: [S7]
pages: 180
msc: [97H, 97K]
status: released
```

**Why read it.** Many things follow a hidden rule. You will find the rule, write it with a letter (this is the start of algebra), and draw it on a grid. You will also tell stories with data and say how likely something is.

**Milestone.** You can write the rule of a growing pattern with a letter, use it to find the 100th step, and draw the rule as points on a grid.

**Chapters.** 1 What comes next?; 2 Growing patterns of dots and tiles; 3 A letter for a number; 4 Input, rule, output: tables; 5 Points on a grid; 6 Drawing a rule; 7 Find the missing number: equations with a box; 8 What is a fair share? The mean; 9 Which graph tells the story?; 10 Likely or unlikely?; 11 Puzzles with rules.

**For parents and teachers.** The volume builds the first algebra: a letter as a number that can change, and a rule as a link between two quantities (the Japanese course of study calls this "how things change together"). The usual difficulties are the step rule "add 3 each time" in place of the rule for the n-th step, "3n + 1", and a letter read as a label ("a" for apples) and not as a number.

**Sources.** Singapore, *Primary Mathematics* 5A to 6B (algebra and average); Art of Problem Solving, *Beast Academy* 5; Wu, *Understanding Numbers in Elementary School Mathematics* (2011), the chapter on the use of symbols; Tokyo Shoseki, *Mathematics for Elementary School*, grade 6 (English edition, 2006).

**Mathlib.** `Mathlib/Algebra/BigOperators` (sums), `Mathlib/Algebra/BigOperators/Expect.lean` (the mean of a finite list of numbers), `Mathlib/Data/Nat` (rules on ℕ).

## Middle

### S9 Ratio and Rate

```yaml
code: S9
title: Ratio and Rate
slug: ratio-and-rate
level: middle
grades: [6, 7]
prereqs: [S8]
pages: 260
msc: [97F, 97M]
status: released
```

**Why read it.** Recipes, maps, speeds, prices per kilogram and price changes all use ratios. This is the mathematics that adults use most often in daily life, and it is the bridge from arithmetic to algebra.

**Milestone.** You can solve any problem about ratios, rates and percent change, with a table, a double number line or the equation y = kx.

**Chapters.** 1 Three cups of flour for every two eggs: ratio; 2 Equal ratios and ratio tables; 3 Which is the better buy? Unit rates; 4 How fast? Speed, distance and time; 5 Double number lines; 6 Percent as a ratio; 7 Up and down: percent increase and decrease; 8 Money that grows: simple interest; 9 Proportional relationships: y = kx; 10 Maps and models: scale drawings; 11 More workers, less time: inverse proportion.

**For parents and teachers.** The volume builds multiplicative reasoning: two quantities that change by the same factor. The usual difficulties are additive reasoning ("add the same number to both"), percents of percents, and the belief that a rise of 10% and a fall of 10% cancel.

**Sources.** Rusczyk, Patrick and Boppana, *Prealgebra* (Art of Problem Solving, 2011), the chapters on ratios, rates and percents; Wu, *Teaching School Mathematics: Pre-Algebra* (AMS, 2016); Singapore, *Primary Mathematics* 6A and 6B; Lang, *Basic Mathematics* (1971).

**Mathlib.** `Mathlib/Algebra/Order/Field` (inequalities with quotients), `Mathlib/Data/Rat`; rates and units have little support, and the hidden layer states them as facts about ℚ.

### S10 Integers and Rational Numbers

```yaml
code: S10
title: Integers and Rational Numbers
slug: integers-and-rational-numbers
level: middle
grades: [6, 7]
prereqs: [S8]
pages: 240
msc: [97F]
status: released
```

**Why read it.** Temperatures below zero, debts and depths under the sea need numbers less than zero. You will learn the rules for negative numbers and, for the first time, the reasons why the rules must be so.

**Milestone.** You can add, subtract, multiply and divide any two rational numbers, positive or negative, and explain why (−1) × (−1) = 1.

**Chapters.** 1 Below zero; 2 Opposites and absolute value; 3 Adding on the number line; 4 Subtracting is adding the opposite; 5 Why is minus times minus plus?; 6 Dividing with signs; 7 Every number is a product of primes; 8 Greatest common divisor and least common multiple; 9 Negative fractions and decimals: the rational numbers; 10 Powers and the order of operations; 11 Four quadrants: the full coordinate plane.

**For parents and teachers.** The volume builds the integers and the rationals as the number line made symmetric, and derives the rules of signs from the laws of arithmetic (the distributive law forces (−1) × (−1) = 1). The usual difficulties are −3 − 5, −(−4), the difference between (−3)² and −3², and the sign of a quotient.

**Sources.** Wu, *Rational Numbers to Linear Equations* (AMS, 2020), Part 1; Rusczyk, Patrick and Boppana, *Prealgebra* (2011); Lang, *Basic Mathematics* (1971), chapter 1; Kodaira (ed.), *Japanese Grade 7 Mathematics* (UCSMP, 1992).

**Mathlib.** `Mathlib/Data/Int`, `Mathlib/Data/Rat`, `Mathlib/Algebra/Order/Group/Abs.lean` (absolute value), `Mathlib/Data/Nat/Factorization` (prime factorization), `Mathlib/Data/Nat/GCD`.

### S11 Expressions and Equations

```yaml
code: S11
title: Expressions and Equations
slug: expressions-and-equations
level: middle
grades: [6, 7, 8]
prereqs: [S9, S10]
pages: 300
msc: [97H]
status: released
```

**Why read it.** You will turn a word problem into an equation, and solve the equation by steps that always work. After this volume, a problem that took a page of trial and error takes three lines.

**Milestone.** You can solve any linear equation in one unknown, with the unknown on both sides and with fractions and brackets, and any linear inequality, and check the answer.

**Chapters.** 1 Letters that stand for numbers; 2 Writing expressions from words; 3 Like terms and the distributive law; 4 When are two expressions the same?; 5 Balance scales: what is an equation?; 6 Undo it: one-step and two-step equations; 7 Unknowns on both sides; 8 Equations with fractions and brackets; 9 Word problems into equations; 10 When is it bigger? Inequalities; 11 Formulas: solving for one letter; 12 No solution, one solution, every number.

**For parents and teachers.** The volume builds the equation as a statement that is true for some numbers and false for others, and each step of a solution as a move that keeps the set of solutions. The usual difficulties are "=" read as "the answer is", sign errors when a term moves across the equal sign, and an inequality multiplied by a negative number without turning the sign.

**Sources.** Gelfand and Shen, *Algebra* (Birkhäuser, 1993); Rusczyk, *Introduction to Algebra* (Art of Problem Solving, 2007), chapters 1 to 7; Wu, *Rational Numbers to Linear Equations* (2020), Part 2; Kodaira (ed.), *Japanese Grade 7 Mathematics* (1992).

**Mathlib.** `Mathlib/Algebra/Ring` (the laws used to rewrite expressions), `Mathlib/Algebra/Order/Field` (linear inequalities), `Mathlib/Tactic/Ring` and `Mathlib/Tactic/Linarith` (the tactics that check each step in the hidden layer).

### S12 Geometry and Transformations

```yaml
code: S12
title: Geometry and Transformations
slug: geometry-and-transformations
level: middle
grades: [7, 8]
prereqs: [S11]
pages: 300
msc: [97G]
status: released
```

**Why read it.** You will slide, flip, turn and stretch shapes, find out why the angles of a triangle add up to 180°, prove the Pythagorean theorem with a picture, and measure distances that you cannot walk.

**Milestone.** You can prove the Pythagorean theorem by cutting and moving squares, and use it, with square roots, to find any distance in the plane and in a box.

**Chapters.** 1 Angles at a crossing and on parallel lines; 2 Why do the angles of a triangle add up to 180°?; 3 Building triangles with ruler and compass; 4 Slides, flips and turns; 5 Same shape, same size: congruence; 6 Same shape, different size: similarity and scale; 7 Squares and square roots; 8 Is √2 a fraction?; 9 The Pythagorean theorem; 10 Distance in the coordinate plane; 11 Prisms and cylinders; 12 Cones and spheres.

**For parents and teachers.** The volume builds the first proofs in words, from facts about parallel lines to the angle sum and to Pythagoras; S16 later rebuilds the same results from axioms. The usual difficulties are a picture taken as a proof of a general claim, corresponding and alternate angles mixed up, a² + b² = c² used for a triangle that has no right angle, and √(a² + b²) written as a + b.

**Sources.** Jacobs, *Geometry: Seeing, Doing, Understanding* (3rd ed., 2003), the first chapters; Kiselev, *Kiselev's Geometry, Book I: Planimetry* (adapted by Givental, 2006); Rusczyk, Patrick and Boppana, *Prealgebra* (2011), the chapters on geometry and square roots; Kodaira (ed.), *Japanese Grade 8 Mathematics* and *Japanese Grade 9 Mathematics* (UCSMP, 1992).

**Mathlib.** `Mathlib/Geometry/Euclidean/Triangle.lean` (the angle sum: `EuclideanGeometry.angle_add_angle_add_angle_eq_pi`), `Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean` (Pythagoras: `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two`), `Mathlib/NumberTheory/Real/Irrational.lean` (`irrational_sqrt_two`), `Mathlib/MeasureTheory/Measure/Lebesgue/VolumeOfBalls.lean` (the volume of a ball).

### S13 Data and Chance

```yaml
code: S13
title: Data and Chance
slug: data-and-chance
level: middle
grades: [6, 7, 8]
prereqs: [S9]
pages: 240
msc: [97K]
status: released
```

**Why read it.** You will ask a question, collect data, and find the story in the numbers. You will also learn how likely an event is, and check your answer with an experiment.

**Milestone.** You can find the probability of any event built from two or three stages of equally likely outcomes, with a tree or a table, and check it with an experiment.

**Chapters.** 1 Asking a question that data can answer; 2 Dot plots and histograms; 3 The middle of the data: mean, median and mode; 4 How spread out? Range and quartiles; 5 Box plots: comparing two groups; 6 What can a small sample tell about a large group?; 7 How likely? Probability from 0 to 1; 8 Experiments: when does the frequency settle down?; 9 Trees and tables: two stages; 10 Fair games and unfair games.

**For parents and teachers.** The volume builds the ideas of variability and of probability as a long-run frequency and as a ratio of equally likely cases. The usual difficulties are the mean used where an outlier makes the median better, the belief that a coin "owes" a head after five tails, and outcomes treated as equally likely when they are not (the sums of two dice).

**Sources.** Freedman, Pisani and Purves, *Statistics* (4th ed., 2007), Parts 1 and 2; Rusczyk, Patrick and Boppana, *Prealgebra* (2011), the chapters on statistics and probability; Kodaira (ed.), *Japanese Grade 8 Mathematics* (1992), the chapter on probability.

**Mathlib.** `Mathlib/Probability/UniformOn.lean` (equally likely outcomes: `ProbabilityTheory.uniformOn`), `Mathlib/Probability/ProbabilityMassFunction`, `Mathlib/Algebra/BigOperators/Expect.lean` (the mean); the median and quartiles have little support.

### S14 Linear Functions

```yaml
code: S14
title: Linear Functions
slug: linear-functions
level: middle
grades: [8]
prereqs: [S12, S13]
pages: 300
msc: [97H]
status: released
```

**Why read it.** A taxi fare, a phone plan and a burning candle follow straight-line rules. You will read and write these rules, draw them, and solve two equations at once to find where two rules agree.

**Milestone.** You can find the equation of the line through any two points, and solve any system of two linear equations in two unknowns by a graph, by substitution or by elimination.

**Chapters.** 1 What is a function? Rules, tables and graphs; 2 How steep? Slope from similar triangles; 3 The equation y = mx + b; 4 The line through two points; 5 Parallel and perpendicular lines; 6 Two conditions at once: systems of equations; 7 Solving by substitution; 8 Solving by elimination; 9 Lines through data: scatter plots and trend lines; 10 Which plan is cheaper? Models with lines; 11 Regions in the plane: linear inequalities.

**For parents and teachers.** The volume builds the function as a dependence of one quantity on another, and the slope as a constant rate, proved constant by the similar triangles of S12. The usual difficulties are rise and run swapped, the two intercepts mixed up, and systems with no solution or with infinitely many.

**Sources.** Gelfand, Glagoleva and Kirillov, *The Method of Coordinates* (Birkhäuser, 1990); Rusczyk, *Introduction to Algebra* (2007), the chapters on lines and systems; Wu, *Rational Numbers to Linear Equations* (2020), Part 3; Kodaira (ed.), *Japanese Grade 8 Mathematics* (1992).

**Mathlib.** `Mathlib/LinearAlgebra/AffineSpace/Slope.lean` (`slope`), `Mathlib/LinearAlgebra/Matrix/NonsingularInverse.lean` (the inverse of a 2 by 2 matrix, for the hidden proof of the elimination formulas), `Mathlib/Tactic/Linarith`.

## High

### S15 Polynomials and Quadratic Equations

```yaml
code: S15
title: Polynomials and Quadratic Equations
slug: polynomials-and-quadratic-equations
level: high
grades: [9]
prereqs: [S14]
pages: 360
msc: [97H]
status: released
```

**Why read it.** Throw a ball and its path is a parabola. Quadratic equations answer the questions that linear ones cannot: the side of a field from its area, the highest point of a throw, the best price. This volume finishes the first course of algebra.

**Milestone.** You can solve any quadratic equation by factoring, by completing the square or by the formula, prove the formula, and read the number of real solutions from the discriminant.

**Chapters.** 1 From 2³ to 2⁰ and 2⁻³: the laws of exponents; 2 Square roots and surds; 3 Adding and multiplying polynomials; 4 Special products: (a + b)² and (a + b)(a − b); 5 Factoring: multiplication undone; 6 When is a product zero? Solving by factoring; 7 Completing the square; 8 The quadratic formula and the discriminant; 9 Parabolas: the graph of y = ax² + bx + c; 10 Highest and lowest: problems of maximum and minimum; 11 The sum and the product of the roots; 12 A line meets a parabola: systems with a quadratic.

**For parents and teachers.** The volume builds algebra as a chain of reasons: each step of a computation follows from a law of arithmetic, and the quadratic formula is proved, not given. The usual difficulties are (a + b)² written as a² + b², a division by an unknown that can be zero (which loses a root), and the sign of the discriminant.

**Sources.** Gelfand and Shen, *Algebra* (1993); Rusczyk, *Introduction to Algebra* (2007), chapters 8 to 16; Jacobs, *Elementary Algebra* (1979); Kodaira (ed.), *Japanese Grade 9 Mathematics* (UCSMP, 1992).

**Mathlib.** `Mathlib/Algebra/QuadraticDiscriminant.lean` (`quadratic_eq_zero_iff`, `discrim`), `Mathlib/Algebra/Polynomial`, `Mathlib/Data/Real/Sqrt.lean`, `Mathlib/Algebra/GroupWithZero` (integer powers).

### S16 Euclidean Geometry

```yaml
code: S16
title: Euclidean Geometry
slug: euclidean-geometry
level: high
grades: [9, 10]
prereqs: [S15]
pages: 380
msc: [97G]
status: released
```

**Why read it.** Geometry is where people first learned to prove. You will build chains of reasons from a few axioms to theorems that surprise you, such as the fact that the three altitudes of every triangle meet in one point.

**Milestone.** You can prove a geometry theorem from the axioms and the earlier theorems, in two columns or in prose: the congruence criteria, the angle sum of a triangle, the similarity theorems, the inscribed angle theorem and the Pythagorean theorem.

**Chapters.** 1 What is a proof? Axioms, definitions and theorems; 2 Congruent triangles: SAS, ASA and SSS; 3 Parallel lines and the angle sum, now with proof; 4 Isosceles triangles and the perpendicular bisector; 5 Parallelograms and the midpoint theorem; 6 Similar triangles and the intercept theorem; 7 Pythagoras proved three ways; 8 Circles: chords, tangents and the inscribed angle; 9 Why do three lines meet in one point? The centres of a triangle; 10 Area from rectangles to any polygon; 11 What can ruler and compass do? Constructions; 12 Coordinates prove it too.

**For parents and teachers.** The volume builds proof as the centre of mathematics; it is the first volume with Lean boxes for the reader, with a reading guide. The usual difficulties are a proof that assumes what it must prove, a claim read from the picture, a theorem confused with its converse, and congruent triangles named with the vertices out of order.

**Sources.** Kiselev, *Kiselev's Geometry, Book I: Planimetry* (adapted by Givental, 2006); Jacobs, *Geometry: Seeing, Doing, Understanding* (3rd ed., 2003); Hadamard, *Lessons in Plane Geometry* (AMS, 2008); Rusczyk, *Introduction to Geometry* (Art of Problem Solving, 2006).

**Mathlib.** `Mathlib/Geometry/Euclidean` (`Congruence.lean`, `Similarity.lean`, `Triangle.lean`, `Circumcenter.lean`, `Altitude.lean`, `Angle/Sphere.lean` for the inscribed angle, `Sphere/` for chords, tangents and power of a point), `Mathlib/LinearAlgebra/AffineSpace` (`Midpoint.lean`, `Ceva.lean`). Mathlib builds geometry in Euclidean affine spaces, not from axioms of Hilbert's kind: the hidden layer proves the axioms of the book as theorems about the plane `EuclideanSpace ℝ (Fin 2)`, and then proves each theorem of the book.

### S17 Functions and Graphs

```yaml
code: S17
title: Functions and Graphs
slug: functions-and-graphs
level: high
grades: [10, 11]
prereqs: [S15]
pages: 340
msc: [97H, 97I]
status: released
```

**Why read it.** Functions are the language of science. You will see a formula as a picture, change the picture by changing the formula, and read the roots and the shape of a graph from its formula.

**Milestone.** You can sketch the graph of any polynomial or rational function from its formula (roots, signs, end behaviour and asymptotes), and find the inverse of a function where it exists.

**Chapters.** 1 A function is a machine: domain and range; 2 Moving graphs: shifts, stretches and reflections; 3 Symmetry of graphs: even and odd functions; 4 Absolute value and functions in pieces; 5 Machines in a row: composition; 6 A machine run backwards: inverse functions; 7 Dividing polynomials; 8 The remainder theorem and the factor theorem; 9 Which fractions can be roots?; 10 Graphs of polynomials: roots, signs and ends; 11 Rational functions and asymptotes; 12 Solving inequalities with a sign chart.

**For parents and teachers.** The volume builds the function as an object that can be moved, combined and inverted. The usual difficulties are f(x + h) taken as f(x) + f(h), f⁻¹ confused with 1/f, a shift that seems to go the wrong way (the graph of f(x − 2) moves to the right), and a common factor cancelled without noting the hole in the graph.

**Sources.** Gelfand, Glagoleva and Shnol, *Functions and Graphs* (Birkhäuser, 1990); Rusczyk and Crawford, *Intermediate Algebra* (Art of Problem Solving, 2008); Kodaira (ed.), *Mathematics 1: Japanese Grade 10* (AMS, 1996).

**Mathlib.** `Mathlib/Logic/Function` (composition and inverses), `Mathlib/Algebra/Polynomial` (`Div.lean`: the factor theorem `Polynomial.mul_divByMonic_eq_iff_isRoot`; `Roots.lean`), `Mathlib/RingTheory/Polynomial/RationalRoot.lean` (the rational root theorem: `num_dvd_of_is_root`).

### S18 Exponentials and Logarithms

```yaml
code: S18
title: Exponentials and Logarithms
slug: exponentials-and-logarithms
level: high
grades: [10, 11]
prereqs: [S17]
pages: 280
msc: [97I]
status: released
```

**Why read it.** Bacteria, savings, radioactive atoms and viral videos grow or shrink by multiplying. Logarithms turn multiplication into addition, and they answer the question "how long until it doubles?"

**Milestone.** You can solve any equation of the form a · bˣ = c with logarithms, and model growth and decay with the right exponential function.

**Chapters.** 1 Rice on a chessboard: doubling; 2 Roots and fractional exponents; 3 What is 2 to the power √2? Real exponents; 4 Exponential functions and their graphs; 5 Money that grows on itself: compound interest; 6 The number e; 7 Which power? Logarithms; 8 The laws of logarithms; 9 Solving exponential equations; 10 Half-lives and doubling times; 11 Scales that multiply: decibels, pH and earthquake magnitudes.

**For parents and teachers.** The volume builds the exponential function from integer powers to real powers, and the logarithm as its inverse. The number e appears as the value that compound interest approaches; its definition by a limit has its home in N1. The usual difficulties are log(a + b) taken as log a + log b, the cube root of a negative number written as a fractional power, and exponential growth confused with the growth of a power such as x².

**Sources.** Axler, *Precalculus: A Prelude to Calculus* (2nd ed., Wiley, 2013), the chapters on exponents and logarithms; Simmons, *Precalculus Mathematics in a Nutshell* (1981); Maor, *e: The Story of a Number* (1994); Rusczyk and Crawford, *Intermediate Algebra* (2008).

**Mathlib.** `Mathlib/Analysis/SpecialFunctions/Pow` (real powers, `Real.rpow`), `Mathlib/Analysis/SpecialFunctions/Log` (`Real.log`, `Real.logb` in `Base.lean`), `Mathlib/Analysis/SpecialFunctions/Exp.lean`.

### S19 Trigonometry

```yaml
code: S19
title: Trigonometry
slug: trigonometry
level: high
grades: [10, 11]
prereqs: [S16, S17]
pages: 340
msc: [97G, 97I]
status: released
```

**Why read it.** You will measure the height of a mountain and the distance to a ship without going there, and describe every wave and every rotation with two functions, sine and cosine.

**Milestone.** You can prove the addition formulas for sine and cosine, solve any triangle with the law of sines and the law of cosines, and solve the basic trigonometric equations.

**Chapters.** 1 Similar right triangles: sine, cosine and tangent; 2 The angles 30°, 45° and 60°; 3 Heights and distances; 4 The law of sines and the law of cosines; 5 Around the circle: angles of any size; 6 Radians: angles measured by arcs; 7 Waves: the graphs of sine and cosine; 8 sin² + cos² = 1 and other identities; 9 The addition formulas; 10 Double angles and half angles; 11 Inverse trigonometric functions; 12 Solving trigonometric equations.

**For parents and teachers.** The volume builds sine and cosine first as ratios in similar triangles (from S16) and then as coordinates on the unit circle (from S17). The usual difficulties are a calculator in degrees when the problem uses radians, sin(a + b) taken as sin a + sin b, sin⁻¹ confused with 1/sin, solutions lost outside the first period, and the two triangles of the case "two sides and an angle not between them".

**Sources.** Gelfand and Saul, *Trigonometry* (Birkhäuser, 2001); Axler, *Precalculus* (2013), the chapters on trigonometry; Lang, *Basic Mathematics* (1971); Kodaira (ed.), *Mathematics 1: Japanese Grade 10* (1996).

**Mathlib.** `Mathlib/Analysis/SpecialFunctions/Trigonometric` (`Basic.lean`: `Real.sin_add`, `Real.cos_add`, `Real.sin_sq_add_cos_sq`; `Inverse.lean`: `Real.arcsin`), `Mathlib/Geometry/Euclidean/Triangle.lean` (the law of cosines `EuclideanGeometry.law_cos` and the law of sines).

### S20 Sequences and Series

```yaml
code: S20
title: Sequences and Series
slug: sequences-and-series
level: high
grades: [11]
prereqs: [S18]
pages: 280
msc: [97I]
status: released
```

**Why read it.** Savings plans, loans and the growth of populations follow sequences. You will also meet the infinite for the first time: can infinitely many numbers add up to a finite number?

**Milestone.** You can sum any arithmetic or geometric series, find the sum of an infinite geometric series, and prove a formula for every n by induction.

**Chapters.** 1 Number patterns and their rules; 2 The same step: arithmetic sequences; 3 How did Gauss add 1 + 2 + ... + 100?; 4 The same factor: geometric sequences; 5 Sums of geometric sequences: savings and loans; 6 Sigma notation; 7 Each term from the one before: recursion and the Fibonacci numbers; 8 The domino principle: proof by induction; 9 Sums of squares and cubes; 10 Can an infinite sum be finite?; 11 Infinite geometric series.

**For parents and teachers.** The volume builds sequences as functions on the whole numbers, the closed sums, and the first proofs by induction. Chapters 10 and 11 treat infinite sums by the explicit bound for a geometric series; limits in general have their home in N1. The usual difficulties are an index off by one (the number of terms from a to b is b − a + 1), an induction step that assumes what it must prove, a forgotten base case, and a geometric series with ratio 1 or more summed by the formula.

**Sources.** Gelfand and Shen, *Algebra* (1993), the chapters on progressions; Rusczyk and Crawford, *Intermediate Algebra* (2008), the chapters on sequences, series and induction; Sominskii, *The Method of Mathematical Induction* (Little Mathematics Library, 1961).

**Mathlib.** `Mathlib/Algebra/BigOperators` (`Intervals.lean`: `Finset.sum_range_id_mul_two`), `Mathlib/Algebra/Ring/GeomSum.lean` (`geom_sum_eq`), `Mathlib/Analysis/SpecificLimits/Basic.lean` (`tsum_geometric_of_lt_one`), `Mathlib/Data/Nat/Fib`.

### S21 Counting and Probability

```yaml
code: S21
title: Counting and Probability
slug: counting-and-probability
level: high
grades: [11, 12]
prereqs: [S20]
pages: 320
msc: [97K]
status: released
```

**Why read it.** How many passwords of eight characters are there? How many ways to seat ten guests? What does a positive medical test tell you? Counting answers the first questions, and probability the last.

**Milestone.** You can count arrangements and selections with permutations and combinations, expand (a + b)ⁿ by the binomial theorem, and compute probabilities with conditional probability, Bayes' rule and the binomial distribution.

**Chapters.** 1 Make a list, then multiply: the multiplication principle; 2 Arrangements: permutations and n!; 3 Choosing: combinations; 4 Pascal's triangle; 5 The binomial theorem; 6 Count what you do not want: complements and inclusion-exclusion; 7 Probability with equally likely outcomes; 8 When one event tells about another: conditional probability; 9 Independent events; 10 Bayes' rule and the medical test; 11 Random variables and expected value; 12 The binomial distribution.

**For parents and teachers.** The volume builds counting as the art of a good bijection, and probability with conditional probability as its main tool. The usual difficulties are deciding whether order matters, counting the same case twice, P(A | B) confused with P(B | A), and independent events confused with disjoint ones.

**Sources.** Patrick, *Introduction to Counting and Probability* (Art of Problem Solving, 2005); Mosteller, *Fifty Challenging Problems in Probability with Solutions* (1965); Freedman, Pisani and Purves, *Statistics* (4th ed., 2007), Part 4.

**Mathlib.** `Mathlib/Data/Nat/Choose` (`Sum.lean`: `add_pow`), `Mathlib/Data/Nat/Factorial`, `Mathlib/Combinatorics/Enumerative/InclusionExclusion.lean`, `Mathlib/Probability/ConditionalProbability.lean` (`ProbabilityTheory.cond`, Bayes' rule `ProbabilityTheory.cond_eq_inv_mul_cond_mul`), `Mathlib/Probability/ProbabilityMassFunction/Binomial.lean`.

### S22 Statistics

```yaml
code: S22
title: Statistics
slug: statistics
level: high
grades: [11, 12]
prereqs: [S21]
pages: 300
msc: [97K]
status: released
```

**Why read it.** Polls, medical trials, sports and science make claims from data. You will learn when the data supports a claim and when it does not, and how sure you can be.

**Milestone.** You can compute and explain a confidence interval for a proportion or a mean, test a simple hypothesis, and fit and judge a least-squares line.

**Chapters.** 1 Who was asked? Studies and experiments; 2 Describing a distribution; 3 The standard deviation; 4 The normal curve; 5 z-scores and percentiles; 6 Correlation; 7 The least-squares line; 8 Samples vary: sampling distributions; 9 How sure are we? Confidence intervals; 10 Is it chance? Tests of significance; 11 Mistakes with statistics.

**For parents and teachers.** The volume builds statistical reasoning: the design of a study, the variation of a sample, and the size of a chance effect. The normal curve is used and drawn, and its derivation waits for P1. The usual difficulties are correlation read as cause, a p-value read as the probability that the hypothesis is true, a biased sample, and the two standard deviations of a sample and of a population.

**Sources.** Freedman, Pisani and Purves, *Statistics* (4th ed., 2007); Moore, McCabe and Craig, *Introduction to the Practice of Statistics* (W. H. Freeman); Huff, *How to Lie with Statistics* (1954).

**Mathlib.** `Mathlib/Probability/Moments/Variance.lean` (`ProbabilityTheory.variance`), `Mathlib/Probability/Moments/Covariance.lean`, `Mathlib/Probability/Distributions/Gaussian`, `Mathlib/Probability/CentralLimitTheorem.lean`; confidence intervals, tests and least squares have little support, and the hidden layer proves their algebraic facts (the least-squares line minimizes the sum of squares) directly.

### S23 Vectors and Complex Numbers

```yaml
code: S23
title: Vectors and Complex Numbers
slug: vectors-and-complex-numbers
level: high
grades: [11, 12]
prereqs: [S19, S20]
pages: 320
msc: [97G, 97H]
status: released
```

**Why read it.** Forces, velocities and moves in the plane are arrows that add. Complex numbers make every polynomial equation solvable and turn a rotation into a multiplication. Both are the first tools of physics and engineering.

**Milestone.** You can compute with vectors in the plane and in space, with the dot product for lengths and angles, and find all n-th roots of any complex number with De Moivre's formula.

**Chapters.** 1 Arrows that add: vectors in the plane; 2 Vectors in coordinates; 3 The dot product and the angle between two vectors; 4 Lines in vector form; 5 Vectors in space; 6 A number whose square is −1; 7 The complex plane; 8 Turn and stretch: the polar form; 9 De Moivre's formula; 10 Roots of unity and regular polygons; 11 Every polynomial has a root.

**For parents and teachers.** The volume builds vectors as quantities with size and direction and complex numbers as points of the plane that multiply. Chapter 11 states the fundamental theorem of algebra with a picture of the winding argument; its proof is in a later volume. The usual difficulties are a vector confused with a point, the dot product taken as a vector, √(−4) · √(−9) computed as √36, and the range of the argument.

**Sources.** Gelfand, Glagoleva and Kirillov, *The Method of Coordinates* (1990); Andreescu and Andrica, *Complex Numbers from A to ... Z* (Birkhäuser, 2006), chapters 1 and 2; Kodaira (ed.), *Algebra and Geometry: Japanese Grade 11* (AMS, 1996); Rusczyk, *Precalculus* (Art of Problem Solving, 2009), the chapters on vectors and complex numbers.

**Mathlib.** `Mathlib/Analysis/InnerProductSpace` (the dot product, the Cauchy-Schwarz inequality, `PiL2.lean` for `EuclideanSpace`), `Mathlib/Data/Complex`, `Mathlib/Analysis/Complex/Trigonometric.lean` (De Moivre: `Complex.cos_add_sin_mul_I_pow`), `Mathlib/Analysis/SpecialFunctions/Complex/Arg.lean`, `Mathlib/RingTheory/RootsOfUnity`, `Mathlib/Analysis/Complex/Polynomial/Basic.lean` (`Complex.exists_root`).

### S24 Precalculus

```yaml
code: S24
title: Precalculus
slug: precalculus
level: high
grades: [12]
prereqs: [S21, S23]
pages: 340
msc: [97I, 97G]
status: released
```

**Why read it.** This volume brings all the tools of school together and makes you ready for calculus. You meet the conic sections and the curves of polar coordinates, and you see, with numbers and pictures, the two questions that calculus answers: how steep is a curve, and how large is the area under it?

**Milestone.** You can take any function built from polynomials, roots, exponentials, logarithms and trigonometric functions, find its domain, sketch its graph, solve its equations and inequalities, and estimate the slope of its graph at a point and the area under it: the toolkit that N1 Calculus assumes.

**Chapters.** 1 Twelve functions to know by sight; 2 New functions from old: sums, products, quotients and compositions; 3 Inequalities: absolute values and the mean inequality; 4 Slicing a cone: circles, ellipses, parabolas and hyperbolas; 5 Focus and directrix: why a dish reflects to one point; 6 Curves drawn in time: parametric equations; 7 Polar coordinates and polar curves; 8 Where does a sequence go?; 9 How steep is a curve? Slopes of secant lines; 10 How much area is under a curve? Adding rectangles; 11 Which function fits? Models from data and from laws; 12 Ready for calculus.

**For parents and teachers.** The volume is the capstone of the shelf: it joins functions, trigonometry, vectors, complex numbers and the binomial theorem (used in chapter 9 to expand (x + h)ⁿ). Chapters 8 to 10 work with numbers, tables and pictures only; the limit, the derivative and the integral have their home in N1. The usual difficulties are domain errors (a logarithm of a negative number, a division by zero), the signs in the equations of the conics, and points of a polar curve with a negative radius.

**Sources.** Axler, *Precalculus: A Prelude to Calculus* (2nd ed., 2013); Simmons, *Precalculus Mathematics in a Nutshell* (1981); Rusczyk, *Precalculus* (Art of Problem Solving, 2009); Wu, *Pre-Calculus, Calculus, and Beyond* (AMS, 2020).

**Mathlib.** `Mathlib/Analysis/MeanInequalities.lean` (`Real.geom_mean_le_arith_mean2_weighted`), `Mathlib/Analysis/SpecialFunctions/PolarCoord.lean`, `Mathlib/Analysis/SpecificLimits/Basic.lean`, `Mathlib/Analysis/SpecialFunctions/Trigonometric`; the conic sections have little support, and the hidden layer proves their focus and directrix properties by computation in ℝ².

## Standards

The table maps each volume to the school years in which four curricula teach its main content. The curricula place single topics in different years, so each cell is a guide and not a promise: one or two chapters of a volume may come a year earlier or later in a given country. The volumes are ordered for a learner who reads them in sequence, and a learner who follows a national school can read the volumes beside the school year in this table.

Notation of the cells:

- **US**: the Common Core State Standards for Mathematics (2010). K and grades 1 to 8; for high school, the courses of the traditional pathway of its Appendix A (Algebra I, usually year 9; Geometry, year 10; Algebra II, year 11), and "(+)" for the standards beyond them, usually taught in a precalculus course in year 12.
- **Singapore**: the national syllabuses of the Ministry of Education. P1 to P6 (primary, school years 1 to 6), Sec 1 to Sec 4 (secondary, years 7 to 10; "A Math" is Additional Mathematics, Sec 3 and Sec 4), JC1 and JC2 (junior college, H2 Mathematics, years 11 and 12).
- **Japan**: the Course of Study (2017 for elementary and junior high school, 2018 for senior high school). E1 to E6 (elementary, years 1 to 6), J1 to J3 (junior high, years 7 to 9), and the senior high courses Math I and Math A (usually year 10), Math II and Math B (usually year 11), Math C (years 11 to 12) and Math III (year 12).
- **Vietnam**: the general education program of 2018 (Chương trình giáo dục phổ thông 2018). Grades 1 to 5 (primary), 6 to 9 (lower secondary), 10 to 12 (upper secondary).

| Volume | US (CCSS) | Singapore | Japan | Vietnam |
| --- | --- | --- | --- | --- |
| S1 Numbers to 100 | K to 1 | P1 | E1 | 1 |
| S2 Adding and Subtracting | 1 to 3 | P1 to P2 | E1 to E3 | 1 to 3 |
| S3 Multiplying and Dividing | 2 to 3 | P1 to P3 | E2 to E3 | 2 to 3 |
| S4 Big Numbers | 3 to 5 | P3 to P5 | E3 to E5 | 3 to 4; primes in 6 |
| S5 Fractions | 3 to 6 | P2 to P6 | E2 to E6 | 3 to 5 |
| S6 Decimals and Percent | 4 to 6 | P4 to P6 | E3 to E6 | 5 |
| S7 Shapes, Area and Volume | 3 to 6; circles in 7 | P3 to P6 | E2 to E6 | 2 to 5 |
| S8 Patterns, Rules and Data | 4 to 6 | P4 to P6 | E4 to E6 | 4 to 5 |
| S9 Ratio and Rate | 6 to 7 | P5 to Sec 2 | E5 to J1 | 5 to 7 |
| S10 Integers and Rational Numbers | 6 to 7 | Sec 1 | J1 | 6 to 7 |
| S11 Expressions and Equations | 6 to 8 | P6 to Sec 2 | E6 to J2 | 7 to 9 |
| S12 Geometry and Transformations | 7 to 8 | Sec 1 to Sec 2 | E6 to J3 | 6 to 9 |
| S13 Data and Chance | 6 to 8 | P6 to Sec 2 | E6 to J2 | 6 to 9 |
| S14 Linear Functions | 8 | Sec 1 to Sec 2 | J1 to J2 | 8 to 9 |
| S15 Polynomials and Quadratic Equations | Algebra I | Sec 2 to Sec 3 | J3, Math I | 8 to 10 |
| S16 Euclidean Geometry | Geometry | Sec 2 to Sec 4 | J2 to J3, Math A | 7 to 9 |
| S17 Functions and Graphs | Algebra II | Sec 3 to JC1 | Math I, Math II | 10 to 12 |
| S18 Exponentials and Logarithms | Algebra II | Sec 3 to Sec 4 (A Math) | Math II | 11 |
| S19 Trigonometry | Geometry, Algebra II, (+) | Sec 2 to Sec 4 (A Math) | Math I, Math II | 9 to 11 |
| S20 Sequences and Series | Algebra I, Algebra II | JC1 | Math B | 11 |
| S21 Counting and Probability | Geometry, Algebra II, (+) | Sec 4, A Math, JC1 to JC2 | Math A, Math II, Math B | 10 to 12 |
| S22 Statistics | Algebra I, Algebra II | Sec 4, JC2 | Math I, Math B | 10 to 12 |
| S23 Vectors and Complex Numbers | (+) | Sec 3 to Sec 4, JC1 to JC2 | Math C | 10 and 12 (vectors); complex numbers are outside the core program |
| S24 Precalculus | (+), precalculus course | JC1 | Math C, start of Math III | 10 to 11 |

Two differences matter for a learner who follows a national school. First, the elementary school of Singapore and Japan has six years, and its last year covers much of S9 to S11; the Vietnamese primary school has five years, as the S shelf does. Second, Japan and Vietnam teach the first geometric proofs in years 7 and 8 (congruent triangles), before the algebra of S15: a learner from these schools can read S16 beside S12 to S14, after S11.

## Changes from the first roadmap

The first roadmap had no school shelf: all 24 volumes of shelf S are new, with the codes S1 to S24. Three points for the editor:

1. **The anchors.** Volumes of other shelves that name `SCHOOL_MIDDLE` take `S14`, and those that name `SCHOOL_HIGH` take `S24` (section Anchors).
2. **One concept, one home (D5).** Four concepts are met at school and again in a first-year volume: function (S14, S17; F1 chapter 5), proof by induction and sigma notation (S20; F1 chapter 7), the binomial theorem (S21; F1 chapter 7), and the number e and limits of sequences (S18, S20, S24; N1). The S volumes treat the limit informally and point to N1; for function, induction and the binomial theorem the concept registry must choose one home, either the S volume (then F1 recalls it and adds the formal proof) or F1 (then the S volume is a first meeting that the registry marks as informal).
3. **Statistics outside the capstone.** S22 Statistics is not in the closure of S24, because no university volume of the first year needs it and P2 Statistics builds its subject again from P1. It stays on the shelf because every school curriculum of the Standards table teaches it.
4. **Budgets from the written volumes (2026-12-25).** The budget here is now the budget in `volume.yaml`: S7 226 (was 220).

## Anchors

- **SCHOOL_MIDDLE = S14** Linear Functions. Its prerequisite closure is S1 to S13: every elementary and middle volume.
- **SCHOOL_HIGH = S24** Precalculus. Its prerequisite closure is S1 to S21 and S23: every volume of the shelf except S22 Statistics, which a learner may read at any time after S21 and which no first-year volume needs.
