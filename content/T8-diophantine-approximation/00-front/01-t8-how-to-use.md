---
title: How to use this book
---

The equation $x^2 - 2y^2 = 1$ has infinitely many solutions in positive integers. The first ones are $(3, 2)$, $(17, 12)$ and $(99, 70)$, and there is a rule that gives the next one. Now write a cube in place of each square: $x^3 - 2y^3 = 1$. The solutions $(1, 0)$ and $(-1, -1)$ are easy to find. Look for others as long as you like: there are none. Why does one small change turn infinitely many solutions into two?

Read a solution as a fraction. If $x^3 - 2y^3 = m$ and $y$ is large, then $x/y$ is close to $\sqrt[3]{2}$. The error is about $\frac{\lvert m \rvert}{3\sqrt[3]{4}\,y^3}$, so it is as small as $1/y^3$. This is a strong demand. Each irrational number has infinitely many fractions $p/q$ with an error below $1/q^2$. For $\sqrt[3]{2}$, some of them are $5/4$, $63/50$ and $635/504$. They give $5^3 - 2 \cdot 4^3 = -3$, then $63^3 - 2 \cdot 50^3 = 47$, and then $635^3 - 2 \cdot 504^3 = -253$. These values do not stay small. So the question about an equation is now a question about one number: can $\sqrt[3]{2}$ have infinitely many fractions with an error of the size $1/q^3$?

In 1844 Liouville proved that an algebraic number of degree $n$ has no fractions that are much better than $1/q^n$. For $\sqrt[3]{2}$ this is a little too weak to answer the question. In 1909 Thue found the first better exponent, and with it he proved that equations such as $x^3 - 2y^3 = m$ have finitely many solutions. In 1955 Roth found the best exponent. For an algebraic irrational number $\alpha$ and each $\varepsilon > 0$, only finitely many fractions satisfy
$$ \left| \alpha - \frac{p}{q} \right| < \frac{1}{q^{2 + \varepsilon}} . $$
This theorem is the milestone of the book.

Diophantine approximation is the study of how near fractions, or numbers built from integers, can come to a given number. One small fact is behind most of the book: an integer that is not zero has an absolute value of at least 1. So a number that is an integer and lies between $-1$ and $1$ is zero. With this fact and a well chosen function, you will prove that $e$ and $\pi$ are roots of no nonzero polynomial with integer coefficients, and that $2^{\sqrt{2}}$ is not algebraic. You will also show that some equations have only the solutions that a computer finds in a short table. The way to these results is shown in @fig:t8-chapter-graph.

::: figure fig:t8-chapter-graph {fig=t8-front-chapter-graph width=0.95}
The eleven chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 5, 7 and 8 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. A chapter often uses only a few sections of a chapter that it uses. For example, the proof of the milestone needs two sections of Chapter 5 and nothing from Chapters 1 to 4. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

A computer can find solutions of an equation, but no search shows that there are no more. The theorems of this book do that. They say that a solution beyond some size would give a fraction, or a power product, that is too near to a number. Then the list of solutions is finite, and often it can be written down completely.

The same method proves that a number given in advance is transcendental. It is easy to show that most numbers are transcendental, since there are only countably many algebraic numbers. It is hard to show it for one number that you did not choose, such as $\pi$. Hermite did it for $e$ in 1873 and Lindemann for $\pi$ in 1882. So no construction with ruler and compass turns a circle into a square of the same area.

When you finish the book, you can:

- find good approximations of several numbers with one denominator, by lattices and their reduction;
- compute how well a quadratic irrational number is approximated, and find the first numbers of the Markov spectrum;
- prove that $e$ and $\pi$ are transcendental, and that the numbers $e^{\alpha_1}, \ldots, e^{\alpha_n}$ are linearly independent over the algebraic numbers if the algebraic exponents are distinct;
- prove that $2^{\sqrt{2}}$ and $e^\pi$ are transcendental;
- bound a sum of logarithms away from zero, and use the bound to solve an equation completely;
- compute the height of an algebraic number, and prove that only finitely many numbers have a bounded degree and a bounded height;
- build an auxiliary polynomial, and prove the theorems of Thue and of Roth;
- state Schmidt's subspace theorem, prove it for three variables, and derive finiteness theorems from it;
- prove that $x + y = 1$ has finitely many solutions in S-units;
- decide for a set of numbers defined by approximation if its measure is zero or full, and find its Hausdorff dimension.

