---
title: Centres and fixed points
---

Suppose that two balls of the same radius both contain a set $Y$. Then a smaller ball around the midpoint of their centres contains $Y$ too (@fig:catz-centre). The CN inequality says how much smaller: if $Y \subseteq B(x, r) \cap B(x', r)$ and $m$ is the midpoint of $[x, x']$, then
$$ d(m, y)^2 \leq r^2 - \tfrac14 d(x, x')^2 \qquad \text{for all } y \in Y . $$ {#eq:catz-smaller-ball}

::: figure fig:catz-centre {fig=g17-catz-centre width=0.8}
Two circles of radius $1.5$ whose centres $x, x'$ have the distance $1.8$, and a set $Y$ inside both. It also lies in the ball of radius $1.2$ around the midpoint $m$.
:::

::: proposition prop:catz-centre (The centre of a bounded set)
Let $X$ be a complete CAT(0) space, let $Y \subseteq X$ be bounded and not empty, and let $r_Y$ be the infimum of all $r$ such that $Y \subseteq B(x, r)$ for some $x \in X$. There is exactly one point $c_Y$ with $Y \subseteq B(c_Y, r_Y)$.
:::

::: proof
If $Y \subseteq B(x, r) \cap B(x', r)$, then @eq:catz-smaller-ball and the choice of $r_Y$ give $r_Y^2 \leq r^2 - \frac14 d(x, x')^2$, that is
$$ d(x, x')^2 \leq 4(r^2 - r_Y^2) . $$
For $r = r_Y$ this shows that there is at most one centre. Now choose points $x_n$ and radii $r_n$ with $Y \subseteq B(x_n, r_n)$ and $r_n \to r_Y$. For $k, n \geq N$ we have $d(x_k, x_n)^2 \leq 4(\max(r_k, r_n)^2 - r_Y^2)$, which is small for large $N$. So $(x_n)$ is a Cauchy sequence. Since $X$ is complete, it has a limit $c_Y$, and $d(c_Y, y) = \lim d(x_n, y) \leq r_Y$ for all $y \in Y$.
:::

The point $c_Y$ is the **circumcentre of a bounded set** $Y$, and $r_Y$ is its circumradius. In a hyperbolic space the centres are only unique up to a bounded error (@lem:hypg-quasi-centre). Here the centre is one point, so each symmetry of $Y$ must fix it.

::: theorem thm:catz-fixed-point (The fixed point theorem)
Let a group $G$ act on a complete CAT(0) space $X$, and suppose that some orbit $Gx$ is bounded. Then the set of the points that all of $G$ fixes is not empty, closed and convex. In particular, each finite group that acts on $X$ has a fixed point.
:::

::: proof
Let $Y = Gx$ and let $c$ be its centre. For $g \in G$ we have $gY = Y$, so $Y = gY \subseteq B(gc, r_Y)$. By uniqueness $gc = c$. The set of fixed points is closed, since each $g$ is continuous. If $g$ fixes $y$ and $z$, then it maps the geodesic $[y, z]$ to a geodesic from $y$ to $z$. This is the same one, so $g$ fixes each of its points.
:::

Completeness is needed. Let $X$ be the space of all real sequences $(v_1, v_2, \dots)$ with only finitely many entries that are not $0$, with the usual inner product. It is CAT(0) and not complete. Let $g_n$ replace $v_n$ by $2 \cdot 2^{-n} - v_n$, and let $G$ be the group that all $g_n$ generate. The orbit of $0$ is bounded, since its entries are $0$ or $2 \cdot 2^{-n}$. A fixed point would have $v_n = 2^{-n}$ for all $n$, and this sequence is not in $X$.

The next lemma puts geometric actions into this frame.

::: lemma lem:catz-proper (Geometric actions need proper spaces)
If a group $G$ acts geometrically on a metric space $X$, then $X$ is proper, so also complete.
:::

::: proof
Let $K$ be compact with $X = \bigcup_{g \in G} gK$, and let $B$ be a closed ball. Some larger ball $B'$ contains $B$ and $K$. If $gK \cap B \neq \emptyset$, then $gB' \cap B' \neq \emptyset$, and this holds for only finitely many $g$. So $B$ is a closed subset of a union of finitely many compact sets $gK$, and it is compact.
:::

::: corollary cor:catz-finite-subgroups (Finite subgroups)
Let a group $G$ act geometrically on a CAT(0) space $X$. Then $G$ has only finitely many conjugacy classes of finite subgroups.
:::

::: proof
Let $K$ be compact with $X = \bigcup gK$, and let $B$ be a ball that contains $K$. The set $E = \{ g \in G : gB \cap B \neq \emptyset \}$ is finite. By @lem:catz-proper and @thm:catz-fixed-point a finite subgroup $F$ fixes some $x \in X$. Let $x = gy$ with $g \in G$ and $y \in K$. Then $g^{-1}Fg$ fixes $y$, so $g^{-1}Fg \subseteq E$. A finite set has only finitely many subsets.
:::

For example, let $G$ act freely, that is without fixed points for $g \neq 1$. Then no finite subgroup but $\{1\}$ is possible, so $G$ has no torsion.

## Projections

The same argument finds the point of a convex set that is nearest to a given point.

::: proposition prop:catz-projection (The nearest point)
Let $X$ be a CAT(0) space, and let $C \subseteq X$ be convex, not empty and complete.

1. For each $x \in X$ there is exactly one point $\pi(x) \in C$ with $d(x, \pi(x)) = \inf_{y \in C} d(x, y)$.
2. For $y \in C$ we have $d(x, y)^2 \geq d(x, \pi(x))^2 + d(\pi(x), y)^2$.
3. $d(\pi(x), \pi(x')) \leq d(x, x')$ for all $x, x' \in X$.
:::

::: proof
1. Let $\rho$ be the infimum. If $y, y' \in C$ satisfy $d(x, y), d(x, y') \leq r$, then their midpoint lies in $C$. So @eq:catz-cn gives $\rho^2 \leq r^2 - \frac14 d(y, y')^2$, and we continue as for @prop:catz-centre.
2. Let $c \colon [0, L] \to C$ be the geodesic from $\pi(x)$ to $y$, and let $f(s) = d(x, c(s))^2 - s^2$. This function is convex, and $f(s) \geq f(0) - s^2$ since $\pi(x)$ is nearest. For $0 < s \leq L$ convexity gives $\frac{f(L) - f(0)}{L} \geq \frac{f(s) - f(0)}{s} \geq -s$. Let $s \to 0$. Then $f(L) \geq f(0)$, which is the claim.
3. Put $p = \pi(x)$ and $p' = \pi(x')$. By part 2 the diagonals of the quadrilateral $x, p, p', x'$ satisfy
$$ d(x, p')^2 + d(x', p)^2 \geq d(x, p)^2 + d(x', p')^2 + 2d(p, p')^2 . $$
By @eq:catz-four-points the left side is at most $d(x, p)^2 + d(p, p')^2 + d(p', x')^2 + d(x', x)^2$. So $d(p, p')^2 \leq d(x, x')^2$.
:::

If $C$ is a closed subspace of a Hilbert space, then @thm:hilb-decomposition contains parts 1 and 2, and part 2 is an equality.

::: check chk:catz-centres
1. Find the centre and the circumradius of the four corners of a square in the plane, and of the three ends of a tripod with the legs $1$, $2$ and $3$.
2. The group $\mathbb{Z}$ acts on $\mathbb{R}$ by translations. Why does @thm:catz-fixed-point not apply?
3. Let $C$ be a geodesic line in a tree and $x$ a point outside. Describe $\pi(x)$. For which $y \in C$ is part 2 of @prop:catz-projection an equality?
:::
