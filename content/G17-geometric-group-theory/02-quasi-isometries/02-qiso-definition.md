---
title: Quasi-isometries
---

::: definition def:qiso-embedding (Quasi-isometric embedding)
Let $L \geq 1$ and $C \geq 0$. A map $f \colon X \to Y$ between metric spaces is a **quasi-isometric embedding** with the constants $(L, C)$ if for all $x, x' \in X$
$$ \frac1L d(x, x') - C \leq d(f(x), f(x')) \leq L \, d(x, x') + C . $$ {#eq:qiso-embedding}
:::

::: definition def:qiso-quasi-isometry (Quasi-isometry)
A **quasi-isometry** with the constants $(L, C)$ is a quasi-isometric embedding $f \colon X \to Y$ with these constants such that each point of $Y$ has a distance of at most $C$ from a point of $f(X)$. Two metric spaces are quasi-isometric if there is a quasi-isometry from one to the other.
:::

Larger constants are always allowed, so different estimates in one proof can be put together.

::: example ex:qiso-rounding (Rounding down)
The map $f \colon \mathbb{R} \to \mathbb{Z}$, $f(x) = \lfloor x \rfloor$, satisfies $|x - y| - 1 < |f(x) - f(y)| < |x - y| + 1$ and is onto. It is a quasi-isometry with $L = 1$ and $C = 1$, and it is not continuous. The inclusion $\mathbb{Z} \to \mathbb{R}$ has the constants $L = 1$ and $C = \frac12$. In the same way, the inclusion of a finitely generated group $G$ in the Cayley graph $\operatorname{Cay}(G, S)$ is a quasi-isometry with the constants $(1, \frac12)$. So we may replace a group by its Cayley graph.
:::

::: example ex:qiso-plane (The group and the plane)
Let $\mathbb{Z}^2$ have the word metric for $(1, 0)$ and $(0, 1)$. By the inequality of Cauchy and Schwarz,
$$ \frac{1}{\sqrt2} \big( |x| + |y| \big) \leq \sqrt{x^2 + y^2} \leq |x| + |y| . $$
So the inclusion $\mathbb{Z}^2 \to \mathbb{R}^2$ satisfies @eq:qiso-embedding with $L = \sqrt2$ and $C = 0$. The centre of a unit square has the distance $\frac{\sqrt2}{2}$ from its corners, so as a quasi-isometry the inclusion has the constants $(\sqrt2, \frac{\sqrt2}{2})$. The factor cannot be smaller, as the points $(n, n)$ show.
:::

## The way back

A quasi-isometry has in general no inverse, but it has a map back that is almost an inverse.

::: proposition prop:qiso-inverse (Quasi-inverse)
Let $f \colon X \to Y$ be a quasi-isometry with the constants $(L, C)$. Then there is a map $g \colon Y \to X$ with $d(f(g(y)), y) \leq C$ for all $y \in Y$. Each such $g$ is a quasi-isometry with the constants $(L, 3LC)$, and $d(g(f(x)), x) \leq 2LC$ for all $x \in X$.
:::

::: proof
For $y \in Y$ let $g(y)$ be a point $x$ with $d(f(x), y) \leq C$. Let $y, y' \in Y$. By the triangle inequality, $d(f(g(y)), f(g(y')))$ differs from $d(y, y')$ by at most $2C$. The lower bound in @eq:qiso-embedding gives
$$ d(g(y), g(y')) \leq L \big( d(y, y') + 2C + C \big) = L \, d(y, y') + 3LC . $$
The upper bound gives $d(y, y') \leq L \, d(g(y), g(y')) + C + 2C$, so $d(g(y), g(y')) \geq \frac1L d(y, y') - 3C$. For $x \in X$ the points $f(g(f(x)))$ and $f(x)$ have a distance of at most $C$, so $d(g(f(x)), x) \leq L(C + C) = 2LC$. So each point of $X$ is within $2LC$ of $g(Y)$.
:::

A map $g \colon Y \to X$ is a **quasi-inverse** of $f$ if there is a constant $K$ with $d(g(f(x)), x) \leq K$ and $d(f(g(y)), y) \leq K$ for all $x$ and $y$. The choice of $g(y)$ needs the axiom of choice in general. For a countable $X$, such as a finitely generated group, you can take the first point in a list.

If $f_1$ and $f_2$ are quasi-isometric embeddings with the constants $(L_1, C_1)$ and $(L_2, C_2)$, then $f_2 \circ f_1$ is one with the constants
$$ (L_1 L_2, \; L_2 C_1 + C_2) . $$ {#eq:qiso-composite}
If both are quasi-isometries, then so is $f_2 \circ f_1$. This is @exr:qiso-composite. With @prop:qiso-inverse it follows that being quasi-isometric is an equivalence relation.

## Groups

A finitely generated group has many word metrics. For the relation it does not matter which one we take.

::: proposition prop:qiso-first (Generators, finite index, finite kernels)
Let $G$ be a finitely generated group.

1. If $S$ and $S'$ are finite generating sets of $G$, then the identity from $G$ with the metric of $S$ to $G$ with the metric of $S'$ is a quasi-isometry.
2. If $H$ is a subgroup of finite index, then $H$ is finitely generated and the inclusion $H \to G$ is a quasi-isometry.
3. If $N$ is a finite normal subgroup, then the projection $p \colon G \to G/N$ is a quasi-isometry.
:::

::: proof
1. Let $L \geq 1$ be at least $|s|_{S'}$ for each $s \in S$ and $|s'|_S$ for each $s' \in S'$. Replace each letter of a word by a word in the other set. So $|g|_{S'} \leq L |g|_S$ and $|g|_S \leq L |g|_{S'}$. Take $C = 0$. This is the bound of @prop:wmet-change-generators.

2. Choose representatives $t_1, \dots, t_k$ of the cosets $Ht$, and let $D$ be the largest $|t_i|$. If $g = h t_i$, then $d(g, h) = |t_i^{-1}| \leq D$, so each point of $G$ is within $D$ of $H$. Let $S_H$ be the finite set of all $h \neq 1$ in $H$ with $|h| \leq 2D + 1$. Let $h \in H$ with $n = |h|$, and let $1 = g_0, g_1, \dots, g_n = h$ be the vertices of a shortest path. Choose $h_i \in H$ with $d(g_i, h_i) \leq D$, where $h_0 = 1$ and $h_n = h$. Then $|h_{i-1}^{-1} h_i| = d(h_{i-1}, h_i) \leq 2D + 1$. So $h$ is a product of $n$ elements of $S_H \cup \{ 1 \}$. Hence $S_H$ generates $H$, and $|h|_{S_H} \leq |h| \leq (2D + 1) |h|_{S_H}$. The inclusion has the constants $(2D + 1, D)$. By part 1 the choice of the generating set of $H$ does not matter.

3. Let $S$ generate $G$, and give $G/N$ the generating set $p(S)$. Let $M$ be the largest $|n|$ for $n \in N$. Then $|p(g)| \leq |g|$. A word of length $|p(g)|$ for $p(g)$ is the image of a word in $S$ for some $g' = gn$ with $n \in N$, so $|g| \leq |g'| + |n^{-1}| \leq |p(g)| + M$. Since $p$ is onto, it is a quasi-isometry with the constants $(1, M)$.
:::

The idea of part 2 returns in the next section: walk along a path in the large space, and stay near the small one. By part 2, commensurable groups are quasi-isometric (@def:wmet-commensurable). By part 3 with $N = G$, or directly, a finite group is quasi-isometric to a point.

## Trees with different valences

We now keep the promise of Section 2.1 (@fig:qiso-trees). A perfect matching of a graph is a set of edges such that each vertex is an end of exactly one of them.

::: figure fig:qiso-trees {fig=g17-qiso-trees width=1.0}
(a) The tree $T_3$ to the distance $5$ from the middle of the edge at the centre, with a perfect matching in thick lines. (b) Each thick edge has become a point. The result is a part of $T_4$. The two dark vertices of (a) go to the dark vertex of (b).
:::

::: proposition prop:qiso-trees (The trees with valence 3 and 4)
$T_3$ has a perfect matching. If each of its edges shrinks to a point, then $T_3$ becomes $T_4$. On the vertices, this map is a quasi-isometry with the constants $L = 2$ and $C = 1$.
:::

::: proof
Fix a vertex $o$. We choose edges in steps $n = 0, 1, 2, \dots$ such that after step $n$ the chosen edges have no common ends, each vertex with a distance of at most $n$ from $o$ is an end of one of them, and each chosen edge has such a vertex. In step $0$ choose one edge at $o$. In step $n \geq 1$ take each vertex $v$ at the distance $n$ that has no chosen edge yet, and choose an edge from $v$ to one of its two neighbours at the distance $n + 1$. Different $v$ have different neighbours there. All chosen edges together are a perfect matching.

Let $Q$ be the graph that is left when the matching edges shrink. Its vertices are the matching edges, and its edges are the other edges of $T_3$. Each end of a matching edge has two other edges, so the valence in $Q$ is $3 + 3 - 2 = 4$. Since $T_3$ is connected, $Q$ is connected.

A path in $Q$ without backtracking comes from a path in $T_3$ without backtracking: put in the matching edge between two steps when the first step ends at one of its vertices and the second starts at the other. Suppose that a closed path in $Q$ of length at least $1$ had no backtracking. Its path in $T_3$ would start and end in one matching edge. In a tree a path without backtracking is the only one between its ends, so it would be a point or this matching edge. But it contains other edges. So $Q$ is a tree, and $Q = T_4$.

Let $u, v$ be vertices of $T_3$ at the distance $n$. The path from $u$ to $v$ contains $m$ matching edges. No two of them are neighbours in the path, so $m \leq \frac{n+1}{2}$. The image has no backtracking and has the length $n - m$. Hence
$$ \frac{n}{2} - \frac12 \leq d(\bar{u}, \bar{v}) \leq n $$ {#eq:qiso-trees}
for the images $\bar{u}, \bar{v}$, and each vertex of $T_4$ is an image.
:::

::: example ex:qiso-free-product (A second proof by groups)
Let $G = \langle a, b, c \mid a^2, b^2, c^2 \rangle$, the free product of three groups of order $2$. Each element is exactly one word in which no letter stands next to itself. With one edge for the generator $s = s^{-1}$ between $g$ and $gs$, the Cayley graph is $T_3$. The words of even length are a subgroup $K$ of index $2$. It is generated by $x = ab$ and $y = ac$, since $bc = x^{-1}y$, and the other pairs of letters are inverses of these.

$K$ is free on $x$ and $y$. To see this, let an element $\alpha$ of order $2$ act on the free group $F_2$ by $x \mapsto x^{-1}$, $y \mapsto y^{-1}$. In the semidirect product the elements $\alpha$, $\alpha x$ and $\alpha y$ have order $2$, since $\alpha x \alpha x = x^{-1} x = 1$. So there is a homomorphism from $G$ with $a \mapsto \alpha$, $b \mapsto \alpha x$, $c \mapsto \alpha y$ (@thm:pres-dyck). It maps $ab$ to $x$ and $ac$ to $y$, which are free. The Cayley graph of $K$ for $x, y$ is $T_4$. By part 2 of @prop:qiso-first, $T_3$ and $T_4$ are quasi-isometric. Here the edges with the letter $a$ are the perfect matching: if they shrink to points, each point contains exactly one element of $K$.
:::

A subgroup of index $k$ in $F_2$ is free of rank $k + 1$ (@prop:pres-schreier-index). So all free groups of finite rank at least $2$ are quasi-isometric to each other.

::: pitfall
A quasi-isometry of groups need not be a homomorphism, and $L$ and $C$ must work for all pairs of points at once. The map $f(x) = x^2$ on $\mathbb{R}$ has a bound $L$ on each bounded interval, but no bound for all of $\mathbb{R}$ (@exr:qiso-square).
:::

::: check chk:qiso-definition
1. Give a quasi-inverse of the inclusion $\mathbb{Z}^2 \to \mathbb{R}^2$. How far does it move a point of $\mathbb{R}^2$ at most?
2. Which $L$ and $C$ does the proof of @prop:qiso-first give for $H = 2\mathbb{Z}$ in $G = \mathbb{Z}$ with the generator $1$? Which $L$ is the best with $C = 0$, if $H$ has the generator $2$?
3. In @prop:qiso-trees, for which paths of length $5$ is the image shortest?
:::
