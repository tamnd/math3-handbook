---
title: Separation and supporting hyperplanes
---

In the opening of the chapter the line $3x + 2y = 7$ had all diets on one side and all cheaper points on the other. A line, or in $\mathbb{R}^n$ a hyperplane, with two sets on its two sides is the main tool of this volume. The projection of @sec:cvxs-projection produces it.

::: definition def:cvxs-separating-hyperplane (Separating hyperplane)
Let $A, B \subseteq \mathbb{R}^n$. The hyperplane $H = \{ x : \langle a, x \rangle = \beta \}$, with $a \ne 0$, is a **separating hyperplane** of $A$ and $B$ when
$$ \langle a, x \rangle \le \beta \ \text{ for all } x \in A \qquad \text{and} \qquad \langle a, x \rangle \ge \beta \ \text{ for all } x \in B . $$
It separates them strictly when there is $\varepsilon > 0$ with $\langle a, x \rangle \le \beta - \varepsilon$ on $A$ and $\langle a, x \rangle \ge \beta + \varepsilon$ on $B$.
:::

By @prop:dual-hyperplane each hyperplane of $\mathbb{R}^n$ through 0 is the kernel of a nonzero [[linear-functional|linear functional]] $f$. So by a translation each hyperplane is a level set $\{ f = \beta \}$, and on $\mathbb{R}^n$ each linear functional has the form $f(x) = \langle a, x \rangle$. So a separating hyperplane is a nonzero linear functional that is at most $\beta$ on one set and at least $\beta$ on the other.

## Separating a point from a closed convex set

