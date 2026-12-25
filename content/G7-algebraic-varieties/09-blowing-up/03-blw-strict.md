---
title: The strict transform and the tangent cone
---

## Curves on the blow-up

Let $p$ be a smooth point of a surface $S$, and let $\sigma : \widetilde{S} \to S$ be the blow-up at $p$. A curve $C$ through $p$ gives two sets on $\widetilde{S}$.

::: definition def:blw-transforms (Total and strict transform)
Let $C \subseteq S$ be a closed set of pure dimension $1$. The **total transform** of $C$ is $\sigma^{-1}(C)$. The **strict transform** $\widetilde{C}$ of $C$ is the closure of $\sigma^{-1}(C \setminus \{ p \})$ in $\widetilde{S}$.
:::

::: lean def:blw-transforms
:::

If $p \in C$, the total transform is $\widetilde{C} \cup E$. The strict transform is also the blow-up of the variety $C$ at $p$, since both are the closure of the same graph.

For a curve in the plane we find the strict transform by a division. Let $f \in k[x, y]$ have multiplicity $m$ at the origin, $f = f_m + f_{m + 1} + \cdots$ with forms $f_j$ of degree $j$. A form satisfies $f_j(x, xy_1) = x^jf_j(1, y_1)$, so
$$ f(x, xy_1) = x^mf_1(x, y_1) , \qquad f_1 = f_m(1, y_1) + xf_{m + 1}(1, y_1) + x^2f_{m + 2}(1, y_1) + \cdots . $$ {#eq:blw-strict}
We call the polynomial $f_1$ the strict transform of $f$ in the first chart. In the second chart we divide $f(x_1y, y)$ by $y^m$ in the same way.

::: proposition prop:blw-strict (The equation of the strict transform) {lean="none: the strict transform in the first chart needs the factor x^m of f(x, xy) and the irreducibility of f_1, which Mathlib does not give as a short proof"}
Let $f \in k[x, y]$ be nonzero with multiplicity $m$ and lowest part $f_m$ at the origin.

1. If $f$ is irreducible and not divisible by $x$, then $f_1$ is irreducible. We have $(fg)_1 = f_1g_1$ for every nonzero $g$. If $f$ has no repeated factors, then $f_1$ has none.
2. In the first chart $V(f_1)$ is the strict transform of the curve $V(f)$.
3. The strict transform meets $E$ in the directions of the tangent lines of $f$ at the origin. Let $q$ be the point of $E$ with $y_1 = c$. Then $m_q(f_1)$ is at most the multiplicity $r$ of the tangent line $y = cx$. If $m_q(f_1) = r$, then $E$ is not tangent to $f_1$ at $q$. If $r = 1$, then $q$ is a smooth point of $f_1$.
:::

::: proof
*Part 1.* The polynomial $f_m(1, y_1)$ is not $0$, so $x$ does not divide $f_1$. Multiplicities add, and this gives the product rule. Let $f$ be irreducible and not divisible by $x$. Then $f$ is irreducible in $k[x, 1/x, y] = k[x, 1/x, y_1]$. There $f_1 = x^{-m}f$ differs from $f$ by a unit. A factorization of $f_1$ in $k[x, y_1]$ has a factor that becomes a unit when we invert $x$. This factor is a constant times a power of $x$, and so it is a constant. Hence $f_1$ is irreducible. We get $f$ back from $f_1$ and $m$, up to a power of $x$. So different irreducible factors of $f$ have different transforms. The factor $x$ has the transform $1$.

*Part 2.* For $x \ne 0$ the equations $f_1 = 0$ and $f(x, xy_1) = 0$ are equivalent. If $f_1$ is not a constant, then $V(f_1)$ has pure dimension $1$. It meets the line $x = 0$ only in the zeros of $f_m(1, y_1)$, which are finitely many. So no component of $V(f_1)$ lies in $E$, and $V(f_1)$ is the closure of its part outside $E$.

*Part 3.* The equation $f_1(0, y_1) = f_m(1, y_1)$ gives the first claim. The order of the zero of $f_m(1, y_1)$ at $c$ is $r$. Now sort $f_1(x, c + v)$ by degree in $x$ and $v$, and put $x = 0$. All terms of the result $f_1(0, c + v)$ have degree at least $m_q(f_1)$, so $r \ge m_q(f_1)$. If equality holds, then the lowest part of $f_1$ at $q$ is not divisible by $x$.
:::

::: example ex:blw-node-cusp (The node and the cusp)
Let $\operatorname{char} k \ne 2$. For the node $f = y^2 - x^2 - x^3$ we get $f_1 = y_1^2 - 1 - x$. It meets $E$ in the two points $y_1 = \pm 1$, one for each tangent line.

For the cusp $f = y^2 - x^3$ we get $f_1 = y_1^2 - x$. This curve is smooth. It meets $E$ in one point, with the multiplicity $2$ of the tangent line $y = 0$ of the cusp, and it is tangent to $E$ there (@fig:blw-cusp).
:::

::: figure fig:blw-cusp {fig=g7-blw-cusp width=0.95}
The cusp $y^2 = x^3$ and its strict transform $x = y_1^2$. The point of the cusp becomes a smooth point, and the strict transform touches $E$ there.
:::

## The tangent cone

A variety in $\mathbb{A}^n$ has many equations, and we use the lowest parts of all of them. For a polynomial $f \ne 0$ let $f_*$ be the lowest part of $f$ at the origin.

::: definition def:blw-tangent-cone (Tangent cone)
Let $X \subseteq \mathbb{A}^n$ be closed with $0 \in X$. The **tangent cone to a variety** $X$ at $0$ is the set
$$ C_0X = \{ v \in \mathbb{A}^n : f_*(v) = 0 \text{ for all } f \in I(X), \ f \ne 0 \} . $$
For another point $p \in X$ we translate $p$ to the origin.
:::

::: lean def:blw-tangent-cone
:::

The set $C_0X$ contains $0$, and with $v$ all multiples of $v$. It lies in the tangent space $T_0X$, because $f_* = d_0f$ if $d_0f \ne 0$. For a plane curve $f$ without repeated factors, all elements of $I(X)$ are products $gf$, and $(gf)_* = g_*f_*$. So $C_0X$ is the union of the tangent lines of $f$ at the origin.

::: theorem thm:blw-tangent-cone (The exceptional set is the tangent cone) {lean="none: Mathlib has no blow-up of a variety with its exceptional set, so its comparison with the tangent cone has no statement there"}
Let $X \subseteq \mathbb{A}^n$ be closed with $0 \in X$, and let $E \subseteq \{ 0 \} \times \mathbb{P}^{n - 1}$ be the exceptional set of the blow-up of $X$ at $0$.

1. $E = \{ (0, [v]) : v \in C_0X, \ v \ne 0 \}$.
2. If $X$ is irreducible of dimension $r \ge 1$, then every component of $E$ has dimension $r - 1$, and every component of $C_0X$ has dimension $r$.
3. If $X$ is irreducible, then $0$ is a smooth point of $X$ exactly when $C_0X = T_0X$.
:::

::: proof
We use the chart $v_1 = 1$ of $\mathbb{P}^{n - 1}$. The other charts are similar. On the graph and on its closure $x_j = x_1v_j$. So over this chart $\widetilde{X}$ is a closed subset $\widetilde{X}_1$ of the affine space with the coordinates $x_1, v_2, \dots, v_n$, and $E$ is the subset $x_1 = 0$. The points of the graph in the chart are the points with $x_1 \ne 0$. We write $v = (1, v_2, \dots, v_n)$.

*Part 1, $\subseteq$.* Let $f = f_m + f_{m + 1} + \cdots \in I(X)$ with $f_m = f_*$. On the graph
$$ 0 = f(x_1v) = x_1^m \bigl( f_m(v) + x_1f_{m + 1}(v) + \cdots \bigr) . $$
So the bracket vanishes on the graph, and then on its closure $\widetilde{X}_1$. At a point with $x_1 = 0$ this says $f_*(v) = 0$.

*Part 1, $\supseteq$.* Let $b = (1, b_2, \dots, b_n)$ and suppose that $(0, [b]) \notin \widetilde{X}$. Then there is a polynomial $g(x_1, v_2, \dots, v_n)$ that vanishes on $\widetilde{X}_1$, with $g(0, b_2, \dots, b_n) \ne 0$. Let $N$ be at least the degree of $g$ in $v_2, \dots, v_n$. Then
$$ h = x_1^Ng \Bigl( x_1, \frac{x_2}{x_1}, \dots, \frac{x_n}{x_1} \Bigr) $$
is a polynomial. It vanishes at all points of $X$ with $x_1 \ne 0$, so $x_1h \in I(X)$. A term $x_1^iv^\alpha$ of $g$ gives a term of degree $N + i$ in $h$. So the lowest part of $x_1h$ is $x_1^{N + 1}g(0, x_2/x_1, \dots, x_n/x_1)$. Its value at $b$ is $g(0, b_2, \dots, b_n) \ne 0$, and hence $b \notin C_0X$.

*Part 2.* Here $\widetilde{X}$ is irreducible of dimension $r$. If $\widetilde{X}_1$ is not empty, then it is irreducible of dimension $r$, and $x_1 \ne 0$ on the graph. So the components of its subset $x_1 = 0$ have dimension $r - 1$ (@thm:vdim-hypersurface). The set $E$ is not empty: $\sigma(\widetilde{X})$ is closed in $X$, since $\mathbb{P}^{n - 1}$ is complete (@thm:mrat-complete), and it contains the dense set $X \setminus \{ 0 \}$. The components of $C_0X$ are the affine cones over the components of $E$, and these have dimension $r$ (@lem:vdim-cone).

*Part 3.* If $X = \{ 0 \}$, both statements are true. Let $r \ge 1$. The point $0$ is smooth exactly when $\dim T_0X = r$. In this case $C_0X$ is a closed subset of dimension $r$ in a linear space of dimension $r$, and so $C_0X = T_0X$. Conversely, if they are equal, then $\dim T_0X = r$ by part 2.
:::

::: example ex:blw-cone (A quadric cone)
Let $X = V(xz - y^2) \subseteq \mathbb{A}^3$. The equation is a form, so $C_0X = X$. We blow up $X$ at $0$. In the chart with $y = xy_1$ and $z = xz_1$ the equation becomes $x^2z_1 = x^2y_1^2$. So $\widetilde{X}$ is there the surface $z_1 = y_1^2$, which is isomorphic to $\mathbb{A}^2$ with the coordinates $x, y_1$. The chart that belongs to $z$ is similar. In the third chart $x_1z_1 = 1$, so its points lie in the other two charts too. Hence $\widetilde{X}$ is smooth. The curve $E$ is the conic $xz = y^2$ in $\mathbb{P}^2$, one point for each line of the cone (@fig:blw-cone). In @exr:blw-cone-resolved the same is shown for the cone over a smooth plane curve.
:::

::: figure fig:blw-cone {fig=g7-blw-cone width=0.95}
The cone $xz = y^2$ and its blow-up at the vertex, over $\mathbb{R}$. All lines of the cone pass through the vertex. On the blow-up they are disjoint, and each of them meets the curve $E$ in one point.
:::

::: pitfall pit:blw-generators (The lowest parts of generators are not enough)
Let $\operatorname{char} k \ne 2$ and $X = V(x + y^2, \ x + z^2) \subseteq \mathbb{A}^3$. Both generators have the lowest part $x$, which defines a plane. But $X$ is a curve, and its tangent cone has dimension $1$. The difference $y^2 - z^2$ is in $I(X)$ too. So $C_0X$ lies in the union of the two lines $x = 0$, $y = \pm z$, and it is this union, because $X$ consists of two smooth curves with these tangent lines.
:::

::: check chk:blw-strict
1. Let $f$ have multiplicity $m$, and let $x = 0$ be no tangent line of $f$ at the origin. Why does the first chart contain all points of the strict transform over the origin?
2. A curve has the lowest part $x^2y$ at the origin. In how many points does its strict transform meet $E$, and which of them are certainly smooth?
3. Compute the tangent cone of $V(z^2 - x^2y)$ at the origin and at the point $(0, 1, 0)$.
:::
