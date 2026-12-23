---
title: Quasi-geodesics stay close
---

In the plane a quasi-geodesic can go far away from the segment between its ends (@prop:qiso-spiral). In a hyperbolic space it cannot, since a way around a large ball is exponentially long. For a half-circle of radius $D$ in $\mathbb{H}^2$ this is a formula: its length is $\pi \sinh D$ (@fig:hypg-morse).

::: figure fig:hypg-morse {fig=g17-hypg-morse width=1.0}
(a) A quasi-geodesic in the disc and the geodesic between its ends. The region is the neighbourhood of radius $1$ of the geodesic. (b) Ways around the discs of radius $1$, $2$ and $3$ with the centre on a geodesic. Their lengths are $3.69$, $11.39$ and $31.47$, and the ways along the diameter have the lengths $2$, $4$ and $6$.
:::

## The Morse lemma

The next lemma says that a short path from $p$ to $q$ comes close to each point of $[p, q]$. Here a path is continuous, and its length is finite.

::: lemma lem:hypg-exponential (Short paths come close)
Let $X$ be $\delta$-hyperbolic, and let $c$ be a path from $p$ to $q$ of length at most $2^N$ for an integer $N \geq 0$. Then each $x \in [p, q]$ has a distance of at most $N\delta + \frac12$ from the image of $c$.
:::

::: proof
We use induction on $N$. If the length is at most $1$, then $d(p, q) \leq 1$, and $x$ is within $\frac12$ of $p$ or $q$. For the step let $m$ be the point that divides $c$ into two halves. The triangle $p, m, q$ is slim, so $x$ is within $\delta$ of a point $x'$ of $[p, m]$ or $[m, q]$. Each half has a length of at most $2^{N-1}$, so $x'$ is within $(N-1)\delta + \frac12$ of the image of $c$.
:::

A quasi-geodesic can have jumps. We first replace it by a path.

::: lemma lem:hypg-taming (Quasi-geodesics and paths)
Let $\gamma \colon [a, b] \to X$ be a quasi-geodesic with the constants $(L, C)$ in a geodesic space. There is a path $c$ from $\gamma(a)$ to $\gamma(b)$ with these properties.

1. Each point of $c$ is within $L + C$ of a point of $\gamma$, and each point of $\gamma$ is within $L + C$ of a point of $c$.
2. The part of $c$ between any two of its points $x, y$ has a length of at most $k_1 d(x, y) + k_2$, where $k_1 = L(L + C)$ and $k_2 = (L + C)(3L(L + C) + 2)$.
:::

::: proof
The nodes are $a$, $b$ and the integers between them. Let $c$ consist of geodesics between the images of consecutive nodes. Two consecutive nodes have a distance of at most $1$, so each piece has a length of at most $L + C$. This gives property 1.

Let $m$ and $n$ be the outer nodes of the pieces of $x$ and $y$, so that the part of $c$ from $\gamma(m)$ to $\gamma(n)$ contains both. It has at most $|m - n| + 2$ pieces. Also $d(\gamma(m), \gamma(n)) \leq d(x, y) + 2(L + C)$, so
$$ |m - n| \leq L\bigl( d(x, y) + 2(L + C) + C \bigr) \leq L \, d(x, y) + 3L(L + C) . $$
Multiply $|m - n| + 2$ by $L + C$.
:::

::: theorem thm:hypg-morse (Morse lemma)
For all $\delta \geq 0$, $L \geq 1$ and $C \geq 0$ there is a number $R$ such that the following holds. Let $X$ be $\delta$-hyperbolic, let $\gamma \colon [a, b] \to X$ be a quasi-geodesic with the constants $(L, C)$, and let $[p, q]$ be a geodesic from $p = \gamma(a)$ to $q = \gamma(b)$. Then each point of $[p, q]$ is within $R$ of a point of $\gamma$, and each point of $\gamma$ is within $R$ of a point of $[p, q]$.
:::

This is the **Morse lemma for quasi-geodesics**.

::: proof
Take the path $c$ of @lem:hypg-taming. Let $D$ be the largest distance of a point of $[p, q]$ from the image of $c$, and let $x$ be a point with this distance.