## Who this book is for

The book is for students in the first year of a graduate program who have finished T2 Algebraic Number Theory and N6 Measure. It is also for adults who learn on their own. Three research volumes use it: T21 on heights, T22 on transcendence and periods, and X8 on homogeneous dynamics.

You do not need functional analysis, ergodic theory, elliptic curves or algebraic geometry. You need these parts of earlier books.

- From T2: Chapters 1 to 8 and Sections 11.1 to 11.7. Embeddings and norms, lattices and Minkowski's theorem, units and S-units, and the places of a number field are used most.
- From T1: Chapter 7 on continued fractions, and Chapter 8 on Pell's equation. Also Sections 5.5 and 5.6 on Euler's function $\varphi$, Sections 10.1 to 10.6 on the sizes of primes, and Section 12.3 on the tree of Markov.
- From N6: Chapters 1 to 7, 10 and 13. They give measures, Lebesgue measure on the line, the lemma of Borel and Cantelli, the density theorem of Lebesgue and Hausdorff dimension. Only Section 3.2 and Chapter 11 of this book use them.
- From N5: Chapters 1 to 6 and Section 11.5. The maximum principle and the integral formula of Cauchy are used most.
- From A5: Sections 1.4, 1.7, 2.7, 3.1 to 3.3 and 6.1 to 6.3, and Chapter 11. They give algebraic and transcendental numbers, symmetric polynomials, numbers that can be constructed, Galois groups, Liouville's theorem and algebraic independence.
- From N3: Baire's theorem in Chapter 9, for Section 3.2.

The closure of this book also holds A1 to A4, A6, A7, F1, F3, G1, N1 and N2, and school volumes. Take the test @sec:t8-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question about numbers that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the reduction of a lattice basis, the tree of the solutions of Markov's equation, and the complete solution of a cubic equation. The programs are in the folder `examples/T8` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has Dirichlet's theorem for one number, the convergents, Liouville numbers, Siegel's lemma for integers and heights of algebraic numbers. We found no proof in it that $e$ or $\pi$ is transcendental, and no theorem of Thue, Roth, Baker or Schmidt. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. Two of them are the explicit bound of Matveev for sums of logarithms and the subspace theorem in more than three variables. The text marks each of them with the word "stated" and names its source. No result with a full proof rests on such a theorem. A few results do rest on one, for example the solution of the cubic equation in Section 10.3. Each of these names the stated theorem in its first words.

Chapters 1, 2 and 11 end with a section whose title starts with "Link". It shows where the chapter meets G12 Lie Groups, N16 Ergodic Theory and X8 Homogeneous Dynamics. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Many of them have the same four steps, and Section 3.4 names them.

1. Build a function or a polynomial from the numbers in the theorem.
2. Prove that its value at some point is close to 0.
3. Prove that this value is not zero.
4. Prove that a value of this kind that is not zero cannot be so small.

Before you read a long proof, find these four steps in its plan. The third step looks small, and it is often the hardest. The proof of Roth's theorem was found when this step was solved for polynomials in many variables.

Ask of each finiteness theorem if it is effective. The word has one meaning in this book: the proof gives a number that you can compute from the data and that bounds all solutions. The theorems of Thue and Roth are not effective. Their proofs show that the list of solutions ends, and they do not say where. The bounds of Baker's theory are effective. The text says it for each finiteness theorem.

Look at what a constant depends on. The book writes $c(\alpha, \varepsilon)$ for a constant that depends on $\alpha$ and $\varepsilon$ only. The letter $c$ can stand for a different number in each theorem.

Five numbers come back in many chapters. Test each new theorem on them.

- The golden ratio $\frac{1 + \sqrt{5}}{2}$, the number that fractions approximate worst.
- $\sqrt[3]{2}$, an algebraic number of degree 3. Nobody knows if its partial quotients are bounded.
- $e$, whose continued fraction has a simple pattern.
- $\pi$, for which no pattern is known.
- $\frac{\log 2}{\log 3}$, which says how near powers of 2 come to powers of 3.

## Notation

The distance from a real number $x$ to the nearest integer is $\lVert x \rVert$, so $\lVert 3.8 \rVert = 0.2$. A norm on $\mathbb{R}^n$ has one bar on each side and an index, as in $\lvert x \rvert_\infty$ for the largest absolute value of a coordinate. A fraction $p/q$ has $q \ge 1$, and $p_n/q_n$ is a convergent, with partial quotients $a_n$, as in T1.

