---
title: How to use this book
---

A sequence of continuous functions converges to a limit at each point. Is the limit continuous? Can you integrate it term by term? Does the equation $y' = f(t, y)$ have a solution on a whole interval, and is there only one? N1 Calculus answered such questions one at a time, with a new argument for each. This book gives the common language behind those arguments. A function is a point of a space of functions. The distance between two functions is the largest gap between their graphs. A limit, a closed set, a complete space and a compact set then mean the same thing for numbers, for points of the plane, for sequences, for strings of letters and for functions. @fig:n3-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:n3-chapter-graph {fig=n3-front-chapter-graph width=0.95}
The fourteen chapters of this book in five parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. An arrow that follows from a chain of two arrows is not drawn. So Part III also uses Part I, and Parts IV and V also use Parts I and II. Parts IV and V do not use each other.
:::

## Why read it

N1 worked with real numbers and with real functions on intervals. This book works in any space where a distance is given. The spaces include the line and the plane, spaces of sequences, the continuous functions on an interval, the words of a code, and the p-adic numbers of number theory. The same few theorems then solve problems that look different. One fixed point theorem gives the iterations $x_{n+1} = g(x_n)$ of N1, the solutions of differential equations and integral equations, and the fractal pictures of iterated maps. One compactness theorem says which families of functions have a uniformly convergent subsequence. One density theorem says which algebras of functions can approximate every continuous function.

When you finish the book, you can:

- work in any metric space with open and closed sets, limits, completeness, compactness and connectedness;
- prove that the three forms of compactness are the same for metric spaces, and use compactness to get maxima, uniform continuity and finite covers;
- treat the continuous functions on a compact space as a complete normed space, and decide which of its subsets are compact (Arzelà-Ascoli) and which subalgebras are dense (Stone-Weierstrass);
- solve equations by the contraction mapping principle, and prove the Picard-Lindelöf theorem on a whole interval;
- use the Baire category theorem, and show that most continuous functions have a derivative at no point;
- differentiate maps between normed spaces, and prove the inverse and implicit function theorems by a contraction;
- integrate against a function of bounded variation, and decide which bounded functions are Riemann integrable (Lebesgue's criterion);
- build a first Lebesgue integral on an interval from step functions.

## Who this book is for

The book is for students in the second year of university who have finished N1 Calculus. It is also for adults who learn on their own and want the analysis that the rest of mathematics uses. It is the first book of the second year. N4 Ordinary Differential Equations, N5 Complex Analysis and G1 Topology start from it, and N6 Measure and Integration and N7 Functional Analysis use it all the time.

You need all of N1, and the proofs of F1 Proofs: quantifiers, sets and functions, equivalence relations, and countable sets. Most readers also know N2 Multivariable Calculus and A1 Linear Algebra. They help, but the book does not need them. A section with the name of N2 or A1 in its title connects the two books, and you can skip it. Outside those sections the text says in plain words what it uses. For example, a vector space is a set with an addition and a scaling by real numbers that obey the usual rules. Take the test @sec:n3-are-you-ready first. It takes about 40 minutes. Each answer names the section of N1 or F1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/N3` of the source of the book, with tests that check them.
6. Boxes with the name "In Lean". Most theorems of the book are also proved in Lean, a computer program that checks every step of a proof. The box gives the name of the theorem in Lean and its statement as Lean reads it. You can skip these boxes. F1, Chapter 12 teaches how to read them.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Test each definition on more than one space. A statement that is true on the line can fail in a space of sequences or of functions. For each new idea, look at the line, the plane with the taxicab distance, a space with the discrete metric, and the continuous functions on $[0, 1]$. The discrete metric makes every set open and closed. The space of functions shows what changes when the dimension is not finite.

Draw pictures. A ball in the taxicab distance is a square on its corner. A ball of functions is a band of width $2r$ about a graph. Most of the proofs in this book start from such a picture.

A computer with the Go programs of the book is useful to check computations and to see the iterations of a contraction converge. Do the small cases by hand first.

## Notation

The letter $d$ is a metric, and $(X, d)$ is a metric space. The open ball with centre $x$ and radius $r$ is $B(x, r)$, and the closed ball is $\overline{B}(x, r)$. For a compact metric space $K$, the space $C(K)$ holds the continuous real functions on $K$. For a set $X$, the space $B(X)$ holds the bounded real functions on $X$. Both have the uniform norm $\|f\|_\infty = \sup_x |f(x)|$. The spaces of sequences are $\ell^1$, $\ell^2$ and $\ell^\infty$. For normed spaces $X$ and $Y$, the space $L(X, Y)$ holds the bounded linear maps from $X$ to $Y$, and $Df(x)$ is the derivative of a map $f$ at $x$. The variation of a function $f$ on $[a, b]$ is $V(f)$, the Riemann-Stieltjes integral is $\int f \, d\alpha$, and $\omega_f(x)$ is the oscillation of $f$ at $x$. A reference such as "N1, Theorem 6.4" points to a numbered statement in N1.

## The five parts

Part I, Chapters 1 to 3, gives the language of distances. It starts from examples of metric spaces, and defines open and closed sets and limits. It then builds the completion of a metric space, with the real numbers and the p-adic numbers as completions of the rational numbers. Part II, Chapters 4 to 6, proves the main facts on compact sets, continuous maps and connected sets. Part III, Chapters 7 to 10, studies spaces of functions: normed spaces and uniform convergence, the contraction mapping principle, the Baire category theorem, and the Arzelà-Ascoli theorem. Part IV, Chapters 11 to 13, returns to the derivative and the integral of N1. It differentiates maps between normed spaces, integrates against functions of bounded variation, and proves Lebesgue's criterion for the Riemann integral. Part V, Chapter 14, proves the Stone-Weierstrass theorem, the milestone of the book.

## Reading paths

You can read the book in order. Chapters 1 to 7 are the core, and every path starts with them. The paths below add chapters for the book that you read next.

- To N4 Ordinary Differential Equations: the core, then Chapters 8, 10 and 11.
- To N5 Complex Analysis: the core, then Chapters 10 and 14.
- To G1 Topology: the core, then Chapters 9, 10 and 14.
- To N6 Measure and Integration and N7 Functional Analysis: the core, then Chapters 8, 9, 12 and 13.
- A course of one semester: Chapters 1 to 8, 10 and 14.
