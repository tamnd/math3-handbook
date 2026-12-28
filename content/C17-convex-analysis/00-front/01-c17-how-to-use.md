---
title: How to use this book
---

Maximize $3x_1 + 2x_2$ under the conditions $x_1 + x_2 \le 4$, $x_1 + 3x_2 \le 6$, $x_1 \le 3$ and $x_1, x_2 \ge 0$. The point $(3, 1)$ satisfies the conditions and has the value 11. How do you prove that no other point is better? Add twice the first condition to the third one: $3x_1 + 2x_2 = 2(x_1 + x_2) + x_1 \le 8 + 3 = 11$. The numbers $(2, 0, 1)$ are a complete proof of the bound, and C4 shows that each linear program with a solution has such numbers. Now minimize $x_1$ under the condition that the symmetric matrix with the rows $(0, x_1, 0)$, $(x_1, x_2, 0)$ and $(0, 0, x_1 + 1)$ is positive semidefinite. The first entry of its diagonal is 0, so its first row is 0, and each allowed point has $x_1 = 0$. The least value is 0. But the best bound that multipliers can prove here is $-1$. Why does the method fail for matrices and not for linear programs, and how can you repair it? And what does it become when the unknown is a function? This book answers these questions. @fig:c17-chapter-graph shows its twelve chapters in four parts and how they depend on each other.

