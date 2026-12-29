---
title: Nonsmooth and variational analysis
---

Many problems of optimization lead to functions that are neither convex nor smooth. Examples are the maximum of finitely many smooth functions, the distance to a sphere, and a least squares error restricted to vectors with at most $s$ nonzero entries. At a point where such a function has no derivative, the subgradients of Chapter 3 often do not exist. This chapter builds two calculi that take their place. The first uses Clarke's convex sets of slopes. The second uses limits of local slopes from below, which give smaller sets that need not be convex. @fig:vrnl-saddle shows the two sets for the first example of @sec:vrnl-opening.

::: figure fig:vrnl-saddle {fig=c17-vrnl-saddle width=0.95}
(a) The graph of the function $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$ over the square $[-1, 1]^2$: four planes that meet along the two axes. The curve $x_2 \mapsto -\lvert x_2 \rvert$ over the second axis (accent) falls on both sides of $0$. (b) In the plane of slopes, the Clarke subdifferential $[-1, 1]^2$ (tinted) contains $0$. The limiting subdifferential $[-1, 1] \times \{ -1, 1 \}$ (the two thick segments) does not.
:::

With these tools we prove a principle that replaces separation, and we test the stability of equations and of constraint systems. We also pass to the limit in minimization problems, and we prove that descent methods converge when the function satisfies the KL inequality.

The programs are in `examples/C17/variational/`.

## Goals

After this chapter you can:

- compute Clarke subdifferentials, and use the sum rule and the mean value theorem of Lebourg;
- compute Fréchet and limiting normal cones and subgradients, and use the extremal principle and the sum rule for limiting subgradients;
- prove metric regularity of a map with a derivative that is onto, and derive tangent spaces and Lagrange multipliers in Banach spaces;
- decide metric regularity in finite dimension with coderivatives, and link it to the Mangasarian-Fromovitz condition;
- compute epi-limits, and pass to the limit in minima, in Moreau envelopes and in conjugates;
- prove that a descent sequence of a KL function has finite length, and apply this to sparse least squares.

## Prerequisites

From Chapter 1 you need separation (@thm:csep-separation). From Chapter 2 you need the class $\Gamma_0$ (@def:lcvf-gamma-zero), closed epigraphs (@prop:lcvf-closure), local Lipschitz continuity (@thm:lcvf-lipschitz), and the Fenchel-Moreau theorem (@thm:lcvf-fenchel-moreau). From Chapter 3 you need Ekeland's variational principle (@thm:cvsd-ekeland) and the sum rule (@thm:cvsd-sum-rule). From C4 you need tangent and normal cones (@def:kkt-tangent-cone, @def:kkt-normal-cone), the Mangasarian-Fromovitz condition (@def:kkt-mfcq), projections (@thm:cvxs-projection), Gordan's theorem (@cor:cvxs-gordan), Carathéodory's theorem (@thm:cvxs-caratheodory), the descent lemma (@thm:cvxf-descent-lemma), Moreau envelopes (@def:prox-moreau-envelope) and the inequality of Łojasiewicz (@eq:ncvx-lojasiewicz). From N3 you need strict derivatives (@def:bder-strict). From N7 you need the open mapping theorem (@thm:omap-open-mapping), the Hahn-Banach theorem (@thm:hahn-dominated), the Banach-Alaoglu theorem (@thm:wtop-alaoglu) and the dual of $C_0(X)$ (@thm:rmk-dual).

The scalars are real. For a Banach space $X$ we write $\langle v, \xi \rangle$ for the value of $\xi \in X^*$ at $v \in X$. In $\mathbb{R}^n$ this is the dot product. The functions take values in $(-\infty, +\infty]$, and $\iota_C$ is the indicator function of a set $C$: it is $0$ on $C$ and $+\infty$ off $C$.
