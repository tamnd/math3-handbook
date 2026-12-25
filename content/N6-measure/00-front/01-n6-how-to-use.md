---
title: How to use this book
---

Let $f_n$ be the function on $[0, 1]$ that is 1 at the first $n$ rational numbers of a list of all of them, and 0 at every other point. Each $f_n$ has Riemann integral 0. The functions increase, and their limit is the function that is 1 at every rational number and 0 at every irrational number. That limit has no Riemann integral at all. So a limit of integrable functions, each with integral 0, has lost its integral. Analysis takes limits all the time, and an integral that breaks at limits is a poor tool. This book builds the integral of Lebesgue, which does not break. First it says how large a set is: it builds a measure. Then it integrates against the measure. @fig:n6-chapter-graph shows the five parts of the book, the chapters in each, and how the parts depend on each other.

::: figure fig:n6-chapter-graph {fig=n6-front-chapter-graph width=0.95}
The five parts of this book and the chapters in each. An arrow from one part to another says that the second part uses the first. An arrow that follows from a chain of other arrows is not drawn. Parts I and II, shaded, are the core. Parts IV and V both use Part III, and they do not use each other.
:::

## Why read it

Measure theory is the language of most of modern analysis. Probability is measure theory with total mass 1: an event is a measurable set, a random variable is a measurable function, and an expectation is an integral. Fourier analysis works in the spaces $L^1$ and $L^2$ that this book builds. Partial differential equations, ergodic theory and geometric measure theory all start from the limit theorems of Chapter 6 and from the derivatives of measures of Chapters 9 and 10.

The book asks three questions. Which sets can have a size, and how is the size built? How do we integrate against a size, so that limits and integrals commute? How do we take a derivative of one size with respect to another? The answers are Carathéodory's construction of Lebesgue measure, the monotone and dominated convergence theorems, and the theorem of Radon and Nikodym. The milestone of the book joins them. Lebesgue's differentiation theorem says that the averages of an integrable function over small balls around a point tend to the value of the function at almost every point.

When you finish the book, you can:

- explain why the Riemann integral fails at limits, and why no length can be defined on all subsets of the line;
- work with σ-algebras, generators and Borel sets, and prove that two measures are equal by the π-λ theorem;
- build Lebesgue measure on $\mathbb{R}$ and $\mathbb{R}^n$, and the measure of an increasing function, from an outer measure;
- integrate a measurable function against any measure, and use the monotone and dominated convergence theorems and Fatou's lemma;
- compute double integrals with the theorems of Fubini and Tonelli, and know when the order of integration matters;
- work in the spaces $L^p$ with the inequalities of Hölder and Minkowski, convolution and the modes of convergence;
- split a signed measure into its positive and negative parts, and find the derivative of one measure with respect to another;
- prove Lebesgue's differentiation theorem with the maximal function of Hardy and Littlewood;
- change variables in an integral over $\mathbb{R}^n$ for every integrable function;
- build a measure from a positive linear functional by the Riesz representation theorem;
- compute the Hausdorff dimension of a self-similar set such as the Cantor set.

## Who this book is for

The book is for students in the third year of university who have finished N2 Multivariable Calculus and G1 Topology. It is also for adults who learn on their own and want measure theory with full proofs and many pictures. Measure theory has a name for being dry, and this book takes care that it is not: each new idea is first shown on a picture or a small example. P3 Probability Theory and N7 Functional Analysis start from this book. N8 Fourier Analysis, N16 Ergodic Theory and N20 Geometric Measure Theory use it.

You need the Riemann integral, improper integrals and uniform convergence of N1, and the integral over a box, Fubini's theorem on a box and the change of variables theorem of N2. From N3 you need metric spaces, compact sets and the Cantor set, normed and Banach spaces, functions of bounded variation, and the sets of measure zero and Lebesgue's criterion of N3, Chapter 13. From G1 you need compact and locally compact spaces and the Urysohn lemma, and from F1 countable and uncountable sets. From A1 you need determinants and elementary matrices, which Chapter 11 uses. Take the test @sec:n6-are-you-ready first. It takes about 45 minutes. Each answer names the section of F1, N1, N2, N3 or G1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section opens with a picture or a worked example on a small case, such as a finite set, an interval or a step function. Then it gives the definitions, the theorems with full proofs, and more examples. A proof longer than half a page starts with its plan in a few numbered steps. A theorem that the book states without proof says so, and names a source. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the σ-algebra generated by a family of subsets of a finite set and the area of a planar set squeezed between dyadic squares. Others are the maximal function of a sequence and the dimension of a self-similar set. The programs are in the folder `examples/N6` of the source of the book, with tests that check their numbers against exact values. Most figures of the book are drawn from the output of such a program.
6. Boxes with the name "In Lean". Some theorems of the book are also proved in Lean, a computer program that checks every step of a proof. Lean's library has a large part of measure theory, so these boxes are many. The box gives the name of the theorem in Lean and its statement as Lean reads it. You can skip these boxes. F1, Chapter 12 teaches how to read them.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Draw the picture first. Before you read a definition about σ-algebras, take a set of four points and write the family down. Before you read a proof about a sequence of functions, draw three of the functions. Most of the counterexamples in this book are a bump that moves, a spike that grows or a plateau that spreads, and a picture of them shows at once what a theorem rules out.

