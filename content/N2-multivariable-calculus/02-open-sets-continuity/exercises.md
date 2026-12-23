---
title: Exercises
---

::: exercise exr:top-open-closed-practice {level=1}
For each set, decide whether it is open, closed, both or neither, and whether it is compact. Give a reason in each case.

1. $\{(x, y) : x > 0, \ y \ge 0\}$ in $\mathbb{R}^2$.
2. The circle $\{(x, y) : x^2 + y^2 = 1\}$.
3. The set $\mathbb{Z}^2$ of the points with integer coordinates.
4. The strip $\{(x, y) : 0 < x < 1\}$.
5. The set $\{(x, y, z) : x + y + z \le 1, \ x, y, z \ge 0\}$.
:::

::: exercise exr:top-interior-practice {level=1}
Find the interior, the closure and the boundary of each set in $\mathbb{R}^2$.

1. The punctured disc $\{(x, y) : 0 < x^2 + y^2 < 1\}$.
2. The set $\{(x, y) : y > 0\} \cup \{(0, 0)\}$.
3. The set $\{(1/k, 0) : k = 1, 2, 3, \dots\}$.
:::

::: exercise exr:top-sequence-practice {level=1}
Find the limit of each sequence in $\mathbb{R}^2$ or $\mathbb{R}^3$, or show that it has none.

1. $\mathbf{x}_k = \big( 1/k, \ (1 + 1/k)^k \big)$.
2. $\mathbf{x}_k = \big( (\sin k)/k, \ 2^{-k}, \ k/(k + 1) \big)$.
3. $\mathbf{x}_k = \big( \cos(\pi k), \ 1/k \big)$. Find two subsequences with different limits.
:::

::: exercise exr:top-continuity-practice {level=1}
1. Where is $f(x, y) = \dfrac{x^2 + y}{x^2 + y^2 - 1}$ continuous?
2. Find $\lim_{(x, y) \to (1, 2)} \dfrac{xy - 2}{x + y}$.
3. Show that $\lim_{(x, y) \to (0, 0)} \dfrac{x^3}{x^2 + y^2} = 0$. Use polar coordinates.
:::

::: exercise exr:top-connected-practice {level=1}
Decide which of these sets of $\mathbb{R}^2$ are convex and which are path-connected.

1. The closed square $[0, 1]^2$.
2. The union of the two axes $\{(x, y) : xy = 0\}$.
3. The hyperbola $\{(x, y) : xy = 1\}$.
4. The plane with the closed unit disc removed.
:::

::: exercise exr:top-closure-ball {level=2}
Let $\mathbf{a} \in \mathbb{R}^n$ and $r > 0$. Prove that the closure of the open ball $B(\mathbf{a}, r)$ is the closed ball $\overline{B}(\mathbf{a}, r)$, and that its boundary is the sphere $\{\mathbf{x} : \lVert \mathbf{x} - \mathbf{a} \rVert = r\}$. Use the points $\mathbf{a} + t(\mathbf{x} - \mathbf{a})$ with $t < 1$ close to 1.
:::

::: exercise exr:top-unions-fail {level=2}
1. Give closed sets $F_1, F_2, \dots$ of $\mathbb{R}$ whose union is not closed.
2. Give open sets $U_1, U_2, \dots$ of $\mathbb{R}^2$ whose intersection is not open.
3. Is the union of the closed balls $\overline{B}(\mathbf{0}, 1 - 1/k)$, for $k \ge 1$, open, closed or neither?
:::

::: exercise exr:top-limits-two-var {level=2}
Find each limit at $(0, 0)$ or show that it does not exist.

1. $\dfrac{xy}{x^2 + y^2}$.
2. $\dfrac{x^2 y^2}{x^2 + y^2}$.
3. $\dfrac{x^2 y}{x^4 + y^2}$.
4. $\dfrac{\sin(x^2 + y^2)}{x^2 + y^2}$.
:::

::: exercise exr:top-extension {level=2}
Let $f(x, y) = \dfrac{x^3 - y^3}{x^2 + y^2}$ for $(x, y) \ne (0, 0)$. Show that $f$ has a limit at the origin, and that $f$ with $f(0, 0)$ equal to this limit is continuous on $\mathbb{R}^2$. Then show that the function of @ex:top-limit-along-lines has no such continuous extension.
:::

::: exercise exr:top-graph-closed {level=2}
Let $g \colon \mathbb{R} \to \mathbb{R}$ be continuous.

