---
title: How to use this book
---

A club votes with yes or no on a question that splits it evenly, so think of each vote as the toss of a fair coin. A machine reads the votes. It reads each vote correctly with probability $\frac34$, and its errors at different votes are independent. How often is the result of the machine the result of the club?

The answer depends on the voting rule. The table has five rules. In each of them "yes" and "no" have the same chance. The last column is the probability that one given vote decides the result when the other votes are random. For the dictator it is the vote of the dictator.

| Rule | Same result | One vote decides |
| --- | --- | --- |
| One member decides (a dictator) | 0.7500 | 1 |
| Majority of 3 votes | 0.7031 | 0.5 |
| Majority of 9 votes | 0.6776 | 0.2734 |
| Three committees of 3, and the majority of their results | 0.6607 | 0.25 |
| The number of "no" votes of 9 is even | 0.5010 | 1 |

The dictator is the safest rule against errors, but it gives one member all the power. The last rule is hardly better than a coin. For the majority of a large number of votes the probability tends to $\frac23$. Can a rule of a large club give both sides the same chance and each member little power, and still reach the probability $0.7$? The answer is no: there is a fixed small bound, and each rule that gives every member less power than this bound stays below $0.7$. This is a case of the milestone of this book, the theorem that majority is stablest. Mossel, O'Donnell and Oleszkiewicz published the proof in 2010.

The proof uses parts of Chapters 1, 2, 4, 6, 9 and 10. It writes a voting rule as a polynomial in the votes. It measures the power of each vote and the effect of random errors. At last it replaces the votes by Gaussian random variables. @fig:d9-chapter-graph shows the ten chapters and how they depend on each other.

::: figure fig:d9-chapter-graph {fig=d9-front-chapter-graph width=0.95}
The ten chapters of this book, with short titles. The boxes of each part share a color, and the thick frame marks Chapter 10, which has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use a chapter from which a path of arrows leads to it, and no arrow is drawn for such a use. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

A Boolean function takes $n$ bits and gives one bit. A voting rule is such a function, and so are a digital circuit and a question to a database. A property of graphs is one too, because a graph is a list of bits, one for each pair of vertices. There are $2^{2^n}$ such functions, so a table of values soon says nothing to us.

The idea of this book is to write the two values as $1$ and $-1$ and to expand the function in products of its variables. The majority of three votes, for example, is

$$ \tfrac12 x_1 + \tfrac12 x_2 + \tfrac12 x_3 - \tfrac12 x_1 x_2 x_3 . $$

This is a Fourier expansion with finitely many terms. Its coefficients show at once how much each vote counts and how much the result suffers from errors. They also show if the function can be learned from random examples. The same small tool then proves theorems of subjects that look far apart. Examples are Arrow's theorem on elections, a test that finds errors in a table by asking three questions, and the sharp thresholds of random graphs.

When you finish the book, you can:

- write the Fourier expansion of a function on bits, and read its mean, its variance and its influences from it;
- compute influences, and use Poincaré's inequality and the edge isoperimetric inequality;
- compare sensitivity, block sensitivity, certificates, decision trees and degree, and prove Huang's theorem;
- compute noise stability, and prove Arrow's theorem;
- test with three queries if a function is close to a parity;
- learn a function from random examples when its Fourier weight is on low degrees, and find its large coefficients with queries;
- prove the hypercontractive inequality, and use it for norms, tails and small sets;
- prove that a balanced function of $n$ bits has a bit with influence at least $c \ln n / n$, and show an example where no bit has much more;
- approximate a function of small total influence by a function of few bits;
- prove that an increasing property with enough symmetry has a sharp threshold, if its critical probability is not too small;
- replace random bits by Gaussian variables in a polynomial of low degree;
- prove that majority is stablest, and use it for elections and for the approximation of maximum cuts.

## Who this book is for

The book is for students in the first or second year of a graduate program who have finished D4 Probabilistic Method. Students of computer science and of probability can both use it. Adults who study at home can use it too, since every exercise has a solution. D24 Circuit and Proof Complexity and D25 Probabilistically Checkable Proofs start from this book.

You need these parts of earlier books.