::: theorem thm:cvxs-separation (Separation of a point from a closed convex set)
Let $C \subseteq \mathbb{R}^n$ be nonempty, closed and convex, and let $y \notin C$. Put $x = P_C(y)$ and $a = y - x$. Then $a \ne 0$ and
$$ \langle a, z \rangle \le \langle a, x \rangle < \langle a, y \rangle \qquad \text{for all } z \in C . $$ {#eq:cvxs-separation}
So the hyperplane $\langle a, z \rangle = \langle a, \frac12 (x + y) \rangle$ through the midpoint of $x$ and $y$ separates $C$ and $\{ y \}$ strictly.
:::

::: proof
Since $y \notin C$ and $x \in C$, $a \ne 0$. The criterion @eq:cvxs-obtuse says $\langle a, z - x \rangle \le 0$ for $z \in C$, which is the first inequality. The second is $\langle a, y - x \rangle = \lVert a \rVert^2 > 0$. The value of $\langle a, \cdot \rangle$ at the midpoint is $\langle a, x \rangle + \frac12 \lVert a \rVert^2$, so $\varepsilon = \frac12 \lVert a \rVert^2$ works in @def:cvxs-separating-hyperplane.
:::

@fig:cvxs-separation shows the theorem for a point outside the unit disc.

::: figure fig:cvxs-separation {fig=c4-cvxs-separation width=0.7}
The point $y = (2.4, 1.8)$ lies outside the unit disc $C$, and its projection is $P_C(y) = (0.8, 0.6)$. The line $\langle a, x \rangle = 4$ with $a = y - P_C(y) = (1.6, 1.2)$ passes through the midpoint of the gap. On $C$, $\langle a, x \rangle \le 2$, and $\langle a, y \rangle = 6$, so the line separates $y$ from $C$ strictly.
:::

The theorem has a first consequence for the description of closed convex sets. A closed convex set is defined by its points, but it is also cut out by the half-spaces that contain it.

::: proposition prop:cvxs-intersection-halfspaces (A closed convex set is an intersection of half-spaces)
A nonempty closed convex set $C \subseteq \mathbb{R}^n$ is the intersection of all closed half-spaces that contain it.
:::

::: proof
Each such half-space contains $C$, so $C$ lies in the intersection. If $y \notin C$, the half-space $\{ z : \langle a, z \rangle \le \langle a, x \rangle \}$ of @thm:cvxs-separation contains $C$ and not $y$, so $y$ is not in the intersection.
:::

For $C = \mathbb{R}^n$ the family of half-spaces is empty, and its intersection is $\mathbb{R}^n$ by the usual rule. For a closed convex cone the half-spaces can be taken through 0, and this gives the dual of the dual. We first describe the projection onto a cone.

::: lemma lem:cvxs-cone-projection (Projection onto a closed convex cone)
Let $K$ be a closed convex cone, $b \in \mathbb{R}^n$ and $x \in K$. Then $x = P_K(b)$ if and only if
$$ \langle b - x, x \rangle = 0 \qquad \text{and} \qquad \langle b - x, z \rangle \le 0 \ \text{ for all } z \in K . $$ {#eq:cvxs-cone-projection}
:::

::: proof
If @eq:cvxs-cone-projection holds, then $\langle b - x, z - x \rangle = \langle b - x, z \rangle \le 0$ for $z \in K$, so $x = P_K(b)$ by @thm:cvxs-projection. Conversely let $x = P_K(b)$. The points $z = 0$ and $z = 2x$ are in $K$, and @eq:cvxs-obtuse gives $\langle b - x, -x \rangle \le 0$ and $\langle b - x, x \rangle \le 0$. So $\langle b - x, x \rangle = 0$, and then @eq:cvxs-obtuse reads $\langle b - x, z \rangle \le 0$.
:::

::: proposition prop:cvxs-bidual-cone (The dual of the dual cone)
If $K \subseteq \mathbb{R}^n$ is a closed convex cone, then $K^{**} = K$.
:::

::: proof
If $x \in K$ and $y \in K^*$, then $\langle x, y \rangle \ge 0$, so $x \in K^{**}$. Conversely let $b \notin K$, let $x = P_K(b)$ and put $y = x - b \ne 0$. By @lem:cvxs-cone-projection, $\langle y, z \rangle \ge 0$ for all $z \in K$, so $y \in K^*$, and
$$ \langle y, b \rangle = \langle y, x \rangle - \langle y, y \rangle = 0 - \lVert y \rVert^2 < 0 . $$
So $b \notin K^{**}$.
:::

For example, the dual of the cone generated by $(1, 0)$ and $(1, 1)$ is generated by $(0, 1)$ and $(1, -1)$, and the dual of that cone is generated by $(1, 0)$ and $(1, 1)$ again. Without the closure the statement fails: for the cone $K$ that is not closed in @sec:cvxs-cones, $K^{**}$ is the closure $\{ (x, y) : x \ge 0 , \ y \ge x \}$. In general $K^{**}$ is the closure of the smallest convex cone that contains $K$.

## Separating two convex sets

The proof of @thm:cvxs-separation used a point and a closed set. Two closed convex sets that do not meet can come arbitrarily close, as the region $\{ (x, y) : x > 0 , \ xy \ge 1 \}$ and the $x$-axis do, and then no hyperplane separates them strictly. If one of the sets is compact, this cannot happen.

::: proposition prop:cvxs-strict-compact (Strict separation of a compact set)
Let $K, D \subseteq \mathbb{R}^n$ be nonempty, convex and disjoint, with $K$ compact and $D$ closed. Then a hyperplane separates $K$ and $D$ strictly.
:::

::: proof
The set $K - D = \{ k - d : k \in K, \ d \in D \}$ is convex by @prop:cvxs-operations, and it does not contain 0. It is closed: let $k_j - d_j \to w$. A subsequence of $k_j$ converges to some $k \in K$, by @thm:bolzano-weierstrass-rn. Along it $d_j = k_j - (k_j - d_j) \to k - w$, and $k - w \in D$ since $D$ is closed. So $w = k - (k - w) \in K - D$. By @thm:cvxs-separation applied to $0 \notin K - D$, with $x = P_{K - D}(0)$ and $a = -x \ne 0$, we get $\langle a, k - d \rangle \le \langle a, x \rangle = -\lVert x \rVert^2$ for all $k \in K$ and $d \in D$. So $\langle a, k \rangle + \lVert x \rVert^2 \le \langle a, d \rangle$, and with $\beta = \max_K \langle a, \cdot \rangle + \frac12 \lVert x \rVert^2$ the hyperplane $\langle a, z \rangle = \beta$ separates strictly with $\varepsilon = \frac12 \lVert x \rVert^2$.
:::

## Supporting hyperplanes

The separating hyperplane of @thm:cvxs-separation moves to the set as $y$ moves to the set. In the limit it touches the set at a boundary point.

::: definition def:cvxs-supporting-hyperplane (Supporting hyperplane)
Let $C \subseteq \mathbb{R}^n$ and $x_0 \in \mathbb{R}^n$. The hyperplane $\{ x : \langle a, x \rangle = \langle a, x_0 \rangle \}$, with $a \ne 0$, is a **supporting hyperplane** of $C$ at $x_0$ when $\langle a, z \rangle \le \langle a, x_0 \rangle$ for all $z \in C$.
:::

So $C$ lies in one of the two closed half-spaces of the hyperplane, and the hyperplane passes through $x_0$. Usually $x_0$ is a boundary point of $C$. @fig:cvxs-supporting shows that at a corner there can be many supporting hyperplanes, and at a smooth point of the boundary only one, the tangent.

::: figure fig:cvxs-supporting {fig=c4-cvxs-supporting width=0.7}
The disc of radius $\frac32$ cut by the half-plane $x \le 1$. At the corner $(1, \frac{\sqrt5}{2})$ there are many supporting lines, and three of them are drawn. At the point $(-\frac32, 0)$, where the boundary is smooth, the tangent $x = -\frac32$ is the only supporting line.
:::

::: theorem thm:cvxs-supporting (Supporting hyperplane theorem)
Let $C \subseteq \mathbb{R}^n$ be convex, and let $x_0$ be a point that is not an interior point of $C$. Then $C$ has a supporting hyperplane at $x_0$. In particular a convex set has a supporting hyperplane at each of its boundary points.
:::

::: proof
First let $C$ have no interior points. Then $\operatorname{aff} C \ne \mathbb{R}^n$, since otherwise $C$ contains $n + 1$ affinely independent points, and the points with positive weights in their hull form an open set inside $C$, as at the end of @sec:cvxs-hulls. So $\operatorname{aff} C$ lies in a hyperplane $\{ x : \langle a, x \rangle = \gamma \}$. If $\langle a, x_0 \rangle \ge \gamma$, the vector $a$ works, and otherwise $-a$ works.

Now let $C$ have an interior point $c$. We show first that $x_0$ is not an interior point of $\overline{C}$. If it were, then $w = x_0 + \varepsilon (x_0 - c) \in \overline{C}$ for some $\varepsilon > 0$, and
$$ x_0 = \frac{1}{1 + \varepsilon} \, w + \frac{\varepsilon}{1 + \varepsilon} \, c $$
is a point of the segment from $c$ to $w$, other than $w$. By @lem:cvxs-segment it would be an interior point of $C$. So there are points $y_k \notin \overline{C}$ with $y_k \to x_0$. The closure is closed and convex, and @thm:cvxs-separation gives $a_k \ne 0$ with $\langle a_k, z \rangle < \langle a_k, y_k \rangle$ for all $z \in \overline{C}$. Scale so that $\lVert a_k \rVert = 1$. By @thm:bolzano-weierstrass-rn a subsequence of the $a_k$ converges to some $a$ with $\lVert a \rVert = 1$. In the limit, $\langle a, z \rangle \le \langle a, x_0 \rangle$ for all $z \in C$.
:::

The supporting hyperplane at a boundary point need not be unique, and it need not touch the set at one point only: a face of a cube touches its supporting plane along a whole square. From the supporting hyperplane theorem we get separation of any two disjoint convex sets, not strict and without any condition of closedness.

::: proposition prop:cvxs-disjoint-separation (Separation of two disjoint convex sets)
Let $C_1, C_2 \subseteq \mathbb{R}^n$ be nonempty, convex and disjoint. Then there is $a \ne 0$ with
$$ \langle a, x_1 \rangle \le \langle a, x_2 \rangle \qquad \text{for all } x_1 \in C_1 , \ x_2 \in C_2 . $$
So, with $\beta = \sup_{x_1 \in C_1} \langle a, x_1 \rangle$, the hyperplane $\langle a, x \rangle = \beta$ separates $C_1$ and $C_2$.
:::

::: proof
The set $C = C_1 - C_2$ is convex and does not contain 0, so 0 is not an interior point of $C$. By @thm:cvxs-supporting there is $a \ne 0$ with $\langle a, z \rangle \le 0$ for all $z \in C$, that is, $\langle a, x_1 - x_2 \rangle \le 0$. The supremum $\beta$ is finite, since it is at most $\langle a, x_2 \rangle$ for any $x_2 \in C_2$.
:::

The open half-planes $\{ y < 0 \}$ and $\{ y > 0 \}$ of $\mathbb{R}^2$ are disjoint and convex. The $x$-axis separates them, and no line separates them strictly. In infinite-dimensional spaces such separation theorems are forms of the theorem of Hahn and Banach, and they need more care.

::: check chk:cvxs-separation
1. Find a line that separates the point $(3, 0)$ strictly from the unit disc, by @thm:cvxs-separation.
2. Find all supporting lines of the square $[0, 1]^2$ at the corner $(1, 1)$ and at the point $(1, \frac12)$.
3. The sets $\{ (x, y) : y \ge x^2 \}$ and $\{ (x, y) : y \le -1 \}$ are disjoint. Find a separating line.
:::