::: figure fig:c17-chapter-graph {fig=c17-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shortest path to the milestone is in the shaded Chapters 11 and 12. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. The table of reading paths below names the sections, since a chapter often uses only a few sections of an earlier one. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

One method runs through this book. A convex problem has a dual problem, and a dual point is a proof of a bound. You first separate two convex sets by a linear functional. Then you write this functional as a conjugate, a subgradient, a multiplier or a slack vector. Each time you ask the same two questions. Is the best dual bound equal to the value of the problem? Does a dual point reach it?

In $\mathbb{R}^n$ the answers of C4 are often yes. In a space of infinite dimension two disjoint closed convex sets need not have a functional that separates them. The set where a closed convex function is finite can be dense and have no interior point, and then the theorems of C4 on subgradients do not apply. This book finds the right hypotheses, proves the theorems, and gives an example of each failure. It then uses the method on operators, on functions that are not convex, and on linear and conic programs. The milestone of the book is the theorem of Nesterov and Nemirovski on path-following. It is about a convex problem on a bounded set that has a self-concordant barrier of parameter $\nu$. From a given inner point, $O(\sqrt{\nu} \log(\nu/\varepsilon))$ steps of Newton's method solve the problem to relative accuracy $\varepsilon$. The constant depends only on how near the inner point is to the boundary.

When you finish the book, you can:

- say when a functional separates two convex sets in an infinite-dimensional space, and give two sets that no functional separates;
- compute conjugates, recession functions and $\varepsilon$-subdifferentials, also of integral functionals;
- write the dual of a convex problem from a perturbation, and name the hypothesis that closes the gap;
- tell the equality of two values from the existence of a point that reaches the value, and give an example of each failure;
- solve an equation with a monotone operator, and split a sum of two operators into steps that you can compute;
- use a subdifferential without convexity, and test metric regularity with a coderivative;
- bound the distance to a polyhedron by the residual, and explain why linear programs can be solved in polynomial time;
- say what is known about the diameter of polyhedra, and build long spindles into polytopes that break Hirsch's bound;
- write a problem as a conic program with Lorentz, exponential and semidefinite cones;
- repair a semidefinite program that has a duality gap, with facial reduction;
- test whether a polynomial is hyperbolic, and write its cone and its barrier;
- compute the parameter of a barrier, and prove the number of steps of a path-following method from the barrier and nothing else.

## Who this book is for

The book is for students in a graduate program who have finished C4 Optimization and N7 Functional Analysis. It is also for adults who learn on their own. C31 First-Order Methods and C32 Semidefinite Programming and Sums of Squares start from it.

You need C4 for all four parts. From C4 you need Chapter 1 on convex sets, Chapter 2 on convex functions, Sections 3.4 and 3.6 on the KKT theorem and Slater's condition, and Chapter 4 on duality. Chapter 5 of this book also uses Sections 10.2 and 10.3 of C4 on proximal operators, and Section 7.3 uses Moreau's decomposition from Section 10.3. Section 6.8 uses the inequality of Kurdyka and Łojasiewicz from Section 12.2 of C4. Part III uses Sections 5.1 to 5.6 on linear programs, and Part IV uses Section 8.2 on the damped Newton method and Sections 9.3 to 9.7 on interior point methods.

You need N7 for Parts I and II. Some sections of Parts III and IV, such as Sections 8.2 and 11.5, use sections of Part I, and so they need N7 too. Chapter 4 of N7 gives the theorem of Hahn and Banach with separation in a normed space. Chapter 7 gives the weak topologies, with the theorems of Mazur, Banach and Alaoglu, and Krein and Milman. From N7 you also need Sections 2.1, 2.4 and 2.7 on Hilbert spaces, and Chapter 6 on the duals of $L^p$. Sections 5.2 and 5.3 give the Banach-Steinhaus theorem and the open mapping theorem. Section 12.2 of N7 gives locally convex spaces, and Sections 9.2 and 9.8 give compact operators and the fixed point theorem that Section 5.6 of this book needs.

Some theorems come from the books behind these two. From F3 you need Zorn's lemma in Section 7.3, and from N1 Grönwall's inequality in Section 17.6. From N2 you need compact sets and extreme values in Sections 2.3 and 2.5, Taylor's formula in Section 6.4, and contractions in Section 8.2. From N3 you need Baire's theorem in Section 9.2, contractions in Chapter 8, and the inverse and implicit function theorems in Sections 11.6 and 11.7. From N6 you need the convergence theorems in Chapter 6, Fubini's theorem in Chapter 7, and Section 8.5 on subsequences that converge almost everywhere. You also need the linear change of variables in Section 11.1 of N6 and the Riesz representation of functionals on $C(K)$ in Section 12.4. From G1 you need the compact spaces in Chapter 5 and Tychonoff's theorem in Chapter 9. From A1 you need Cramer's rule in Section 7.7, the spectral theorem in Section 12.2 and the factorization of Cholesky in Section 12.5. From A2 you need positive square roots in Section 9.6 and the theorem of Courant and Fischer in Section 13.5. The text recalls each of these theorems at the place where it uses it.

You do not need all of this at the start. Sections 11.2 to 11.4 and 12.2 to 12.4 lead to the milestone. They use C4 and the calculus of N2 and N3, and no theorem of N7. Chapter 7 uses only C4, linear algebra, and from N6 the linear change of variables. Take the test @sec:c17-are-you-ready first. It takes about 60 minutes. Each answer names the section of an earlier book that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure, and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. The first section of a chapter is one small case with numbers. The other sections give the definitions, the theorems with full proofs, and examples. An example without one of the hypotheses shows why the theorem needs it. A long proof starts with its plan.
5. Programs. Each chapter has a small program in the language Go, and the numbers in the examples come from it. The programs are in the folder `examples/C17` of the source of the book, with tests that check the numbers.
6. Lean. Lean is a computer program that checks every step of a proof, and Mathlib is its library. A box with the name "In Lean" gives the Lean name of the statement above it, and you can skip it. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary with a table of the symbols.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, and many of them come from papers. Every exercise has a solution or a hint at the end of its chapter.

A theorem that the book gives without a proof has the word "stated" with it, and its source. The text says at this place that it is not proved here, and no theorem with a full proof rests on it. When the text says that a question is open, it gives the date of this statement. It treats a claim in a preprint in the same way, with its date.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, look for the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Ask of each theorem in which space it holds. It can be a locally convex space, a normed space, a Banach space, a reflexive space, a Hilbert space or $\mathbb{R}^n$. All vector spaces in this book are real. Look for the words "closed", "proper", "attained" and "finite" in the hypotheses and in the conclusion. When you find one, take the word away and look for an example that fails.

Compute before you read a general theorem. These examples come back in many chapters.

- The function $f(x) = \sum n x_n^2$ on $\ell^2$, with the value $+\infty$ where the sum diverges. It is convex and lower semicontinuous, but it is not finite everywhere, and it is not continuous at any point where it is finite.
- The cone of the nonnegative functions in $L^2[0, 1]$. It is closed and it has no interior point.
- The total variation $\sum \lvert u_{i+1} - u_i \rvert$ of a short signal $u$. Its dual variables are numbers between $-1$ and $1$, one for each jump.
- The rotation of the plane by $90°$. It is monotone, and it is not the gradient of a function.
- The function $\lvert x_1 \rvert - \lvert x_2 \rvert$ on the plane. It has more than one good definition of a subdifferential at 0, and they give different sets.
- The symmetric $2 \times 2$ and $3 \times 3$ matrices that are positive semidefinite. The $3 \times 3$ matrices already have the gap of the example above.
- The exponential cone, the closure of the set of $(x, y, z)$ with $y > 0$ and $y e^{x/y} \le z$. With it you can write problems with logarithms.
- The linear program at the start of this page. Chapter 7 finds its solution and its prices, and Chapter 12 follows a smooth curve through the inside of the polygon to the point $(3, 1)$.

Before you read a general theorem, check it on one of them. Run the program of the chapter after you have done a small case by hand.

## Notation

$X$, $Y$ and $Z$ are real vector spaces with a topology, and the text says of which kind. In Chapters 8 to 12 the letters $X$ and $Z$ can also be symmetric matrices. $H$ is a real Hilbert space. $X^*$ is the dual of $X$, and $\langle x, y \rangle$ is the value of $y \in X^*$ at $x$. On $\mathbb{R}^n$ and on $H$ the same brackets are the inner product. $\mathbb{S}^n$ is the space of symmetric $n \times n$ matrices, with $\langle X, S \rangle = \operatorname{tr}(XS)$. We write $X \succeq 0$ if $X$ is positive semidefinite and $X \succ 0$ if it is positive definite. $\mathbb{S}^n_+$ is the cone of the matrices $X \succeq 0$, and $\mathbb{L}^{n+1}$ is the Lorentz cone of the pairs $(x, t)$ with $\lVert x \rVert \le t$. $K^*$ is the dual cone of a cone $K$, as in C4.

$\iota_C$ is the indicator function of a set $C$. It is 0 on $C$ and $+\infty$ outside. $\sigma_C(y)$ is the supremum of $\langle x, y \rangle$ over $x \in C$. $\Gamma_0(X)$ is the set of the proper convex lower semicontinuous functions from $X$ to $\mathbb{R} \cup \{+\infty\}$. $f^*$ is the conjugate of $f$ and $\partial f$ its subdifferential.

Four symbols need care. The polar $C^\circ$ is the set of $y$ with $\langle x, y \rangle \le 1$ for all $x \in C$. N7 has $\lvert \langle x, y \rangle \rvert \le 1$ there, and the two agree when $C = -C$. The letter $A$ is a set, a linear map or a monotone operator. The operators are in Chapter 5, and the text says each time what $A$ is. The parameter of a barrier is $\nu$, and C4 writes $\vartheta$ for it. $L$ is a Lipschitz constant in Parts I and II, and in Chapters 7 and 12 it is the number of bits of a linear program.

## The four parts

Part I, Chapters 1 to 4, is convex analysis in infinite dimension. Chapter 1 separates convex sets and studies polars and recession cones. It proves Farkas's lemma for the images of cones, and the theorems of Bishop and Phelps and of Krein and Šmulian. Chapter 2 is about convex functions and their conjugates. Chapter 3 is about subdifferentials, with the principle of Ekeland and the theorem of Brøndsted and Rockafellar. Chapter 4 proves the duality theorem of Fenchel and Rockafellar and its forms with weaker hypotheses.

Part II, Chapters 5 and 6, goes from functions to operators and leaves convexity. Chapter 5 studies maximally monotone operators, their resolvents, and the methods that split a problem into two easier ones. Chapter 6 is variational analysis: normal cones and subgradients without convexity, and metric regularity.

Part III, Chapters 7 to 10, is about linear and conic programs. Chapter 7 treats polyhedra, the size of the numbers in a linear program, the ellipsoid method and the diameter. Chapter 8 shows which problems you can write with a cone. Chapter 9 proves conic duality and repairs the gaps by facial reduction. Chapter 10 is about hyperbolic polynomials. The determinant of a symmetric matrix is one of them, and its cone is the cone of positive semidefinite matrices.

Part IV, Chapters 11 and 12, is about interior point methods. Chapter 11 builds the self-concordant barriers and their calculus. It proves that each closed convex set of dimension $n$ without lines has a barrier with a parameter at most $n + 1$. Chapter 12 follows the central path and proves the milestone.

## Reading paths

You can read the book in order. The paths below are shorter. Each of them holds every section that its sections use. The first section of a chapter is a small case, and no other section uses it. The paths leave it out, but read it when you come to a new chapter.

| Path | Sections |
| --- | --- |
| The shortest path to the milestone | 11.2 to 11.4 and 12.2 to 12.4 |
| The milestone with the barriers of cones, and linear programs in polynomial time | 1.2 to 1.5, 1.7, 2.2 to 2.5, 3.2, 3.3, 4.2 to 4.4, 7.2 to 7.4, 8.2, 9.2, 11.2 to 11.7 and 12.2 to 12.7 |
| Duality in Banach spaces | 1.2 to 1.5, 1.7, 2.2 to 2.6, 2.8, 3.2, 3.3 and 4.2 to 4.8 |
| Monotone operators and splitting methods | 1.2 to 1.5, 2.2 to 2.4, 2.6, 2.7, 3.2, 3.3, 4.2, 4.3 and 5.2 to 5.9 |
| Subdifferentials without convexity | 1.2 to 1.4, 2.2 to 2.5, 3.2 to 3.5 and 6.2 to 6.8 |
| The geometry of linear programs | 7.2 to 7.7 |
| Conic programs and facial reduction | 1.2 to 1.5, 1.7, 1.8, 2.2 to 2.5, 3.2, 3.3, 4.2 to 4.4, 8.2, 8.3, 8.5 to 8.7, 9.2, 9.3 and 9.5 to 9.7 |
| Hyperbolic polynomials | 1.2 to 1.4, 2.2 to 2.4, 3.2, 3.3, 4.2, 4.3, 8.2, 8.3, 8.5 and 10.2 to 10.7 |
| A course of one semester | 1.2 to 1.8, 2.2 to 2.7, 3.2 to 3.5, 4.2 to 4.5, 5.2 to 5.4, 5.7, 5.8, 8.2, 9.2, 9.3, 9.5, 9.6, 11.2 to 11.4 and 12.2 to 12.4 |

The shortest path to the milestone starts from C4. It assumes that somebody gives you the barrier. The second path also builds the barriers for the usual cones and for each convex domain without lines.