*A bound for $D$.* Let $y \in [p, x]$ have the distance $2D$ from $x$, or let $y = p$ if $d(p, x) < 2D$. Let $y'$ be a point of $c$ with $d(y, y') \leq D$, and $y' = p$ if $y = p$. Take $z \in [x, q]$ and $z'$ in the same way. We go from $y$ on a geodesic to $y'$, then along $c$ to $z'$, then on a geodesic to $z$. This path stays outside the open ball of radius $D$ around $x$: this holds for $c$ by the choice of $D$, and the points of $[y, y']$ have a distance of at least $2D - D$ from $x$ if $y \neq p$. Since $d(y', z') \leq 6D$, its length is at most $\Lambda = 2D + 6k_1D + k_2$. Let $N$ be the least integer with $N \geq 0$ and $2^N \geq \Lambda$. Since $\Lambda \geq k_2 \geq 1$, we have $N \leq \log_2 \Lambda + 1$. By @lem:hypg-exponential
$$ D \leq \delta \bigl( \log_2( (6k_1 + 2)D + k_2 ) + 1 \bigr) + \tfrac12 . $$ {#eq:hypg-morse-bound}
The right side grows more slowly than $D$. So the numbers $D$ with this property are bounded by a number $D_0$ that depends only on $\delta, L, C$.

*The path stays close to $[p, q]$.* Let $u$ be a point of $c$. It divides $c$ into two parts, from $p$ to $u$ and from $u$ to $q$. Each point of $[p, q]$ is within $D_0$ of one of them, the points for each part form a closed set, and the two sets contain $p$ and $q$. As $[p, q]$ is connected, some $w \in [p, q]$ is within $D_0$ of a point $v_1$ of the first part and of a point $v_2$ of the second. Then $d(v_1, v_2) \leq 2D_0$, and $u$ lies between them on $c$. So $u$ has a distance of at most $\frac12(2k_1D_0 + k_2)$ from $v_1$ or $v_2$, and of at most $D_0(1 + k_1) + \frac12 k_2$ from $w$. The number $R = D_0(1 + k_1) + \frac12 k_2 + L + C$ has both properties.
:::

::: corollary cor:hypg-invariant (Hyperbolic spaces and quasi-isometries)
Let $f \colon X \to Y$ be a quasi-isometric embedding of geodesic spaces with the constants $(L, C)$. If $Y$ is $\delta$-hyperbolic, then $X$ is hyperbolic with the constant $L(2R + \delta + C)$, where $R$ is the number of @thm:hypg-morse. In particular, two quasi-isometric geodesic spaces are both hyperbolic or both not hyperbolic.
:::

::: proof
Let $p$ lie on the side $[x, y]$ of a triangle $x, y, z$ in $X$. The map $f$ carries each side to a quasi-geodesic with the constants $(L, C)$. So $f(p)$ is within $R$ of a point of $[f(x), f(y)]$. This point is within $\delta$ of a point of $[f(y), f(z)]$ or $[f(x), f(z)]$, and that one is within $R$ of $f(q)$ for a point $q$ of $[y, z]$ or $[x, z]$. So $d(f(p), f(q)) \leq 2R + \delta$ and $d(p, q) \leq L(2R + \delta + C)$. The last sentence follows with @prop:qiso-inverse.
:::

So $\mathbb{R}^2$ has no quasi-isometric embedding in $\mathbb{H}^2$ or in a tree.

## Rays and lines

A geodesic ray is a geodesic $[0, \infty) \to X$, and a geodesic line is a geodesic $\mathbb{R} \to X$.

::: lemma lem:hypg-limit (Limits of geodesics)
Let $X$ be a proper metric space, and let $I$ be $[0, \infty)$ or $\mathbb{R}$. Let $c_n \colon I_n \to X$ be geodesics on intervals $I_n \subseteq I$ such that each compact part of $I$ lies in $I_n$ for all large $n$. If the points $c_n(0)$ lie in one ball, then a subsequence converges to a geodesic $c \colon I \to X$, uniformly on each compact part of $I$.
:::

::: proof
For each rational $t \in I$ the points $c_n(t)$ lie in a ball, which is compact. Number the rational $t$, and take subsequences one after the other such that $c_n(t)$ converges for the first $1, 2, 3, \dots$ of them. The diagonal sequence converges for all rational $t$. Let $J \subseteq I$ be compact and $\epsilon > 0$. Finitely many rational numbers of $I$ come within $\epsilon$ of each point of $J$. The $c_n$ do not increase distances, so for large $m, n$ we get $d(c_m(t), c_n(t)) \leq 3\epsilon$ for all $t \in J$. A proper space is complete, so the sequence converges uniformly on $J$. The limit keeps distances.
:::

::: corollary cor:hypg-rays (Morse lemma for rays and lines)
Let $X$ be proper and $\delta$-hyperbolic, and let $\gamma \colon I \to X$ be a quasi-geodesic with the constants $(L, C)$, where $I$ is $[0, \infty)$ or $\mathbb{R}$. Then there is a geodesic $c \colon I \to X$ such that each point of $c$ is within $R + 1$ of a point of $\gamma$, and each point of $\gamma$ is within $R + 1$ of a point of $c$. For $I = [0, \infty)$ we can take $c(0) = \gamma(0)$.
:::

::: proof
Let $c_n$ be a geodesic from $\gamma(0)$ to $\gamma(n)$. For $I = \mathbb{R}$ let it go from $\gamma(-n)$ to $\gamma(n)$, with the parameter chosen such that $d(c_n(0), \gamma(0)) \leq R$. The distances $d(\gamma(0), \gamma(\pm n))$ tend to $\infty$, so @lem:hypg-limit applies and gives $c$ as the limit of a subsequence. Each $c_n(t)$ is within $R$ of a point of $\gamma$, so $c(t)$ is within $R + 1$ of one. Let $t \in I$. For $n \geq |t|$ the point $\gamma(t)$ is within $R$ of some $c_n(s_n)$. The $s_n$ are bounded, so by the uniform convergence $\gamma(t)$ is within $R + 1$ of $c(s_n)$ for a large $n$.
:::

## Hyperbolic groups

::: definition def:hypg-group (Hyperbolic group)
A **hyperbolic group** is a finitely generated group $G$ such that the Cayley graph $\mathrm{Cay}(G, S)$ is hyperbolic for some finite generating set $S$.
:::

For another finite generating set $S'$ the graphs $\mathrm{Cay}(G, S)$ and $\mathrm{Cay}(G, S')$ are quasi-isometric (@prop:qiso-first). By @cor:hypg-invariant one is hyperbolic exactly if the other is. The constant $\delta$ can change. When we say that $G$ is $\delta$-hyperbolic, a finite set $S$ is fixed. In the same way, a finitely generated group that is quasi-isometric to a hyperbolic group is hyperbolic.

::: example ex:hypg-groups (First examples)
1. Finite groups are hyperbolic, since their Cayley graphs are bounded. Free groups of finite rank are hyperbolic, since for a basis the Cayley graph is a tree.
2. If $G$ acts geometrically on a proper geodesic hyperbolic space, then $G$ is hyperbolic, by @thm:qiso-svarc-milnor. So $\pi_1(M_g)$ is hyperbolic for $g \geq 2$ (@thm:qiso-octagon).
3. A subgroup of finite index in $G$ is hyperbolic exactly if $G$ is (@exr:hypg-finite-index).
4. $\mathbb{Z}^2$ is not hyperbolic, by @ex:hypg-lattice.
5. Let $G = \mathbb{Z}/2 * \mathbb{Z}/3$ with generators $s, u$ of the orders $2$ and $3$. In its Cayley graph each vertex lies on one triangle for $u$ and on one edge for $s$, and the graph becomes a tree $T$ if each triangle shrinks to a point (@exr:wmet-triangle-tree). Let $x, y$ be vertices with images at the distance $n$ in $T$. A shortest path from $x$ to $y$ has $n$ edges for $s$ and at most one edge in each of the $n + 1$ triangles. So $n \leq d(x, y) \leq 2n + 1$. The graph is quasi-isometric to a tree, and $G$ is hyperbolic.
:::

## Paths that are geodesic on short pieces

In a hyperbolic space one can test a path near each of its points and learn something about the whole path. In the plane this fails: a large circle is almost straight near each point.

Let $k > 0$. A $k$-local geodesic is a map $c \colon [a, b] \to X$ with $d(c(s), c(t)) = |s - t|$ for all $s, t$ with $|s - t| \leq k$.

::: theorem thm:hypg-local-geodesic (Local geodesics)
Let $X$ be $\delta$-hyperbolic, $k > 8\delta$, and let $c \colon [a, b] \to X$ be a $k$-local geodesic. Let $\sigma$ be a geodesic from $c(a)$ to $c(b)$.

1. Each point of $c$ is within $2\delta$ of $\sigma$.
2. Each point of $\sigma$ is within $3\delta$ of $c$.
3. For all $s, t \in [a, b]$ we have $\bigl( 1 - \frac{4\delta}{k} \bigr) |s - t| - 2\delta \leq d(c(s), c(t)) \leq |s - t|$. So $c$ is a quasi-geodesic with the constants $(2, 2\delta)$.
4. If $a < b$, then $c(a) \neq c(b)$.
:::

::: proof
If $b - a \leq k$, then $c$ is a geodesic. Then 3 and 4 hold, and 1 and 2 hold even with $\delta$, since $c$ and $\sigma$ are two sides of a triangle with a third side of length $0$. So let $b - a > k$.

1. Let $x = c(t)$ have the largest distance from $\sigma$. We choose two points $y = c(t_1)$ and $z = c(t_2)$ with $t_1 \leq t \leq t_2$ and $t_2 - t_1 \leq k$. If $t - a > 4\delta$ and $b - t > 4\delta$, let $t - t_1 = t_2 - t > 4\delta$. If $t - a \leq 4\delta$, let $t_1 = a$ and $t_2 - t > 4\delta$. This is possible since $k > 8\delta$ and $b - a > k$. If $b - t \leq 4\delta$, do the same with $t_2 = b$. Let $y'$ and $z'$ be points of $\sigma$ nearest to $y$ and $z$. The part of $c$ from $y$ to $z$ is a geodesic. In the quadrilateral $y, z, z', y'$ it is one side, so $x$ is within $2\delta$ of a point $w$ on one of the three others. Suppose that $w \in [y, y']$ and $t_1 > a$. Then
$$ d(x, y') - d(y, y') \leq d(x, w) - d(w, y) \leq 2d(x, w) - d(x, y) < 4\delta - 4\delta = 0 . $$
So $x$ is nearer to $\sigma$ than $y$, a contradiction. The case $w \in [z, z']$ with $t_2 < b$ is the same. If $t_1 = a$, then $y = y'$ lies on $\sigma$, and the same holds for $t_2 = b$. So $w \in \sigma$ in all cases.

2. Let $p \in \sigma$. The points of $[a, b]$ whose image is within $2\delta$ of the part of $\sigma$ before $p$ form a closed set that contains $a$. For the part after $p$ we get a closed set that contains $b$. By part 1 they cover $[a, b]$. So some $x = c(t)$ is within $2\delta$ of a point $u$ before $p$ and of a point $v$ after $p$. In the triangle $x, u, v$ the point $p \in [u, v]$ is within $\delta$ of $[x, u]$ or $[x, v]$, so within $3\delta$ of $x$.

3. The upper bound holds since each interval is a union of intervals of length at most $k$. Each restriction of $c$ is also a $k$-local geodesic, so for the lower bound let $s = a$ and $t = b$. For $t \in [a, b]$ let $h(t)$ be the distance from $c(a)$ to a point of $\sigma$ within $2\delta$ of $c(t)$, with $h(a) = 0$ and $h(b) = d(c(a), c(b))$. For $|s - t| \leq k$ the numbers $|h(s) - h(t)|$ and $|s - t|$ differ by at most $4\delta$. Let $g(t) = h(t + k) - h(t)$ for $a \leq t \leq b - k$. Then $|g(t)| \geq k - 4\delta$. If $|s - t| \leq \epsilon$, then $|g(s) - g(t)| \leq 2\epsilon + 8\delta$, and for small $\epsilon$ this is less than $2(k - 4\delta)$. So $g(s)$ and $g(t)$ have the same sign. Hence all $g(t)$ have the sign of $g(a) = h(a + k) \geq 0$, and $g(t) \geq k - 4\delta$. Write $b - a = mk + r$ with an integer $m$ and $0 \leq r < k$. Since $h(a + r) \geq r - 2\delta$,
$$ d(c(a), c(b)) = h(b) \geq r - 2\delta + m(k - 4\delta) \geq \bigl( 1 - \tfrac{4\delta}{k} \bigr)(b - a) - 2\delta . $$

4. If $c(a) = c(b)$, then $\sigma$ is one point, and by part 1 each $c(t)$ is within $2\delta$ of $c(a)$. But $d(c(a), c(a + k)) = k > 2\delta$.
:::

::: check chk:hypg-morse
1. Let $\delta = 0$. What does @eq:hypg-morse-bound say about a continuous quasi-geodesic in a tree?
2. In a tree, what does @thm:hypg-local-geodesic say for a very small $k$?
3. The path that runs $n$ times around a circle of length $1$ is a $k$-local geodesic for $k = \frac12$. Why does @thm:hypg-local-geodesic not apply, although the circle is hyperbolic?
:::
