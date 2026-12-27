---
title: How to use this book
---

The real function $1/(1 + x^2)$ is smooth on the whole line, yet its Taylor series about 0 converges only for $|x| < 1$. Nothing on the real line explains this. In the complex plane the reason is plain: the function has poles at $i$ and $-i$, at distance 1 from 0. This book studies functions of a complex variable that have a derivative. That one condition gives much more than it gives for real functions. A function with one complex derivative has derivatives of all orders and is the sum of its Taylor series. Its values inside a circle follow from its values on the circle. Integrals along closed curves can be computed from a few numbers at isolated points, and they give real integrals and sums of series that N1 Calculus could not reach. @fig:n5-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:n5-chapter-graph {fig=n5-front-chapter-graph width=0.85}
The thirteen chapters of this book in four parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. An arrow that follows from a chain of two arrows is not drawn. So each part also uses every part before it.
:::

## Why read it

Complex analysis is a tool for the rest of mathematics and for physics. The residue theorem computes integrals such as $\int_0^\infty \frac{\sin x}{x} \, dx$ and sums such as $\sum_{n \ge 1} 1/n^2$. The argument principle counts the zeros of a function inside a curve, and engineers use it to decide whether a system is stable. Harmonic functions are the real parts of holomorphic functions, so the steady temperatures and the potentials of the plane come from complex functions. Conformal maps carry these problems from one region to another. The gamma function and the zeta function of number theory live in the complex plane, and so do the elliptic functions that parametrize cubic curves.

When you finish the book, you can:

- compute with complex numbers, power series, the exponential, the logarithm and complex powers, and choose a branch of a logarithm on a region;
- integrate along curves, and prove Cauchy's theorem and Cauchy's integral formula with their consequences: Liouville's theorem, the identity theorem and the maximum modulus principle;
- expand a function in a Laurent series, classify its isolated singularities, and compute residues;
- evaluate real integrals and sums of series with the residue theorem, and count zeros with the argument principle and Rouché's theorem;
- solve the Dirichlet problem in the disc with the Poisson integral, and move it to other regions by conformal maps;
- work with Möbius transformations and the Schwarz lemma, and prove the Riemann mapping theorem, the milestone of the book;
- build entire functions with given zeros and meromorphic functions with given poles, and continue functions along paths;
- prove the main facts about the gamma function, the zeta function and the Weierstrass elliptic function.

## Who this book is for

The book is for students in the second year of university who have finished N3 Real Analysis and N2 Multivariable Calculus. It is also for adults who learn on their own and want the complex analysis that the rest of mathematics uses. N8 Fourier Analysis, G6 Riemann Surfaces, T3 Analytic Number Theory and T4 Elliptic Curves start from it.

You need all of N3: metric spaces, compact and connected sets, uniform convergence and the Arzelà-Ascoli theorem. From N2 you need the Jacobian matrix (Chapter 4), the Laplacian and harmonic functions (Chapter 6), line integrals and the winding number (Chapter 12), and Green's theorem (Chapter 13). From N1 you need series and power series (Chapters 4 and 15), improper integrals and the gamma function (Chapter 12), and the elementary functions (Chapter 16). You do not need to know the complex numbers already: Chapter 1 builds them from pairs of real numbers. Take the test @sec:n5-are-you-ready first. It takes about 45 minutes. Each answer names the section of N1, N2 or N3 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. A box with the name "Pitfall" names an error that is easy to make. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/N5` of the source of the book, with tests that check them.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Some exercises ask for a computation with a program, and some ask for a proof in Lean. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Draw pictures. A complex function maps a region of one plane to a region of another, so you cannot draw its graph. Draw instead the image of a grid of lines, or the curves where the real part or the imaginary part is constant. Most chapters open with such a picture. A small square near a point where the derivative is not zero goes to a small square that is turned and scaled. Keep that picture in mind: it is the meaning of the complex derivative.

Compute residues and integrals by hand until the steps are routine. Then check the answers with the Go programs of the book, which compute contour integrals by the trapezoidal rule and count zeros along a curve.

## Notation

A complex number is $z = x + iy$ with $x$ and $y$ real, and $\bar z = x - iy$ is its conjugate. The modulus is $|z|$, the set of its arguments is $\arg z$, and $\operatorname{Arg} z$ in $(-\pi, \pi]$ is the principal argument. The open disc with centre $a$ and radius $r$ is $D(a, r)$, and $\mathbb{D} = D(0, 1)$ is the unit disc. The extended plane is $\hat{\mathbb{C}} = \mathbb{C} \cup \{\infty\}$. For a curve $\gamma$, the integral of $f$ along $\gamma$ is $\int_\gamma f(z) \, dz$, and $n(\gamma, a)$ is the index of $\gamma$ about the point $a$. The residue of $f$ at $a$ is $\operatorname{Res}(f, a)$. For an open set $U$, the set $H(U)$ holds the holomorphic functions on $U$. The Weierstrass elliptic function of a lattice $\Lambda$ is $\wp$. A reference such as "N3, Theorem 10.3" points to a numbered statement in N3.

## The four parts

Part I, Chapters 1 to 4, gives the foundation. It builds the complex numbers, defines the complex derivative, and shows that power series are holomorphic. It then integrates along curves and proves Cauchy's theorem and Cauchy's integral formula. Every later chapter uses Part I. Part II, Chapters 5 to 7, studies isolated singularities. It expands functions in Laurent series, proves the residue theorem, and uses it to evaluate real integrals, to sum series and to count zeros. Part III, Chapters 8 to 10, studies the geometry of holomorphic maps. It solves the Dirichlet problem in the disc, studies Möbius transformations and other conformal maps, and proves the Riemann mapping theorem with normal families. Part IV, Chapters 11 to 13, studies functions on the whole plane: entire functions as infinite products, analytic continuation, the gamma and zeta functions, and the elliptic functions.

## Reading paths

You can read the book in order. Chapters 1 to 6 are the core, and every path starts with them. The paths below add chapters for the book that you read next.

- To the Riemann mapping theorem: the core, then Chapters 7, 9 and 10. Section 9.9 also uses Chapter 8, and you can skip it.
- For physics and engineering: the core, then Chapters 8 and 9.
- To T3 Analytic Number Theory and T4 Elliptic Curves: the core, then Chapters 11, 12 and 13. Chapter 12 also uses Section 8.6, and Chapter 13 uses Sections 9.1 and 9.2.
- To G6 Riemann Surfaces: the core, then Chapters 7 to 13.
- A course of one semester: Chapters 1 to 7, 9 and 10.
