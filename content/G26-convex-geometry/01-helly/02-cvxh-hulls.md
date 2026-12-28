---
title: Hulls and dimension
---

A set $C \subseteq \mathbb{R}^n$ is a [[convex-set|convex set]] if $(1 - t)a + tb \in C$ for all $a, b \in C$ and all $t \in [0, 1]$. So $C$ contains the segment between each two of its points. The empty set is convex, and so is each intersection of convex sets. A convex combination of points $x_1, \dots, x_m$ is a sum $\lambda_1 x_1 + \dots + \lambda_m x_m$ with all $\lambda_i \ge 0$ and $\lambda_1 + \dots + \lambda_m = 1$. The point $(1, 1)$ is a convex combination of $(0, 0)$, $(3, 0)$ and $(0, 3)$, with all three coefficients equal to $1/3$.

The convex hull $\operatorname{conv} A$ of a set $A \subseteq \mathbb{R}^n$ is the intersection of all convex sets that contain $A$. It is the least convex set that contains $A$. The empty set is convex, so $\operatorname{conv} \varnothing = \varnothing$.

::: proposition prop:cvxh-combinations (The hull is the set of combinations) {lean="none: Mathlib has it as convexHull_eq"}
For each $A \subseteq \mathbb{R}^n$ the hull $\operatorname{conv} A$ is the set of all convex combinations of finitely many points of $A$.
:::

::: proof
Let $K$ be the set of these combinations. Each point $a \in A$ is the combination $1 \cdot a$, so $A \subseteq K$. The set $K$ is convex. Indeed, let $x = \sum_i \lambda_i x_i$ and $y = \sum_j \mu_j y_j$ be two combinations, and let $t \in [0, 1]$. Then $(1 - t)x + ty$ is a combination of the points $x_i$ and $y_j$ with the coefficients $(1 - t)\lambda_i$ and $t\mu_j$. These are nonnegative, and their sum is $(1 - t) + t = 1$. So $\operatorname{conv} A \subseteq K$.

Now let $C$ be a convex set with $A \subseteq C$. We show by induction on $m$ that $C$ contains each convex combination $x = \lambda_1 x_1 + \dots + \lambda_m x_m$ of points of $A$. For $m = 1$ we have $x = x_1$. Let $m \ge 2$. If $\lambda_m = 1$, then $x = x_m$. If not, put $s = 1 - \lambda_m > 0$ and
$$y = \frac{\lambda_1}{s} x_1 + \dots + \frac{\lambda_{m-1}}{s} x_{m-1}.$$
The coefficients of $y$ are nonnegative with sum $1$, so $y \in C$ by induction. Then $x = s y + \lambda_m x_m$ lies on the segment from $y$ to $x_m$, so $x \in C$. Thus $K \subseteq C$ for each such $C$, and $K \subseteq \operatorname{conv} A$.
:::

## The affine hull and the dimension

An affine combination of $x_1, \dots, x_m$ is a sum $\sum_i \lambda_i x_i$ with $\sum_i \lambda_i = 1$, and now the $\lambda_i$ may be negative. The affine combinations of two different points fill the line through them.

::: definition def:cvxh-affine-hull (Affine hull) {lean="none: Mathlib has it as affineSpan"}
The affine hull $\operatorname{aff} A$ of a set $A \subseteq \mathbb{R}^n$ is the set of all affine combinations of finitely many points of $A$. So $\operatorname{aff} \varnothing = \varnothing$.
:::

Fix a point $x_0 \in A$, and let $W = \operatorname{span}(A - x_0)$ be the span of the vectors $a - x_0$ with $a \in A$. Then
$$\operatorname{aff} A = x_0 + W.$$
Indeed, $\sum_i \lambda_i x_i = x_0 + \sum_i \lambda_i (x_i - x_0)$ when $\sum_i \lambda_i = 1$. Conversely, $x_0 + \sum_i \mu_i (x_i - x_0)$ is the affine combination with the coefficient $1 - \sum_i \mu_i$ at $x_0$ and $\mu_i$ at $x_i$. The space $W$ is the set of differences $y - z$ with $y, z \in \operatorname{aff} A$, so it does not depend on $x_0$. An affine combination of points of $\operatorname{aff} A$ lies again in $\operatorname{aff} A$, by the same formula.

