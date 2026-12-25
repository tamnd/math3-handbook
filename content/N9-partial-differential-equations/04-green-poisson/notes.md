---
title: Notes
---

## History

George Green was a miller in Nottingham with little schooling. In 1828 he published an essay on electricity and magnetism at his own cost [@green1828]. It introduces the word "potential function", proves the second identity, and uses the function that now has his name. Few people read it. William Thomson found a copy in 1845 and had it printed again in a mathematical journal.

Poisson showed that the potential $V$ of a mass with the density $\rho$ satisfies $\Delta V = -4\pi\rho$ inside the mass, where Laplace had written $0$. His name also stands for the integral in the disc, which he used in the 1820s to sum trigonometric series. His memoir [@poisson1823] on definite integrals belongs to that work. Schwarz gave the first complete proof that the integral in the disc takes the boundary values, and in 1870 he solved the problem for unions of regions by his alternating method [@schwarz1870].

Thomson, later Lord Kelvin, invented the method of images for a sphere and a point charge. He explained inversion in a sphere in letters to Liouville, which appeared in 1847 [@thomson1847].

Zaremba and Lebesgue found regions for which the problem has no solution [@zaremba1911; @lebesgue1912]. This changed the question: one had to separate the construction of a harmonic function from the study of its boundary values. Perron's paper of 1923 does this [@perron1923]. Wiener gave a solution for every bounded region and the exact criterion for its boundary points [@wiener1924].

## Where it goes

Chapter 5 finds the kernel of the heat equation, which plays the part of $\Phi$. Chapter 6 solves the wave equation, again with integrals over spheres. Chapter 7 finds the eigenfunctions of $-\Delta$ on each bounded open set, and no regular boundary is needed. Chapter 8 returns to $-\Delta u = f$ and finds $u$ as the function with the least energy. Chapter 11 finds a fundamental solution for each operator with constant coefficients. N11 Elliptic Equations proves that $u$ is of class $C^2$ up to a smooth boundary, which we used as a hypothesis in @eq:pgn-green-solution.

## Other books

[@evans2010, Section 2.2.4] derives the Green's functions of the half-space and the ball in the same way. [@john1982, Chapter 4] treats Poisson's formula and Perron's method in a few pages. [@gilbargtrudinger2001, Sections 2.4 to 2.9] treats Green's functions, Poisson's formula, Perron's method and Wiener's criterion. [@morters2010, Chapter 3] solves the Dirichlet problem with Brownian motion.

Mathlib has Poisson's formula in the disc, as `HarmonicOnNhd.circleAverage_poissonKernel_smul` and `HarmonicContOnCl.circleAverage_poissonKernel_smul`. It has the divergence theorem on a box, as `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable` [@mathlib2026]. The Newtonian potential, Poisson's formula for a ball in $\mathbb{R}^n$ and Perron's method are not in Mathlib.
