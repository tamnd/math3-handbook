---
title: CAT(0) spaces
---

::: definition def:catz-space (CAT(0) space)
A triangle in a geodesic space $X$ is thin if $d(u, v) \leq |\bar u - \bar v|$ for all points $u, v$ on its sides and their comparison points $\bar u, \bar v$. A **CAT(0) space** is a geodesic space in which each triangle is thin.
:::

The name is due to Gromov. The letters stand for Cartan, Alexandrov and Toponogov, and $0$ is the curvature of the plane. Thin is not the same as slim in Chapter 4. There a side is near the two other sides up to a constant $\delta$. Here there is no constant, and flat triangles of any size are allowed.

The definition speaks of all pairs of points on the sides. It is enough to look at a corner and a midpoint (@fig:catz-cn).

::: figure fig:catz-cn {fig=g17-catz-cn width=0.95}
A triangle in the disc model of $\mathbb{H}^2$ and its comparison triangle. The median $[p, m]$ on the left is shorter than the one on the right. The CN inequality compares its square with the squares of the sides.
:::

::: proposition prop:catz-cn (The CN inequality)
For a geodesic space $X$ these statements are equivalent.

1. $X$ is a CAT(0) space.
2. For each $p \in X$ and each geodesic $c \colon [0, L] \to X$ the function $s \mapsto d(p, c(s))^2 - s^2$ is convex.
3. For all $p, x, y \in X$ and each midpoint $m$ of a geodesic $[x, y]$ we have
$$ d(p, m)^2 \leq \tfrac12 d(p, x)^2 + \tfrac12 d(p, y)^2 - \tfrac14 d(x, y)^2 . $$ {#eq:catz-cn}
:::

::: proof
For $s = (1 - t)a + tb$ we have $s^2 = (1 - t)a^2 + tb^2 - t(1 - t)(a - b)^2$. So statement 2 says that for each point $z$ at the fraction $t$ of a geodesic $[x, y]$
$$ d(p, z)^2 \leq (1 - t)\, d(p, x)^2 + t\, d(p, y)^2 - t(1 - t)\, d(x, y)^2 . $$ {#eq:catz-fraction}
By @eq:catz-stewart the right side is $|\bar p - \bar z|^2$. So 1 implies 2, and 2 implies 3 with $t = \frac12$.

*3 implies 2.* By 3 the function $f(s) = d(p, c(s))^2 - s^2$ satisfies $f(\frac{a+b}{2}) \leq \frac12 f(a) + \frac12 f(b)$. By induction on $k$ we get $f((1 - t)a + tb) \leq (1 - t)f(a) + tf(b)$ for all fractions $t = \frac{j}{2^k}$ in $[0, 1]$: for odd $j$ the point is the midpoint of the points for $\frac{j - 1}{2^k}$ and $\frac{j+1}{2^k}$. Since $f$ is continuous, this holds for all $t \in [0, 1]$.

*2 implies 1.* Let $u$ and $v$ be points on the sides of a triangle $p, x, y$. If both lie on one side, then $d(u, v) = |\bar u - \bar v|$. So let $u \in [p, x]$ and $v \in [p, y]$, with $u$ at the fraction $t$. First, $d(x, v) \leq |\bar x - \bar v|$ by @eq:catz-fraction for the corner $x$ and the side $[p, y]$. Next, @eq:catz-fraction for the point $v$ and the geodesic $[p, x]$ gives
$$ d(u, v)^2 \leq (1 - t)\, d(v, p)^2 + t\, d(v, x)^2 - t(1 - t)\, d(p, x)^2 . $$
If we replace $d(v, x)$ by $|\bar v - \bar x|$, the right side does not get smaller, and by @eq:catz-stewart it becomes $|\bar u - \bar v|^2$.
:::

Inequality @eq:catz-cn is the **CN inequality** of Bruhat and Tits. The letters stand for the French words for negative curvature. In the plane it is an equality. The proof uses no completeness of $X$. Completeness enters in Section 9.3, where a point is found as a limit.

Two consequences come up often. Let $p, q, r, s \in X$, and let $m$ be the midpoint of $[p, r]$. Then $d(q, s)^2 \leq (d(q, m) + d(m, s))^2 \leq 2d(q, m)^2 + 2d(m, s)^2$, and the CN inequality for $q$ and for $s$ gives
$$ d(p, r)^2 + d(q, s)^2 \leq d(p, q)^2 + d(q, r)^2 + d(r, s)^2 + d(s, p)^2 . $$ {#eq:catz-four-points}
The squares of the diagonals of a quadrilateral add up to at most the sum of the squares of the sides. In a parallelogram in the plane there is equality. The second consequence is about the set of points near a geodesic.

::: proposition prop:catz-geodesics (Geodesics in CAT(0) spaces)
Let $X$ be a CAT(0) space.

1. Any two points $x, y$ are joined by only one geodesic $[x, y]$.
2. Let $z$ and $z'$ be the points at the fraction $t$ of $[x, y]$ and of $[x', y']$. Then
$$ d(z, z') \leq (1 - t)\, d(x, x') + t\, d(y, y') . $$ {#eq:catz-convex}
3. So $z$ depends continuously on $x$, $y$ and $t$, balls are convex, and $X$ is contractible.
4. Let $I$ be an interval, and let $c \colon I \to X$ be a local geodesic: each $s \in I$ has a neighbourhood in $I$ on which $c$ keeps distances. Then $c$ keeps all distances.
:::

::: proof
1. Let $c$ and $c'$ be geodesics from $x$ to $y$. In the triangle with the corner $p = c'(s)$ and the side $c$ the comparison triangle is a segment, since $d(x, p) + d(p, y) = d(x, y)$. The comparison points of $p$ and $c(s)$ are the same, so $c'(s) = c(s)$.
2. For $x = x'$ the two points lie on two sides of the triangle $x, y, y'$. The distance of their comparison points is $t\,d(y, y')$. The general case follows with a diagonal (@exr:catz-convex-distance).
3. The first claim follows from @eq:catz-convex and $d(z, w) = |s - t| d(x, y)$ for the points $z, w$ at the fractions $s, t$ of $[x, y]$. For $x' = y' = p$ the inequality gives $d(z, p) \leq \max(d(x, p), d(y, p))$, so $B(p, r)$ is convex. Fix $o \in X$, and send $(x, t)$ to the point at the fraction $t$ of $[o, x]$. This is a homotopy from a constant map to the identity.
4. Let $I = [0, L]$, which is enough. Let $b$ be the largest number such that $c$ keeps distances on $[0, b]$. Suppose that $b < L$. We have $b > 0$, and $c$ keeps distances on $[b - \epsilon, b + \epsilon]$ for some $\epsilon > 0$ with $\epsilon < b$ and $b + \epsilon \leq L$. By @prop:catz-cn the function $f(s) = d(c(0), c(s))^2 - s^2$ is convex on this interval. It is $0$ for $s \leq b$, so $f(s) \geq 0$ for $s > b$. Hence $d(c(0), c(b + \epsilon)) \geq b + \epsilon$. For $0 \leq s \leq s' \leq b + \epsilon$ the three pieces of $c$ have distances of at most $s$, $s' - s$ and $b + \epsilon - s'$ between their ends, since $c$ is a local geodesic. Their sum is at least $b + \epsilon$, so all three are equalities, and $d(c(s), c(s')) = s' - s$. This contradicts the choice of $b$.
:::

A set $C \subseteq X$ is convex if $[x, y] \subseteq C$ for all $x, y \in C$. By part 2, for any two geodesics with the same parameter interval the function $s \mapsto d(c(s), c'(s))$ is convex.

::: proposition prop:catz-examples (Examples)
These spaces are CAT(0).

1. A real vector space with an inner product, so $E^n$ and each real Hilbert space.
2. A tree with edges of length $1$, also if infinitely many edges meet in a vertex.
3. The hyperbolic plane $\mathbb{H}^2$.
4. The product $X \times Y$ of two CAT(0) spaces with the distance $d((x, y), (x', y'))^2 = d(x, x')^2 + d(y, y')^2$.
:::

::: proof
1. Segments are geodesics. Let $z \in [x, y]$, that is $|x - z| + |z - y| = |x - y|$. In an inner product space this forces $z$ to lie on the segment from $x$ to $y$. So geodesics are segments, and @eq:catz-stewart holds in each inner product space, with the same proof. Its case $t = \frac12$ is @eq:catz-cn with equality.
2. Two points $x, y$ are joined by one path without a turn, which is the geodesic. Let $o$ be the last common point of the paths from $p$ to $x$ and from $p$ to $y$. Put $a = d(p, o)$, $b = d(x, o)$ and $c = d(y, o)$, with $b \geq c$. The midpoint $m$ of $[x, y]$ lies on $[x, o]$ at the distance $\frac{b - c}{2}$ from $o$. So $d(p, m) = a + \frac{b - c}{2}$, and
$$ \tfrac12(a + b)^2 + \tfrac12(a + c)^2 - \tfrac14(b + c)^2 - \bigl( a + \tfrac{b - c}{2} \bigr)^2 = 2ac \geq 0 . $$
3. Let a triangle in $\mathbb{H}^2$ have the sides $a, b, c$ and the angle $\gamma$ opposite to $c$. We claim $c^2 \geq a^2 + b^2 - 2ab\cos\gamma$. The function $\varphi(w) = \cosh\sqrt w = \sum_{k \geq 0} \frac{w^k}{(2k)!}$ is increasing and convex for $w \geq 0$. So $h(s) = \varphi(a^2 + b^2 - 2abs)$ is convex for $s \in [-1, 1]$, with the values $h(\pm 1) = \cosh(a \mp b) = \cosh a \cosh b \mp \sinh a \sinh b$ at the ends. A convex function lies below its chord. With $s = \cos\gamma$ and @eq:qiso-cosine
$$ \varphi(a^2 + b^2 - 2ab\cos\gamma) \leq \cosh a \cosh b - \cos\gamma \sinh a \sinh b = \cosh c = \varphi(c^2) , $$
and the claim follows, since $\varphi$ is increasing. Now let $m$ be the midpoint of $[x, y]$, and let $\gamma$ be the angle between $[m, p]$ and $[m, x]$. The angle between $[m, p]$ and $[m, y]$ is $\pi - \gamma$. We add the two claims for the triangles $p, m, x$ and $p, m, y$. The terms with $\cos\gamma$ cancel, and
$$ d(p, x)^2 + d(p, y)^2 \geq 2d(p, m)^2 + \tfrac12 d(x, y)^2 . $$
4. Two geodesics with the lengths $a$ and $b$, run with the constant speeds $\frac{a}{L}$ and $\frac{b}{L}$ for $L = \sqrt{a^2 + b^2} > 0$, form a geodesic of $X \times Y$. Now let $(m, n)$ be a midpoint of $(x, y)$ and $(x', y')$, at the distance $D$ from both. The vectors $v = (d(x, m), d(y, n))$ and $v' = (d(m, x'), d(n, y'))$ of $E^2$ have the length $D$. By the triangle inequality in $X$ and $Y$ the vector $v + v'$ has a length of at least $2D$. So $v = v'$, and the two triangle inequalities are equalities. Hence $m$ and $n$ are midpoints of $x, x'$ and of $y, y'$. The sum of the CN inequalities for $X$ and for $Y$ is the one for $X \times Y$.
:::

By part 4, $\mathbb{H}^2 \times \mathbb{R}$, the product of a tree and a line, and the product of two trees are CAT(0). The last two are made of flat pieces, and neither is a manifold in general. A circle, a sphere and the plane with the maximum norm are not CAT(0), since some of their points are joined by more than one geodesic.

::: check chk:catz-definition
1. For which points $p, x, y$ of a tree is @eq:catz-cn an equality?
2. The square $[0, 1]^2$ without its centre has the distance of shortest paths. Is it a CAT(0) space?
3. Let $x, y$ be points of a CAT(0) space with $d(x, y) = 2$, and let $d(p, x) \leq 1.1$ and $d(p, y) \leq 1.1$. How far can $p$ be from the midpoint of $[x, y]$?
:::