The set $x_0 + W$ is closed. By @thm:complement we have $W = (W^\perp)^\perp$. If $w_k \in W$ and $w_k \to w$, then $\langle w, v \rangle = \lim_k \langle w_k, v \rangle = 0$ for all $v \in W^\perp$, so $w \in W$. Thus $W$ is closed by @prop:top-closed-sequences, and so is its translate.

The dimension $\dim A$ of a nonempty set $A$ is $\dim W$. We put $\dim \varnothing = -1$. In this chapter we use it mostly for a convex set $C$, and then $\dim C$ is the dimension of the affine hull of $C$. A segment in $\mathbb{R}^3$ has the dimension $1$, and a triangle has the dimension $2$.

Points $x_0, \dots, x_k$ are affinely independent if the only numbers $\mu_0, \dots, \mu_k$ with
$$\sum_{i=0}^{k} \mu_i x_i = 0 \quad \text{and} \quad \sum_{i=0}^{k} \mu_i = 0$$
are $\mu_0 = \dots = \mu_k = 0$. A family $(\mu_i)$ with these two sums equal to $0$ is an affine relation of the points. Since $\sum_i \mu_i (x_i, 1) = (\sum_i \mu_i x_i, \sum_i \mu_i)$, the points are affinely independent exactly when the vectors $(x_i, 1) \in \mathbb{R}^{n+1}$ are linearly independent. They are also affinely independent exactly when $x_1 - x_0, \dots, x_k - x_0$ are linearly independent: a relation $\sum_{i \ge 1} \mu_i (x_i - x_0) = 0$ is the affine relation with $\mu_0 = -\sum_{i \ge 1} \mu_i$. For example, $(0, 0)$, $(1, 0)$ and $(0, 1)$ are affinely independent, but $(0, 0)$, $(1, 1)$ and $(2, 2)$ are not.

::: lemma lem:cvxh-affine-relation (Too many points have an affine relation) {lean="none: a short step of linear algebra"}
Let $x_1, \dots, x_m$ lie in an affine subspace $x_0 + W$ of $\mathbb{R}^n$ with $\dim W = d$, and let $m \ge d + 2$. Then the points have an affine relation $(\mu_i)$ in which not all $\mu_i$ are $0$. In particular, each $m \ge n + 2$ points of $\mathbb{R}^n$ have such a relation.
:::

::: proof
The $m - 1 \ge d + 1$ vectors $x_2 - x_1, \dots, x_m - x_1$ lie in $W$. By @thm:exchange a space of dimension $d$ has no $d + 1$ linearly independent vectors. So the vectors are linearly dependent, and the points are not affinely independent, by the remark above.
:::

Now let $A$ be nonempty with $\dim A = k$, and fix $x_0 \in A$. Choose points $x_1, \dots, x_j \in A$ such that $x_1 - x_0, \dots, x_j - x_0$ are linearly independent and $j$ is as large as possible. By @thm:exchange we have $j \le k$. Each $a - x_0$ with $a \in A$ lies in the span of these vectors, or else @prop:add-vector would give a longer list. So the vectors span $W$, they are a basis, and $j = k$. Thus $A$ contains $k + 1$ affinely independent points, and $\operatorname{aff}\{x_0, \dots, x_k\} = x_0 + W = \operatorname{aff} A$.

The hull of $k + 1$ affinely independent points is a **simplex** of dimension $k$, and the points are its vertices. A simplex of dimension $1$ is a segment, of dimension $2$ a triangle, and of dimension $3$ a tetrahedron. The standard simplex in $\mathbb{R}^{k+1}$ is the hull of the unit vectors $e_1, \dots, e_{k+1}$.

## The relative interior

A segment in the plane has no interior points, but it is open inside its own line. The relative interior uses this idea.

