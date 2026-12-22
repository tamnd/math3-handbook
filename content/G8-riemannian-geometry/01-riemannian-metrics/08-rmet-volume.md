---
title: Volume
---

On an oriented manifold the metric gives the volume form $dV_g$, with the value $1$ on positive orthonormal bases (@def:stk-riemannian-volume). The projective plane has no orientation, so it has no volume form. But it has an area, and an area needs no signs.

At each point $p$ let
$$ |dV_g|(v_1, \dots, v_n) = \sqrt{\det \big( \langle v_i, v_j \rangle \big)} \qquad \text{for } v_1, \dots, v_n \in T_pM . $$ {#eq:rmet-density}
This is the volume of the parallelepiped that the vectors span (@thm:wedge-gram-volume). It is $1$ on each orthonormal basis, and a linear map $A$ of $T_pM$ multiplies it by $|\det A|$, where an $n$-form has the factor $\det A$. The function $|dV_g|$ is the **Riemannian density** of $g$. On an oriented manifold it is the absolute value of $dV_g$, and we write $dV_g$ for it in all cases. In a chart $|dV_g|(\partial_1, \dots, \partial_n) = \sqrt{\det(g_{ij})}$.

::: proposition prop:rmet-density (Integration against the density)
Let $(M, g)$ be a Riemannian manifold, with or without an orientation. There is exactly one linear map $f \mapsto \int_M f \, dV_g$ on the continuous functions with compact support such that, for each chart $x \colon U \to \mathbb{R}^n$ and each $f$ with support in $U$,
$$ \int_M f \, dV_g = \int_{x(U)} \big( f \sqrt{\det(g_{ij})} \big) \circ x^{-1} \, dx^1 \cdots dx^n . $$ {#eq:rmet-density-chart}
The integral is $\ge 0$ for $f \ge 0$. If $F \colon N \to M$ is an isometry, then $\int_N (f \circ F) \, dV = \int_M f \, dV$. If $M$ is oriented and $f$ is smooth, it is the integral of the form $f \, dV_g$.
:::

::: proof
*Two charts agree.* Let the support of $f$ lie in the domains of the charts $x$ and $y$, and let $J = \big( \frac{\partial x^i}{\partial y^j} \big)$. By @eq:rmet-change, $\sqrt{\det(\tilde{g}_{ij})} = |\det J| \sqrt{\det(g_{ij})}$. The change of variables in $\mathbb{R}^n$ has the same factor $|\det J|$ (@thm:change-of-variables). So the right side of @eq:rmet-density-chart is the same in both charts.

*Existence.* Let $f$ have compact support $K$. Take charts $x_\alpha$ on open sets $U_\alpha$ that cover $M$, and a partition of unity $(\rho_\alpha)$ with $\operatorname{supp} \rho_\alpha \subseteq U_\alpha$ (@thm:pou-partition-exists). Only finitely many $\rho_\alpha$ are not $0$ on $K$. Define
$$ \int_M f \, dV_g = \sum_\alpha I_\alpha(\rho_\alpha f) , $$ {#eq:rmet-density-sum}
where $I_\alpha$ is the right side of @eq:rmet-density-chart for the chart $x_\alpha$. This is linear in $f$, and it is $\ge 0$ for $f \ge 0$. If the support of $f$ lies in the domain of a chart $x$ with the integral $I$, then $I_\alpha(\rho_\alpha f) = I(\rho_\alpha f)$ by the first step. The sum is $I(\sum_\alpha \rho_\alpha f) = I(f)$, which is @eq:rmet-density-chart.

*Uniqueness.* A linear map with @eq:rmet-density-chart has the value $I_\alpha(\rho_\alpha f)$ on $\rho_\alpha f$, so its value on $f = \sum_\alpha \rho_\alpha f$ is @eq:rmet-density-sum. So the sum does not depend on the charts and the partition.

*The last two statements.* If $F$ is an isometry and $x$ is a chart of $M$, then $x \circ F$ is a chart of $N$ with the same components of the metric. So $f \mapsto \int_N (f \circ F) \, dV$ satisfies @eq:rmet-density-chart, and the uniqueness applies. If $M$ is oriented, the integral of the form $f \, dV_g$ satisfies @eq:rmet-density-chart by @eq:stk-volume-chart. In a negative chart both the form and the integral change the sign.
:::

The volume of a compact $M$ is $\mathrm{vol}(M) = \int_M 1 \, dV_g$. For an open set or a manifold that is not compact, $\mathrm{vol}$ is the supremum of the integrals of continuous functions $0 \le f \le 1$ with compact support, and it can be $\infty$. A set that is null in each chart, such as a circle in $S^2$, does not count (compare @lem:stk-null-sets).

If $\pi \colon \tilde{M} \to M$ is a local isometry and a covering with $k$ sheets, then $\mathrm{vol}(\tilde{M}) = k \, \mathrm{vol}(M)$, by a partition of unity with supports in evenly covered charts. So $\mathrm{vol}(\mathbb{R}P^2) = \frac12 \cdot 4\pi = 2\pi$. By integration over a cell, $\mathrm{vol}(\mathbb{R}^n/\Lambda) = |\det(v_1, \dots, v_n)|$.

## Warped products and submersions

In a product chart of a warped product $B \times_f F$ with $\dim F = m$, the matrix of $g$ has the blocks $g_B$ and $f^2 g_F$. So its determinant is $f^{2m} \det g_B \det g_F$, and
$$ dV_g = f^m \, dV_{g_B} \, dV_{g_F} , \qquad \mathrm{vol}(B \times_f F) = \mathrm{vol}(F) \int_B f^m \, dV_{g_B} $$ {#eq:rmet-warped-volume}
for compact $F$. For a rotational metric the ball of radius $R$ about the centre has the volume $\mathrm{vol}(S^{n-1}) \int_0^R f(r)^{n-1} \, dr$.

::: proposition prop:rmet-submersion-volume (Volume and submersions)
Let $\pi \colon M \to N$ be a Riemannian submersion of compact manifolds in which all fibres have the volume $c$. Then $\mathrm{vol}(M) = c \cdot \mathrm{vol}(N)$.
:::

::: proof
Near $p \in M$ take a chart $(x, y)$ of $M$ in which $\pi$ is $(x, y) \mapsto x$ (@cor:sie-local-forms). Let $X_i$ be the horizontal lift of the coordinate field $\partial_{x^i}$ of $N$. In $M$, $\partial_{x^i} - X_i$ is vertical, so it is a combination of the $\partial_{y^k}$. So the change from the basis $(\partial_{x^i}, \partial_{y^k})$ to $(X_i, \partial_{y^k})$ has the determinant $1$. The $X_i$ are orthogonal to the $\partial_{y^k}$, so the Gram determinant is a product:
$$ \det(g) = \det \big( \langle X_i, X_j \rangle \big) \cdot \det \big( \langle \partial_{y^k}, \partial_{y^l} \rangle \big) = \det(h) \circ \pi \cdot \det(g_{\text{fibre}}) . $$
By Fubini's theorem, for a continuous $f$ with support in this chart,
$$ \int_M f \, dV_g = \int_N \Big( \int_{\pi^{-1}(q)} f \, dV \Big) dV_h(q) . $$ {#eq:rmet-coarea}
By a partition of unity this holds for each continuous $f$ on $M$. For $f = 1$ the inner integral is $c$.
:::

For the Hopf map @exr:rmet-hopf-volume checks this in coordinates.

::: example ex:rmet-cpn-volume (The volume of complex projective space)
The fibres of $S^{2n+1} \to \mathbb{C}P^n$ are great circles of the length $2\pi$. The unit ball in $\mathbb{R}^{2n+2}$ has the volume $\frac{\pi^{n+1}}{(n+1)!}$ (@thm:volume-ball), and its boundary has the volume $2n + 2$ times this, by polar coordinates. So
$$ \mathrm{vol}(S^{2n+1}) = \frac{2\pi^{n+1}}{n!} , \qquad \mathrm{vol}(\mathbb{C}P^n) = \frac{\mathrm{vol}(S^{2n+1})}{2\pi} = \frac{\pi^n}{n!} . $$
For $n = 1$ this is $\pi$, the area of the sphere of radius $\frac12$. For $n = 2$, $\mathrm{vol}(S^5) = \pi^3 = 31.0063$ and $\mathrm{vol}(\mathbb{C}P^2) = \frac{\pi^2}{2} = 4.93480$. A sum over $200000$ random points, with the density of @eq:rmet-fs-chart, gives $3.1460$ for $\mathbb{C}P^1$ and $4.9375$ for $\mathbb{C}P^2$.
:::

::: check chk:rmet-volume
1. Compute the volume of $\mathbb{R}P^3$.
2. Find the area of the disc of radius $R$ in $\mathbb{H}^2$.
3. What is the volume of the part $y \ge 1$, $0 \le x \le 1$ of the half-plane?
:::
