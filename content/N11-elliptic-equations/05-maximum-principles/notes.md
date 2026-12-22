---
title: Notes
---

## History

Hopf proved the strong maximum principle for general operators in 1927, in a paper of six pages [@hopf1927b]. Before it, proofs for variable coefficients needed smooth coefficients, or gave only the weak form. Hopf needed only bounded coefficients, and his comparison in a ring is still the usual proof. He published the lemma on the normal derivative in 1952 [@hopf1952]. Bernstein used inequalities for functions of the gradient in his papers on the calculus of variations and quasilinear equations. In his theorem on minimal graphs from 1915 the same view leads to a statement on the whole plane [@bernstein1915].

The reflection in moving planes has its origin in geometry. Alexandrov used it to show that a closed embedded surface with constant mean curvature is a sphere [@alexandrov1962]. Serrin brought it to differential equations in 1971. He proved the statement of @exr:emx-serrin, which came from a question on the flow of a liquid in a pipe [@serrin1971]. Gidas, Ni and Nirenberg proved @thm:emx-moving-planes in 1979 and gave many other cases [@gidas1979]. Berestycki and Nirenberg replaced the study of the boundary by the principle for small domains [@berestyckinirenberg1991]. Our proof follows them. Coffman found the solutions in an annulus that are not radial [@coffman1984].

## Where it goes

In Chapter 6 the bound of @prop:emx-bound removes the term with $\sup |u|$ from Schauder's estimates, and this gives solutions of the Dirichlet problem for $c \ge 0$. Chapter 8 replaces the number $\pi^2$ of @ex:emx-threshold by the principal eigenvalue of $L$: the maximum principle holds exactly if this eigenvalue is positive. Chapter 10 proves a maximum principle in which $f$ enters only by its norm in $L^n$. It gives small domains for general operators, too. In Chapter 11 the gradient of a solution of a quasilinear equation is bounded by comparison functions at the boundary.

How large may the drift be? For $n \ge 3$ the condition $b \in L^\infty$ in @thm:emx-weak-solutions can be replaced by $b \in L^n(U)$. The condition $b \in L^2(U)$ is not enough. Let $n \ge 3$, $\kappa > n - 2$ and $b = \kappa x / |x|^2$ in the unit ball. Then $u = 1 - |x|^{\kappa - n + 2}$ satisfies $-\Delta u + b \cdot \nabla u = 0$ for $x \ne 0$. For $\kappa > \frac n2 - 1$, and so for all our $\kappa$, it is in $H_0^1(B_1)$ and is a weak solution for test functions in $C_c^\infty(B_1)$. It is not $0$. Here $|b| = \kappa / |x|$ is in $L^q$ for all $q < n$.

## Other books

[@gilbargtrudinger2001, Chapter 3] is the standard text for operators in nondivergence form. It has the gradient bound of @exr:emx-cube, and Section 8.1 there has the principle for weak solutions with the same test function. [@evans2010, Section 6.4] proves the weak and the strong principle in a few pages. [@evans2010, Section 9.3] has the method of subsolutions and supersolutions, and Section 9.5 has moving planes. [@hanlin2011, Chapter 2] adds many a priori bounds, and the versions for thin and small domains.

Mathlib has the maximum modulus principle for holomorphic functions and the second derivative test for functions of one variable [@mathlib2026]. At the time of writing we found no maximum principle for elliptic operators there. The proof of @thm:emx-weak for the interval is a good project, and @exr:emx-lean-maximum is its first step.
