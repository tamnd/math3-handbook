---
title: Gauss and Bonnet for every metric
---

Let $M$ be a compact surface with a Riemannian metric, connected or not. Let $dA$ be its area measure and $\chi(M) = V - E + F$, computed from a smooth triangulation (@thm:pou-triangulation). G4 states the existence of triangulations without proof. G3 proved $\int K \, dA = 2\pi \chi$ for surfaces in $\mathbb{R}^3$. The proof here uses a vector field, which is only continuous. The index of an isolated zero is the winding number of @def:ggb-index.

## The indices of a field

::: lemma lem:rcur-index-sum (The integral of $K$ and the indices)
Let $M$ be oriented, and let $X$ be a continuous vector field on $M$ whose zeros $p_1, \dots, p_k$ are isolated. Then
$$ \int_M K \, dA = 2\pi \sum_{j} \operatorname{ind}_{p_j}(X) . $$ {#eq:rcur-index-sum}
:::

::: proof
Let $D_1, \dots, D_k$ be disjoint closed discs around the zeros in positive charts, and let $M'$ be $M$ without their interiors. On the compact set $M'$ we have $|X| \ge c > 0$. By a partition of unity there is a smooth field $Y$ with $|Y - X| < c$ on $M'$. So $Y \ne 0$ on $M'$, and the segment from $X$ to $Y$ never meets $0$. Hence $X$ and $Y$ have the same winding number along $\partial D_j$, which is $\operatorname{ind}_{p_j}(X)$.

On $M'$ let $e_1 = Y/|Y|$, and let $e_2$ make $(e_1, e_2)$ a positive orthonormal frame. Let $\alpha = \omega^2_1$, so $\nabla e_1 = \alpha \, e_2$. By @thm:rcur-cartan-second, $d\alpha = \Omega^2_1 = -K \, dA$. The theorem of Stokes gives
$$ \int_{M'} K \, dA = -\int_{\partial M'} \alpha = \sum_j \int_{\partial D_j} \alpha , $$ {#eq:rcur-outside}
where $\partial D_j$ is oriented as the boundary of $D_j$.

On a neighbourhood of $D_j$ let $(f_1, f_2)$ be the positive orthonormal frame that the steps of Gram and Schmidt make from the frame of the chart. Let $\beta = \langle \nabla f_1, f_2 \rangle$. Along $\partial D_j$ write $e_1 = \cos\psi \, f_1 + \sin\psi \, f_2$. Then $\nabla e_1 = (d\psi + \beta) e_2$, so $\alpha = \beta + d\psi$. Once around, $\psi$ grows by $2\pi \operatorname{ind}_{p_j}(X)$. The index is defined with the frame of the chart, but these steps deform that frame to $(f_1, f_2)$ through frames. And $\int_{\partial D_j} \beta = \int_{D_j} d\beta = -\int_{D_j} K \, dA$. So the right side of @eq:rcur-outside is $\sum_j \big( 2\pi \operatorname{ind}_{p_j}(X) - \int_{D_j} K \, dA \big)$. Bring the integrals over $D_j$ to the left side.
:::

The left side does not contain $X$, and the right side does not contain the metric. So one good field gives the value for all metrics.

## A field on a triangulation

::: lemma lem:rcur-triangulation-field (A field with $V + E + F$ zeros)
Let $M$ be a compact oriented surface with a smooth triangulation. There is a continuous vector field on $M$ whose zeros are the vertices, the midpoints of the edges and the centres of the triangles, with the indices $1$, $-1$ and $1$.
:::

::: proof
Let $\lambda_0, \lambda_1, \lambda_2$ be the barycentric coordinates on a triangle $T$, and take the field
$$ \lambda_i' = \lambda_i \, (s - \lambda_i) , \qquad s = \lambda_0^2 + \lambda_1^2 + \lambda_2^2 . $$ {#eq:rcur-replicator}
Since $\lambda_0 + \lambda_1 + \lambda_2 = 1$, the three right sides have the sum $0$. On the edge $\lambda_0 = 0$ we have $\lambda_0' = 0$. So the field is tangent to the edge there, and it depends only on $\lambda_1$ and $\lambda_2$. The triangulation is a smooth embedding $h_T$ on each closed triangle, and two triangles give the same map on a common edge. So the fields $dh_T(\lambda')$ agree on common edges and form a continuous field $X$ on $M$. At a zero each $\lambda_i$ is $0$ or $s$. So all $\lambda_i \ne 0$ are equal, and the zeros are the points of the lemma.

Now take a positive chart around a zero, with the zero at $0$, and write $o$ for a term $r(x)$ with $r(x)/|x| \to 0$.

*A vertex.* Let it be $\lambda_0 = 1$. Near it $\lambda_i' = \lambda_i + o$ for $i = 1, 2$. With $x = h_T(\lambda)$ we get $X = x + o$ on each triangle at the vertex. So $X$ turns like the field $x$, and the index is $1$.

*A centre.* For $\lambda_i = \frac{1}{3} + \epsilon_i$ we have $\sum_i \epsilon_i = 0$, $s = \frac{1}{3} + o$ and $\epsilon_i' = -\frac{1}{3} \epsilon_i + o$. So $X = -\frac{1}{3} x + o$, and the index is $1$ too.

*A midpoint.* Let $t = \lambda_0$ and $q = \frac{1}{2} (\lambda_1 - \lambda_2)$. Then $s = \frac{1}{2} - t + o$, and
$$ t' = \tfrac{1}{2} t + o , \qquad q' = -\tfrac{1}{2} q + o . $$ {#eq:rcur-saddle}
Choose the chart so that the edge has the direction $(1, 0)$ at $0$, with $x = q \, (1, 0) + t \, (a_\pm, b_\pm) + o$ on the two triangles. They lie on the two sides of the edge, so we can take $b_+ > 0 > b_-$. Then
$$ X = \big( {-\tfrac{1}{2}} x_1 + a_\pm t , \; \tfrac{1}{2} x_2 \big) + o , \qquad t = x_2 / b_\pm + o . $$
Replace $a_\pm$ by $\tau a_\pm$ and let $\tau$ go from $1$ to $0$. The main part vanishes only at $x = 0$ for each $\tau$. So $X$ has the index of $(-x_1, x_2)$, which is $-1$.
:::

::: theorem thm:rcur-gauss-bonnet (Gauss-Bonnet theorem for a Riemannian metric)
For each Riemannian metric on a compact surface $M$
$$ \int_M K \, dA = 2\pi \chi(M) . $$ {#eq:rcur-gauss-bonnet}
:::

::: proof
If $M$ has an orientation, use both lemmas: the sum of the indices is $V - E + F$. If not, let $\pi \colon \tilde{M} \to M$ be the orientation cover (@prop:stk-double-cover) with the metric $\pi^* g$. It is compact and oriented, and $\pi$ is a local isometry and two to one. So $\int_{\tilde{M}} K \, dA = 2 \int_M K \, dA$. Each triangle, edge and vertex of $M$ has exactly two lifts, so $\chi(\tilde{M}) = 2 \chi(M)$.
:::

So $V - E + F$ is the same for all triangulations, and $\int K \, dA$ is the same for all metrics. A surface with $K > 0$ everywhere has $\chi > 0$. A metric on a torus has $K = 0$ everywhere, or $K$ takes both signs.

## A torus that does not fit in space

::: example ex:rcur-torus (A torus that is not a surface in $\mathbb{R}^3$)
On the torus $\mathbb{R}^2 / (2\pi \mathbb{Z})^2$ let $g = e^{2u} (dx^2 + dy^2)$ with $u = \frac{1}{4} \cos x \cos y$. By @prop:rcur-conformal $K \, dA = -\Delta u \, dx \, dy = \frac{1}{2} \cos x \cos y \, dx \, dy$, with the Laplacian of the flat metric. The integral of $|\cos|$ over a period is $4$, so the integral of $|K|$ is $8$. The parts with $K > 0$ and $K < 0$ give $+4$ and $-4$ (@fig:rcur-gauss-bonnet).

A compact connected surface in $\mathbb{R}^3$ has an outer unit normal (@thm:stk-jordan-brouwer), and $\int K \, dA \ge 4\pi = 12.566$ over its part with $K > 0$. In fact let $\langle x, v \rangle$ be greatest at $x$ for a unit vector $v$. The points $x + sv$ with $s > 0$ are outside, so $v$ is the outer normal at $x$, and $K \ge 0$ there. So the normals at the points with $K \ge 0$ fill $S^2$. The integral of $K$ is at least the area of the image under the normal map, and the points with $K = 0$ give the area $0$ by @thm:pou-sard. So our torus is not isometric to any smooth surface in $\mathbb{R}^3$.
:::

::: figure fig:rcur-gauss-bonnet {fig=g8-rcur-gauss-bonnet width=1.0}
The torus of @ex:rcur-torus. (a) The curvature $K$ on the square of side $2\pi$, positive in the dark parts and negative in the light ones. (b) The integral of $K$ over the part with $K > 0$, over the part with $K < 0$, and the sum $0$. The dashed line is $4\pi$, the least value of the first one for a smooth compact surface in $\mathbb{R}^3$.
:::

::: algorithm alg:rcur-gauss-bonnet (The integral of $K$)
Input: a metric $g$ on a rectangle of a chart, and a number $n$.

1. Take the $n^2$ midpoints of a grid in the rectangle.
2. At each point compute $K \sqrt{\det g} = R_{1221} / \sqrt{\det g}$ by @alg:rcur-riemann.
3. Return the sum of these numbers times the area of a cell.
:::

This is the function `Total` of the package. A sphere needs two discs, one from each stereographic chart, with polar coordinates in each (`TotalDisc`). For ten metrics on the torus the sum is $0$ up to $4 \cdot 10^{-16}$. For ten metrics on the sphere it is $12.566371$, which is $4\pi$.

::: check chk:rcur-gauss-bonnet
1. Find $\int K \, dA$ for each metric on $\mathbb{R}P^2$.
2. Which compact connected surfaces can have a metric with $K < 0$ everywhere, by the theorem?
3. Check @lem:rcur-triangulation-field on the surface of a tetrahedron: how many zeros of each index are there?
:::
