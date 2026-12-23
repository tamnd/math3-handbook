---
title: Means over thin rectangles
---

## All directions at once

The maximal function $M_a f(x)$ of Section 1.7 is the supremum of the means of $|f|$ over all open rectangles in the plane that contain $x$, with sides in any direction. By @prop:hmx-all-directions it is unbounded on $L^p$ for $p \le 2$. The reason there was the size of $M_a f$ far away. The tree gives a local reason that works for all $p < \infty$.

::: theorem thm:hkk-rectangles (Rectangles in all directions) {lean="none: new; Mathlib has no maximal function over rectangles"}
For $1 \le p < \infty$ there is no constant $C$ with $\lVert M_a f \rVert_p \le C \lVert f \rVert_p$ for all $f \in L^p(\mathbb{R}^2)$. There is no such constant even if we allow only indicator functions of compact subsets of one fixed disc.
:::

Let $f$ be the indicator function of a tree. A thin rectangle around $T_j$ and its reflection $R_j$ has a large part in $T_j$. So $M_a f$ is large on $R_j$, and the sets $R_j$ are disjoint.

::: proof
Let $T$ have the vertices $(-\frac12, 0)$, $(\frac12, 0)$ and $(0, 1)$. For $\varepsilon > 0$ let $T_1, \dots, T_N$ with $N = 2^k$ be a tree of $T$ whose union $E$ has an area less than $\varepsilon$. The base of $T_j$ has the length $w = \frac1N \le \frac12$. Let $u$ be the vector from the midpoint of the base of $T_j$ to the vertex $V_j$, and let $h = (1, 0)$. Then $|u| \le \frac{\sqrt5}{2}$, and
$$ T_j \cup R_j \subset \big\{ V_j + \tau u + s h : |\tau| \le 1 , \ |s| \le \tfrac w2 \big\} . $$ {#eq:hkk-parallelogram}
This parallelogram lies in a rectangle with one side parallel to $u$. The other side of the rectangle is at most $w$, and the side parallel to $u$ is at most $\sqrt5 + w < 2.8$. So the parallelogram is in an open rectangle of area at most $3w$. For $x \in R_j$ this rectangle contains $x$ and $T_j$, and $|T_j| = \frac w2$. So
$$ M_a 1_E(x) \ge \frac{w/2}{3w} = \frac16 \qquad \Big( x \in \bigcup_j R_j \Big) . $$ {#eq:hkk-one-sixth}
By @lem:hkk-reach the $R_j$ are disjoint, so their union has the area $|T| = \frac12$. Hence $\lVert M_a 1_E \rVert_p^p \ge \frac12 \, 6^{-p}$, while $\lVert 1_E \rVert_p^p < \varepsilon$. All sets are in one disc, and $\varepsilon$ is arbitrary.
:::

::: example ex:hkk-growth (How fast the norm grows)
Take the tree with the ratios of @exr:hkk-best-ratio. Its area is at most $\frac{2}{k+2} |T|$, and the $R_j$ together have the area $|T|$. So @eq:hkk-one-sixth gives
$$ \frac{\lVert M_a 1_E \rVert_p}{\lVert 1_E \rVert_p} \ge \frac16 \Big( \frac{k+2}{2} \Big)^{1/p} . $$ {#eq:hkk-growth}
For $p = 2$ and $k = 10$ the right side is $\frac{\sqrt6}{6} = 0.408$. This says nothing, because $M_a 1_E = 1$ on the interior of $E$, so the quotient is at least $1$ anyway. The right side is larger than $1$ only for $k > 70$, that is, for more than $2^{70}$ thin triangles. So a small experiment on a computer does not show that $M_a$ is unbounded. In terms of the number $N = 2^k$ of directions the bound has the order $(\log N)^{1/p}$.
:::

The strong maximal function of @thm:hmx-strong is bounded for $p > 1$. The difference is the number of directions. For a tree with $N$ thin triangles only $N$ directions are used, and the bound must grow with $N$. The next section bounds a related maximal function in the plane, and there the growth for $p = 2$ is only a power of a logarithm.

## Sets of Nikodym

There is a similar set for differentiation.

::: definition def:hkk-nikodym (Nikodym set) {lean="none: Mathlib has no Nikodym sets"}
A **Nikodym set** is a set $N \subseteq [0, 1]^2$ of area $1$ with the following property. For each $x \in N$ there is a line $\ell_x$ with $\ell_x \cap N = \{x\}$.
:::

Nikodym proved in 1927 that such sets exist [@nikodym1927]. We state this without proof. It has a strange consequence. Take a compact set $F \subset N$ of area larger than $\frac12$, and let $x \in F$. A segment of $\ell_x$ around $x$ of length $r$ meets $F$ only in $x$. Rectangles around this segment whose width goes to $0$ contain less and less of $F$: for each $\eta > 0$, the thin ones meet $F$ only within the distance $\eta$ of $x$. So the means of $1_F$ over them tend to $0$, although $1_F(x) = 1$. The theorem of Lebesgue is false at every point of $F$ for thin rectangles in all directions. By @cor:hmx-strong-differentiation this cannot happen for two directions.

::: check chk:hkk-rectangles
1. What is the norm of $M_a$ on $L^\infty(\mathbb{R}^2)$?
2. Show that there is no bound $|\{M_a f > \beta\}| \le C \beta^{-p} \lVert f \rVert_p^p$ either, for $p < \infty$.
3. Where does the proof use that the triangles $T_j$ are thin?
:::
