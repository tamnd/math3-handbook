---
title: What coordinates cannot remove
---

Fix a point $p$ of a Riemannian manifold of dimension $n$ and a chart $x$ with $x(p) = 0$. How simple can the functions $g_{ij}$ become near $p$ if you choose the chart well? We compare Taylor coefficients.

## Values and first derivatives

A new chart $y$ has $x^i = a^i_k y^k + \frac{1}{2} b^i_{kl} y^k y^l + \frac{1}{6} c^i_{klm} y^k y^l y^m + \dots$ with $b$ and $c$ symmetric in the lower indices, and $\tilde{g}_{kl} = \frac{\partial x^i}{\partial y^k} \frac{\partial x^j}{\partial y^l} \, g_{ij}$.

*The values.* There are $\frac{1}{2} n(n + 1)$ values $g_{ij}(0)$. The matrix $a$ makes $\tilde{g}(0)$ the unit matrix, by an orthonormal basis of $T_pM$. From now on let $g_{ij}(0) = \delta_{ij}$ and $a = 1$.

*The first derivatives.* There are $n \cdot \frac{1}{2} n(n + 1)$ of them. The same number of coefficients $b^i_{kl}$ is free. With $b^i_{kl} = -\Gamma^i_{kl}(0)$ all first derivatives of $\tilde{g}$ at $0$ vanish. In fact, by the product rule
$$ \partial_m \tilde{g}_{kl}(0) = \partial_m g_{kl}(0) + b^l_{km} + b^k_{lm} , $$ {#eq:rcur-first-order}
and $\partial_m g_{kl} = \Gamma^l_{mk} + \Gamma^k_{ml}$ at $0$, since the connection is metric.

## Second derivatives

There are $\frac{1}{2} n(n+1) \cdot \frac{1}{2} n(n+1)$ second derivatives $\partial_k \partial_l g_{ij}(0)$. To keep what we have, we may only use the coefficients $c^i_{klm}$. There are $n \cdot \binom{n+2}{3}$ of them. The difference is
$$ \frac{n^2 (n+1)^2}{4} - \frac{n^2 (n+1)(n+2)}{6} = \frac{n^2 (n+1)}{12} \big( 3(n+1) - 2(n+2) \big) = \frac{n^2(n^2 - 1)}{12} . $$ {#eq:rcur-count}
So at least this many numbers survive each choice of coordinates. For $n = 1$ it is $0$: each curve has a parameter of unit speed, and all curves of the same length are isometric. For $n = 2, 3, 4$ it is $1$, $6$ and $20$.

For $n = 2$ you know the number. By @thm:egr-theorema-egregium the Gauss curvature of a surface in $\mathbb{R}^3$ depends only on the metric. In a chart with $g_{ij} = \delta_{ij}$ and $\partial_k g_{ij} = 0$ at $p$, Brioschi's formula (@thm:egr-brioschi) reads
$$ K(p) = \partial_1 \partial_2 g_{12} - \tfrac{1}{2} \, \partial_1 \partial_1 g_{22} - \tfrac{1}{2} \, \partial_2 \partial_2 g_{11} . $$ {#eq:rcur-brioschi}

The count tells us how many numbers to look for, but not what they are. A list of $20$ numbers that depends on the chart would be of little use. The next section finds a tensor whose components are the right combinations of second derivatives. Its symmetries leave exactly $\frac{1}{12} n^2(n^2-1)$ free components (@prop:rcur-dimension).

::: check chk:rcur-opening
1. Compute the three numbers of @eq:rcur-count (second derivatives, coefficients $c$, difference) for $n = 2$.
2. Show that $c$ does not change the combination of second derivatives in @eq:rcur-brioschi.
:::
