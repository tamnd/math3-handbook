---
title: How to use this book
---

Take a solid ball of radius 1 in $\mathbb{R}^3$ and ask three questions about it.

First, hold the upper half of its surface at the temperature 1 and the lower half at the temperature 0, and wait until nothing changes. How warm is the point at height $1/2$ on the axis? The temperature $u$ solves the Laplace equation $\Delta u = 0$ in the ball, and Poisson's formula gives $u \approx 0.829$ at this point.

Second, let the ball have the temperature 1 and all the space around it the temperature 0, and let the heat flow. How warm is a point at distance 5 from the center? The temperature solves the heat equation $u_t = \Delta u$. At $t = 1$ it is about $0.0003$, and at $t = 5$ about $0.0024$. It is positive at every time $t > 0$, however small, so the heat arrives everywhere at once.

Third, let the ball start a sound, with the pressure 0 at the time 0 and the initial speed of change 1 in the ball and 0 outside. When does the point at distance 5 hear it? The pressure solves the wave equation $u_{tt} = \Delta u$. It is exactly 0 until $t = 4$, it rises to $0.05$ at $t = 5$, and from $t = 6$ on it is exactly 0 again. The sound has a sharp start and a sharp end. In the plane the same data give a sound that never ends.

Three equations that look alike give three kinds of behavior. This book explains why. For each equation it asks whether there is a solution, whether there is only one, and whether a small change of the data changes it little. @fig:n9-chapter-graph shows the eleven chapters of the book in four parts and how they depend on each other.

::: figure fig:n9-chapter-graph {fig=n9-front-chapter-graph width=0.95}
The eleven chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 3, 4, 5, 6 and 8 hold the proof of the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, so Chapter 8 uses Chapters 1 to 7. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn. The arrow from Chapter 5 to Chapter 10 crosses the arrow from Chapter 2 to Chapter 6.
:::

## Why read it

An ordinary differential equation follows one point as time passes. A partial differential equation follows a whole function: the temperature of a body, the shape of a drum, the density of cars on a road. The unknown function depends on several variables, and the equation connects its partial derivatives. Heat, sound, light, elastic bodies, fluids and prices are described by such equations. In geometry and probability they are tools of proof.

There is no single theory of all partial differential equations. The subject grows from a few model equations, and this book treats each of them with its own methods. The milestone of the book is existence and uniqueness for three model problems. The Dirichlet problem in a ball is solved by Poisson's formula, and the maximum principle proves that there is no second solution. The Cauchy problem for the heat equation is solved by the heat kernel. The Cauchy problem for the wave equation in $\mathbb{R}^3$ is solved by Kirchhoff's formula, and the energy method gives uniqueness.

When you finish the book, you can:

- classify a linear equation of the second order as elliptic, parabolic or hyperbolic, and find its characteristic curves;
- solve an equation of the first order by characteristics, and find the time when the solution breaks;
- prove the mean value property and the maximum principle in $\mathbb{R}^n$, and use them for uniqueness and for error bounds;
- write the Green's functions of a half-space and of a ball, and solve the Dirichlet problem in a ball;
- solve the Cauchy problem for the heat equation, and say why uniqueness needs a condition on the growth of the solution;
- solve the wave equation in dimensions 1, 2 and 3, and explain why a sound in $\mathbb{R}^3$ has a sharp end;
- expand solutions in eigenfunctions on a rectangle, a disc and a ball, and prove Weyl's law for the eigenvalues of a bounded open set;
- prove uniqueness and finite speed of propagation by energy;
- solve a Hamilton-Jacobi equation by the Hopf-Lax formula, and a scalar conservation law with shocks;
- find fundamental solutions by the Fourier transform.

## Who this book is for

The book is for students in the fourth year of university who have finished N4 Ordinary Differential Equations and N8 Fourier Analysis. It is also for adults who learn on their own. N11 Elliptic Equations, C15 General Relativity and C23 Mathematical Biology start from it. Through N11 it leads to N17 Calculus of Variations, N22 Evolution Equations and C18 Continuum Mechanics and Fields.

You do not need Sobolev spaces or manifolds, and the text does not use them by name. You need these parts of earlier books.