- From D4: random graphs and their thresholds in Chapter 4, Harris's inequality in Section 8.2, and the critical probability and the theorem of Park and Pham in Chapter 12. Chapter 8 of this book uses all of them.
- From P1: expectation, variance and the inequalities of Markov, Chebyshev and Jensen in Chapter 4. Chapter 7 has independent variables and the inequality of Cauchy and Schwarz, Chapter 8 has conditional expectation, and Section 10.3 has the bounds of Chernoff and Hoeffding.
- From P3: the central limit theorem in Section 6.7, Gaussian vectors and the replacement method in Chapter 7, and conditional expectation in Chapter 9. Weak convergence is in Chapter 5, and characteristic functions are in Chapter 6. Section 4.3 and Chapters 9 and 10 of this book need them, and the other chapters hardly do.
- From N6: dominated convergence in Section 6.4, Fubini's theorem in Section 7.4, and the spaces $L^p$ with the inequalities of Hölder and Minkowski in Chapter 8.
- From A1: the trace as the sum of the eigenvalues in Section 8.6, orthonormal bases in Section 10.2, and symmetric matrices in Chapter 12. From D3: eigenvalues of graphs and interlacing in Section 10.5. Chapter 3 of this book needs the matrices.

You do not need complexity theory, group theory or measure theory on general spaces. Some sections name them, but no proof needs them. If a proof uses one more fact from an earlier book, the text names its place. Take the test @sec:d9-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with small numbers, such as nine voters or a table with one wrong entry. You can check the facts by hand or with a few lines of a program. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. The sections. A general notion is first seen on a function that you know. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words.
4. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
5. Programs. They are written in the language Go, in the folder `examples/D9` of the source of the book, with tests that check the numbers of the text. Most of them take the table of values of a function and compute with exact fractions.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has characters of finite groups, Gaussian measures and the central limit theorem. In December 2026 we did not find influences, the noise operator or hypercontractivity there, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Between 15 and 20 exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) mark a longer problem that goes in steps to a theorem beyond the text. Every exercise has a solution.

## Three kinds of statements

This subject is young, and some of its theorems have long proofs. So the book sorts its statements into three kinds.

- Most theorems have a complete proof here, or in an earlier book that the text names.
- Some theorems are stated without a proof. The text marks them with the word "stated" and names the source. No proof of this book rests on such a theorem in silence. If a statement needs one, the assumption stands in the statement, in words. The same holds for an open conjecture, such as the unique games conjecture in Section 10.7.
- Some questions are open. The word "open" always has a date, because this field moves fast. A result that exists only as a preprint is called a claim. The text gives its date, and no proof uses it.

## How to read

Test each theorem on small functions. A few of them come back in many chapters.

- The dictator $x_1$, the parity $x_1 x_2 \cdots x_n$, and the functions AND and OR.
- The majority of 3, 5, 7 and 9 bits.
- The tribes function: several groups of voters, and the result is "true" if in one group everybody says "true".
- The inner product modulo 2, whose Fourier coefficients all have the same size.
- The address function, in which a few bits name the position of the bit that is the result.
- The property of a random graph that it is connected, or that it has a triangle.

Three habits help. First, compute the expansion of a new function on two or three bits before you read a theorem about it. Second, look at the values that a function can take. A theorem for functions with values $1$ and $-1$ can be false for real functions, and each statement says which ones it means. Third, watch the constants. Many theorems have a constant $C$ that does not depend on $n$. When you put $n = 1000$ into such a bound, you see how much it says.

## Notation

The cube $\{-1, 1\}^n$ always has the uniform probability, unless the text says something else. The value $-1$ stands for "true" and for the bit 1, and the value $1$ stands for "false" and for the bit 0. This looks odd at first, but then the product of signs is the sum of bits modulo 2. A Boolean function has values in $\{-1, 1\}$, or in $\{0, 1\}$ if the text says so.

For points $x$ and $y$ of the cube, $xy$ is the point with the coordinates $x_i y_i$. The point $x^{\oplus i}$ is $x$ with the sign of $x_i$ changed. The character of a set $S$ is $\chi_S(x) = \prod_{i \in S} x_i$, and the Fourier coefficient is $\hat f(S) = \mathbb{E}[f \chi_S]$. The inner product is $\langle f, g \rangle = \mathbb{E}[fg]$, and the norm is $\|f\|_p = \mathbb{E}[|f|^p]^{1/p}$. Both use the mean and not the sum. The number $W^k[f]$ is the sum of the squares $\hat f(S)^2$ over the sets $S$ with $k$ elements.

