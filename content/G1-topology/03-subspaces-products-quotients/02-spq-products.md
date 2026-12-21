---
title: Products
---

The plane is the product $\mathbb{R} \times \mathbb{R}$, and its open sets are unions of open rectangles. In general, for spaces $X$ and $Y$ the sets $U \times V$ with $U$ open in $X$ and $V$ open in $Y$ form a basis on $X \times Y$ by @thm:tsp-basis-criterion, since they cover $X \times Y$ and
$$ (U \times V) \cap (U' \times V') = (U \cap U') \times (V \cap V') . $$
The topology they generate is the product topology of $X \times Y$. For a family of factors we define it by the projections.

::: definition def:spq-product (Product topology)
Let $(X_i)_{i \in I}$ be a family of topological spaces, let $\prod_{i \in I} X_i$ be the set of families $x = (x_i)_{i \in I}$ with $x_i \in X_i$, and let $p_j(x) = x_j$ be the projections. The **product topology** is the initial topology of the projections $p_j$. Its subbasis is the family of the sets $p_j^{-1}(U_j)$ with $U_j$ open in $X_j$.
:::

::: lean def:spq-product
:::

A finite intersection of subbasic sets is a set $\prod_i U_i$ in which each $U_i$ is open and $U_i = X_i$ for all but finitely many $i$. These sets form a basis. So a basic open set restricts finitely many coordinates and leaves the others free, as in @fig:spq-product-basis (b). For two factors the basis is the family of the sets $U \times V$, so the definition agrees with the one above.

::: figure fig:spq-product-basis {fig=g1-spq-product-basis width=0.95}
(a) In the plane an open rectangle $U \times V$ about $p$ lies in a disc about $p$ and holds a smaller disc, so rectangles and discs give the same open sets. (b) A point $x$ of $\mathbb{R}^\omega$, drawn as one dot on each copy of $\mathbb{R}$. A basic open set about $x$ restricts the coordinates $1$, $2$ and $4$ to intervals and leaves the others free.
:::

For metric spaces the product topology is the topology of the product metric. The ball of $d_\infty$ in $X \times Y$ (@def:ms-product-metric) is the product of two balls, $B(x, r) \times B(y, r)$. So each open set of $d_\infty$ is a union of basic sets $U \times V$. Conversely, each $U \times V$ is open for $d_\infty$. Thus $\mathbb{R}^n$ with its usual topology is the product of $n$ copies of $\mathbb{R}$.

The projections are continuous by the definition, and the initial topology has the universal property of @thm:tmap-initial-universal.

::: theorem thm:spq-product-universal (Maps into a product)
A map $f \colon Z \to \prod_i X_i$ is continuous exactly when each coordinate $f_i = p_i \circ f$ is continuous.
:::

::: lean thm:spq-product-universal
:::

So a map into $\mathbb{R}^n$ is continuous when its $n$ coordinates are. If $f \colon Z \to X$ and $g \colon Z \to Y$ are continuous, so is $z \mapsto (f(z), g(z))$. If $f \colon X \to X'$ and $g \colon Y \to Y'$ are continuous, so is $f \times g \colon (x, y) \mapsto (f(x), g(y))$, whose coordinates are $f \circ p_1$ and $g \circ p_2$. The diagonal map $X \to X \times X$, $x \mapsto (x, x)$, is an embedding: its inverse on the image is the restriction of $p_1$.

Closures and projections also behave well.

::: proposition prop:spq-product-closure (Closures in a product)
For subsets $A_i \subseteq X_i$, the closure of $\prod_i A_i$ in the product is $\prod_i \overline{A_i}$. In particular a product of closed sets is closed.
:::

::: lean prop:spq-product-closure
:::

@exr:spq-product-closure proves this. The projections send open sets to open sets.

::: proposition prop:spq-projection-open (Projections are open)
Each projection $p_j \colon \prod_i X_i \to X_j$ is an open map.
:::

::: proof
Images keep unions, so it is enough to take a basic open set $W = \prod_i U_i$. If some $U_i$ is empty then $W$ is empty. Otherwise $p_j(W) = U_j$, which is open.
:::

::: lean prop:spq-projection-open
:::

The projections need not be closed maps: the projection of the closed set $\{ xy = 1 \}$ of the plane is $\mathbb{R} \setminus \{ 0 \}$ (@ex:tmap-projection). A second topology on a product is also natural.

::: definition def:spq-box (Box topology)
The **box topology** on $\prod_i X_i$ is the topology with the basis of all sets $\prod_i U_i$ with each $U_i$ open in $X_i$.
:::

::: lean def:spq-box
:::

The box topology is finer than the product topology, and the two agree when $I$ is finite. For infinite products the box topology has too many open sets, and the universal property fails. Let $\mathbb{R}^\omega$ be the product of countably many copies of $\mathbb{R}$, the set of real sequences.

::: proposition prop:spq-box-fails (The diagonal map and the box topology)
The map $d \colon \mathbb{R} \to \mathbb{R}^\omega$, $d(t) = (t, t, t, \dots)$, is continuous for the product topology and not for the box topology.
:::

::: proof
Each coordinate of $d$ is the identity, so $d$ is continuous for the product topology by @thm:spq-product-universal. The box $B = \prod_{n \ge 1} (-1/n, 1/n)$ is open in the box topology and holds $d(0)$. For $t \ne 0$, take $n > 1/|t|$; then $t \notin (-1/n, 1/n)$, so $d(t) \notin B$, as in @fig:spq-box. Thus $d^{-1}(B) = \{ 0 \}$, which is not open in $\mathbb{R}$.
:::

::: figure fig:spq-box {fig=g1-spq-box width=0.95}
The box $\prod_n (-1/n, 1/n)$ of $\mathbb{R}^\omega$, one interval for each coordinate $n$. The point $d(0.3) = (0.3, 0.3, \dots)$ lies in the first three intervals and leaves the box at $n = 4$. Each $d(t)$ with $t \ne 0$ leaves it at some $n$.
:::

The coordinates of $d$ are continuous, so the box topology does not have the universal property. This is why the product topology is the right one, even though the box topology looks simpler. Chapter 9 adds a second reason: products of compact spaces are compact in the product topology.

::: check chk:spq-products
1. Describe the basic open sets of the product $S \times S$, where $S$ is the Sierpiński space with the open sets $\varnothing$, $\{ 1 \}$ and $\{ 0, 1 \}$.
2. Show that the addition $\mathbb{R} \times \mathbb{R} \to \mathbb{R}$ is continuous for the product topology.
3. Is $\{ (x_n) \in \mathbb{R}^\omega : |x_n| < 1 \text{ for all } n \}$ open in the product topology? In the box topology?
:::
