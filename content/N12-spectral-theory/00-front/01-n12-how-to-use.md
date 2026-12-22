---
title: How to use this book
---

Three operators look simple, and each of them breaks a rule of finite-dimensional linear algebra.

The first is the position operator: multiply a function $f$ in $L^2(\mathbb{R})$ by $x$. It is symmetric, $\langle g, xf \rangle = \langle xg, f \rangle$, so it should have a basis of eigenvectors. It has no eigenvector at all, since $xf = \lambda f$ forces $f = 0$ away from the point $\lambda$. It is not defined on every function either: $xf$ is not in $L^2$ for $f = 1/(1 + |x|)$.

The second is the momentum on an interval, $-i\,du/dx$ on $L^2(0, 1)$. On smooth functions that vanish near both ends it is symmetric. Add the condition $u(1) = e^{i\theta}u(0)$ for one number $\theta$, and you get an operator with the eigenvalues $\theta + 2\pi k$, $k \in \mathbb{Z}$. Every $\theta$ gives a different spectrum, and nothing in the formula $-i\,d/dx$ says which one is the momentum.

The third is the energy of the hydrogen atom, $-\Delta - 1/|x|$ on $L^2(\mathbb{R}^3)$ in suitable units. It has the eigenvalues $-1/(4n^2)$ for $n = 1, 2, 3, \ldots$, which give the lines of the hydrogen spectrum. It also has the whole half-line $[0, \infty)$ in its spectrum, with no eigenvalue there. The electron is either bound or flies away.

The milestone of this book explains all three. Every self-adjoint operator, bounded or not, is a multiplication operator in a suitable space $L^2$: this is the spectral theorem for unbounded self-adjoint operators. With it, functions of an operator such as $e^{-itH}$ make sense, and Stone's theorem says that every strongly continuous group of unitary operators is of this form. @fig:n12-chapter-graph shows the twelve chapters of the book in five parts and how they depend on each other.

