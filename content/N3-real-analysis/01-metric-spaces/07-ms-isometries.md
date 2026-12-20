---
title: Maps that keep distances
---

Two metric spaces can be the same space in a new form. The interval $[0, 1]$ and the interval $[5, 6]$ differ as sets, but the shift $x \mapsto x + 5$ carries each distance of the first to the same distance of the second. For the questions of this volume, which ask only about distances, the two intervals are the same.

::: definition def:ms-isometry (Isometry)
Let $(X, d_X)$ and $(Y, d_Y)$ be metric spaces. A function $f \colon X \to Y$ is an **isometric embedding** when
$$ d_Y(f(x), f(x')) = d_X(x, x') \quad \text{for all } x, x' \in X . $$
An **isometry** is an isometric embedding that is onto $Y$. When there is an isometry from $X$ onto $Y$, the two spaces are **isometric**.
:::

::: lean def:ms-isometry
:::

An isometric embedding is injective: if $f(x) = f(x')$, then $d_X(x, x') = 0$, so $x = x'$. An isometry is thus a bijection, and its inverse is an isometry from $Y$ onto $X$. The composite of two isometric embeddings is an isometric embedding. Each property of a metric space that is stated in terms of the metric only, such as being bounded or the diameter of a set, is the same for two isometric spaces.

An isometric embedding $f \colon X \to Y$ makes $X$ an isometric copy of the subspace $f(X)$ of $Y$. So a space that seems new is often a subspace of a known one up to isometry. By @exr:ms-kuratowski, each metric space is isometric to a subspace of a space $B(X)$ of bounded functions.

## The isometries of the line

::: example ex:ms-isometries-line (The isometries of the line)
The isometries of $\mathbb{R}$ onto itself are the maps $x \mapsto x + c$ and $x \mapsto -x + c$ with a real number $c$.

Both kinds keep distances, since $|(x + c) - (y + c)| = |x - y|$ and $|(-x + c) - (-y + c)| = |x - y|$. Conversely, let $f$ be an isometric embedding of $\mathbb{R}$ in itself, and put $c = f(0)$ and $g(x) = f(x) - c$. Then $g$ keeps distances and $g(0) = 0$, so $|g(x)| = |x|$ for each $x$. Thus $g(1) = 1$ or $g(1) = -1$.

Suppose $g(1) = 1$. For each $x$, the number $g(x)$ is $x$ or $-x$, and $|g(x) - 1| = |x - 1|$. If $g(x) = -x$ with $x \ne 0$, this gives $|x + 1| = |x - 1|$, so $x = 0$, which is false. So $g(x) = x$ and $f(x) = x + c$. In the same way $g(1) = -1$ gives $f(x) = -x + c$.
:::

The proof shows more: an isometric embedding of $\mathbb{R}$ in itself is already onto. This fails for other spaces. The map $x \mapsto x + 1$ is an isometric embedding of $[0, \infty)$ in itself, but its image $[1, \infty)$ misses $0$.

::: example ex:ms-isometric-embeddings (Isometric embeddings)
1. The map $x \mapsto (x, 0)$ is an isometric embedding of $\mathbb{R}$ in the plane with any of the metrics $d_1$, $d_2$ and $d_\infty$.
2. The map $x \mapsto (x_1, x_2, \ldots, x_n, 0, 0, \ldots)$ is an isometric embedding of $\mathbb{R}^n$ with $d_2$ in $\ell^2$. In the same way $\mathbb{R}^n$ with $d_1$ embeds in $\ell^1$ and $\mathbb{R}^n$ with $d_\infty$ in $\ell^\infty$.
3. A sequence is a function on $\mathbb{N}$. A bounded sequence is thus a point of $B(\mathbb{N})$, and the distance $d_\infty$ of $\ell^\infty$ is the uniform distance of $B(\mathbb{N})$. So $\ell^\infty$ and $B(\mathbb{N})$ are the same metric space.
4. The plane with $d_1$ and the plane with $d_\infty$ are isometric. The map $f(x_1, x_2) = (x_1 + x_2, x_1 - x_2)$ is an isometry from $(\mathbb{R}^2, d_1)$ onto $(\mathbb{R}^2, d_\infty)$, since $\max(|s + t|, |s - t|) = |s| + |t|$ for real numbers $s$ and $t$. It carries the corners $(\pm 1, 0)$ and $(0, \pm 1)$ of the diamond of @fig:ms-opening to the four corners $(\pm 1, \pm 1)$ of the square.
:::

## Product metrics

The plane is the product $\mathbb{R} \times \mathbb{R}$, and its three metrics $d_1$, $d_2$ and $d_\infty$ are built from the distance on each factor. The same construction works for any two metric spaces.

::: definition def:ms-product-metric (Product metrics)
Let $(X, d_X)$ and $(Y, d_Y)$ be metric spaces. For points $p = (x, y)$ and $q = (x', y')$ of the Cartesian product $X \times Y$ (@def:cartesian-product), put $a = d_X(x, x')$ and $b = d_Y(y, y')$, and define
$$ d_1(p, q) = a + b , \qquad d_2(p, q) = \sqrt{a^2 + b^2} , \qquad d_\infty(p, q) = \max(a, b) . $$
These three functions are the **product metrics** on $X \times Y$.
:::

::: lean def:ms-product-metric
:::

::: proposition prop:ms-product-metric (The product metrics are metrics)
The functions $d_1$, $d_2$ and $d_\infty$ are metrics on $X \times Y$, and
$$ d_\infty \le d_2 \le d_1 \le 2\, d_\infty . $$ {#eq:ms-product-comparison}
:::

::: proof
Positivity and symmetry come from those of $d_X$ and $d_Y$: each of the three numbers is 0 exactly when $a = b = 0$, that is when $x = x'$ and $y = y'$. For the triangle inequality, take a third point $r = (x'', y'')$, and write $a' = d_X(x', x'')$, $b' = d_Y(y', y'')$, $a'' = d_X(x, x'')$ and $b'' = d_Y(y, y'')$. The triangle inequalities of the factors give $a'' \le a + a'$ and $b'' \le b + b'$.

