---
title: Zeros of a vector field
---

A vector field on a manifold is a map to a space that changes from point to point. Near one zero we use a chart, and the field becomes a map to $\mathbb{R}^m$. Its direction on a small sphere has a degree.

## The index

::: definition def:oint-index (Index of a zero) {lean="none: Mathlib has no degree of maps between spheres of higher dimension"}
Let $V$ be a continuous vector field on a manifold $M$ of dimension $m \geq 1$. Let $p \in M \setminus \partial M$ be an isolated zero of $V$. In a chart at $p$ the field is a map $v$ from an open subset of $\mathbb{R}^m$ to $\mathbb{R}^m$. Let $B$ be a closed ball around the image of $p$ in which $v$ has no other zero. The **index of an isolated zero**, here of $p$, is
$$ \operatorname{ind}_p(V) = \deg \Bigl( \frac{v}{|v|} \colon \partial B \to S^{m-1} \Bigr) . $$ {#eq:oint-index}
A zero is *nondegenerate* if $V$ is smooth near $p$ and the derivative $dv$ at the point is invertible. On a manifold of dimension $0$ each point is a zero, and it has the index $1$.
:::

The radius does not matter, by part 1 of @lem:oint-direction. For $m = 1$ the sphere $S^0$ consists of two points. The index is $1$ if $v$ changes from negative to positive, $-1$ if it changes from positive to negative, and $0$ if it does not change its sign. An orientation of $M$ is not needed. If we reflect the chart, then the sphere $\partial B$ and the target $S^{m-1}$ are both reflected, and the degree stays the same. But a change of charts need not be linear, so this needs a proof.

::: lemma lem:oint-index-diffeo (The index does not depend on the chart) {lean="none: Mathlib has no degree of maps between spheres of higher dimension"}
Let $p$ be an isolated zero of a continuous field $V$ on an open set $U \subseteq \mathbb{R}^m$, $m \geq 1$.

1. If $p$ is nondegenerate, then $\operatorname{ind}_p(V)$ is the sign of $\det dV_p$.
2. Let $\phi \colon U \to U'$ be a diffeomorphism to an open set of $\mathbb{R}^m$, and let $\phi_*V$ be the field with $(\phi_*V)(\phi(x)) = d\phi_x(V(x))$. Then $\operatorname{ind}_{\phi(p)}(\phi_*V) = \operatorname{ind}_p(V)$, also if $\phi$ reverses the orientation.
:::

::: proof
Part 1 is part 2 of @lem:oint-direction. For part 2 suppose first that $p$ is nondegenerate. Differentiate $(\phi_*V) \circ \phi = d\phi(V)$ at $p$. The term with the second derivatives of $\phi$ contains the factor $V(p) = \mathbf{0}$. So
$$ d(\phi_*V)_{\phi(p)} = d\phi_p \circ dV_p \circ d\phi_p^{-1} . $$ {#eq:oint-conjugate}
The two derivatives have the same determinant, and part 1 gives the claim.

In general let $B \subset U$ be a closed ball around $p$ with no other zero, and let $\delta > 0$ be the minimum of $|V|$ on $\partial B$. Choose a smooth $G$ near $B$ with $|G - V| < \delta$ on $B$ that has the regular value $\mathbf{0}$: approximate $V$, and subtract a small regular value (@thm:pou-sard). Let $p_1, \dots, p_r$ be the zeros of $G$ in $B$. They are in the interior and nondegenerate. The fields $(1 - t)V + tG$ have no zero on $\partial B$. So by @lem:oint-direction
$$ \operatorname{ind}_p(V) = \sum_i \operatorname{sign} \det dG_{p_i} . $$ {#eq:oint-split}
Now carry everything to $U'$. The set $\phi(B)$ is a compact manifold with boundary in $\mathbb{R}^m$. The fields $\phi_*((1 - t)V + tG)$ have no zero on $\partial \phi(B)$. By part 1 of @lem:oint-direction the direction of $\phi_*V$ on $\partial \phi(B)$ has the degree $\operatorname{ind}_{\phi(p)}(\phi_*V)$. By the homotopy and part 2 of that lemma this degree is the sum of the signs of $\det d(\phi_*G)$ at the points $\phi(p_i)$. By @eq:oint-conjugate it is the sum in @eq:oint-split.
:::

::: example ex:oint-powers (Fields in the plane)
On $\mathbb{C} = \mathbb{R}^2$ let $k \geq 1$. The field $z^k$ is $e^{iks}$ at the point $e^{is}$ of the unit circle, so it has the index $k$ at $0$. The conjugate field $\bar{z}^k$ has the index $-k$. The field $(x^2, y)$ has an isolated zero at $\mathbf{0}$. It never has the direction $(-1, 0)$, so its index is $0$. @fig:oint-indices shows six of these fields. To read the index from a picture, follow the arrow while the point runs once around the circle.
:::

::: figure fig:oint-indices {fig=g9-oint-indices width=0.95}
Six fields with an isolated zero at the centre and with the indices from $-2$ to $3$. The arrow turns as many times counterclockwise as the index says, while its foot runs once counterclockwise around the circle.
:::

::: example ex:oint-height (Height fields)
Let $f$ be a smooth function on a Riemannian manifold, and $p$ a critical point with an invertible Hessian matrix $H$. The gradient is $v = g^{-1} \nabla f$ in coordinates, with the positive definite matrix $g$ of the metric. So $dv_p = g^{-1}H$, and the index is the sign of $\det H$. It is $(-1)^\lambda$ for the number $\lambda$ of negative eigenvalues.

*The sphere.* The height on $S^2$ has a maximum with $\lambda = 2$ and a minimum with $\lambda = 0$. The indices are $1$ and $1$, with the sum $2$.

*The torus.* The torus that stands on its side has the height $f(s, t) = (2 + \cos t) \cos s$. The critical points are $s, t \in \{0, \pi\}$. There the Hessian matrix is diagonal with the entries $-(2 + \cos t)\cos s$ and $-\cos t \cos s$. Its determinant is $(2 + \cos t) \cos t$, which is $3$ for $t = 0$ and $-1$ for $t = \pi$. So the top and the bottom have the index $1$, and the two saddle points have the index $-1$. The sum is $0$.
:::

## The sum of the indices

A degenerate zero can split. The field $(x^2 - \varepsilon, y)$ has two zeros with the indices $1$ and $-1$ for $\varepsilon > 0$, and none for $\varepsilon < 0$. The sum is always the index $0$ of $(x^2, y)$. The next theorem is the general form of this. It allows manifolds that are not orientable.

::: theorem thm:oint-index-sum (The sum of the indices) {lean="none: Mathlib has no index of a zero of a vector field"}
Let $M$ be a compact manifold with or without boundary. Let $V_0$ and $V_1$ be continuous vector fields on $M$ with $V_0 = V_1$ on $\partial M$. Suppose that they have no zero on $\partial M$ and finitely many zeros in $M$. Then
$$ \sum_{p} \operatorname{ind}_p(V_0) = \sum_{p} \operatorname{ind}_p(V_1) . $$ {#eq:oint-index-sum}
:::

For $m = 0$ both sums are the number of points. Let $m \geq 1$, and fix a norm on the spaces $T_xM$ from a Riemannian metric.

::: proof (Step 1. Smooth fields with nondegenerate zeros)
Let $V_t = (1 - t)V_0 + tV_1$. The set of the zeros of $V_t$ for all $t \in [0, 1]$ is compact in $M \times [0, 1]$, and it does not meet $\partial M \times [0, 1]$. So there is a compact set $K \subset M \setminus \partial M$ whose interior contains all these zeros and also small disjoint closed balls $B_i$ around the zeros of $V_0$, and the same for $V_1$. Let $\delta > 0$ be smaller than $|V_t|$ outside the interior of $K$, than $|V_0|$ outside the interiors of its balls, and than $|V_1|$ outside the interiors of its balls.

Approximate $V_0$ in charts and join the pieces by a partition of unity. This gives a smooth field $W$ with $|W - V_0| < \delta/2$. In a chart around $B_i$ let $c$ be a small regular value of $W$, and let $\beta$ be a bump function that is $1$ near $B_i$ and $0$ outside a slightly larger ball. Replace $W$ by $W - \beta c$ there, for each $i$. If the values $c$ are small, the new field $W_0$ has $|W_0 - V_0| < \delta$. Its zeros lie inside the balls $B_i$, and they are nondegenerate. By the homotopy $(1 - t)V_0 + tW_0$ on $\partial B_i$ and @lem:oint-direction, the indices of $W_0$ in $B_i$ have the sum $\operatorname{ind}(V_0)$ at the centre. In the same way we get $W_1$ from $V_1$. Outside the interior of $K$ the field $W_t = (1 - t)W_0 + tW_1$ differs from $V_t$ by less than $\delta$, so it has no zero there.
:::

::: proof (Step 2. The zeros of a homotopy form a curve)
Let $U = M \setminus \partial M$ and $X = U \times [0, 1]$. By a finite cover of $K$ by charts there are smooth fields $w_1, \dots, w_r$ with compact support in $U$ that span $T_xM$ at each $x \in K$. For $s$ in a small ball $S \subset \mathbb{R}^r$ around $\mathbf{0}$ let
$$ F(x, t, s) = W_t(x) + t(1 - t) \sum_i s_i w_i(x) \in T_xM . $$ {#eq:oint-field-family}
For small $S$ the zeros of $F$ have $x \in K$. A zero of a field is a point in which the field, as a map to $TU$, meets the zero section. It is nondegenerate exactly if the field is transverse to the zero section there. So $F$ is transverse to the zero section for $t = 0$ and for $t = 1$. For $0 < t < 1$ it is transverse too, since the derivatives in the directions $s_i$ span $T_xM$. By @thm:trnv-parametric there is an $s$ such that $F_s = F(\cdot, \cdot, s) \colon X \to TU$ is transverse to the zero section, on $X$ and on $\partial X$. By @thm:trnv-preimage-boundary its zero set $L$ is a manifold of dimension $1$ with $\partial L = L \cap \partial X$. It is a closed subset of $K \times [0, 1]$, so it is compact.
:::

::: proof (Step 3. Signs without an orientation of $M$)
Let $q = (x, t) \in L$. In a chart the derivative of $F_s$ at $q$ is a map $D$ from $T_xM \oplus \mathbb{R} \partial_t$ onto $T_xM$ with the kernel $T_qL$. It does not depend on the chart since $F_s(q) = \mathbf{0}$. Choose an orientation of $T_xM$. As in @def:oint-preimage-orientation, $D$ orients each complement $H$ of $T_qL$, and we orient $T_qL$ by $H \oplus T_qL = T_xM \oplus \mathbb{R}\partial_t$. The other orientation of $T_xM$ changes the orientation of $H$ and that of the sum, so that of $T_qL$ stays. This is the reason that $M$ need not be orientable. So $L$ is a compact oriented manifold of dimension $1$.

At an end point $q$ of $L$ let $A$ be the derivative of $W_1$ or $W_0$ at $x$, and let $e$ be a positive vector of $T_qL$. We can take $H = T_xM$ with $D|_H = A$. So $H$ has the orientation of $T_xM$ exactly if $\det A > 0$, and $dt(e)$ has the sign of $\det A$, the index of $x$. At $t = 1$ the vector $\partial_t$ points out of $X$, and at $t = 0$ into $X$. So $q$ has the sign $\operatorname{ind}_x(W_1)$ or $-\operatorname{ind}_x(W_0)$ as a point of $\partial L$. By @eq:oint-sum-zero the two sums of indices are equal, and Step 1 gives the claim for $V_0$ and $V_1$.
:::

If $M$ has no boundary, then the sum is the same for all fields with finitely many zeros. It is a number that belongs to $M$. The examples suggest which one: $2$ for the sphere and $0$ for the torus. If $M$ is a compact domain in $\mathbb{R}^m$, then by @lem:oint-direction the sum is the degree of $V/|V|$ on $\partial M$.

::: check chk:oint-index
1. What is the index of the zero of $-V$ if $V$ has the index $i$ on a manifold of dimension $m$?
2. A field on the closed disc equals $z^3$ on the unit circle and has nondegenerate zeros only. What is the smallest possible number of zeros? Give an example.
3. The field $z^2$ on $\mathbb{C}$ is written in the coordinate $w = 1/z$ near $z = \infty$. Which field do we get, and does it have a zero at $w = 0$? Here a field $a(z)\partial_z$ becomes $-w^2 a(1/w) \partial_w$.
:::