- From N4: the core, Chapters 1 to 4, and Chapters 5 to 8, as N4 says in its path to this book. They give flows and their smooth dependence on the initial value, Bessel functions, boundary value problems on an interval with their Green's functions, and the expansions of Sturm and Liouville.
- From N8: its path to this book. This is Chapters 1, 2, 3, 5 and 6, Sections 4.5, 4.6 and 7.1 to 7.3, and Chapters 8 and 12. They give the heat equation on the circle, the Fourier transform on $\mathbb{R}^n$ and the tempered distributions. Only Chapter 11 of this book needs the tempered distributions in a proof.
- From N7: its path to N8. The Hilbert spaces, the spectral theorem for compact operators and the distributions are used here, the first two in Chapters 7 and 8 and the last in Chapter 11.
- From N6: the core, Chapters 1 to 6, and Chapters 7, 8, 10 and 11, as N6 says in its path to partial differential equations. They give Fubini's theorem, mollifiers, compact sets in $L^p$, Lebesgue points and polar coordinates in $\mathbb{R}^n$.
- From N5: Chapter 4, for Cauchy's estimates, and Chapter 8, which has the theory of harmonic functions in the plane. Chapters 3 and 4 of this book prove the same results in $\mathbb{R}^n$ by other means.
- From N2: the Laplacian of Chapter 6, the inverse function theorem of Chapter 8, the integrals of Chapters 10, 11 and 14, and the divergence theorem of Chapter 15. Almost every chapter of this book uses the divergence theorem.

The closure of this book also holds A1, A2, F1, F3, G1, N1 and N3, and the school volumes. Take the test @sec:n9-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A method is first seen on a problem whose solution you can compute by hand. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the upwind scheme, relaxation for the Laplace equation, Kirchhoff's formula by quadrature and Godunov's scheme for shocks. The programs are in the folder `examples/N9` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the Laplacian, harmonic functions with Poisson's formula in the disc, and the Fourier transform. It has no heat equation, no wave equation and no conservation laws, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need the tools of later books. Wiener's criterion for the boundary points of a domain and Lewy's equation without solution are two of them. The text marks each of them and says where to find its proof. Six chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure. These books are C8 Classical Mechanics, C1 Numerical Analysis, P4 Stochastic Processes and N11 Elliptic Equations. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Physical words help you to guess what is true. They do not prove it. Heat flows from hot to cold, so you expect that a temperature has its maximum at the start or on the boundary. The maximum principle proves this from the equation. Read each physical sentence in this way, as a question to which a theorem gives the answer.

Check a formula in two ways. Put it into the equation and differentiate, and compute a value with the program of the chapter. A few solutions come back in several chapters, and you can test a new theorem on each of them.

- The function $|x|^{-1}$ on $\mathbb{R}^3$ without 0. It is harmonic, and with the factor $1/(4\pi)$ it is the potential of a point charge.
- The heat kernel $K_t(x) = (4\pi t)^{-n/2} e^{-|x|^2/(4t)}$. Its integral over $\mathbb{R}^n$ is 1 for every $t > 0$.
- The wave $F(x - ct) + G(x + ct)$ on the line, with the speed $c > 0$ and two functions $F$ and $G$ of class $C^2$. It is a sum of two profiles that move without a change of shape.
- The product $e^{-k^2 t}\sin kx$ for $k = 1, 2, \ldots$. It solves the heat equation on $[0, \pi]$ and vanishes at both ends.
- The function $u(x, t) = |x| - t/2$ for $|x| \ge t$ and $x^2/(2t)$ for $|x| \le t$. It solves $u_t + u_x^2/2 = 0$ with the initial value $|x|$. Its derivative in $x$ is a wave that spreads out like a fan.

Ask the three questions of each new problem. Is there a solution? Is there only one? Does a small change of the data change it little? The answers can be surprising. The heat equation on the line has a solution that is not 0 and starts from 0. The Laplace equation with Cauchy data can turn an error of size $e^{-10}$ into one of size $10^{36}$. A nonlinear equation can have a smooth start and break after a finite time.

## Notation

$U$ is an open set of $\mathbb{R}^n$, bounded unless the text says otherwise, $\partial U$ is its boundary, and $\nu$ is the outward unit normal. $\Delta$ is the Laplacian, the sum of the second derivatives in $x_1, \ldots, x_n$. Derivatives are also written as indices, so $u_t = \partial u/\partial t$ and $u_{xx} = \partial^2 u/\partial x^2$. $\nabla u$ is the gradient in the variables of space. $U_T = U \times (0, T]$ is a cylinder in space and time, and $\Gamma_T$ is its parabolic boundary, the bottom and the sides. $\omega_n$ is the volume of the unit ball of $\mathbb{R}^n$, so the unit sphere has the area $n\omega_n$. $dS$ is the measure of area on a surface. $M_u(x, r)$ is the mean of $u$ over the sphere with center $x$ and radius $r$. The letters $g$, $h$ and $f$ are initial or boundary values, an initial speed, and a source. The letter $c$ is the speed of a wave. In Chapter 10, $f$ is the flux.

