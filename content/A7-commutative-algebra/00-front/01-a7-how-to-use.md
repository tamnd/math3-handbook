---
title: How to use this book
---

The prime 5 is a product $(2 + i)(2 - i)$ in the Gaussian integers $\mathbb{Z}[i]$, while 3 stays prime there, and $2 = -i(1 + i)^2$ is a square up to a unit. Why do the primes of $\mathbb{Z}$ behave in three ways? This book answers such questions by treating a ring as a space. The points of $\mathbb{Z}[i]$ are its prime ideals, and each of them lies over one prime of $\mathbb{Z}$. Over 5 there are two points, over 3 one point, and over 2 one point that counts twice. The map from the parabola $y^2 = x$ to the $x$-axis, over $\mathbb{R}$, behaves in the same three ways. Over $x = 1$ it has two points, and over $x = 0$ one point that counts twice. Over $x = -1$ it has one point with the residue field $\mathbb{C}$. @fig:a7-chapter-graph shows the thirteen chapters of the book and how they depend on each other.

::: figure fig:a7-chapter-graph {fig=a7-front-chapter-graph width=0.95}
The thirteen chapters of this book in six parts, with short titles. Each box names its part, and the boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it. The dashed arrow says that Chapter 11 uses only Sections 10.1 to 10.3 of Chapter 10.
:::

## Why read it

A commutative ring is a space of points, its spectrum. The points are the prime ideals, and the closed sets are the sets of primes that contain an ideal. The spectrum of $\mathbb{Z}$ has a point for each prime number and one more point for the ideal $(0)$. The spectrum of the ring of polynomials $k[x, y]$ over an algebraically closed field has a point for each point of the plane, a point for each irreducible curve, and the point $(0)$. Most theorems of this book are statements about the dimension and the shape of this space. A prime ideal of height 1 is a curve on a surface. A finite extension of rings is a map of spaces with finite fibres. The local ring at a prime looks at the space near one point, and its completion looks at it with a magnifying glass. A regular local ring is a point at which the space is smooth.

The same tools serve number theory and geometry. The ring of integers of a number field and the ring of a smooth affine curve are both Dedekind domains, and their ideals factor into primes in the same way. The ideal class group measures how far such a ring is from unique factorization, and it is $\mathbb{Z}/2$ for $\mathbb{Z}[\sqrt{-5}]$. The book ends with Gröbner bases, which turn many of its questions into computations that a program can do.

When you finish the book, you can:

- draw the spectrum of $\mathbb{Z}$, $\mathbb{Z}[x]$, $k[x, y]$ and $\mathbb{Z}/n$, find its closed points and its generic points, and read off the minimal primes and the irreducible components;
- localize a ring and a module at a prime, at an element and at any multiplicative set, and prove that a property is local;
- prove that a ring is Artinian exactly when it is Noetherian of dimension 0, and split an Artinian ring into local factors;
- find a minimal primary decomposition, the associated primes and the embedded primes of an ideal, and prove that the radicals do not depend on the decomposition;
- decide whether an element is integral, compute the integral closures of small domains, and use lying over, going up and going down;
- prove the Nullstellensatz in its weak and strong forms, and use Noether normalization to show that $k[x_1, \dots, x_n]$ has dimension $n$;
- prove Krull's principal ideal theorem and the height theorem, and compute the height of an ideal;
- build the $I$-adic completion, prove the Artin-Rees lemma and Krull's intersection theorem, and compute in $\mathbb{Z}_p$ and $k[[x]]$;
- compute the Hilbert function of a graded ring and the Hilbert-Samuel function of a local ring, and prove the dimension theorem;
- prove that a Noetherian local domain of dimension 1 is a discrete valuation ring exactly when it is integrally closed, factor ideals in a Dedekind domain, and compute the class group of $\mathbb{Z}[\sqrt{-5}]$;
- decide whether a local ring is regular by its embedding dimension and by the Jacobian criterion;
- test flatness by ideals and by relations, and use faithful flatness and going down for flat maps;
- divide by several polynomials, run Buchberger's algorithm, and use Gröbner bases to test membership, eliminate variables and compute Hilbert functions.

## Who this book is for

