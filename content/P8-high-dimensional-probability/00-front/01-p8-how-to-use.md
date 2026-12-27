---
title: How to use this book
---

Take a vector $g$ of 1,000 independent standard Gaussian numbers. For each unit vector $t$ the product $\langle g, t\rangle$ is again a standard Gaussian number, so its size is about 1. How large is the largest of these products, if $t$ runs over a set $T$ of unit vectors?

The answer depends on the set. If $T$ is the whole sphere, then the largest product is the length of $g$. Its mean is 31.6, and in most draws it is within 1.5 of this mean. If $T$ has only the 1,000 vectors of the standard basis, then the largest product is the largest coordinate, and its mean is 3.24. Next, make the vectors of the basis a little shorter, and let the $k$-th one have the length $1/\sqrt{1 + \log k}$. The largest product then has a mean below 2 in every dimension, for 1,000 coordinates and for $10^{100}$ coordinates.

So the number of points does not decide the size, and neither do their lengths. The three cases also show a second fact. The largest product is a function of 1,000 independent variables, but it is mostly within about 1 of its mean, and this is true in every dimension. So a largest product with a large mean is almost constant.

The milestone of this book is a theorem of Talagrand on this question. It says that the mean of the largest product is given, up to two constant factors, by the geometry of $T$ and nothing else. One number $\gamma_2(T)$ measures how well finite sets with 1, 4, 16, 256 points and so on can come near to all points of $T$ at the same time. The constants are the same for every set in every dimension.

Such questions are everywhere. The norm of a random matrix is the largest of the numbers $\langle Ax, y\rangle$ over all unit vectors $x$ and $y$. The error of an estimate from a sample is the largest error over a class of functions. The way from a sum of coin tosses to Talagrand's theorem is the way through this book, and @fig:p8-chapter-graph shows it.