::: definition def:cvxh-relative-interior (Relative interior) {lean="none: Mathlib has it as intrinsicInterior"}
Let $A \subseteq \mathbb{R}^n$. The relative interior $\operatorname{relint} A$ is the set of the points $x \in A$ for which some $\varepsilon > 0$ gives $B(x, \varepsilon) \cap \operatorname{aff} A \subseteq A$.
:::

If $\operatorname{aff} A = \mathbb{R}^n$, then $\operatorname{relint} A = \operatorname{int} A$. A point is its own relative interior, since $\operatorname{aff}\{x\} = \{x\}$. The relative interior of the segment from $(0, 0)$ to $(2, 0)$ is the segment without its two ends.

::: proposition prop:cvxh-relative-interior (The relative interior is not empty) {lean="none: Mathlib has it as Set.Nonempty.intrinsicInterior"}
Let $C \subseteq \mathbb{R}^n$ be a nonempty convex set with $\dim C = k$, and let $x_0, \dots, x_k \in C$ be affinely independent. Then the barycentre $b = \frac{1}{k+1}(x_0 + \dots + x_k)$ lies in $\operatorname{relint} C$. In particular, $\operatorname{relint} C \ne \varnothing$.
:::

::: proof
For $k = 0$ we have $C = \{x_0\} = \operatorname{relint} C$. Let $k \ge 1$, and put $T(t) = \sum_{i=1}^{k} t_i (x_i - x_0)$ for $t \in \mathbb{R}^k$. The map $T$ is linear and injective, since the vectors $x_i - x_0$ are linearly independent. It maps $\mathbb{R}^k$ onto the space $W$ with $\operatorname{aff} C = x_0 + W$, because $\dim W = k$. The function $t \mapsto \lVert T(t) \rVert$ is continuous and positive on the unit sphere of $\mathbb{R}^k$, which is compact. By @thm:extreme-value-rn it has a least value $c > 0$ there, and so $\lVert T(t) \rVert \ge c \lVert t \rVert$ for all $t$.

Put $\varepsilon = c/(k(k+1))$, and let $y \in \operatorname{aff} C$ with $\lVert y - b \rVert < \varepsilon$. Write $y = x_0 + T(t)$, and let $\beta = (\frac{1}{k+1}, \dots, \frac{1}{k+1})$, so that $b = x_0 + T(\beta)$. Then $\lVert t - \beta \rVert \le \lVert y - b \rVert/c < 1/(k(k+1))$. Hence each $t_i > \frac{1}{k+1} - \frac{1}{k(k+1)} \ge 0$, and
$$1 - \sum_{i=1}^{k} t_i = \frac{1}{k+1} - \sum_{i=1}^{k} (t_i - \beta_i) > \frac{1}{k+1} - \frac{k}{k(k+1)} = 0.$$
So $y = (1 - \sum_i t_i) x_0 + \sum_i t_i x_i$ is a convex combination of points of $C$, and $y \in C$ by @prop:cvxh-combinations.
:::

The next lemma is the tool for all later work with relative interiors. Here $\overline{C}$ is the closure of $C$.

::: lemma lem:cvxh-segment (The segment lemma) {lean="none: Mathlib has the form for the interior as Convex.openSegment_interior_closure_subset_interior"}
Let $C$ be convex, $x \in \operatorname{relint} C$ and $y \in \overline{C}$. Then $(1 - t)x + ty \in \operatorname{relint} C$ for all $t \in [0, 1)$. So the segment from $x$ to $y$, without the point $y$, lies in $\operatorname{relint} C$.
:::