1. Prove that the graph $\{(x, g(x)) : x \in \mathbb{R}\}$ is closed in $\mathbb{R}^2$. Use @prop:top-preimages with the function $(x, y) \mapsto y - g(x)$.
2. Prove that the region $\{(x, y) : y > g(x)\}$ above the graph is open.
3. Give a function $g$ that is not continuous and whose graph is closed.
:::

::: exercise exr:top-uniform-practice {level=2}
1. Prove that $\mathbf{x} \mapsto \lVert \mathbf{x} \rVert$ is uniformly continuous on $\mathbb{R}^n$.
2. Prove that $f(x, y) = 1/(x^2 + y^2)$ is not uniformly continuous on the punctured disc $\{0 < x^2 + y^2 < 1\}$.
3. Is $f$ of part 2 uniformly continuous on the annulus $\{1/4 \le x^2 + y^2 \le 1\}$?
:::

::: exercise exr:top-compact-lean {level=2 lean=true}
In Mathlib, the closed ball $\overline{B}(\mathbf{a}, r)$ is `Metric.closedBall a r`, and a set `K` is compact when `IsCompact K` holds. Prove in Lean that each closed ball of `EuclideanSpace ℝ (Fin 2)` is compact. Then prove that each closed and bounded set of this space is compact, as in @thm:heine-borel.
:::

::: lean exr:top-compact-lean
:::

::: exercise exr:top-image-compact {level=3}
Let $K \subseteq \mathbb{R}^n$ be compact and let $\mathbf{f} \colon K \to \mathbb{R}^m$ be continuous.

1. Prove that the image $\mathbf{f}(K)$ is compact.
2. Deduce @thm:extreme-value-rn from part 1 and the fact that a compact set of $\mathbb{R}$ that is not empty contains its supremum.
3. Show by an example that the image of a closed set under a continuous map need not be closed.
:::

::: exercise exr:top-distance-closed-set {level=3}
Let $F \subseteq \mathbb{R}^n$ be closed and not empty, and put $d_F(\mathbf{x}) = \inf \{ \lVert \mathbf{x} - \mathbf{y} \rVert : \mathbf{y} \in F \}$.

1. Prove that $|d_F(\mathbf{x}) - d_F(\mathbf{z})| \le \lVert \mathbf{x} - \mathbf{z} \rVert$, so $d_F$ is uniformly continuous.
2. Prove that the infimum is attained: there is a $\mathbf{y} \in F$ with $\lVert \mathbf{x} - \mathbf{y} \rVert = d_F(\mathbf{x})$.
3. Prove that $d_F(\mathbf{x}) = 0$ if and only if $\mathbf{x} \in F$.
4. Let $K$ be compact, $F$ closed, and $K \cap F$ empty. Prove that there is a $\delta > 0$ with $\lVert \mathbf{x} - \mathbf{y} \rVert \ge \delta$ for all $\mathbf{x} \in K$ and $\mathbf{y} \in F$. Show that this fails for two disjoint closed sets.
:::

::: exercise exr:top-open-connected {level=3}
Let $U \subseteq \mathbb{R}^n$ be open and not empty, and suppose that $U$ is not the union of two disjoint nonempty open sets. Prove that $U$ is path-connected. Fix $\mathbf{a} \in U$ and let $V$ be the set of the points of $U$ that are joined to $\mathbf{a}$ by a path in $U$. Show that $V$ and $U \setminus V$ are both open.
:::

::: exercise exr:top-sine-curve {level=3}
Let $G = \{(x, \sin(1/x)) : 0 < x \le 1\}$ and let $A = G \cup \{(0, y) : -1 \le y \le 1\}$.

1. Prove that $G$ is path-connected, and that $A$ is the closure of $G$, so $A$ is compact.
2. Prove that no path in $A$ joins $(0, 0)$ to $(1, \sin 1)$.
:::

::: exercise exr:top-lebesgue-number {level=4 source=lebesgue1904}
Let $K \subseteq \mathbb{R}^n$ be compact, and let $\mathcal{U}$ be a family of open sets whose union contains $K$.

1. Prove that there is a number $\lambda > 0$ such that for each $\mathbf{x} \in K$ the ball $B(\mathbf{x}, \lambda)$ lies in one set of $\mathcal{U}$. Such a $\lambda$ is a Lebesgue number of the cover.
2. Deduce that finitely many sets of $\mathcal{U}$ cover $K$.
:::
