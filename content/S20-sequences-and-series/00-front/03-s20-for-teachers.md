---
title: A note for teachers and parents
---

This book is for students in the eleventh year of school, at about age 16 or 17. It follows S18, so the students know exponents, logarithms and compound interest. From S17 they know functions, and from S15 they solve quadratic equations.

## What the book teaches

The book treats a sequence as a function on the whole numbers. Chapters 1 to 5 study the two simplest kinds, the sequences with a fixed difference and the sequences with a fixed ratio, and find closed formulas for their sums. The proofs are the classical ones: the sum written forwards and backwards for an arithmetic series, and the sum multiplied by the ratio and subtracted for a geometric series. Chapter 5 applies the geometric sum to savings plans and loans, and builds on the compound interest of S18.

Chapters 6 to 9 give the tools of a first course in discrete mathematics: the sign $\sum$, sequences defined by recursion, and proof by induction. Chapter 8 is the centre of the book. It shows first that a pattern in a table is not a proof, and then that induction turns such a pattern into a proof. Chapter 9 uses induction, and a telescoping sum, for the sums of squares and of cubes.

Chapters 10 and 11 meet the infinite. They define the sum of an infinite series by its partial sums, and they prove the formula $\frac{a}{1 - r}$ for $|r| < 1$ with an explicit bound on the remainder. Limits in general have their home in N1 Calculus, so this book does not define them. It says what a sum means for geometric series and for a few series that can be compared with them.

## Four usual difficulties

### Off by one

How many terms are there from $a_5$ to $a_{20}$? Many students say 15. The answer is 16, since the number of whole numbers from $a$ to $b$ is $b - a + 1$. Chapter 2 draws fence posts to show the reason, and Chapter 6 comes back to it when the index of a sum is shifted.

### An induction step that assumes what it must prove

Students often write "assume the formula for every $n$" in the induction step, and then check it for $n + 1$. This assumes the result. The step assumes the formula for one $n$ and proves it for $n + 1$. Chapter 8 asks the students to write the two statements, for $n$ and for $n + 1$, before they start.

### A forgotten base case

An induction step can be correct for a false statement. For example, if $n = n + 1$, then $n + 1 = n + 2$. Without a base case nothing is proved. Chapter 8 shows this example and the well-known "proof" that all horses have the same colour, where the step fails for one value of $n$.

### A geometric series with ratio 1 or more

The formula $\frac{a}{1 - r}$ gives $1 + 2 + 4 + 8 + \dots = -1$ if a student uses it for $r = 2$. Chapter 11 shows why the formula needs $|r| < 1$: for other ratios the terms do not get small, and the partial sums do not settle. Ask the students to check the size of the ratio first, every time.

## Calculators and data

A scientific calculator is needed in Chapters 4, 5 and 11. A spreadsheet helps in Chapters 5 and 7: a repayment table or the Fibonacci numbers fill a column with one formula. The "Talk about it" projects ask the students to collect data, for example the heights of a bouncing ball, and to compare it with a geometric sequence.
