---
title: The Bonnet-Myers theorem
---

## The diameter

The *diameter* of a connected $M$ is $\operatorname{diam} M = \sup_{p, q} d(p, q)$.

::: theorem thm:svar-bonnet-myers (Bonnet and Myers)
Let $M$ be a complete connected Riemannian manifold of dimension $n \ge 2$, and let $k > 0$ be a number with
$$ \operatorname{Ric}(v, v) \ge (n - 1) k \, |v|^2 \qquad \text{for all } v \in TM . $$ {#eq:svar-ric-bound}
Then $M$ is compact and $\operatorname{diam} M \le \dfrac{\pi}{\sqrt{k}}$.
:::

This is the **Bonnet-Myers theorem**.

::: proof
*Plan: push a shortest geodesic in $n - 1$ orthogonal directions, as in Section 7.1. The sum of the second variations contains the Ricci curvature.*

Let $p, q \in M$ with $L = d(p, q) > 0$. By @thm:hori-hopf-rinow there is a geodesic $\gamma \colon [0, L] \to M$ of unit speed from $p$ to $q$ that is a shortest curve. Let $E_2, \dots, E_n$ be parallel fields along $\gamma$ that form an orthonormal basis of $\gamma'(t)^\perp$ for each $t$, and let
$$ V_i(t) = \sin\frac{\pi t}{L} \, E_i(t) . $$ {#eq:svar-myers-fields}
These fields are $0$ at both ends (@fig:svar-field). By @eq:rcur-averages $\sum_i K(E_i, \gamma') = \operatorname{Ric}(\gamma', \gamma')$. So
$$ \begin{aligned} \sum_{i=2}^{n} I(V_i, V_i) &= \int_0^L \Big( (n - 1) \frac{\pi^2}{L^2} \cos^2\frac{\pi t}{L} - \operatorname{Ric}(\gamma', \gamma') \sin^2\frac{\pi t}{L} \Big) dt \\ &\le (n - 1) \frac{L}{2} \Big( \frac{\pi^2}{L^2} - k \Big) . \end{aligned} $$ {#eq:svar-myers-sum}
Since $\gamma$ is shortest, each $I(V_i, V_i) \ge 0$ by @cor:svar-minimum. Hence $\frac{\pi^2}{L^2} \ge k$, that is $L \le \frac{\pi}{\sqrt{k}}$. This holds for all $p$ and $q$. So $M$ is bounded, and by @thm:hori-hopf-rinow it is compact.
:::

::: figure fig:svar-field {fig=g8-svar-field width=0.95}
The field $\sin\frac{\pi t}{L} E(t)$ along a geodesic of length $L$, for a parallel unit field $E$. It is $0$ at the ends and longest in the middle. The broken line is the curve $\exp(sV)$ for a small $s$.
:::

The bound must be one positive number for all of $M$. The condition $\operatorname{Ric} > 0$ is not enough for a manifold that is not compact, as @sec:svar-sharp shows. The proof uses the bound only along one geodesic, and Myers's paper goes further in this direction (@exr:svar-myers-ricci).

## The fundamental group

::: corollary cor:svar-finite-group (Finite fundamental group)
Under the hypotheses of @thm:svar-bonnet-myers the fundamental group $\pi_1(M)$ is finite.
:::

::: proof
Let $\pi \colon \tilde{M} \to M$ be the universal cover (@thm:covr-universal), with the metric that makes $\pi$ a local isometry (@prop:rmet-covering-metric). By @cor:hori-covering-complete $\tilde{M}$ is complete. A local isometry keeps $\operatorname{Ric}$, so $\tilde{M}$ satisfies @eq:svar-ric-bound. By the theorem $\tilde{M}$ is compact. The fibre of $\pi$ over a point is closed and discrete in $\tilde{M}$, so it is finite. By @thm:covr-deck-group $\pi_1(M)$ is isomorphic to the group of deck transformations, and such a map is determined by the image of one point of the fibre. So $\pi_1(M)$ is finite.
:::

::: corollary cor:svar-betti (The first Betti number)
Let $M$ be a compact connected Riemannian manifold of dimension $n \ge 2$ with $\operatorname{Ric}(v, v) > 0$ for all $v \ne 0$. Then $\pi_1(M)$ is finite, and $b_1(M) = 0$.
:::

::: proof
The unit vectors of $TM$ form a compact set. So $\operatorname{Ric}$ has a positive minimum on it, which we call $(n - 1)k$. By @cor:svar-finite-group $\pi_1(M)$ is finite. A homomorphism from a finite group to $\mathbb{R}$ is $0$. So $H^1(M; \mathbb{R}) \cong \operatorname{Hom}(\pi_1(M), \mathbb{R}) = 0$ by @prop:coh-h1-hom, and by @thm:drc-de-rham this group is the first cohomology group of de Rham.
:::

::: example ex:svar-no-metric (Manifolds without a metric of positive Ricci curvature)
The groups $\pi_1(S^1 \times S^{n-1})$, $n \ge 2$, and $\pi_1(T^n) = \mathbb{Z}^n$ are infinite (@prop:fgrp-product). So these compact manifolds have no metric with $\operatorname{Ric} > 0$. The same holds for $S^1 \times N$ with any compact connected $N$. For a surface $\operatorname{Ric} = Kg$. So a compact connected surface with $K > 0$ has a finite fundamental group, and by the list of surfaces (@thm:cw-classification, @prop:cw-surface-groups) it is $S^2$ or $\mathbb{R}P^2$.
:::

The first Betti number has a second proof by differential forms. Chapter 12 gives it, and it also treats $\operatorname{Ric} \ge 0$.

::: check chk:svar-bonnet-myers
1. A complete connected manifold of dimension $4$ has $\operatorname{Ric} \ge 12$ on unit vectors. Bound its diameter.
2. Why do we need $n \ge 2$?
3. $S^2 \times \mathbb{R}$ has $\operatorname{Ric} \ge 0$ and is not compact. Which hypothesis fails?
:::
