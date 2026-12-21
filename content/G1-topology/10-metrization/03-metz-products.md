---
title: Products of metrizable spaces
---

A product of two metric spaces has the metric $d_1(x_1, y_1) + d_2(x_2, y_2)$, and the same works for finitely many factors. For countably many factors the sum can diverge. We first make each metric bounded by $1$, and then give the factors weights that add up to a finite number.

::: theorem thm:metz-countable-product (Countable products)
Let $(X_n, d_n)$ be metric spaces for $n \ge 0$. On $X = \prod_n X_n$ put
$$ D(x, y) = \sum_{n \ge 0} 2^{-n} \min(d_n(x_n, y_n), 1). $$
Then $D$ is a metric on $X$, and it is compatible with the product topology. So a countable product of metrizable spaces is metrizable.
:::

::: proof
The series converges, since its terms are at most $2^{-n}$, and $D(x, y) \le 2$. The function $\min(d_n, 1)$ is a metric on $X_n$: the triangle inequality holds because $\min(a + b, 1) \le \min(a, 1) + \min(b, 1)$ for $a, b \ge 0$. A sum of such terms with positive weights is symmetric and satisfies the triangle inequality, and $D(x, y) = 0$ forces $x_n = y_n$ for all $n$. So $D$ is a metric.

Each ball of $D$ contains a basic open set about its centre. Let $r > 0$, and choose $N$ with $2^{1 - N} < r/2$. Let $y$ satisfy $d_n(x_n, y_n) < r/4$ for each $n < N$. The terms with $n < N$ add up to less than $(r/4) \sum_n 2^{-n} = r/2$, and the terms with $n \ge N$ add up to at most $\sum_{n \ge N} 2^{-n} = 2^{1 - N} < r/2$. So $D(x, y) < r$. The set of these $y$ is a basic open set that contains $x$. Each open ball of $D$ is a union of balls about its points, so each open set of $D$ is open in the product topology.

Each basic open set contains a ball of $D$ about each of its points. Let $x \in \prod_n U_n$, with $U_n$ open and $U_n = X_n$ for $n$ outside a finite set $F$. For $n \in F$ choose $0 < \varepsilon_n < 1$ with $B_{d_n}(x_n, \varepsilon_n) \subseteq U_n$, and let $r$ be the least of the numbers $2^{-n} \varepsilon_n$ with $n \in F$. If $D(x, y) < r$, then for $n \in F$ we have $2^{-n} \min(d_n(x_n, y_n), 1) < 2^{-n} \varepsilon_n$. As $\varepsilon_n < 1$, this gives $d_n(x_n, y_n) < \varepsilon_n$, so $y_n \in U_n$. So $B_D(x, r) \subseteq \prod_n U_n$.
:::

::: lean thm:metz-countable-product
:::

@fig:metz-weights shows the weights. Points that agree in many first coordinates are close for $D$, whatever their later coordinates are. This is the product topology seen through a metric: a basic open set restricts finitely many coordinates.

::: figure fig:metz-weights {fig=g1-metz-weights width=0.85}
The terms of $D(x, y)$ for two points of a product. The bar for coordinate $n$ has height $2^{-n} \min(d_n(x_n, y_n), 1)$, below the dashed bound $2^{-n}$. Coordinates past $N$ add at most $2^{1 - N}$ to the sum.
:::

::: example ex:metz-products (Metrizable products)
The spaces $\mathbb{R}^{\mathbb{N}}$, $[0, 1]^{\mathbb{N}}$, $\{ 0, 1 \}^{\mathbb{N}}$ and $\mathbb{N}^{\mathbb{N}}$ are metrizable. On $\{ 0, 1 \}^{\mathbb{N}}$ the metric is $D(x, y) = \sum_n 2^{-n} |x_n - y_n|$. Points that differ first at coordinate $k$ have $2^{-k} \le D(x, y) \le 2^{1-k}$.
:::

## Uncountable products

Each property in @prop:metz-necessary is a test, and an uncountable product fails the first countability test.

::: proposition prop:metz-uncountable-product (Uncountable products)
Let $X = \prod_{i \in I} X_i$ with $I$ uncountable, and let each $X_i$ be a Hausdorff space with at least two points. Then $X$ is not first countable at any point, and so $X$ is not metrizable.
:::

::: proof
Fix $x \in X$. For each $i$ choose $y_i \in X_i$ with $y_i \ne x_i$, and an open $U_i \ni x_i$ with $y_i \notin U_i$; the Hausdorff property gives it. Let $W_1, W_2, \dots$ be neighbourhoods of $x$. Each $W_k$ contains a basic open set about $x$ that restricts the coordinates in a finite set $F_k$. The union of the sets $F_k$ is countable, so there is a $j \in I$ outside all of them. The set $V = \{ z : z_j \in U_j \}$ is a neighbourhood of $x$. Let $z$ agree with $x$ at each coordinate except $j$, with $z_j = y_j$. Then $z$ lies in the basic set inside each $W_k$, and $z \notin V$. So no $W_k$ lies in $V$, and the sets $W_k$ are not a neighbourhood basis at $x$.
:::

So $\{ 0, 1 \}^{\mathbb{R}}$ and $[0, 1]^{\mathbb{R}}$ are compact Hausdorff spaces that are not metrizable. Together with @thm:metz-countable-product, the proposition answers the question for products: a product of nonempty metrizable spaces is metrizable exactly when all but countably many factors have one point.

::: check chk:metz-products
1. In $\{ 0, 1 \}^{\mathbb{N}}$, let $x = (0, 0, 0, \dots)$ and $y = (0, 1, 0, 0, \dots)$. Find $D(x, y)$.
2. Why does the proof of @thm:metz-countable-product replace $d_n$ by $\min(d_n, 1)$?
3. Is the product of $\aleph_1$ copies of a one-point space metrizable?
:::
