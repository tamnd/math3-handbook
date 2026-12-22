---
title: Where to go next
---

You can now solve the Laplace, heat and wave equations on the whole space and on domains with boundary. You can prove uniqueness by the maximum principle and by energy, and you know examples in which existence or uniqueness fails. You can follow characteristics until a solution breaks, and continue it with corners or shocks. You have met the eigenvalues of a drum, and a fundamental solution for every linear equation with constant coefficients. These skills open several roads.

## N11 Elliptic Equations

Section 7.5 used the energy space of a bounded open set, and Section 8.3 found the minimum of an energy in it. N11 calls this space a Sobolev space and builds the theory of such spaces. It then solves equations whose coefficients vary from point to point: first a weak solution, and then a proof that the weak solution is smooth. Weyl's lemma of Section 3.7 is the first example of this second step. The milestone of N11 is the theorem of De Giorgi, Nash and Moser: such a solution is Hölder continuous even when the coefficients are only bounded and measurable.

## N22 Evolution Equations

Section 7.6 wrote the solution of the heat equation as $e^{t\Delta}g$. N22 gives a meaning to $e^{tA}$ for many operators $A$, with the theorem of Hille and Yosida, and treats nonlinear equations as a disturbance of linear ones. It also treats systems, where the shocks of Chapter 10 are much harder. Its milestone is Leray's theorem that the Navier-Stokes equations in $\mathbb{R}^3$ have a global weak solution for each initial velocity of finite energy. It needs N11 and N13 Harmonic Analysis.

## N17 Calculus of Variations

Dirichlet's principle in Section 8.2 found a harmonic function as the minimum of an integral. The Hopf-Lax formula in Section 9.7 is also a minimum. N17 studies such minima in general and proves that the minimizers of regular convex integrals are smooth. It also returns to the Hamilton-Jacobi equation. There it defines viscosity solutions, which select the right solution also when the Hamiltonian is not convex. It needs N11 and C8 Classical Mechanics.

## N13 Harmonic Analysis

Section 4.1 solved $-\Delta u = f$ by the Newtonian potential. If $f$ is in $L^p$, are the second derivatives of $u$ in $L^p$ too? For $1 < p < \infty$ they are, and the milestone of N13, the theorem of Calderón and Zygmund, proves it. N13 needs only N8, so you can read it now.

## C15 General Relativity

The Einstein equations are a system of nonlinear wave equations. The cone of Section 8.5, outside which a signal is not felt, becomes the light cone of a curved space-time. The milestone of C15 is the theorem of Choquet-Bruhat that the initial value problem for these equations is well posed. It needs G8 Riemannian Geometry as well.

## C23 Mathematical Biology

Section 2.6 followed a population with ages, and Chapter 5 the diffusion of heat. C23 lets a population grow and spread at the same time. Its milestone is the minimal speed $2\sqrt{rD}$ of a traveling front, where $r$ is the rate of growth and $D$ the rate of diffusion. It needs N10 Dynamical Systems and P4 Stochastic Processes as well.

## C18 Continuum Mechanics and Fields

Chapter 1 derived the model equations from balance laws. C18 does this for solids, fluids and electromagnetic fields, and proves the first theorems on each. It meets the shocks of Chapter 10 in gases and elastic bodies. It also treats free boundaries, such as the edge of melting ice. It needs N11 and C8.

## Alongside this book

Four books outside the closure meet this one in its Link sections. C8 Classical Mechanics uses the continuity equation of Section 2.5 for the volume in phase space, and the Hamilton-Jacobi equation for the motion of particles. P4 Stochastic Processes solves the Dirichlet problem with a random path: the solution at $x$ is the mean of the boundary values at the point where a Brownian motion from $x$ leaves the domain. The heat kernel is the density of the same motion. C1 Numerical Analysis solves the large linear systems of Section 3.9. The last one is N11.

## Other books

Four books cover much of the ground of this one, each with its own order and taste.

- L. C. Evans, *Partial Differential Equations*, is the standard graduate text. Its first four chapters treat the subjects of this book, and the rest goes on to Sobolev spaces and nonlinear equations.
- F. John, *Partial Differential Equations*, is shorter and close to the classical formulas, with careful chapters on the wave equation.
- W. A. Strauss, *Partial Differential Equations: An Introduction*, asks for fewer prerequisites and has many problems from physics.
- G. B. Folland, *Introduction to Partial Differential Equations*, uses the Fourier transform from the start, and suits a reader of N8.

Reread your own notes with one question in mind. For each theorem, which kind of equation is it about, and does it fail for the other kinds? The maximum principle fails for the wave equation, and finite speed fails for the heat equation. A reader who can explain these two failures has understood the book.
