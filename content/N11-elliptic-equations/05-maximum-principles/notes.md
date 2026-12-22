---
title: Notes
---

## History

Hopf proved the strong maximum principle for general operators in 1927, in a paper of six pages [@hopf1927b]. It needs only bounded coefficients, and its comparison in a ring is still the usual proof. He published the lemma on the normal derivative in 1952 [@hopf1952]. Bernstein's theorem from 1915 says that a minimal graph over the whole plane is flat [@bernstein1915].

The reflection in moving planes has its origin in geometry. Alexandrov used it to show that a closed embedded surface with constant mean curvature is a sphere [@alexandrov1962]. Serrin brought it to differential equations in 1971. He proved the statement of @exr:emx-serrin, which came from a question on the flow of a liquid in a pipe [@serrin1971]. Gidas, Ni and Nirenberg proved @thm:emx-moving-planes in 1979 and gave many other cases [@gidas1979]. Berestycki and Nirenberg replaced the study of the boundary by the principle for small domains [@berestyckinirenberg1991]. Our proof follows them. Coffman found the solutions in an annulus that are not radial [@coffman1984].

## Where it goes

In Chapter 6 the bound of @prop:emx-bound removes the term with $\sup |u|$ from Schauder's estimates, and this gives solutions of the Dirichlet problem for $c \ge 0$. Chapter 8 replaces the number $\pi^2$ of @ex:emx-threshold by the principal eigenvalue of $L$: the maximum principle holds exactly if this eigenvalue is positive. Chapter 10 proves a maximum principle in which $f$ enters only by its norm in $L^n$. In Chapter 11 comparison functions at the boundary bound the gradient of the solution of a quasilinear equation.

How large may the drift be? For $n \ge 3$ the condition $b \in L^\infty$ in @thm:emx-weak-solutions can be replaced by $b \in L^n(U)$. The condition $b \in L^2(U)$ is not enough. Let $n \ge 3$, $\kappa > n - 2$ and $b = \kappa x / |x|^2$ in the unit ball. Then $u = 1 - |x|^{\kappa - n + 2}$ satisfies $-\Delta u + b \cdot \nabla u = 0$ for $x \ne 0$. It is in $H_0^1(B_1)$, it is a weak solution for test functions in $C_c^\infty(B_1)$, and it is not $0$. Here $|b| = \kappa / |x|$ is in $L^q$ for all $q < n$.

## Other books

[@gilbargtrudinger2001, Chapter 3] is the standard text for operators in nondivergence form. It has the gradient bound of @exr:emx-cube. The principle for weak solutions, with the same test function, is in [@gilbargtrudinger2001, Section 8.1]. The weak and the strong principle fill a few pages in [@evans2010, Section 6.4], and Sections 9.3 and 9.5 there have the iteration and moving planes. The book of Han and Lin [@hanlin2011, Chapter 2] adds many a priori bounds, and the versions for thin and small domains.

Mathlib has the maximum modulus principle for holomorphic functions and the second derivative test for functions of one variable [@mathlib2026]. At the time of writing we found no maximum principle for elliptic operators there. @exr:emx-lean-maximum is a first step.