The book is for students in the fourth year of university who have finished A5 Galois Theory and A6 Modules. It is also for adults who learn on their own. You may study with friends or a class, compute the ideals by hand together and compare them with the programs. G7 Algebraic Varieties, T2 Algebraic Number Theory, A16 Cohen-Macaulay Rings, G25 Incidence Geometry and Buildings and A13 Algebraic K-Theory start from this book. G13 Schemes reaches it through G7.

From A4 Rings you need Chapters 1 to 5, 7, 8 and 11. These give prime and maximal ideals, rings of fractions of a domain, factorization and its failure in $\mathbb{Z}[\sqrt{-5}]$, and polynomial rings with Gauss's lemma. They also give the Chinese remainder theorem, modules, Hilbert's basis theorem, Dickson's lemma, varieties and the Lasker-Noether theorem. A4, Section 3.7 stated that the ring $R_P$ is local and left the full proof to this book, and Chapter 2 gives it. A4, Section 11.5 named the Nullstellensatz, and Chapter 6 proves it.

From A5 you need its core, Chapters 1, 2, 4 and 6, with Chapters 5 and 11 and Sections 12.1 and 12.2. These give finite and algebraic extensions with their degrees, separability, finite fields, transcendence bases and the transcendence degree. Chapter 6 of this book proves that the dimension of an affine domain is its transcendence degree. Section 12.1 of A5 puts all finite fields of characteristic $p$ into one algebraic closure, and Chapter 8 of this book uses the inverse limits of Section 12.2.

From A6 you need Chapters 1 to 9 and Sections 12.1 to 12.5. These give modules, exact sequences, projective, injective and flat modules, the tensor product and the localized module, length, local rings and Nakayama's lemma. The reading path of A6 to this book has Chapters 1 to 7 and 9 and Sections 12.1 to 12.3. Also read Sections 8.3 to 8.5 and Sections 12.4 and 12.5 of A6, which that path leaves out. Chapter 2 of this book uses the Fitting ideals of A6, Section 8.5, and Chapter 5 the Cayley-Hamilton theorem for modules of A6, Section 8.4. Chapter 9 uses the Hilbert series of A6, Section 8.3, and Chapter 3 the nilpotent radical and the Hopkins-Levitzki theorem of A6, Sections 12.4 and 12.5. A6, Section 3.4 stated Steinitz's theorem on the modules $I \oplus J$ over a Dedekind domain, and Section 10.7 proves it.