$\operatorname{Inf}_i[f]$ is the influence of the bit $i$, and $\mathbf{I}[f]$ is the sum of all influences. The letter $\rho$ is the correlation of two inputs, and $T_\rho$ is the noise operator. If each bit is changed with probability $\delta$, then $\rho = 1 - 2\delta$. In the example of the votes $\delta = \frac14$ and $\rho = \frac12$. The biased measure on the cube is $\mu_p$, and the standard Gaussian measure on $\mathbb{R}^n$ is $\gamma_n$.

The logarithm $\ln$ is the natural one, and $\log_2$ shows its base. $O(\cdot)$ in a statement hides a constant that depends on nothing else, unless the statement says so. Some books write $f\colon \{0, 1\}^n \to \{0, 1\}$ and use $(-1)^{x \cdot y}$ for the characters. Section 1.2 has the dictionary. A reference such as "D4, Section 8.2" points to a section of D4.

## The four parts

Part I, Chapters 1 to 3, has the language and the first theorems. Chapter 1 builds the Fourier expansion. Chapter 2 measures how much each bit decides, and finds the sets with the smallest boundary in the cube. Chapter 3 compares several measures of a function. It ends with the theorem that Huang proved in 2019, after the question had been open for about thirty years.

Part II, Chapters 4 and 5, uses the expansion with algebra and with the probability of P1 and P3. Chapter 4 studies functions under random errors and proves Arrow's theorem, first by a formula for the probability of a rational result. Chapter 5 tests if a table is a parity, and learns functions from examples and from queries.

Part III, Chapters 6 to 8, has the deeper tool. Chapter 6 proves the hypercontractive inequality: noise makes a function flatter in a strong sense. Chapter 7 gets two theorems from it. A balanced function has a bit with influence at least $c \ln n / n$. A function of small total influence depends on few bits, up to a small error. Chapter 8 applies this to random graphs and proves that many properties appear in a short interval of $p$.

Part IV, Chapters 9 and 10, goes to the limit. Chapter 9 shows that a polynomial of low degree without influential bits cannot tell random bits from Gaussian variables. Chapter 10 solves the question of stability in Gaussian space, where a half-space is the best set, and carries the answer back to the cube.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the proofs of its sections use, and the program of @fig:d9-chapter-graph checks this section by section. The paths leave out the first section of each chapter, which has the opening question. Read it too: it needs nothing, and it says why the chapter exists.

- The shortest path to the milestone: Sections 1.2 to 1.6, 2.2 to 2.4, 2.8, 4.2 and 4.3. Then come Sections 6.2, 6.3, 6.8, 9.2, 9.3, 9.5 to 9.8 and 10.2 to 10.5.
- Huang's theorem and the measures of a function: Sections 1.2 to 1.5, 2.2, 2.3 and 3.2 to 3.8.
- Voting: Sections 1.2 to 1.6, 2.2 to 2.5, 2.8 and 4.2 to 4.6. Then come Sections 6.2, 6.3, 6.7, 6.8, 9.2, 9.3, 9.5 to 9.8 and 10.2 to 10.6.
- Tests and learning: Sections 1.2 to 1.6, 2.2, 2.3, 2.5 and 3.2. Then come Sections 4.2 to 4.4, 4.7 and 5.2 to 5.9.
- Influences and juntas: Sections 1.2 to 1.5, 2.2 to 2.4, 2.6, 2.7, 3.2, 3.4 and 4.2. Then come Sections 5.5, 6.2 to 6.5, 7.2, 7.3 and 7.5 to 7.7.
- Sharp thresholds: Sections 1.2 to 1.5, 2.2 to 2.4, 2.8 and 4.2. Then come Sections 6.2, 6.3, 6.8, 7.2 and 8.2 to 8.6.
- Noise sensitivity: Sections 1.2 to 1.6, 2.2, 2.3, 2.7, 4.2, 4.3 and 4.8. Then come Sections 6.2 to 6.5, 7.3 and 7.4.
- The maximum cut: the shortest path to the milestone, and then Section 10.7.
- A course of one semester: Sections 1.2 to 1.6, 2.2 to 2.8, 3.2, 3.3 and 3.5 to 3.8. Then come Sections 4.2 to 4.6, 5.2, 5.3, 5.5 and 5.6. Last come Sections 6.2, 6.3, 6.7, 6.8, 7.2, 7.5, 7.6 and 8.2 to 8.5.
