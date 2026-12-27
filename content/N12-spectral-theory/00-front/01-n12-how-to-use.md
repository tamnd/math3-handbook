---
title: How to use this book
---

Three operators look simple, and each of them breaks a rule of finite-dimensional linear algebra.

The first is the position operator: multiply a function $f$ in $L^2(\mathbb{R})$ by $x$. It is symmetric, $\langle g, xf \rangle = \langle xg, f \rangle$, so it should have a basis of eigenvectors. It has no eigenvector at all, since $xf = \lambda f$ forces $f = 0$ away from the point $\lambda$. It is not defined on every function either: $xf$ is not in $L^2$ for $f = 1/(1 + |x|)$.

The second is the momentum on an interval, $-i\,du/dx$ on $L^2(0, 1)$. On smooth functions that vanish near both ends it is symmetric. Add the condition $u(1) = e^{i\theta}u(0)$ for one number $\theta$, and you get an operator with the eigenvalues $\theta + 2\pi k$, $k \in \mathbb{Z}$. Every $\theta$ in $[0, 2\pi)$ gives a different spectrum, and nothing in the formula $-i\,d/dx$ says which one is the momentum.

The third is the energy of the hydrogen atom, $-\Delta - 1/|x|$ on $L^2(\mathbb{R}^3)$ in suitable units. It has the eigenvalues $-1/(4n^2)$ for $n = 1, 2, 3, \ldots$, which give the lines of the hydrogen spectrum. It also has the whole half-line $[0, \infty)$ in its spectrum, with no eigenvalue there. The electron is either bound or flies away.

The milestone of this book explains all three. Every self-adjoint operator, bounded or not, is a multiplication operator in a suitable space $L^2$: this is the spectral theorem for unbounded self-adjoint operators. With it, functions of an operator such as $e^{-itH}$ make sense, and Stone's theorem says that every strongly continuous group of unitary operators is of this form. @fig:n12-chapter-graph shows the twelve chapters of the book in five parts and how they depend on each other.