::: figure fig:p8-chapter-graph {fig=p8-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapters 1, 3, 6, 8, 10 and 12 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it, and Chapter 12 uses six of the chapters before it. A chapter often uses only a few sections of another one, and the reading paths below take this into account. Only the arrows that no other path of arrows replaces are drawn.
:::

## Why read it

In low dimension a random object is hard to predict. In high dimension it is often easy. The length of a random vector, the angle between two of them, the norm of a random matrix and the length of the shortest tour through random points are all close to their means. The reason is always the same: many independent variables act, and no single one has much influence.

Modern statistics, the theory of learning and the numerical algebra of large matrices all use this fact. They need it with explicit bounds that hold for each size and not only in a limit. This book proves such bounds.

When you finish the book, you can:

- find the right norm for a variable with a light tail, and get the tail of a sum from it;
- say how long a random vector is, and at which angle two of them meet;
- prove that a Lipschitz function of a Gaussian vector is close to its mean, in two ways;
- use Talagrand's convex distance and the entropy method for functions of independent variables;
- bound the singular values of a random matrix, and the norm of a sum of random matrices;
- compare two Gaussian processes by the distances of their variables;
- find the VC dimension of a class of sets, and prove a uniform law of large numbers for it;
- bound the supremum of a process by chaining, and see when Dudley's integral is too large;
- say how many samples a covariance matrix needs, and how many measurements a sparse vector needs;
- prove that $\gamma_2$ gives the size of every Gaussian process.

## Who this book is for

The book is for students in the first year of a graduate program who have finished P3 Probability Theory and N7 Functional Analysis. It is also for adults who learn on their own. P9 Random Matrices, P15 High-Dimensional Statistics, C12 Mathematics of Machine Learning and C26 Randomized Numerical Linear Algebra start from it. Two volumes on convex bodies in high dimension start from it too: N46 and G42.

You do not need statistics, the theory of learning, convex optimization or stochastic calculus. You need these parts of earlier books.

- From P3: independence, Lindeberg's method and Gaussian vectors, the cumulant generating function, conditional expectations, and martingales with the inequality of Azuma and Hoeffding. The definition of Brownian motion is used in examples.
- From P1: the inequalities of Markov and Chebyshev, moment generating functions, and the inequality of Hoeffding.
- From N7: dual spaces, the theorems of Hahn and Banach with the separation of convex sets, and Hilbert spaces.
- From N6: the theorems of Tonelli and Fubini, the inequalities of Hölder and Minkowski, dominated convergence, and polar coordinates.
- From N3: totally bounded sets, compactness and Lipschitz maps.
- From A1 and A2: the spectral theorem, positive semidefinite matrices, the singular value decomposition and the min-max principle.

The closure of this book also holds D1, F1, F3, G1, N1 and N2, and school volumes. Take the test @sec:p8-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves. As a rule the problem is one random object with numbers, such as 1,000 coin tosses or a matrix of random signs.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples. The text compares each bound with the truth. It says when the bound is sharp up to a constant, and it shows a case in which it is not. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the exact tail of a binomial law, the VC dimension of a finite class and a greedy sequence of partitions. The programs are in the folder `examples/P8` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has sub-Gaussian moment generating functions, relative entropy, covering numbers and the lemma of Sauer and Shelah. It has no chaining and no Gaussian comparison, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need other tools or a book of their own. The isoperimetric inequalities on the sphere and in Gauss space are two of them. The text marks each of them and says where to find its proof. Chapters 1, 3, 4, 8, 9 and 11 end with a Link section. Its title names a book outside the closure, one of C5, C6, D4, P2 and P4, and the section shows where the chapter meets that book. No later section of this book uses a Link section.

## How to read

Most theorems of this book are inequalities for a probability. Read each proof with a pencil, and ask three questions of each inequality.

First, what does it say for one Gaussian variable, or for a sum of signs? There you know the truth. A bound that is far from the truth in these cases loses something in its proof, and you can find the line where it does.

Second, how does each side depend on the dimension $n$, on the number of points $N$ and on the norm $K$? A constant that is hidden in the letter $C$ never depends on these numbers.

Third, where was independence used? Some steps need it, such as the product of moment generating functions. Others do not, such as the union bound. A supremum over many variables is often bounded with the second kind of step only.

A few examples come back in many chapters. Test each new theorem on them.

- The sum of $n$ random signs, and its largest value over a set of coefficients.
- A standard Gaussian vector $g$ in $\mathbb{R}^n$, its length and its largest coordinate.
- A random vector of the scaled basis $\sqrt{n}\,e_1, \ldots, \sqrt{n}\,e_n$. The matrix $\mathbb{E}[XX^\top]$ is $I$, as for $g$, but its projections can have much heavier tails.
- An $m \times n$ matrix with independent random signs or Gaussian entries.
- The points $e_k/\sqrt{1 + \log k}$, for which simple methods fail.

## Notation

$\mathbb{P}$ and $\mathbb{E}$ are the probability and the mean, and $\log$ is the natural logarithm. $|x|$ is the Euclidean norm of $x \in \mathbb{R}^n$, and $\langle x, y\rangle$ is the inner product. The sub-Gaussian norm of a random variable is $\lVert X \rVert_{\psi_2}$, and the sub-exponential norm is $\lVert X \rVert_{\psi_1}$. Chapter 1 defines both.

$g$ is a standard Gaussian vector, $G$ is a matrix with independent standard Gaussian entries, and $\gamma^n$ is the law of $g$ in $\mathbb{R}^n$. The letters $\varepsilon_1, \varepsilon_2, \ldots$ with an index are independent random signs, and $\varepsilon$ with no index is a small number. $\theta$ is a random point of the sphere $S^{n-1}$ with the uniform law $\sigma_{n-1}$.

A matrix has $m$ rows and $n$ columns. Its singular values are $s_1 \ge s_2 \ge \cdots \ge s_n$, its operator norm is $\lVert A \rVert$ and its Frobenius norm is $\lVert A \rVert_F$. For symmetric matrices $A \preceq B$ says that $B - A$ is positive semidefinite.

$N(T, d, \varepsilon)$ is the covering number: the least number of open balls with radius $\varepsilon$ and centers in $T$ that cover $T$. $P(T, d, \varepsilon)$ is the packing number: the largest number of points of $T$ with distances at least $\varepsilon$. For a set $T$ in $\mathbb{R}^n$, $w(T) = \mathbb{E}\sup_{t \in T}\langle g, t\rangle$ is its Gaussian width. The symbol $\gamma_2(T, d)$ with a lower index has nothing to do with the measure $\gamma^n$.

$C$ and $c$ are universal constants, $C$ large and $c$ small. They can change from line to line, and they never depend on the dimension, on the law of the variables or on the set $T$. If a constant depends on something, the text says on what. A reference such as "P3, Section 7.5" points to a section of P3.

A supremum over a set $T$ that is not countable needs care, since it need not be a random variable. In this book it is the supremum over a countable dense subset, or over a countable subclass with the same supremum. A third case is a separable process, for which the choice of the dense subset has no influence. Sections 8.1, 9.1 and 10.2 explain this rule.

## The five parts

Part I, Chapters 1 and 2, is about single variables and vectors. Chapter 1 measures the tail of a variable with a norm, and proves Bernstein's inequality for sums. Chapter 2 shows that a random vector in high dimension has nearly a fixed length, and that two of them are nearly orthogonal.

Part II, Chapters 3 to 5, is about functions of many variables. Chapter 3 proves that a Lipschitz function on the sphere or in Gauss space is almost constant. Chapter 4 proves Talagrand's inequality for product spaces, where convexity helps. Chapter 5 gives a second method, with entropy in the place of the variance, and it finds the best constant in Gauss space.

Part III, Chapters 6 and 7, is about random matrices. Chapter 6 replaces the sphere by a finite net of points. Chapter 7 treats a sum of random matrices like a sum of random numbers, with the theorem of Lieb.

Part IV, Chapters 8 to 10, is about suprema. Chapter 8 compares Gaussian processes with each other. Chapter 9 counts the subsets that a class of sets can cut out of a sample. Chapter 10 approximates each point by a chain of points in finer and finer nets, and proves Dudley's inequality.

Part V, Chapters 11 and 12, has the uses and the milestone. Chapter 11 estimates covariance matrices and recovers sparse vectors. Chapter 12 improves the chains of Chapter 10, and proves with Talagrand that no method can do better by more than a constant factor.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:p8-chapter-graph checks this section by section.

- The milestone: Sections 1.1 to 1.4 and 1.8, 3.1 to 3.3, 6.2, 8.1 to 8.4 and 8.7. Then read Sections 10.1 to 10.3 and 10.8, and 12.1 to 12.5.
- The path to C12 Mathematics of Machine Learning: Chapter 1, and Sections 2.1 to 2.4, 3.1 to 3.4, 5.1 to 5.6 and 6.1 to 6.3. Then read Section 8.1, Chapter 9 and Sections 10.1 to 10.7.
- The path to P9 Random Matrices: Chapters 1 to 3, Sections 5.1 to 5.6, Chapters 6 and 7, and Sections 8.1 to 8.6.
- The path to P15 High-Dimensional Statistics: Chapters 1 to 3, Sections 5.1 to 5.6, Chapters 6 to 8, and Chapter 11.
- The path to C26 Randomized Numerical Linear Algebra: Chapters 1 and 2, Sections 3.1 to 3.7, and Chapters 6 and 7.
- The path to N46 and G42 on convex bodies: Chapters 1 to 3, Sections 5.1 to 5.6 and 6.1 to 6.4, and Chapter 8. Then read Sections 10.1 to 10.4, 10.8 and 12.1 to 12.7.
- A course of one semester: Chapters 1 to 3, and Sections 5.1 to 5.6, 6.1 to 6.4 and 7.1 to 7.6. Then read Sections 8.1 to 8.4, 9.1 to 9.5 and 10.1 to 10.4. Chapter 12 can serve as a project.
