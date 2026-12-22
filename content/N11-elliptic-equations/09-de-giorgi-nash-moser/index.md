---
title: "The De Giorgi-Nash-Moser theorem"
---

Mix grains of two metals at random, press them into a plate, and keep two opposite sides at different temperatures. The conductivity jumps from grain to grain. It has no derivative, and it is not continuous. How smooth can the temperature be?

All estimates of the last chapters measured the smoothness of the coefficients. For the plate they say nothing. But the picture does not look wild.

::: figure fig:edg-opening {fig=n11-edg-opening width=0.95}
(a) A square of $16 \times 16$ grains. The conductivity is $1$ in the white grains and $9$ in the shaded ones. (b) Level lines of the temperature $u$, if $u = 0$ on the left side, $u = 1$ on the right side, and no heat flows through the other two sides. The lines have corners, but none of them breaks off, and they do not crowd at one point.
:::

The theorem of this chapter says that this is always so. A weak solution of $-\operatorname{div}(A \nabla u) = 0$ is Hölder continuous, and the exponent depends only on $n$ and on the two constants of ellipticity. The pattern of the grains does not matter, and no continuity of $A$ is needed.

De Giorgi proved this in 1957. Nash proved it independently, by another way, and Moser gave a third proof in 1960. The theorem was the missing step in the answer to a question of Hilbert from 1900, and it opened the theory of nonlinear equations in more than two variables. This chapter has the proofs of De Giorgi and of Moser. We need only one inequality for the solution, Caccioppoli's, but we use it at infinitely many heights.

## Goals

After this chapter you can:

- find the exponent of a solution near a singular point, and say why no better one holds in general;
- bound a solution by its mean square with De Giorgi's iteration;
- show that the oscillation of a solution decreases by a fixed factor from ball to ball;
- prove and use Harnack's inequality for positive solutions;
- decide if a solution is continuous up to the boundary;
- prove that minimizers of regular energies are smooth;
- compute the conductivity of a mixture on a small scale.

## Prerequisites

From Chapters 1 and 2: truncation (@lem:esb-truncation), zero boundary values (@prop:esb-zero-rules), the inequalities of Sobolev and Poincaré (@thm:esm-sobolev, @thm:esm-poincare-wirtinger). From Chapter 3: the constants $a_0$ and $a_1$ (@def:ewk-elliptic) and the functionals $f - \operatorname{div} F$ (@prop:ewk-dual). From Chapter 4: Caccioppoli's inequality (@prop:edq-caccioppoli) and difference quotients (@prop:edq-quotients). From Chapter 5: weak subsolutions (@sec:emx-weak-solutions). From Chapter 6, for @sec:edg-hilbert only: @thm:esc-divergence and @thm:esc-higher. From Chapter 7, for @sec:edg-harnack only: @lem:ecz-exponential. For limits of sequences we use weak compactness (@thm:wtop-reflexive-ball), @thm:esm-rellich-kondrachov and @thm:asc-arzela-ascoli.

In this chapter $n \ge 2$. In dimension $1$ the flux $A u'$ of a solution without right side is constant, so $u$ is Lipschitz. The matrix $A$ satisfies @eq:ewk-elliptic with the constants $a_0$ and $a_1$. It is measurable, it need not be symmetric, and nothing else is known about it. For $p > 0$, a set $E$ with $0 < |E| < \infty$ and a measurable function $v$ on $E$ let
$$ m_p(v, E) = \Big( \frac{1}{|E|} \int_E |v|^p \, dx \Big)^{1/p} . $$ {#eq:edg-mean}
By Hölder's inequality $m_p(v, E)$ increases with $p$. The words $\sup$ and $\inf$ mean the essential supremum and infimum.