There are two ways to measure an approximation, by $\left| \xi - \frac{p}{q} \right|$ and by $\lVert q\xi \rVert$. The second is $q$ times the first for the best $p$, so their exponents differ by 1. Books differ in their choice. In this book the irrationality exponent of a number belongs to the first, and Roth's theorem has the exponent 2. The exponents of systems in Section 1.2 belong to the second.

The numbers $\alpha$, $\beta$ and $\gamma$ are algebraic, except in Chapters 1, 2 and 11, where they are real. A number $\xi$ or $\theta$ is real, with no other hypothesis. A lattice is $\Lambda$, and $\lambda_1 \le \cdots \le \lambda_n$ are its successive minima. In Chapter 6 the letter $\Lambda$ is a sum of logarithms.

A number field is $K$, and its ring of integers is $\mathcal{O}_K$. A place of $K$ is $v$, with the absolute value $\lvert x \rvert_v$, always with its index. The set $S$ is a finite set of places that contains all infinite ones. In T2 the set $S$ has only the primes, and the group of the S-units is the same. The logarithmic height of an algebraic number is $h(\alpha)$, and $H(P)$ is the largest absolute value of a coefficient of a polynomial $P$. A logarithm is natural if the text names no other base. The Lebesgue measure of a set $E$ of real numbers is $\operatorname{leb}(E)$. A reference such as "T2, Section 7.7" points to a section of T2.

## The four parts

Part I, Chapters 1 and 2, is on fractions and lattices. Chapter 1 approximates several numbers at once. It finds how many independent points of a lattice lie in a convex body, and it proves the theorem of Kronecker on multiples of a point modulo 1. Chapter 2 returns to one number and its continued fraction. It measures how well a number can be approximated, finds the numbers that are approximated worst, and proves the pattern in the fraction of $e$.

Part II, Chapters 3 to 6, is on transcendental numbers. Chapter 3 proves that $e$ and $\pi$ are transcendental. Chapter 4 proves that $e^\alpha$ is transcendental for each algebraic $\alpha \neq 0$. It also proves that such powers with distinct exponents have no nontrivial linear relation with algebraic coefficients. Chapter 5 solves the seventh problem of Hilbert, on powers such as $2^{\sqrt{2}}$. Chapter 6 proves Baker's theorem on logarithms, and it shows how a bound of this kind finds all solutions of an equation.

Part III, Chapters 7 to 10, is on algebraic numbers. Chapter 7 proves Thue's theorem with a polynomial in two variables. Chapter 8 takes many variables and proves Roth's theorem. Chapter 9 goes from one number to several, with the subspace theorem of Schmidt. Chapter 10 is on equations: the equations of Thue, and $x + y = 1$ in S-units.

Part IV, Chapter 11, asks what is true for almost every number. It proves that sets of numbers defined by approximation have measure zero or full measure, decides which of the two holds in many cases, and finds the dimension of some sets of measure zero.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:t8-chapter-graph checks this section by section. Some sections also state a result from outside the path, or name one to compare. The statement is enough there.

- The milestone: Sections 5.2, 5.3, 7.1, 7.3 to 7.7 and 8.1 to 8.7.
- Transcendence: Sections 2.5 and 2.6, Chapters 3, 4 and 5, and Sections 6.1 to 6.5.
- Equations: Sections 5.2, 5.3, 6.1, 6.2, 6.6, 6.7, 7.1 and 7.3 to 7.7, and Chapter 10.
- Almost all numbers, for readers of N6: Sections 1.1 to 1.3, 2.1, 2.2, 2.6 and 3.1 to 3.3, and Chapter 11.
- The path to T21 Heights and Unlikely Intersections: Sections 1.1 to 1.6, 5.2, 5.3, 6.1, 6.2, 6.6 and 6.7, and Chapters 7 to 10.
- The path to T22 Transcendence and Periods: Sections 2.5 and 2.6, and Chapters 3 to 6.
- The path to X8 Homogeneous Dynamics: Chapter 1, Sections 2.1 to 2.3, 2.6 and 3.1 to 3.3, and Chapter 11.
- A course of one semester: Sections 1.1 to 1.7, 2.1, 2.2, 2.5, 2.6 and 3.1 to 3.6. Then read Sections 5.1 to 5.7, 7.1 to 7.7, 8.1 to 8.8 and 11.1 to 11.5.
