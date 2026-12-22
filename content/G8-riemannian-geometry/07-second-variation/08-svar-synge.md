---
title: Positive sectional curvature
---

In the proof of @thm:svar-bonnet-myers the push must be $0$ at the ends, and this costs $\frac{\pi^2}{L^2}$. A closed geodesic has no ends. There a parallel field costs nothing.

## Synge's theorem

::: lemma lem:svar-synge (Closed geodesics)
Let $M$ have positive sectional curvature, and let $\gamma \colon [0, L] \to M$ be a closed geodesic of unit speed, $\gamma'(L) = \gamma'(0)$. Let $E$ be a parallel unit field along $\gamma$ with $E \perp \gamma'$ and $E(L) = E(0)$. Then for small $s \ne 0$ the loops $c_s(t) = \exp(sE(t))$ are shorter than $\gamma$. They are freely homotopic to $\gamma$.
:::

::: proof
The map $f(s, t) = \exp(sE(t))$ is a homotopy of loops. The curves $s \mapsto f(s, t)$ are geodesics, so $Z = 0$. The end terms of the first variation cancel because $E$ and $\gamma'$ close, so $\frac{d}{ds} E(c_s)|_{s=0} = 0$. Since $E' = 0$, @eq:svar-energy gives
$$ \frac{d^2}{ds^2} E(c_s) \Big|_{s=0} = I(E, E) = -\int_0^L K(E, \gamma') \, dt < 0 . $$ {#eq:svar-synge}
So $E(c_s) < E(\gamma)$ for small $s \ne 0$, and $L(c_s)^2 \le 2L \, E(c_s) < 2L \, E(\gamma) = L^2$.
:::

On a sphere the loops are the parallels beside the equator. @fig:svar-synge shows them on a spheroid.

::: figure fig:svar-synge {fig=g8-svar-synge width=1.0}
(a) The equator of the spheroid with the half axes $1$, $1$, $0.6$ and the loops $\exp(sE)$ for $s = \pm 0.2$ and $\pm 0.4$, where $E$ points north. (b) The length of the loops. It is $6.283$ for $s = 0$, $5.957$ for $s = 0.2$ and $5.153$ for $s = 0.4$. The dashed parabola has the second derivative $-2\pi K = -17.45$, with $K = \frac{1}{0.36}$ on the equator.
:::

::: theorem thm:svar-synge (Synge)
Let $M$ be a compact connected Riemannian manifold of dimension $n$ with positive sectional curvature.

1. If $n$ is even and $M$ is orientable, then $M$ is simply connected.
2. If $n$ is odd, then $M$ is orientable.
:::

This is **Synge's theorem**.

::: proof
*Plan: if the claim is false, there is a class of loops with a shortest loop. The parity of $n$ gives a parallel field that closes, and then the loop is not shortest.*

*Transport and orientation.* Along a loop $c$, parallel transport is an orthogonal map of $T_{c(0)}M$. We say that $c$ reverses the orientation if its determinant is $-1$. An orientation that is transported along $c$ is a lift of $c$ to the orientation double cover (@prop:stk-double-cover), and $c$ reverses the orientation exactly if this lift does not close. By the lifting of homotopies this depends only on the free homotopy class of $c$. If no loop reverses the orientation, then transport from one point gives an orientation of $M$.

*The class.* Suppose that the theorem is false. In case 1 there is a loop that is not freely homotopic to a constant loop. In case 2 there is a loop that reverses the orientation, so it is not freely homotopic to a constant one either. Let $\mathcal{C}$ be its class. By @thm:hori-closed-geodesic $\mathcal{C}$ contains a shortest loop $\gamma$, which is a closed geodesic. We give it unit speed.

*The fixed vector.* Let $P$ be the parallel transport around $\gamma$. It fixes $\gamma'(0)$. Let $Q$ be its restriction to $\gamma'(0)^\perp$, which has the dimension $n - 1$. In case 1 $\det P = 1$, and in case 2 $\det P = -1$. So in both cases
$$ \det Q = \det P = (-1)^n . $$ {#eq:svar-parity}
Suppose that $1$ is not an eigenvalue of the orthogonal map $Q$. Its other eigenvalues are $-1$ and pairs $e^{\pm i\theta}$ with the product $1$. So the number of eigenvalues $-1$ has the parity of $n - 1$, and $\det Q = (-1)^{n-1}$, against @eq:svar-parity. Hence there is a unit vector $e \perp \gamma'(0)$ with $Qe = e$. The parallel field $E$ with $E(0) = e$ closes. By @lem:svar-synge there is a shorter loop in $\mathcal{C}$. This is a contradiction.
:::

::: corollary cor:svar-even (Even dimension)
Let $M$ be compact and connected with positive sectional curvature, and let $n$ be even. Then $\pi_1(M)$ is trivial or has two elements.
:::

::: proof
If $M$ is not orientable, its orientation cover $\tilde{M} \to M$ is connected, compact and orientable, and it has $K > 0$ in the metric of @prop:rmet-covering-metric. By @thm:svar-synge $\tilde{M}$ is simply connected. The cover has two sheets, so $\pi_1(M)$ has two elements (@thm:covr-deck-group).
:::

::: example ex:svar-projective-product (Projective spaces and their products)
For even $n$ the space $\mathbb{R}P^n$ has two elements in its group and is not orientable. For odd $n$ it is orientable (@prop:stk-projective), as part 2 demands. Part 1 needs even dimension: $\mathbb{R}P^3$ has $K = 1$, is orientable and is not simply connected.

The manifold $\mathbb{R}P^2 \times \mathbb{R}P^2$ has a fundamental group with four elements (@cor:covr-rpn, @prop:fgrp-product). So by @cor:svar-even it has no metric with positive sectional curvature. The theorem of Bonnet and Myers cannot show this, since the product metric has $\operatorname{Ric} > 0$. On $S^2 \times S^2$ Synge's theorem says nothing. Hopf asked whether this manifold has a metric with positive sectional curvature. The question is open [@ziller2014].
:::

## Frankel's theorem

Two different great circles on $S^2$ meet. In general, large totally geodesic submanifolds cannot avoid each other if $K > 0$.

::: theorem thm:svar-frankel (Frankel)
Let $M$ be a complete connected Riemannian manifold of dimension $n$ with positive sectional curvature. Let $A, B \subseteq M$ be compact embedded [[totally-geodesic-submanifold|totally geodesic submanifolds]], not empty, with $\dim A + \dim B \ge n$. Then $A \cap B \ne \emptyset$.
:::

This is **Frankel's theorem**.

::: proof
Suppose that $A \cap B = \emptyset$. The compact sets $A$ and $B$ have a distance $\ell > 0$, and there are $p \in A$ and $q \in B$ with $d(p, q) = \ell$. By @thm:hori-hopf-rinow there is a shortest geodesic $\gamma \colon [0, \ell] \to M$ of unit speed from $p$ to $q$. No curve from $A$ to $B$ is shorter, so $\gamma$ is orthogonal to $A$ and $B$ (@cor:rgeo-perpendicular).

Let $P \colon T_pM \to T_qM$ be the parallel transport along $\gamma$. Both $P(T_pA)$ and $T_qB$ lie in $\gamma'(\ell)^\perp$, which has the dimension $n - 1$. The sum of their dimensions is at least $n$. So they have a common unit vector. This means that there is a parallel unit field $E \perp \gamma'$ along $\gamma$ with $E(0) \in T_pA$ and $E(\ell) \in T_qB$.

Let $c_s(t) = \exp(sE(t))$. Since $A$ and $B$ are totally geodesic, $c_s(0) \in A$ and $c_s(\ell) \in B$ for small $s$. The curves $s \mapsto c_s(t)$ are geodesics, so $Z = 0$. The first variation is $0$, since $E \perp \gamma'$. By @eq:svar-length the second is $-\int_0^\ell K(E, \gamma') \, dt < 0$. So $c_s$ is shorter than $\ell$ for small $s \ne 0$, a contradiction.
:::

::: example ex:svar-frankel (Projective subspaces)
In $\mathbb{C}P^n$ the subspaces $\mathbb{C}P^a$ and $\mathbb{C}P^b$ are totally geodesic, since they are sets of fixed points of isometries (@prop:rgeo-fixed-set). They meet if $a + b \ge n$, as we know from linear algebra. In $S^2 \times S^2$ with the product metric $S^2 \times \{x\}$ and $S^2 \times \{y\}$ are disjoint for $x \ne y$, and the dimensions add up to $4$. There $K$ has zeros. So in a metric with $K > 0$ on $S^2 \times S^2$ these two spheres cannot both be totally geodesic.
:::

::: check chk:svar-synge
1. Where does the proof of @lem:svar-synge fail for a closed geodesic of a flat torus?
2. What is the map $Q$ for a great circle of $S^n$, and for the shortest closed geodesic of $\mathbb{R}P^n$?
3. Can a compact $M$ of dimension $4$ with $K > 0$ contain two disjoint totally geodesic surfaces?
:::