The closure of this book also holds A1, A2, A3, F1, N1 and the school volumes except S22. G1 Topology, N3 Real Analysis, T1 Elementary Number Theory and A8 Representations of Finite Groups are not in the closure. Many readers have met them, and four sections are links to them. Section 1.8 links to the topological spaces of G1, and Section 5.8 to the algebraic integers of A8. Section 8.9 links to the completions of metric spaces of N3, and Section 10.8 to the $p$-adic valuation of T1. You can skip these link sections. Take the test @sec:a7-are-you-ready first. It takes about 45 minutes. Each answer names the section of A4, A5 or A6 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question about one of the rings of @sec:a7-rings, such as how to invert 2 in $\mathbb{Z}/6$, where $2 \cdot 3 = 0$. The chapter answers the question by hand on that ring before it states a theorem for all rings.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and worked examples. A long proof starts with its plan in numbered steps, and the proof follows the plan.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/A7` of the source of the book, with tests that check it. Each chapter also has 9 to 11 figures, each drawn by a program.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Eighteen exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution or a hint.

A few theorems are stated without proof, because their proofs need more than this book can hold. Hochster's theorem on the spaces that are spectra in Chapter 1 and Cohen's structure theorem for complete local rings in Chapter 8 are among them. So are Serre's theorem that a localization of a regular local ring is regular in Chapter 11, and the theorem that a flat family of projective varieties keeps its Hilbert polynomial in Chapter 12. The text marks each of them, says where to find its proof, and checks it on the rings of the book.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Lean is a computer program that checks every step of a proof, and F1, Chapter 12 teaches how to read it. The Lean library Mathlib has the prime spectrum with its topology, localization, Noetherian and Artinian rings, and the Lasker-Noether theorem. It has integral closure with going up and going down, the Nullstellensatz, Noether normalization, and Krull's principal ideal and height theorems. It has the Artin-Rees lemma, the Krull intersection theorem, adic completion, valuation rings, Dedekind domains with the class group, regular local rings, flatness and the division algorithm for monomial orders. It has no dimension theorem for a Noetherian local ring, no Hilbert-Samuel function, no Jacobian criterion and no Buchberger algorithm, so the library of the series proves these results itself.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read the proof of a theorem about all rings, compute the ideal by hand on one of the running rings, and check the theorem on it. After you read the proof, close the book and write it again in your own words.

The book keeps four rules.

- The same rings run through the book, and @sec:a7-rings lists them. Each chapter meets them before it meets a theorem.
- A picture or a worked ideal comes before each abstract step. Each definition is first seen on one of these rings, and each theorem is followed by a check on one of them.
- Every ideal, decomposition and Hilbert function that the text prints is computed again by a Go program, with exact rational or modular arithmetic, so you can compute it again.
- Each chapter has 9 to 11 figures, each drawn by a program in the folder `figs/A7`. The figures show spectra as Mumford drew them, the real points of curves and surfaces, lattices of ideals, staircases of monomial ideals and the value groups of valuations.

You can check some numbers of the book now. With the lexicographic order and $x > y > z$, the reduced Gröbner basis of the ideal $(y - x^2, z - x^3)$ is $x^2 - y$, $xy - z$, $xz - y^2$ and $y^3 - z^2$. Its only element without $x$ is $y^3 - z^2$, the equation of the cusp. The cone $xz = y^2$ has the Hilbert function $2n + 1$, and the twisted cubic has $3n + 1$. For the node and for the cusp, the length of $A/\mathfrak{m}^n$ is $2n - 1$, so the multiplicity is 2 and the dimension is 1. The ring $k[x, y]/(x^2, xy)$ has the Hilbert function $1, 2, 1, 1, 1, \dots$. Chapters 9 and 13 explain these numbers.

Run the program of a chapter after you have done a small case by hand. Then compare your ideal with the ideal of the program. If they differ, check first that you used the same monomial order.

## Notation

All rings are commutative with 1, and $A$, $B$ and $R$ are rings. $k$ is a field, and $K$ is the field of fractions of a domain. $\mathfrak{p}$ and $\mathfrak{q}$ are prime ideals, $\mathfrak{m}$ is a maximal ideal, and $I$ and $J$ are ideals. $\operatorname{Spec} A$ is the prime spectrum. $V(I)$ is the closed set of the primes that contain $I$, and $D(f)$ is the open set of the primes that do not contain $f$. $I(Y)$ is the ideal of a set $Y$ of primes. $\operatorname{rad}(I)$ is the radical of $I$, and $\operatorname{nil}(A)$ is the nilradical.

$S^{-1}A$ is the localization at a multiplicative set $S$, $A_\mathfrak{p}$ is the localization at $\mathfrak{p}$, and $A_f$ is the localization at the powers of $f$. $k(\mathfrak{p}) = A_\mathfrak{p}/\mathfrak{p}A_\mathfrak{p}$ is the residue field of $\mathfrak{p}$. For a module $M$, $\operatorname{Supp} M$ is its support, $\operatorname{Ann} M$ its annihilator and $\operatorname{Ass} M$ its set of associated primes. $\dim A$ is the Krull dimension, and $\operatorname{ht} \mathfrak{p}$ is the height of $\mathfrak{p}$. $(A, \mathfrak{m}, k)$ is a local ring with maximal ideal $\mathfrak{m}$ and residue field $k$.

$\hat{A}$ is the $I$-adic completion, and $\operatorname{gr}_I(A)$ is the associated graded ring. $H_M(n)$ is the Hilbert function of a graded module. The Hilbert-Samuel function of an $\mathfrak{m}$-primary ideal $\mathfrak{q}$ is $n \mapsto \operatorname{length}(A/\mathfrak{q}^n)$. $d(A)$ is the degree of the Hilbert-Samuel polynomial, and $\delta(A)$ is the least number of generators of an ideal of definition. $v$ is a valuation, and $\operatorname{Cl}(A)$ is the ideal class group. $\operatorname{edim} A = \dim_k \mathfrak{m}/\mathfrak{m}^2$ is the embedding dimension. In Chapter 13, $<$ is a monomial order, $\operatorname{LT}(f)$ is the leading term and $\operatorname{LM}(f)$ the leading monomial of $f$, $\operatorname{in}(I)$ is the initial ideal, and $S(f, g)$ is the S-polynomial.

The letter $V$ names a set of primes, or in Chapter 6 a set of points, and not a vector space. The letter $v$ is a valuation, and not a vector. A reference such as "A4, Theorem 11.4" points to a result of A4.

## The six parts

Part I, Chapters 1 and 2, is the spectrum and localization. Chapter 1 builds the spectrum with its Zariski topology, the nilradical and the radical, irreducible components and generic points, and the Krull dimension. It shows that $\mathbb{Z}[x]$ has dimension 2. Chapter 2 builds fractions in a ring with zero divisors, the ideals and modules of a localization, local properties, the support of a module and the fibres of a ring map.

Part II, Chapters 3 and 4, is about finiteness conditions. Chapter 3 proves Cohen's theorem, and that a ring is Artinian exactly when it is Noetherian of dimension 0. It splits an Artinian ring into a product of local rings. Chapter 4 proves that the radicals of a minimal primary decomposition do not depend on the decomposition, builds the associated primes of a module, and computes the decomposition $(x^2, xy) = (x) \cap (x^2, y)$.

Part III, Chapters 5 and 6, is integrality and the Nullstellensatz. Chapter 5 builds integral extensions and integral closures, and proves lying over, going up and going down. It reads the fibres of $\mathbb{Z} \subset \mathbb{Z}[i]$ over 2, 3 and 5 as a model of lying over. Chapter 6 proves Zariski's lemma, the weak and strong Nullstellensatz and Noether normalization. It shows that the dimension of an affine domain is its transcendence degree.

Part IV, Chapters 7 to 9, is dimension theory. Chapter 7 proves Krull's principal ideal theorem and the height theorem, and shows that the ideal of the twisted cubic has height 2 but needs three generators. Chapter 8 builds the $I$-adic completion, proves the Artin-Rees lemma and Krull's intersection theorem, and lifts roots by Hensel's method. Chapter 9 builds Hilbert functions and Hilbert-Samuel functions. It proves the dimension theorem, the milestone of the book. For a Noetherian local ring, the dimension, the degree of the Hilbert-Samuel polynomial and the least number of generators of an ideal of definition are equal.

Part V, Chapters 10 and 11, is about dimension one and regularity. Chapter 10 builds valuation rings, discrete valuation rings and Dedekind domains. It factors ideals into primes, computes the class group of $\mathbb{Z}[\sqrt{-5}]$, and proves Steinitz's theorem on modules over a Dedekind domain. Chapter 11 builds regular local rings, proves that they are domains, and decides which points of a variety are smooth by the Jacobian criterion.

Part VI, Chapters 12 and 13, is flatness and computation. Chapter 12 tests flatness by ideals and by relations, builds faithfully flat maps, and proves going down for flat maps. It shows that a completion is flat. Chapter 13 builds monomial orders, the division algorithm in several variables, Gröbner bases and Buchberger's algorithm. It uses them to test membership, to eliminate variables and to compute Hilbert functions.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. The program of @fig:a7-chapter-graph checks that each path holds every chapter that the main theorems of its chapters use. A few examples use more, and the paths below name them.

- The core, for every reader: Chapters 1 to 4.
- The path to the milestone: the core, then Chapters 7, 8 and 9. Some examples in Chapter 7 use the dimension of an affine algebra from Section 6.6 and the strong Nullstellensatz of Section 6.4. You can take these two results as given.
- The path to G7 Algebraic Varieties: the core, then Chapters 5 to 9, Sections 10.1 to 10.3, and Chapter 11.
- The path to T2 Algebraic Number Theory: the core, then Chapters 5 and 10.
- The path to G13 Schemes: the core, then Chapters 5, 7 and 8, Sections 10.1 to 10.4, and Chapter 12. For the examples in Chapter 7, see the path to the milestone. The end of Section 12.8 uses the Hilbert polynomial, so read Sections 9.2 and 9.3 before it.
- The path to A16 Cohen-Macaulay Rings: Chapters 1 to 9, Sections 10.1 to 10.3, and Chapters 11 and 12. One proposition of Section 12.2 uses the Dedekind domains of Section 10.4, and you can skip it.
- A course of one semester: Chapters 1 to 7.
