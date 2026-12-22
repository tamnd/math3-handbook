---
title: The curvature tensor
---

Let $(M, g)$ be a Riemannian manifold with the Levi-Civita connection $\nabla$.

::: definition def:rcur-tensor (Riemann curvature tensor)
The **Riemann curvature tensor** of $M$ is the curvature of $\nabla$,
$$ R(X, Y) Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z . $$ {#eq:rcur-tensor}
We use the same letter for the $4$-linear form $R(X, Y, Z, W) = \langle R(X, Y) Z, W \rangle$. Its components in a chart are $R_{ijkl} = \langle R(\partial_i, \partial_j) \partial_k, \partial_l \rangle$.
:::

By @def:lcc-curvature the value at $p$ depends only on the vectors at $p$. A local isometry maps the Levi-Civita connection of one manifold to that of the other, because @thm:lcc-levi-civita says that there is only one. So it maps the curvature tensors to each other.

## The components in a chart

Let $\Gamma_{l,ij} = \langle \nabla_{\partial_i} \partial_j, \partial_l \rangle = \frac{1}{2} (\partial_i g_{jl} + \partial_j g_{il} - \partial_l g_{ij})$. The fields $\partial_i$ commute, so the bracket in @eq:rcur-tensor vanishes. The connection is metric, so
$$ \langle \nabla_{\partial_i} \nabla_{\partial_j} \partial_k, \partial_l \rangle = \partial_i \Gamma_{l,jk} - \langle \nabla_{\partial_j} \partial_k, \nabla_{\partial_i} \partial_l \rangle = \partial_i \Gamma_{l,jk} - g^{mp} \, \Gamma_{m,jk} \Gamma_{p,il} . $$
Exchange $i$ and $j$ and subtract. The term $\partial_i \partial_j g_{kl}$ cancels, and we get
$$ R_{ijkl} = \tfrac{1}{2} \big( \partial_i \partial_k g_{jl} + \partial_j \partial_l g_{ik} - \partial_i \partial_l g_{jk} - \partial_j \partial_k g_{il} \big) + g^{mp} \big( \Gamma_{m,ik} \Gamma_{p,jl} - \Gamma_{m,jk} \Gamma_{p,il} \big) . $$ {#eq:rcur-chart}
At a point with $g_{ij} = \delta_{ij}$ and $\partial_k g_{ij} = 0$ the component $R_{1221}$ is the right side of @eq:rcur-brioschi. So for $n = 2$ the number $R_{1221}$ is the Gauss curvature there.

::: pitfall pit:rcur-sign (Two signs and two orders)
Some books use $-R(X, Y)Z$, and others write $R_{ijkl}$ for what is here $R_{ijlk}$. Before you copy a formula, test it on the unit sphere. There $\langle R(X, Y)Y, X \rangle = +1$ for orthonormal $X$, $Y$ in our convention (@eq:lcc-sphere-curvature).
:::

## The symmetries

::: proposition prop:rcur-symmetries (Symmetries of the curvature tensor)
For all vectors $X, Y, Z, W$ at a point:

1. $R(X, Y, Z, W) = -R(Y, X, Z, W)$ and $R(X, Y, Z, W) = -R(X, Y, W, Z)$;
2. $R(X, Y) Z + R(Y, Z) X + R(Z, X) Y = 0$;
3. $R(X, Y, Z, W) = R(Z, W, X, Y)$.
:::

::: proof
The first part of 1 is clear from @eq:rcur-tensor. For the second part take an orthonormal frame. The connection is metric, so its matrix $\omega$ is skew-symmetric by @prop:lcc-metric. The curvature matrix is $\Omega = d\omega + \omega \wedge \omega$ (@thm:lcc-structure), and
$$ \Omega^j_i = d\omega^j_i + \omega^j_k \wedge \omega^k_i = -d\omega^i_j + \omega^k_j \wedge \omega^i_k = -\big( d\omega^i_j + \omega^i_k \wedge \omega^k_j \big) = -\Omega^i_j . $$

For 2 it suffices to take coordinate fields, since both sides are tensors. The sum of the three terms is
$$ \nabla_i (\nabla_j \partial_k - \nabla_k \partial_j) + \nabla_j (\nabla_k \partial_i - \nabla_i \partial_k) + \nabla_k (\nabla_i \partial_j - \nabla_j \partial_i) , $$
where $\nabla_i = \nabla_{\partial_i}$. Each bracket is $0$, because $\nabla$ has no torsion.

For 3 look at @eq:rcur-chart. Exchange $i$ with $k$ and $j$ with $l$. The first two second derivatives stay, the last two change places, and both products of symbols stay, because $\Gamma_{m,ij} = \Gamma_{m,ji}$ and $g^{mp} = g^{pm}$.
:::

Part 2 is the first of the two **Bianchi identities**. The second one is @thm:rcur-bianchi. Part 3 also follows from 1 and 2 by algebra (@exr:rcur-pair-symmetry). Now we can compare with @eq:rcur-count. Let $V$ be a real vector space of dimension $n$, and let $\mathcal{R}(V)$ be the space of the $4$-linear forms on $V$ with the properties 1, 2 and 3.

::: proposition prop:rcur-dimension (The number of components)
The dimension of $\mathcal{R}(V)$ is $\frac{1}{12} n^2(n^2 - 1)$.
:::

::: proof
By 1 and 3 such a form is a symmetric bilinear form on $\Lambda^2 V$, a space of dimension $N = \frac{1}{2} n(n-1)$. The space $S$ of these forms has the dimension $\frac{1}{2} N(N+1)$. For $T \in S$ let
$$ b(T)(x, y, z, w) = T(x, y, z, w) + T(y, z, x, w) + T(z, x, y, w) . $$
This form is skew in $x, y, z$. It is also skew in $z, w$: for $z = w$ the first term is $0$, and the other two cancel by 3 and 1. So $b$ maps $S$ to $\Lambda^4 V^*$. If $T$ is in $\Lambda^4 V^*$, then $T \in S$ and $b(T) = 3T$, so $b$ is onto. Its kernel is $\mathcal{R}(V)$, and
$$ \dim \mathcal{R}(V) = \frac{N(N+1)}{2} - \binom{n}{4} = \frac{n(n-1)}{24} \big( 3(n^2 - n + 2) - (n-2)(n-3) \big) = \frac{n^2(n^2-1)}{12} . $$
:::

## Flat metrics

A metric is flat if its Levi-Civita connection is flat, that is, if $R = 0$. The name is right.

::: theorem thm:rcur-flat (Flat metrics)
The curvature tensor of $M$ vanishes if and only if each point of $M$ has a neighbourhood that is isometric to an open set of $\mathbb{R}^n$.
:::

::: proof
The derivatives of the constant functions $\delta_{ij}$ vanish, so $\mathbb{R}^n$ has $R = 0$, and local isometries keep $R$.

Let $R = 0$ and $p \in M$. By @thm:lcc-flat there is a parallel frame on a neighbourhood of $p$. By a constant change of the frame we can make it orthonormal at $p$. The functions $\langle e_i, e_j \rangle$ are constant on a connected neighbourhood, because $\nabla$ is metric and $\nabla e_i = 0$. So the frame is orthonormal on it. Its connection forms are $0$. By @eq:lcc-cartan-first the dual forms have $d\theta^i = 0$. On a neighbourhood $U$ of $p$ that a chart maps onto a ball, closed $1$-forms are exact (@thm:drc-poincare-lemma), so $\theta^i = dx^i$ with functions $x^1, \dots, x^n$. The differentials $dx^i$ are independent at $p$. Hence $x = (x^1, \dots, x^n)$ is a diffeomorphism from a smaller neighbourhood onto an open set of $\mathbb{R}^n$, and $g = \sum_i (\theta^i)^2 = \sum_i (dx^i)^2$.
:::

The theorem is local. The flat tori of Section 1.5 have $R = 0$, and they are compact, so they are not isometric to $\mathbb{R}^n$. Chapter 6 finds all complete manifolds with $R = 0$.

## Transport around a small loop

Curvature is what parallel transport sees on a small loop. Take a chart around $p$, and go around the square with the sides $s \, \partial_1$ and $t \, \partial_2$, first along $\partial_1$. By @exr:lcc-small-square the transport around it is
$$ P_{s,t} = 1 - st \, R(\partial_1, \partial_2) + \text{terms of order } 3 \text{ in } (s, t) . $$ {#eq:rcur-loop}
So $-R(\partial_1, \partial_2) w$ is the limit of $\frac{1}{st} (P_{s,t} w - w)$. @fig:rcur-loop shows this on the unit sphere, with $s = t = h$ in the coordinates of latitude and longitude.

::: figure fig:rcur-loop {fig=g8-rcur-loop width=1.0}
Transport around a small square on the unit sphere. (a) The vector $w$ goes around the square and comes back as $P w$ (accent), turned by an angle. (b) The length of the difference between $\frac{1}{h^2}(Pw - w)$ and $-R(\partial_1, \partial_2)w$ for squares of side $h$. It goes to $0$ in proportion to $h$.
:::

::: check chk:rcur-tensor
1. Which of the components $R_{1212}$, $R_{1221}$, $R_{1122}$, $R_{1123}$ are $0$ on every Riemannian manifold?
2. Let $n = 3$. Name six components of $R$ that determine all others.
3. A cone in $\mathbb{R}^3$ without its vertex is flat. Is it isometric to an open set of the plane?
:::