For $d_1$, add the two inequalities. For $d_\infty$, note that $a'' \le a + a' \le \max(a, b) + \max(a', b')$ and the same for $b''$. For $d_2$, the function $\sqrt{s^2 + t^2}$ grows with $s \ge 0$ and $t \ge 0$, so
$$ d_2(p, r) = \sqrt{a''^2 + b''^2} \le \sqrt{(a + a')^2 + (b + b')^2} \le \sqrt{a^2 + b^2} + \sqrt{a'^2 + b'^2} . $$
The last step is the triangle inequality of $d_2$ in the plane (@prop:ms-euclidean-triangle) for the vectors $(a, b)$ and $(a', b')$.

The comparison holds for any two numbers $a, b \ge 0$, as in @eq:ms-plane-comparison: $\max(a, b)^2 \le a^2 + b^2 \le (a + b)^2$, and $a + b \le 2 \max(a, b)$.
:::

::: lean prop:ms-product-metric
:::

The product with any of the three metrics makes the maps $x \mapsto (x, y_0)$ isometric embeddings of $X$ in $X \times Y$, for each fixed $y_0 \in Y$. For $X = Y = \mathbb{R}$ the three product metrics are the metrics $d_1$, $d_2$ and $d_\infty$ of the plane. The construction extends to $n$ factors with the same formulas, $\sum a_i$, $(\sum a_i^2)^{1/2}$ and $\max a_i$, and the comparison becomes $d_\infty \le d_2 \le d_1 \le n\, d_\infty$.

## Metrics with the same balls up to a factor

The three product metrics give different balls, but each ball of one holds a ball of the other with the same centre. By @eq:ms-product-comparison, for each point $p$ and each $r > 0$,
$$ B_1(p, r) \subseteq B_2(p, r) \subseteq B_\infty(p, r) \subseteq B_1(p, 2r) , $$
where the subscript names the metric of the ball. A larger distance gives a smaller ball, so the order of the balls is the reverse of the order of the metrics. In the plane, this is the diamond inside the disc inside the square of @fig:ms-opening, and the square inside the diamond of twice the size.

In general, call two metrics $d$ and $d'$ on one set $X$ comparable with factors when there are constants $c > 0$ and $C > 0$ with
$$ c\, d(x, y) \le d'(x, y) \le C\, d(x, y) \quad \text{for all } x, y \in X . $$ {#eq:ms-comparable}
Then $B_d(x, r/C) \subseteq B_{d'}(x, r) \subseteq B_d(x, r/c)$ for each point $x$ and each $r > 0$. So a set is bounded for $d$ exactly when it is bounded for $d'$. Chapter 2 shows that such metrics also have the same open sets, the same convergent sequences and the same limits. Many statements about $\mathbb{R}^n$ can then use whichever of $d_1$, $d_2$ and $d_\infty$ gives the shortest proof.

Not every two metrics on a set are comparable in this way. On $\mathbb{R}$, the usual metric and the metric $|\arctan x - \arctan y|$ of @ex:ms-metric-from-injection are not: the first makes $\mathbb{R}$ unbounded and the second makes it bounded. The metric $\min(|x - y|, 1)$ of @exr:ms-truncated-metric is also bounded, but it has the same small balls as the usual metric. Chapter 2 calls metrics with the same open sets equivalent, and that is a weaker condition than @eq:ms-comparable.

::: check chk:ms-isometries
1. Is the map $x \mapsto 2x$ an isometric embedding of $\mathbb{R}$ in itself? Is the map $x \mapsto (\cos x, \sin x)$ an isometric embedding of $\mathbb{R}$ in the plane with $d_2$?
2. Compute $d_1$, $d_2$ and $d_\infty$ between the points $(0, 000)$ and $(3, 110)$ of the product $\mathbb{R} \times \{0, 1\}^3$, where $\{0, 1\}^3$ has the Hamming distance.
3. Find constants $c$ and $C$ with $c\, d_2 \le d_1 \le C\, d_2$ on $\mathbb{R}^2$, and show that no smaller $C$ works.
:::
