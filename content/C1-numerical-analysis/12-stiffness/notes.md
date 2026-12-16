---
title: Notes
---

## History

C. F. Curtiss and J. O. Hirschfelder met stiffness in 1952 in the equations of chemical kinetics [@curtiss1952]. They saw that explicit methods took tiny steps on smooth solutions, and they proposed the backward differentiation formulas as a cure. H. H. Robertson's reaction system of 1966 [@robertson1966] became the standard test problem.

G. Dahlquist gave the theory its form in 1963 [@dahlquist1963]. He defined A-stability, showed that the trapezoidal method has it, and proved the second barrier with the bound on the error constant. In 1964 J. C. Butcher studied implicit Runge-Kutta methods and the Gauss methods of order $2 s$ [@butcher1964a], and A-stable methods of high order became possible. O. Widlund introduced A($\alpha$)-stability in 1967 for the multistep methods that the barrier excludes [@widlund1967]. C. W. Gear's code of 1971 changed the order and the step of the BDF methods, and made them the standard tool for stiff problems [@gear1971].

In 1978 G. Wanner, E. Hairer and S. P. Nørsett introduced order stars [@wanner1978]. With them they decided which Padé approximations of $e^{z}$ are A-stable, and they found new proofs of the barriers. Hairer and Wanner collected the theory and the codes, among them the Radau IIA code of order 5, in their book [@hairer1996].

## Where it goes

The volume N4, Ordinary Differential Equations, studies the solutions of the equations that this chapter computes. Most large stiff systems come from partial differential equations by the method of lines, as with @eq:stf-heat. The volume C10, Numerical PDE, takes this road. There the eigenvalues of the discrete operator grow with the fineness of the grid, and the regions of this chapter decide which time steps are allowed. Each step of an implicit method solves a large linear system, and the volume C3, Numerical Linear Algebra, treats the iterative methods for these systems that Chapter 8 began.

## Other books

Hairer and Wanner [@hairer1996, Chapters IV and V] is the standard reference, with the proofs of the barriers, order stars, the theory of implicit Runge-Kutta methods and the details of production codes. Iserles [@iserles2009] gives a clear account at the level of this chapter, order stars included. Süli and Mayers [@suli2003] treat stability regions in their chapter on initial value problems, and Butcher [@butcher2016] treats the stability of Runge-Kutta and general linear methods in depth.