Ask what fails without each hypothesis. The theorems of measure theory have short statements with careful conditions: the measure is σ-finite, the functions are nonnegative, the sequence is dominated. For each condition the book gives an example where the theorem fails without it. Find the example before you read it.

Keep the line in mind. Most theorems hold for every measure on every set, but almost all of them were first found for length on the line. When a statement looks abstract, read it for Lebesgue measure on $[0, 1]$ first, then for counting measure on the positive integers, where an integral is a sum of a series.

## Notation

A measure space is $(X, \mathcal{A}, \mu)$: a set $X$, a σ-algebra $\mathcal{A}$ of subsets of $X$, and a measure $\mu$ on $\mathcal{A}$. The letters $\mu$ and $\nu$ name measures; in the statistics volumes $\mu$ is a mean, and in this book it is never one. The σ-algebra generated by a family $\mathcal{C}$ is $\sigma(\mathcal{C})$, and the Borel sets of a space $X$ are $\mathcal{B}(X)$. Lebesgue measure on $\mathbb{R}^n$ is $m$, or $m_n$ when the dimension matters, and $m^*$ is Lebesgue outer measure. The integral of $f$ against $\mu$ is $\int f \, d\mu$, and against Lebesgue measure it is also written $\int f(x) \, dx$. The positive and negative parts of $f$ are $f^+$ and $f^-$. The norm of $L^p(\mu)$ is $\|f\|_p$, and the exponent conjugate to $p$ is $p'$, with $1/p + 1/p' = 1$. For measures, $\nu \ll \mu$ says that $\nu$ is absolutely continuous with respect to $\mu$, $\mu \perp \nu$ says that they are mutually singular, and $d\nu/d\mu$ is the derivative of Radon and Nikodym. The product of two measures is $\mu \times \nu$, and the convolution of two functions is $f * g$. The maximal function of $f$ is $Mf$. The $s$-dimensional Hausdorff measure is $\mathcal{H}^s$ and the Hausdorff dimension of a set $E$ is $\dim_H E$. The words "almost everywhere", written a.e., mean "except on a set of measure zero". A reference such as "N3, Theorem 13.4" points to a numbered statement in N3.

## The five parts

Part I, Chapters 1 to 3, builds measures. Chapter 1 shows where the Riemann integral fails and why no length fits all subsets of the line: the Vitali set. Chapter 2 sets up σ-algebras, measures and the π-λ theorem, which proves that two measures are equal. Chapter 3 builds Lebesgue measure from covers by intervals and Carathéodory's criterion, and the measures of increasing functions in the same way. Part II, Chapters 4 to 6, builds the integral: measurable functions, the integral of Lebesgue against any measure, and the limit theorems of Beppo Levi, Fatou and Lebesgue. Part III, Chapters 7 to 9, gives three ways to make new objects from measures. They are products of measures with the theorems of Fubini and Tonelli, the spaces $L^p$, and the derivative of one measure with respect to another. Part IV, Chapters 10 and 11, is about measure in $\mathbb{R}^n$. Chapter 10 proves Lebesgue's differentiation theorem, the milestone of the book, and Chapter 11 proves the change of variables formula for every integrable function. Part V, Chapters 12 and 13, puts measures on other spaces: Radon measures on a locally compact space, built from linear functionals, and Hausdorff measure on a metric space, which measures sets of any dimension.

## Reading paths

You can read the book in order. Chapters 1 to 6 are the core, and every path starts with them. The paths below add chapters for the book that you read next.

- To P3 Probability Theory: the core, then Chapters 7, 8 and 9, with their Link sections.
- To N7 Functional Analysis: the core, then Chapters 7, 8, 9 and 12.
- To harmonic analysis and partial differential equations: the core, then Chapters 7, 8, 10 and 11.
- To geometric measure theory and fractals: the core, then Chapters 7, 8, 10, 11 and 13.
- A course of one semester: Chapters 1 to 8, with Sections 1.6, 3.6, 6.6 and 8.8 left out.

Some sections end a chapter with the word "Link" in their heading. They connect the chapter to P1 Probability, a book that is not a prerequisite of this one. There the book proves the results that P1 states and leaves to this book, such as the existence of the uniform probability on $[0, 1]$ and the strong law of large numbers. You can skip them, and no later chapter needs them.