::: figure fig:n12-chapter-graph {fig=n12-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapters 1 to 5 hold the proof of the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also depends on every chapter from which a path of arrows reaches it. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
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

The book is for students in the first year of a graduate program who have finished N8 Fourier Analysis. It is also for adults who study without a course. The planned volumes C14 Quantum Mechanics, N14 Operator Algebras, N47 Random and Quasi-Periodic Schrödinger Operators and T11 Automorphic Forms start from it.

You do not need physics. Every physical word is explained when it first appears, and the physics only motivates the questions. You need these parts of earlier books.

- From N8: the transform on $L^1$ and the Schwartz space of Chapter 5, Plancherel's theorem and the Hermite functions of Chapter 6, and the theta function of Section 7.4. Also the Sobolev spaces $H^s(\mathbb{R}^n)$ of Section 8.7, and the uncertainty principle and the oscillator of Chapter 11. Then the heat equation, the multipliers, the Schrödinger equation and its dispersive bound of Sections 12.2, 12.5 and 12.6. N8's path to N12 leaves out Section 7.4 and Chapter 12. Read Section 7.4 and Sections 12.1 to 12.3, 12.5 and 12.6 as well, since Sections 12.2, 12.5 and 12.6 build on Sections 12.1 and 12.3.
- From N7: Hilbert spaces and the theorem of Lax and Milgram (Chapter 2), and the multiplication and Volterra operators (Chapter 3). Also closed operators, the closed graph theorem and the uniform boundedness principle (Chapter 5), and the spectrum of a bounded operator (Chapter 8). Then Fredholm operators (Chapter 9), compact self-adjoint operators, the min-max principle, Hilbert-Schmidt operators, Mercer's theorem and the trace class (Chapter 10), and the continuous functional calculus (Chapter 11).
- From N6: the integral, the convergence theorems, Fubini's theorem, polar coordinates and absolutely continuous functions. Also the spaces $L^p$ with the compact sets in them, the Lebesgue decomposition, the Radon-Nikodym theorem and the Riesz representation theorem for measures.
- From N5: Cauchy's theorem and Cauchy's integral formula. From N3: the theorems of Weierstrass and of Stone and Weierstrass, and the theorem of Picard and Lindelöf.
- From A2: the spectral theorem for normal matrices, the polar decomposition and the singular values, and the theorem of Courant and Fischer with Weyl's inequalities.

The closure of this book also holds A1, F1, F3, G1, N1 and N2, and school volumes. Take the test @sec:n12-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves. Often the problem is an operator for which the obvious statement is false.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each abstract statement is first seen on an operator that you can write down: a multiplication operator, the derivative on an interval, or $-\Delta$ through the Fourier transform. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the Lanczos process for a spectral measure, the split step method for the Schrödinger equation, finite elements for the eigenvalues of a drum, and transfer matrices for scattering on the line. The programs are in the folder `examples/N12` of the source of the book, one package for each chapter, with tests that check their numbers against exact values. The packages are `unbounded`, `extensions`, `spectralmeasure`, `functionalcalculus`, `stone`, `forms`, `perturbation`, `essential`, `minmax`, `schrodinger`, `heattrace` and `scattering`, for Chapters 1 to 12 in this order.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has partial linear maps with their adjoints, the spectrum in a C*-algebra, the continuous functional calculus and the spectral theorem in finite dimension. It has no spectral theorem for unbounded operators, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need other tools or a book of their own. The theorem of Stone and von Neumann on the commutation relations and the asymptotic completeness of wave operators are two of them. The text marks each of them and says where to find its proof. Five chapters end with a Link section, which shows where the chapter meets a book outside the closure. Section 2.9 meets N4 Ordinary Differential Equations, Sections 6.9 and 9.8 meet N11 Elliptic Equations, and Sections 10.10 and 11.10 meet N9 Partial Differential Equations. No other section of this book uses a Link section.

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

$-\Delta$ is the Laplacian on $H^2(\mathbb{R}^n)$, with the sign that makes it positive, and $-\Delta_U$ is the Dirichlet Laplacian of an open set $U$. $H_0 = -\Delta$ and $H = -\Delta + V$ are the free and the full energy. $H$ is never a Hilbert space, which is always $\mathcal{H}$. A form is $q$ and its domain is $Q(q)$. $N(\lambda, A)$ is the dimension of $\operatorname{ran} E((-\infty, \lambda))$. When $\lambda$ is at most the bottom of the essential spectrum, it is the number of eigenvalues of $A$ below $\lambda$, counted with multiplicity. The singular values of a compact operator are $s_n(A)$, and $\mathcal{S}_p$ is the Schatten class.

The Fourier transform is that of N8, with $e^{-2\pi i x \cdot \xi}$ in the integral, so that $-\Delta$ is multiplication by $4\pi^2|\xi|^2$. The oscillator of N8 is $-d^2/dx^2 + 4\pi^2x^2$; this book uses $-d^2/dx^2 + x^2$, and Section 10.2 gives the change of scale. A reference such as "N7, Section 10.3" points to a section of N7.

## The five parts

Part I, Chapters 1 and 2, is about operators that are not bounded. Chapter 1 defines operators with a domain, closed and closable operators, and their spectrum, which can be empty or all of $\mathbb{C}$. Chapter 2 defines the adjoint and self-adjointness, gives the criteria that decide it, and finds all self-adjoint extensions of a symmetric operator with von Neumann's deficiency indices. It ends with Weyl's alternative for operators on a half-line.

Part II, Chapters 3 to 5, proves the milestone. Chapter 3 proves the spectral theorem for bounded self-adjoint operators, with projection-valued measures and the multiplication form, and splits the spectrum into three types. Chapter 4 extends it to unbounded operators through the Cayley transform. Chapter 5 builds the functional calculus, proves Stone's theorem, studies the long-time behavior of $e^{-itH}$ with the theorems of Wiener and RAGE, and proves the Trotter product formula.

Part III, Chapters 6 and 7, constructs operators and perturbs them. Chapter 6 builds self-adjoint operators from quadratic forms, with the Friedrichs extension and the Dirichlet Laplacian of any open set. Chapter 7 proves the theorem of Kato and Rellich with Kato's theorem for the hydrogen atom, and the KLMN theorem with Hardy's inequality. It follows isolated eigenvalues with Riesz projections and through analytic perturbations, and it ends with convergence in the resolvent sense.

Part IV, Chapters 8 and 9, locates the spectrum. Chapter 8 separates the discrete from the essential spectrum, proves Weyl's theorem that compact perturbations do not change the essential spectrum, meets Fredholm operators, and finds the bands of periodic operators. Chapter 9 proves the min-max principle and uses it for Dirichlet and Neumann bracketing, for bounds from above and from below, and to count bound states.

Part V, Chapters 10 to 12, applies the theory. Chapter 10 solves the harmonic oscillator and the hydrogen atom. Chapter 11 develops the Schatten classes and the trace, proves the Birman-Schwinger principle, and proves Weyl's law for the eigenvalues of the Dirichlet Laplacian from the heat trace. Chapter 12 defines wave operators, proves that they exist for short range potentials, computes scattering on the line, and meets resonances.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:n12-chapter-graph checks this section by section. Some examples quote a later result ahead of time and say so, as the example of a well with one bound state in Section 5.6 quotes two facts of Chapter 12. Such a quotation is not a use. A whole chapter in a path does not include its Link section, which you may add or skip.

- The milestone: Chapter 1, Sections 2.1 to 2.5 and 3.1 to 3.7, Chapter 4, and Sections 5.1 to 5.4.
- The path to the planned volume C14 Quantum Mechanics: Chapters 1 to 5, 7, 8, 10 and 12. Within the other chapters, Sections 6.1 to 6.5, 9.1 to 9.3 and 9.6.
- The path to the planned volume N14 Operator Algebras: Chapters 1 to 3, and Sections 4.1 to 4.7 and 5.1 to 5.4.
- The path to the planned volume N47 Random and Quasi-Periodic Schrödinger Operators: Chapters 1 to 5, 7 and 8. Within the other chapters, Sections 6.1 to 6.5, 9.1 to 9.3 and 11.1 to 11.5.
- The path to the planned volume T11 Automorphic Forms: Chapters 1 to 4. Within the other chapters, Sections 5.1 to 5.3, 5.6, 6.1 to 6.7, 7.1 to 7.7, 7.9, 8.1 to 8.6, 9.1 to 9.4, 11.1 to 11.3, 11.6 and 11.7.
- The path to the planned volumes C10 Numerical PDE and N32 Nonlinear Elliptic and Parabolic Regularity: Chapters 1, 4 and 6. Within the other chapters, Sections 2.1 to 2.6, 3.1 to 3.7, 5.1 to 5.3, 5.6, 7.1 to 7.7, 7.9, 8.1 to 8.6, 9.1 to 9.5 and 9.7.
- A course of one semester: Chapters 1 to 6, and Sections 7.1 to 7.4 and 8.1 to 8.5. The min-max principle of Chapter 9 needs more of Chapters 7 and 8, since Section 9.1 starts from the eigenvalues computed in Section 7.9 and the confining potentials of Section 8.6.
