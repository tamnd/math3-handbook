---
title: How to use this book
---

A string of length 1 is held at both ends, and a force $f$ pushes on it. Its shape $u$ solves $-u'' = f$ with $u(0) = u(1) = 0$. The solution is $u = Kf$, where $(Kf)(x) = \int_0^1 (\min(x, y) - xy) f(y) \, dy$. For $f = 1$ this gives $u(x) = x(1 - x)/2$, and you can check that $-u'' = 1$. The functions $\sin(n\pi x)$ satisfy $K \sin(n\pi x) = \sin(n\pi x)/(n^2\pi^2)$. So $K$ acts on them as a diagonal matrix with the entries $1/(n^2\pi^2)$. For a matrix, the sum of the diagonal entries is the sum of the eigenvalues. For $K$, the integral of its kernel along the diagonal is $\int_0^1 (x - x^2) \, dx = 1/6$. If the rule for matrices holds for $K$, then the sum of $1/(n^2\pi^2)$ is $1/6$, and the sum of $1/n^2$ is $\pi^2/6$. The rule does hold for $K$, and this book proves it. It also shows where such rules fail. The Volterra operator $(Vf)(x) = \int_0^x f$ has no eigenvalues at all, although every matrix that approximates it has eigenvalues. @fig:n7-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:n7-chapter-graph {fig=n7-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 5 are the core. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, so Chapter 12 uses Chapters 1 to 5. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

Linear algebra solves equations in a space of finite dimension. Many equations of analysis are linear too, but their unknowns are functions, and the space of functions has infinite dimension. A differential equation, an integral equation and a problem of best approximation are all of this kind. Functional analysis treats each space of functions as one object with a norm. It then asks which theorems of linear algebra survive the step to infinite dimension. The answer is that some survive, some survive with a new hypothesis, and some fail. A complex square matrix always has an eigenvalue, but $V$ has none. A linear map on a space of finite dimension is always continuous, but differentiation on the polynomials with the sup norm on $[0, 1]$ is not. The book proves the theorems that survive and shows an example for each one that fails. Its milestone is the spectral theorem for compact self-adjoint operators, with the Fredholm alternative. These two theorems solve the problem of the string above, and with it many problems of vibration and heat. The book ends with the distributions, which let you differentiate a function with a corner, and which carry the theory of partial differential equations.

When you finish the book, you can:

- compute norms of sequences, functions and operators, and decide whether a normed space is complete, separable, strictly convex or uniformly convex;
- find the nearest point of a closed subspace of a Hilbert space, expand a function in an orthonormal basis, and solve a weak boundary value problem by the Lax-Milgram theorem;
- identify the duals of $c_0$, $\ell^p$, $L^p$ and $C(K)$, and show that $\ell^1$, $L^1$ and $C[0, 1]$ are not reflexive;
- extend a functional by the Hahn-Banach theorem, separate convex sets by a closed hyperplane, and build a Banach limit;
- use the uniform boundedness principle, the open mapping theorem and the closed graph theorem, and say which hypothesis of completeness each one needs;
- work with weak and weak-star convergence, prove the Banach-Alaoglu theorem from Tychonoff's theorem, and find the extreme points of a unit ball;
- compute the adjoint and the spectrum of an operator, split the spectrum into its point, continuous and residual parts, and compute a spectral radius by Gelfand's formula;
- prove the Fredholm alternative for $I - K$ with $K$ compact, describe the spectrum of a compact operator, and compute the index of a Fredholm operator;
- prove the spectral theorem for compact self-adjoint operators, the min-max principle and Mercer's theorem, and sum $1/n^2$ and $1/n^4$ with them;
- compute the Gelfand transform of $\ell^1(\mathbb{Z})$ and prove Wiener's lemma;
- differentiate a distribution, compute the fundamental solution of the Laplacian in the plane, and say why the space of test functions has no norm that gives its convergence.

## Who this book is for

The book is for students in the third year of university who have finished N6 Measure and A2 Advanced Linear Algebra. It is also for adults who learn on their own. It is the second analysis book of the third year, after N6. N8 Fourier Analysis, N15 Several Complex Variables and N16 Ergodic Theory start from it, and N20 Geometric Measure Theory uses it. P6 Stochastic Calculus, P8 High-Dimensional Probability, C17 Convex Analysis, F22 Proof Mining and X6 Condensed Mathematics start from it too.

You need the core of N6 and its Chapters 7, 8, 9 and 12, as N6 says in its path to this book. These give the spaces $L^p$ with Hölder's inequality, the projection theorem in $L^2$, the Radon-Nikodym theorem, and the Riesz representation of the functionals on $C(K)$ by measures. You need the analysis path of A2, Chapters 1 to 6, 8, 9 and 13. It gives dual spaces and the double dual, inner products and adjoints, the spectral theorem for normal operators, and the norms and spectral radius of matrices.

From N3 you need the core, Chapters 1 to 7, and Chapters 8, 9, 12 and 13, as N3 says in its path to this book. They give normed spaces and Banach spaces, bounded linear maps, the Neumann series, and the Baire category theorem with the uniform boundedness principle. They also give the functions of bounded variation with the Riemann-Stieltjes integral, and the completeness of $L^1[a, b]$. This book also uses three parts of N3 that its path to this book does not name. The first is the Arzelà-Ascoli theorem with the compact operators of N3, Chapter 10. The second is the Stone-Weierstrass theorem of N3, Chapter 14. The third is the inverse function theorem of N3, Section 11.6, which Section 5.7 uses. From G1 you need Chapters 1 to 3, 5 to 7, 9, 11 and 12, as G1 says in its path to this book. Chapter 7 of this book also uses the nets of G1, Chapter 8. From F3 you need the axiom of choice and Zorn's lemma, F3, Sections 1.6 and 7.3. Section 8.4 and Chapter 12 use Green's theorem of N2, Section 13.4, and Chapter 12 uses Gauss's theorem of N2, Section 15.5.

The closure of this book also holds A1, F1, N1 and N2, and the school volumes. Take the test @sec:n7-are-you-ready first. It takes about 45 minutes. Each answer names the section of N6, A2, A1, N3 or G1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a space or an operator on which you can compute by hand. Then it gives the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the norm of a matrix that approximates $V$, the eigenvalues of a matrix that approximates $K$, and the coefficients of $1/f$ in Wiener's lemma. The programs are in the folder `examples/N7` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has a large part of functional analysis. Many definitions and theorems of this book are tied to their names in Mathlib, and each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs are long or need the tools of later books. The text marks each of them, says where to find its proof, and checks it on examples. Some chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure, such as N4 Ordinary Differential Equations or N5 Complex Analysis. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Compute before you read a theorem. Four operators come back in every chapter.

- The Volterra operator $V$ on $L^2[0, 1]$, with $(Vf)(x) = \int_0^x f$. It sends $1$ to $x$, $x$ to $x^2/2$, and $x^{n-1}/(n-1)!$ to $x^n/n!$. Its norm is $2/\pi$, it has no eigenvalues, and its spectrum is $\{0\}$.
- The right shift $S$ on $\ell^2$, with $S(x_1, x_2, \ldots) = (0, x_1, x_2, \ldots)$. It keeps every norm, but it is not onto, and it has no eigenvalues. Its spectrum is the closed unit disc. The left shift has each $z$ with $|z| < 1$ as an eigenvalue, with the eigenvector $(1, z, z^2, \ldots)$.
- The multiplication operator $M$ on $L^2[0, 1]$, with $(Mf)(x) = x f(x)$. It is self-adjoint, its spectrum is $[0, 1]$, and it has no eigenvalues.
- The operator $K$ of the string above. It is compact and self-adjoint, with the eigenvalues $1/(n^2\pi^2)$ and the eigenfunctions $\sqrt{2} \sin(n\pi x)$.

Before you read a general theorem, check it on one of them.

Check each theorem on matrices first. Most theorems of this book have a version for matrices that A1 or A2 proved. Write that version down, and then ask which step of its proof needs finite dimension. The text does the same, and then shows what fails or changes in infinite dimension.

Run the program of the chapter after you have done a small case by hand. The norm of a matrix that approximates $V$ tends to $2/\pi \approx 0.6366$, and you can watch it do so. The largest eigenvalue of a matrix that approximates $K$ tends to $1/\pi^2 \approx 0.1013$.

## Notation

$X$ and $Y$ are normed spaces, and $\|x\|$ is the norm of $x$. $H$ is a Hilbert space, and $\langle x, y \rangle$ is its inner product. $B(X, Y)$ is the space of bounded linear maps from $X$ to $Y$ with the operator norm $\|T\|$, and $B(X) = B(X, X)$. $I$ is the identity map. $X^*$ is the dual of $X$, the space of bounded linear functionals on $X$, and $X^{**}$ is its bidual. For $x \in X$ and $f \in X^*$, the pairing $\langle x, f \rangle$ is the number $f(x)$. The same brackets name a pairing and an inner product, and the text says which one it means when both appear. For $T \in B(X, Y)$, $T'$ is the Banach space adjoint in $B(Y^*, X^*)$. For $T \in B(H)$, $T^*$ is the Hilbert space adjoint, as for matrices in A2.

$\sigma(T)$ is the spectrum of an operator $T$, and $r(T)$ is its spectral radius. Earlier books use these letters in other ways. In N6, $\sigma(\mathcal{C})$ is the sigma-algebra generated by a family $\mathcal{C}$ of sets, and in A1, $\sigma_i$ is a singular value of a matrix. A2 writes the spectral radius of a matrix as $\rho(A)$. In this book, $\sigma(T)$ is always a spectrum and $r(T)$ is always a spectral radius. $\ell^p$ is the space of sequences with $\sum |x_n|^p < \infty$, or bounded sequences for $p = \infty$, and $c_0$ is the space of sequences that tend to 0. $L^p$ is the space of N6, and $C(K)$ is the space of continuous functions on a compact space $K$ with the sup norm. In this book $K$ is also the operator of the string, and the text keeps the two apart. For an open set $\Omega$ in $\mathbb{R}^n$, $\mathcal{D}(\Omega)$ is the space of test functions on $\Omega$ and $\mathcal{D}'(\Omega)$ is the space of distributions on $\Omega$. A reference such as "N6, Section 8.7" points to a section of N6. A numbered statement of an earlier book is cited in the same way, with the name of the book first, as "N3, Theorem" and its number.

## The four parts

Part I, Chapters 1 to 3, gives the spaces and the operators. Chapter 1 builds the Banach spaces $\ell^p$, $c_0$, $C[0, 1]$ and $L^p$, with quotients, bases and the shape of the unit ball. Chapter 2 is about Hilbert spaces: orthogonal projection, the Riesz-Fréchet theorem, orthonormal bases and the Lax-Milgram theorem. Chapter 3 meets the four operators, the operator norm, the Neumann series and the dual spaces. Part II, Chapters 4 to 7, has the great theorems and duality. They are the Hahn-Banach theorem with separation, and the uniform boundedness, open mapping and closed graph theorems. Then come the duals of $L^p$ with reflexivity, and the weak and weak-star topologies with the theorems of Banach-Alaoglu and Krein-Milman. Part III, Chapters 8 to 10, is about operators and their spectra: adjoints and the spectrum, compact operators and the Fredholm alternative, and the spectral theorem for compact self-adjoint operators. Part IV, Chapters 11 and 12, goes beyond the operators on a Banach space in two ways. Chapter 11 studies Banach algebras, the Gelfand transform and C*-algebras. Chapter 12 leaves normed spaces for the locally convex spaces, with the test functions and the distributions.

## Reading paths

You can read the book in order. The paths below are shorter, and each path after the core leads to a group of later books. Each path holds every section that its sections use.

- The core, for every reader: Chapters 1 to 5.
- The path to the milestone and to N12 Spectral Theory: the core, then Sections 7.1 and 7.2, and Chapters 8, 9 and 10. For the functional calculus, add Sections 7.4 and 7.5 and Chapter 11.
- The path to N8 Fourier Analysis, and through it to N9 Partial Differential Equations and N11 Elliptic Equations: the core, then Chapters 6 to 10 and 12.
- The path to probability (P6 and P8): the core, then Chapters 6 and 7, Sections 8.1 to 8.6, Sections 9.1 and 9.2, and Sections 10.1 to 10.6.
- A course of one semester: Chapters 1 to 5, Sections 7.1 and 7.2, and Chapters 8 to 10, with Sections 7.3 to 7.5 as a project.
