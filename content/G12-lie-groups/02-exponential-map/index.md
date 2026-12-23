---
title: The exponential map
---

Fix three axes in a room. Turn a box by $90^\circ$ about the $y$ axis, and then by $90^\circ$ about the $x$ axis. One turn gives the same result: a turn by $120^\circ$ about the direction $(1, 1, 1)$ (@fig:gexp-opening). In the Lie algebra the sum of the two rotation vectors has the length $127.28^\circ$ and the direction $(1, 1, 0)$. So the exponential map does not turn sums into products. This chapter finds the vector of the product. It is the sum of a series, and each term of the series is made of brackets.

::: figure fig:gexp-opening {fig=g12-gexp-opening width=1.0}
(a) The rotation vectors $\mathbf{a}$ and $\mathbf{b}$ of two turns by $90^\circ$, their sum, and the vector of the product. (b) The product sends $\mathbf{e}_1$ to $\mathbf{e}_2$, $\mathbf{e}_2$ to $\mathbf{e}_3$ and $\mathbf{e}_3$ to $\mathbf{e}_1$, so it is the turn by $120^\circ$ about $(1, 1, 1)$.
:::

Section 2.1 computes the two turns. Section 2.2 treats abelian groups, where all brackets vanish. Section 2.3 finds the derivative of $\exp$ at each point. Section 2.4 integrates it and proves the formula of Baker, Campbell and Hausdorff, as an integral and as Dynkin's series.

Section 2.5 uses the formula to give each Lie group analytic coordinates. Section 2.6 proves that a continuous homomorphism of Lie groups is smooth. Section 2.7 shows that a Lie group has no small subgroups, and states the theorem of Gleason and Yamabe on locally compact groups. Section 2.8 computes the series by degree and measures the error of two splitting methods.

## Goals

After this chapter you can:

- find the discrete subgroups of $\mathbb{R}^n$ and the connected abelian Lie groups;
- differentiate $\exp X(t)$, and find the points where $\exp$ is not a local diffeomorphism;
- write the first terms of $\log(\exp X \exp Y)$, with a condition for convergence, and the finite sum for a nilpotent Lie algebra;
- use coordinates of the first and of the second kind;
- prove that a homomorphism is smooth when it is only continuous or Borel measurable;
- explain what Hilbert's fifth problem asks and what the answer says;
- compute the series and the derivative of $\exp$ by a program, with a bound for the error.

## Prerequisites

Chapter 1: the maps $\operatorname{Ad}$ and $\operatorname{ad}$ (@def:gliea-adjoint, @thm:gliea-ad), semidirect products (@def:gliea-semidirect) and the Heisenberg group (@eq:gliea-heisenberg). G4, Chapter 12: one-parameter subgroups, the exponential map near $0$, and the rotation groups. From A1, the [[matrix-exponential|matrix exponential]] and eigenvalues. From A2, the spectral theorem for normal matrices. From N1, power series. The exercise on Borel measurable homomorphisms uses the [[lebesgue-measure|Lebesgue measure]] on $\mathbb{R}$ from N6.