::: proof
Choose $\varepsilon > 0$ with $B(x, \varepsilon) \cap \operatorname{aff} C \subseteq C$, fix $t \in [0, 1)$, and let $w = (1 - t)x + ty$. Put $\delta = (1 - t)\varepsilon/2$. Since $y \in \overline{C}$, there is a point $y' \in C$ with $t\lVert y - y' \rVert < \delta$. Let $z \in \operatorname{aff} C$ with $\lVert z - w \rVert < \delta$, and put
$$u = \frac{z - t y'}{1 - t}.$$
Then $u$ is an affine combination of $z$ and $y'$, so $u \in \operatorname{aff} C$. Also $(1 - t)(u - x) = z - w + t(y - y')$, so
$$\lVert u - x \rVert < \frac{\delta + \delta}{1 - t} = \varepsilon.$$
Hence $u \in C$, and $z = (1 - t)u + ty'$ lies in $C$. This holds for $z = w$ too, so $w \in C$ and $B(w, \delta) \cap \operatorname{aff} C \subseteq C$.
:::

::: proposition prop:cvxh-closure (Closure and relative interior) {lean="none: Mathlib has parts of it, such as Convex.closure"}
Let $C \subseteq \mathbb{R}^n$ be convex. Then:

1. $\overline{C}$ is convex;
2. $\operatorname{aff} \overline{C} = \operatorname{aff} C$, so $\dim \overline{C} = \dim C$;
3. $\operatorname{relint} \overline{C} = \operatorname{relint} C$;
4. $\overline{\operatorname{relint} C} = \overline{C}$.
:::

::: proof

1. Let $a, b \in \overline{C}$, $t \in [0, 1]$ and $\varepsilon > 0$. Choose $a', b' \in C$ with $\lVert a - a' \rVert < \varepsilon$ and $\lVert b - b' \rVert < \varepsilon$. The point $(1 - t)a' + tb'$ lies in $C$, and its distance from $(1 - t)a + tb$ is less than $\varepsilon$. So $(1 - t)a + tb \in \overline{C}$.
2. The set $\operatorname{aff} C$ is closed and contains $C$, so it contains $\overline{C}$ by @prop:top-interior-closure. Hence $\operatorname{aff} C \subseteq \operatorname{aff} \overline{C} \subseteq \operatorname{aff} C$.
3. If $B(x, \varepsilon) \cap \operatorname{aff} C \subseteq C$, then the same ball works for $\overline{C}$, by part 2. So $\operatorname{relint} C \subseteq \operatorname{relint} \overline{C}$. Conversely, let $z \in \operatorname{relint} \overline{C}$ with $B(z, \varepsilon) \cap \operatorname{aff} C \subseteq \overline{C}$. Then $C \ne \varnothing$, and @prop:cvxh-relative-interior gives a point $x \in \operatorname{relint} C$. If $z = x$, we are done. If not, put $\eta = \varepsilon/(2\lVert z - x \rVert)$ and $y = z + \eta(z - x)$. Then $y \in \operatorname{aff} C$ and $\lVert y - z \rVert = \varepsilon/2$, so $y \in \overline{C}$. Now $z = (1 - s)x + sy$ with $s = 1/(1 + \eta) < 1$, and @lem:cvxh-segment gives $z \in \operatorname{relint} C$.
4. Since $\operatorname{relint} C \subseteq C$, we have $\overline{\operatorname{relint} C} \subseteq \overline{C}$. Conversely, let $y \in \overline{C}$. Then $C \ne \varnothing$; take $x \in \operatorname{relint} C$. The points $(1 - t)x + ty$ with $t < 1$ lie in $\operatorname{relint} C$ by @lem:cvxh-segment, and they tend to $y$ as $t \to 1$. So $y \in \overline{\operatorname{relint} C}$.
:::

Convexity is needed in part 3. The set $\mathbb{Q}$ of rational numbers has an empty relative interior in $\mathbb{R}$, but its closure is $\mathbb{R}$.

::: check chk:cvxh-hulls

1. Write $(2, 1)$ as a convex combination of $(4, 0)$, $(0, 4)$ and $(0, 0)$.
2. Are the points $(0, 0)$, $(1, 1)$ and $(2, 2)$ affinely independent? Find an affine relation, and the dimension of their hull.
3. Let $\Delta = \operatorname{conv}\{e_1, e_2, e_3\} \subseteq \mathbb{R}^3$. Find $\operatorname{int} \Delta$ and $\operatorname{relint} \Delta$.
:::