The signs of three functions are fixed in the whole book. $\Phi$ is the fundamental solution with $-\Delta\Phi = \delta$. In $\mathbb{R}^3$ it is $1/(4\pi|x|)$, so it is positive. N7 takes a fundamental solution $E$ of $\Delta$ itself, with $\Delta E = \delta$, so $\Phi = -E$. $G(x, y)$ is the Green's function of $-\Delta$, and it is never negative, like the Green's function of $-y''$ in N4, Chapter 7. The eigenvalues $\lambda_1 \le \lambda_2 \le \cdots$ of a bounded open set are those of $-\Delta$ with the value 0 on the boundary, so they are positive. $N(\lambda)$ is the number of them that are at most $\lambda$.

The Fourier transform is that of N8,
$$ \hat{f}(\xi) = \int_{\mathbb{R}^n} f(x)\,e^{-2\pi i x \cdot \xi}\,dx , $$
with no factor in front. So the transform of $\Delta f$ is $-4\pi^2|\xi|^2 \hat{f}(\xi)$. $K_t$ is the heat kernel of $\mathbb{R}^n$, and $H_t$ is the heat kernel of the circle, as in N8. The letter $H$ without an index is the Hamiltonian of Chapter 9, and $L$ is its Lagrangian. $E(t)$ is the energy of a solution at the time $t$. A reference such as "N4, Section 7.3" points to a section of N4.

## The four parts

Part I, Chapters 1 and 2, takes the first steps. Chapter 1 derives the model equations from balance laws, classifies the equations of the second order, and proves the Cauchy-Kovalevskaya theorem on analytic data. Chapter 2 solves equations of the first order by following their characteristic curves. Part II, Chapters 3 to 6, is about the three model equations. Chapter 3 proves the mean value property and the maximum principle for harmonic functions. Chapter 4 finds Green's functions, proves Poisson's formula and solves the Dirichlet problem by Perron's method. Chapter 5 treats the heat equation with its kernel, its maximum principle and the limits of uniqueness. Chapter 6 solves the wave equation in dimensions 1, 2 and 3.

Part III, Chapters 7 and 8, is about domains with boundary. Chapter 7 separates the variables, meets Bessel functions and spherical harmonics, and proves Weyl's law. Chapter 8 proves uniqueness, decay and finite speed by one method, the energy integral. Part IV, Chapters 9 to 11, is about nonlinear equations and transforms. Chapter 9 treats the Hamilton-Jacobi equation and the Hopf-Lax formula. Chapter 10 treats conservation laws, where solutions jump and an entropy condition selects the right one. Chapter 11 returns to linear equations with the Fourier transform, and proves that every linear equation with constant coefficients has a fundamental solution.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:n9-chapter-graph checks this section by section.

- The milestone: Chapter 1, Section 2.1, Sections 3.1 to 3.3, and Sections 4.1, 4.2 and 4.4. After these come Sections 5.1, 5.2, 5.5 and 5.6, Sections 6.1, 6.2, 6.4 and 6.5, and Sections 8.1, 8.4 and 8.5.
- The path to N11 Elliptic Equations: Chapters 1, 3 and 4, Sections 5.1, 5.2 and 5.5, Chapter 7, and Sections 8.1 to 8.3.
- The path to N22 Evolution Equations: Chapters 1, 2 and 3, Section 4.1, Chapters 5 and 6, Sections 7.1, 7.5 and 7.6, and Chapters 8 to 11.
- The path to the Hamilton-Jacobi equation in N17 Calculus of Variations and to the shocks in C18 Continuum Mechanics and Fields: Sections 1.1 to 1.5 and Chapter 2. After these come Sections 5.1, 5.2, 5.5 and 5.6, and Chapters 9 and 10.
- The path to C15 General Relativity and C23 Mathematical Biology: Chapters 1 to 7. For C15 add Sections 8.1, 8.4 and 8.5.
- A course of one semester: Chapters 1 to 3 and Sections 4.1 to 4.4, 5.1 to 5.6 and 6.1 to 6.6. After these come Sections 7.1 to 7.5 and 8.1 to 8.6. Chapter 9 can serve as a project.