::: figure fig:n12-chapter-graph {fig=n12-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapters 1 to 5 hold the proof of the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

In quantum mechanics a state is a unit vector of a Hilbert space, and an observable such as energy, position or momentum is a self-adjoint operator. The possible values of a measurement form the spectrum of the operator, and the time evolution is $e^{-itH}$ for the energy $H$. In the theory of partial differential equations the same operators appear as $-\Delta$ with a boundary condition, as $-\Delta + V$, and as the generators of the heat and the wave equations. None of these operators is bounded, and the spectral theorem for compact operators of N7 does not apply to them.

This book gives the theory that does apply. It shows how to decide whether an operator given by a formula is self-adjoint, and what to do when it is not. It proves the spectral theorem and uses it to define functions of an operator. It builds operators from energies, follows eigenvalues under perturbations, and locates the spectrum with Weyl sequences and the min-max principle. The last three chapters use all of this for the harmonic oscillator and the hydrogen atom, for the eigenvalues of a drum, and for a particle that is scattered by a potential.

When you finish the book, you can:

- decide whether an operator given by a formula and a domain is closed, symmetric or self-adjoint, whether its closure is self-adjoint, and find its self-adjoint extensions;
- state and use the spectral theorem for bounded and for unbounded self-adjoint operators, both with a projection-valued measure and with a multiplication operator;
- compute $f(A)$ for a Borel function $f$, and the spectral measure of a vector, for the standard examples;
- pass between strongly continuous unitary groups and their generators with Stone's theorem;
- build a self-adjoint operator from a quadratic form, and in particular the Dirichlet Laplacian of any open set;
- prove that a Schrödinger operator is self-adjoint with the theorems of Kato and Rellich and of KLMN, and follow an isolated eigenvalue under a perturbation;
- find the essential spectrum with Weyl sequences and Weyl's theorem, and bound eigenvalues from above and below with the min-max principle;
- find the spectra of the harmonic oscillator and of the hydrogen atom;
- work with the Schatten classes, count bound states, and prove Weyl's law from the heat trace;
- prove that wave operators exist, and compute the reflection and transmission of a potential on the line.

## Who this book is for

The book is for students in the first year of a graduate program who have finished N8 Fourier Analysis. It is also for adults who learn on their own. C14 Quantum Mechanics, N14 Operator Algebras, N47 Random and Quasi-Periodic Schrödinger Operators and T11 Automorphic Forms start from it.

You do not need physics. Every physical word is explained when it first appears, and the physics only motivates the questions. You need these parts of earlier books.

- From N8: Plancherel's theorem and the Hermite functions of Chapter 6, the Sobolev spaces $H^s(\mathbb{R}^n)$ of Section 8.7, the oscillator of Section 11.3. Also the multipliers, the heat and Schrödinger equations and the dispersive bound of Chapter 12. N8's path to N12 holds them all.
- From N7: Hilbert spaces and the theorem of Lax and Milgram (Chapter 2), closed operators and the closed graph theorem (Chapter 5), and the spectrum of a bounded operator (Chapter 8). Then Fredholm operators (Chapter 9), compact self-adjoint operators, Hilbert-Schmidt operators and the trace class (Chapter 10), and the continuous functional calculus (Chapter 11).
- From N6: the integral, the convergence theorems, Fubini's theorem, the spaces $L^p$ with the compact sets in them, the Radon-Nikodym theorem and the Riesz representation theorem for measures.
- From N5: Cauchy's integral formula and the residue theorem. From N3: the theorems of Weierstrass and of Stone and Weierstrass, and the theorem of Picard and Lindelöf.
- From A2: the spectral theorem for normal matrices and the theorem of Courant and Fischer.

The closure of this book also holds A1, F1, F3, G1, N1 and N2, and school volumes. Take the test @sec:n12-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves. Often the problem is an operator for which the obvious statement is false.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each abstract statement is first seen on an operator that you can write down: a multiplication operator, the derivative on an interval, or $-\Delta$ through the Fourier transform. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the Lanczos process for a spectral measure, the split step method for the Schrödinger equation, finite elements for the eigenvalues of a drum, and transfer matrices for scattering on the line. The programs are in the folder `examples/N12` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has partial linear maps with their adjoints, the spectrum in a C*-algebra, the continuous functional calculus and the spectral theorem in finite dimension. It has no spectral theorem for unbounded operators, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1, Chapter 12 teaches how to read Lean.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need other tools or a book of their own. The theorem of Stone and von Neumann on the commutation relations and the asymptotic completeness of wave operators are two of them. The text marks each of them and says where to find its proof. Five chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure. These books are N4 Ordinary Differential Equations, N9 Partial Differential Equations and N11 Elliptic Equations. No later section of this book uses a Link section.

## How to read

The domain of an operator is part of the operator. The same formula $-d^2/dx^2$ on different domains gives operators with different spectra, and most errors in this subject come from a forgotten domain. When you read a statement about an operator, ask three questions.

First, what is the domain? The text never writes "the operator $-d^2/dx^2$" without it, and each example says which domain it takes.

Second, what does the statement say for a multiplication operator? By the spectral theorem every self-adjoint operator is one, and for $M_g$ on $L^2(X, \mu)$ most statements become statements about the function $g$. If you can prove the statement for $M_g$, you usually understand it.

Third, what does it say for a matrix? Many theorems of the book are theorems of linear algebra that survive in infinite dimension, and some do not. The difference is often the whole point.

A few operators come back in many chapters. Test each new theorem on them.

- Multiplication by $x$ on $L^2(0, 1)$ and on $L^2(\mathbb{R})$.
- The derivative $-i\,d/dx$ on an interval, on a half-line and on the line, with various boundary conditions.
- The Laplacian $-\Delta$ on $\mathbb{R}^n$, which the Fourier transform turns into multiplication by $4\pi^2|\xi|^2$.
- The harmonic oscillator $-d^2/dx^2 + x^2$, with the eigenvalues $1, 3, 5, \ldots$ and the Hermite functions.
- The potential well $-d^2/dx^2 - 2\operatorname{sech}^2 x$, with one eigenvalue $-1$ and no reflection at any energy.
- The hydrogen atom $-\Delta - 1/|x|$ on $L^2(\mathbb{R}^3)$.

## Notation

$\mathcal{H}$ is a complex separable Hilbert space, and its inner product $\langle x, y \rangle$ is linear in $y$ and conjugate linear in $x$, as in N7. An operator $A$ comes with its domain $D(A)$, a subspace of $\mathcal{H}$; $\operatorname{ran} A$ is its range and $\ker A$ its kernel. $A \subset B$ says that $B$ extends $A$. $\bar{A}$ is the closure and $A^*$ the adjoint. $T$ is a bounded operator, as in N7.

The spectrum is $\sigma(A)$ and the resolvent set is $\rho(A)$. The resolvent is $R(z) = (z - A)^{-1}$, with the sign of N7. The point, discrete and essential spectrum are $\sigma_p(A)$, $\sigma_d(A)$ and $\sigma_{ess}(A)$. The projection-valued measure of a self-adjoint $A$ is $E$, so that $A = \int \lambda \, dE(\lambda)$, and the spectral measure of a vector $x$ is $\mu_x(\Omega) = \langle x, E(\Omega)x \rangle$. The unitary group with the generator $A$ is $U(t) = e^{itA}$. The Schrödinger group of an energy $H$ is $e^{-itH}$.

$-\Delta$ is the Laplacian on $H^2(\mathbb{R}^n)$, with the sign that makes it positive, and $-\Delta_U$ is the Dirichlet Laplacian of an open set $U$. $H_0 = -\Delta$ and $H = -\Delta + V$ are the free and the full energy. $H$ is never a Hilbert space, which is always $\mathcal{H}$. A form is $q$, its domain is $Q(q)$, and $N(\lambda, A)$ is the number of eigenvalues of $A$ below $\lambda$. The singular values of a compact operator are $s_n(A)$, and $S_p$ is the Schatten class.

The Fourier transform is that of N8, with $e^{-2\pi i x \cdot \xi}$ in the integral, so that $-\Delta$ is multiplication by $4\pi^2|\xi|^2$. The oscillator of N8 is $-d^2/dx^2 + 4\pi^2x^2$; this book uses $-d^2/dx^2 + x^2$, and Section 10.2 gives the change of scale. A reference such as "N7, Section 10.3" points to a section of N7.

## The five parts

Part I, Chapters 1 and 2, is about operators that are not bounded. Chapter 1 defines operators with a domain, closed and closable operators, and their spectrum, which can be empty or all of $\mathbb{C}$. Chapter 2 defines the adjoint and self-adjointness, gives the criteria that decide it, and finds all self-adjoint extensions of a symmetric operator with von Neumann's deficiency indices.

Part II, Chapters 3 to 5, proves the milestone. Chapter 3 proves the spectral theorem for bounded self-adjoint operators, with projection-valued measures and the multiplication form, and splits the spectrum into three types. Chapter 4 extends it to unbounded operators through the Cayley transform. Chapter 5 builds the functional calculus, proves Stone's theorem, and studies the long-time behavior of $e^{-itH}$.

Part III, Chapters 6 and 7, constructs operators and perturbs them. Chapter 6 builds self-adjoint operators from quadratic forms, with the Friedrichs extension and the Dirichlet Laplacian of any open set. Chapter 7 proves the theorem of Kato and Rellich and Kato's theorem for the hydrogen atom, and follows eigenvalues through analytic perturbations.

Part IV, Chapters 8 and 9, locates the spectrum. Chapter 8 separates the discrete from the essential spectrum, proves Weyl's theorem that compact perturbations do not change the essential spectrum, and finds the bands of periodic operators. Chapter 9 proves the min-max principle and uses it for bounds from above and from below.

Part V, Chapters 10 to 12, applies the theory. Chapter 10 solves the harmonic oscillator and the hydrogen atom. Chapter 11 develops the Schatten classes and proves Weyl's law for the eigenvalues of the Dirichlet Laplacian from the heat trace. Chapter 12 defines wave operators, proves that they exist for short range potentials, and computes scattering on the line.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:n12-chapter-graph checks this section by section.

- The milestone: Chapter 1, Sections 2.1 to 2.5, 3.1 to 3.5 and 3.7, Chapter 4, and Sections 5.1 to 5.4.
- The path to C14 Quantum Mechanics: Chapters 1 to 5, 10 and 12. Within the other chapters, Sections 6.1 to 6.4, 7.1 to 7.4, 8.1 to 8.5, 9.1 and 9.2.
- The path to N14 Operator Algebras: Chapters 1 to 3, and Sections 4.1 to 4.5 and 5.1 to 5.3.
- The path to N47 Random and Quasi-Periodic Schrödinger Operators: Chapters 1 to 5 and 8. Within the other chapters, Sections 6.1 to 6.5, 7.1 to 7.4, 7.8, 9.1 to 9.3 and 11.1 to 11.5.
- The path to T11 Automorphic Forms: Chapters 1 to 4. Within the other chapters, Sections 5.1, 5.2, 6.1 to 6.7, 8.1 to 8.4, 9.1 to 9.4, 11.6 and 11.7.
- The path to C10 Numerical PDE and N32 Nonlinear Elliptic and Parabolic Regularity: Chapters 1 and 6. Within the other chapters, Sections 2.1 to 2.5, 3.1 to 3.5, 3.7, 4.1 to 4.4, 4.7, 5.1 and 5.2. Then Sections 8.2, 9.1 to 9.5 and 9.7.
- A course of one semester: Chapters 1 to 6, and Sections 8.1 to 8.4 and 9.1 to 9.4.
