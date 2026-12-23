---
title: Where to go next
---

You can now solve an elliptic equation whose coefficients are only bounded, and say how smooth the solution is and on what the constants depend. You know the estimates in $L^2$, in $L^p$ and in Hölder spaces, the maximum principle in several forms, and the two theorems that need no condition on the coefficients but their bounds. You can turn an estimate into an existence theorem for a nonlinear equation. You also know where the theory stops: at corners, at the limit exponents, on domains that are not convex, and for systems. These skills open several roads.

## N17 Calculus of Variations

Section 3.7 found a weak solution as the minimum of an energy, and Section 9.6 proved that a solution of $\operatorname{div} F'(\nabla u) = 0$ is smooth. N17 joins the two for general integrals. It proves that minimizers exist, and its milestone is the solution of Hilbert's 19th problem: the minimizers of regular convex integrals are smooth. It also defines viscosity solutions, which give a meaning to the fully nonlinear equations of Section 10.7. It needs C8 Classical Mechanics as well.

## N22 Evolution Equations

Add a time derivative, and the equation $Lu = f$ becomes $u_t + Lu = f$, with the same operators $L$. N22 builds the theory of such equations with semigroups of operators, and the theorems of Chapters 9 and 10 have parabolic forms. Its milestone is Leray's theorem: the Navier-Stokes equations in $\mathbb{R}^3$ have a global weak solution for each initial velocity of finite energy. It needs N13 as well.

## N13 Harmonic Analysis

Chapter 7 studied one family of singular integrals, the second derivatives of the Newtonian potential. N13 treats all of them, with the space of functions of bounded mean oscillation and with the interpolation theorems in full. Its milestone is the theorem of Calderón and Zygmund that such operators are bounded on $L^p(\mathbb{R}^n)$ for $1 < p < \infty$. N13 needs only N8, so you can read it now.

## N12 Spectral Theory

The eigenvalues of Chapter 8 belong to operators on bounded domains. On $\mathbb{R}^n$ the operator $-\Delta + V$ can have eigenvalues and a continuous part of the spectrum at once. The milestone of N12 is the spectral theorem for unbounded self-adjoint operators, with Stone's theorem on unitary groups. It needs only N8.

## N20 Geometric Measure Theory

Section 2.8 proved an isoperimetric inequality from Sobolev's inequality, and Chapter 11 found minimal surfaces that are graphs. N20 studies sets of least perimeter and surfaces that are not graphs. The scheme of Section 12.7, an estimate where a scaled energy is small and a bound for the size of the rest, comes back in its milestone. There the boundary of a perimeter minimizer in $\mathbb{R}^n$ is smooth outside a closed set of dimension at most $n - 8$. It needs G4 Manifolds as well.

## C10 Numerical PDE

Sections 3.9 and 4.8 found the order of convergence of linear finite elements. C10 treats elements of any degree and problems that are not coercive. Its milestone is a bound for the error of Galerkin's method under the inf-sup condition, with the rate $h^k$ for elements of degree $k$. It needs C3 Numerical Linear Algebra as well.

## C18 Continuum Mechanics and Fields

The clamped body of Section 12.3 is the first problem of linear elasticity. C18 derives the equations of solids and fluids from balance laws, and proves existence theorems for them. It needs C8 as well.

## G15 Complex Geometry

On a compact manifold the estimates of Chapters 4 and 6 hold in the charts, and a partition of unity joins them. They give a harmonic form in each cohomology class, the start of Hodge theory. The milestone of G15 is the embedding theorem of Kodaira: a compact complex manifold with a positive line bundle embeds in a projective space. It needs G6 Riemann Surfaces and G11 Characteristic Classes as well.

## P4 Stochastic Processes

The random walk of Section 10.8 has a limit in continuous time, a diffusion with the generator $-L$. The Harnack inequality of Chapter 10 was first proved with it, as a bound for the chance that a path hits a set. P4 builds the Brownian motion, and P6 Stochastic Calculus the diffusions that solve stochastic differential equations.

## N32 Nonlinear Elliptic and Parabolic Regularity

Section 10.7 stops at an estimate for the gradient of solutions of $F(D^2 u) = 0$. N32 is a research volume that goes on from there. It treats fully nonlinear and nonlocal equations. Its milestone is the theorem of Evans and Krylov: for a concave $F$ the solutions are of class $C^{2,\gamma}$. It needs N13 and N17.

## Other books

Five books cover much of the ground of this one, each with its own order and taste.

- L. C. Evans, *Partial Differential Equations*, treats Sobolev spaces, weak solutions and regularity in $L^2$ in its Chapters 5 and 6, and goes on to evolution equations and the calculus of variations.
- D. Gilbarg and N. S. Trudinger, *Elliptic Partial Differential Equations of Second Order*, is the standard reference. It has almost everything on equations of the second order, with full detail.
- Q. Han and F. Lin, *Elliptic Partial Differential Equations*, is short and goes straight to the estimates of our Chapters 5, 6, 9 and 10.
- M. Giaquinta, *Multiple Integrals in the Calculus of Variations and Nonlinear Elliptic Systems*, is the book for systems, with partial regularity and reverse Hölder inequalities.
- L. A. Caffarelli and X. Cabré, *Fully Nonlinear Elliptic Equations*, continues Chapter 10 to equations that depend on $D^2 u$ in a nonlinear way.

Reread your own notes with one question in mind. For each theorem, on what does the constant depend? If the list holds only the dimension and the constants of ellipticity, the theorem can serve a nonlinear equation. If the list holds the smoothness of the coefficients, it can serve only after another theorem has proved that smoothness. A reader who can put the theorems of this book in this order has understood it.
