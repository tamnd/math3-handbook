---
title: Solutions
---

## Check yourself

::: answer chk:hypg-opening
1. Here $\sin\theta = \frac45$, so $\sinh s = \frac{1 - 3/5}{4/5} = \frac12$ and $s = \operatorname{arsinh} \frac12 = 0.4812$.
2. A side is at most $0.05$ from the two others. The middle of the long side has this distance. In each space the points of a small triangle are close to each other, since the diameter is small. A condition on triangles says something only if one bound holds for all sizes.
:::

::: answer chk:hypg-slim
1. For $(n, 0)$ and $(0, n)$ the distance is $2n$, and the product is $\frac12(n + n - 2n) = 0$. For $(n, n)$ and $(n, 0)$ the distance is $n$, and the product is $\frac12(2n + n - n) = n$.
2. The two pairs of opposite sides give $n + n = 2n$ each, and the diagonals give $2n + 2n = 4n$. The largest sum minus the second largest is $2n$, so $\eta \geq n$.
3. A circle of length $1$ is bounded, so it is hyperbolic. The joined circles are not. The circle of length $n$ has two geodesics of length $\frac n2$ between opposite points, and the middle of one has the distance $\frac n4$ from the other one. This is a triangle with one side of length $0$.
:::

::: answer chk:hypg-morse
1. It says $D \leq \frac12$. In fact $D = 0$: a path in a tree from $p$ to $q$ passes through each point of $[p, q]$. The number $\frac12$ comes from the start of the induction in @lem:hypg-exponential.
2. For $\delta = 0$ each $k > 0$ is allowed, and part 3 gives $d(c(s), c(t)) = |s - t|$. So a path in a tree that is a geodesic near each point is a geodesic.
3. For this circle no $\delta$ smaller than $\frac14$ is possible, so the theorem needs $k > 2$. The path is a $k$-local geodesic only for $k \leq \frac12$. The conclusion is false for it, since it is closed.
:::

::: answer chk:hypg-dehn
1. No. The word $w = a^2b^2a^{-2}b^{-2}$ is $1$ in $\mathbb{Z}^2$. The words of $R^{\pm}$ have $4$ letters, so $u$ must have at least $3$. Each part of $3$ letters of $w$ contains $aa$, $bb$, $a^{-1}a^{-1}$ or $b^{-1}b^{-1}$, and no word of $R^{\pm}$ does.
2. Only the words that become empty if we delete parts $ss^{-1}$ and $s^{-1}s$. By @lem:hypg-surface-dehn a reduced word that is $1$ and not empty has at least $6$ letters.
3. The condition speaks of all reduced words that are $1$ in $G$. The proof writes each of them as a product of conjugates of words of $R^{\pm}$. So the kernel of $F(S) \to G$ is the normal closure of $R$.
:::

::: answer chk:hypg-subgroups
1. Let $v$ be the reduced word in the middle. It is not empty, and its first letter is not the inverse of its last one. So $u = xvx^{-1}$ and $u^{-1} = xv^{-1}x^{-1}$ have exactly the common beginning $x$. Hence $(u \mid u^{-1})_1 = |x|$, and $|u| = 2|x| + |v| > 2|x|$.
2. $E(a^2) = \langle a \rangle$. The group $E(a^2)$ contains $a$, and it is free, as a subgroup of a free group. Since $\langle a^2 \rangle$ has finite index in it, its rank is $1$. So it is $\langle c \rangle$ with $a = c^k$. In $\mathbb{Z}^2$, the quotient of $F(a, b)$ by its commutators, $a$ is not a multiple of another element. So $k = \pm 1$.
3. The maps commute exactly if $(2^k - 1)e = (2^l - 1)d$. A subgroup $\mathbb{Z}^2$ in which all $k$ are $0$ would lie in $\mathbb{Z}[\frac12]$. This is impossible, since any two of its elements have a common multiple that is not $0$, unless one of them is $0$. If some map has $k \neq 0$, then it has exactly one fixed point $u_0$. Each map that commutes with it also fixes $u_0$, so it is determined by its number $l$. So the subgroup is isomorphic to a subgroup of $\mathbb{Z}$.
:::

::: answer chk:hypg-ping-pong
1. No. $ab^{-1}a = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Its square is $-1$ and its fourth power is $1$. A free group has no such element.
2. In $\mathbb{Z}/2 * \mathbb{Z}/2 = \langle s, u \rangle$ the element $su$ generates a subgroup $\mathbb{Z}$ of index $2$. $\pi_1(M_2)$ has the quotient $\mathbb{Z}^4$ by its commutators. A group with a cyclic subgroup of finite index has no quotient $\mathbb{Z}^2$. So the third case holds, and $\pi_1(M_2)$ contains a free group of rank $2$.
:::

::: answer chk:hypg-boundary
1. A bounded space has no rays, so its boundary is empty. $\mathbb{Z} \times \mathbb{Z}/2$ is quasi-isometric to a line, so its boundary has two points.
2. Two different rays from $0$ go apart, so the set is the circle of directions. No geodesic ray stays at a bounded distance from the spiral, since the direction of the spiral never settles. The corollary needs a hyperbolic space, and the plane is not one.
3. The common beginning is $ab$. So the distance is $0$ for $t \leq 2$ and $2(t - 2)$ for $t \geq 2$.
:::

::: answer chk:hypg-common
1. $P_1(\mathbb{Z})$ is the line, with an edge between $n$ and $n + 1$. The largest simplices of $P_r(\mathbb{Z})$ are $\{ n, n + 1, \dots, n + r \}$, so the dimension is $r$.
2. The model chooses $3^5 = 243$ relators. There are $4 \cdot 3^9 = 78{,}732$ reduced words of length $10$.
:::

::: answer chk:hypg-computing
1. $\binom{65}{4} = 677{,}040$.
2. All four. The sums are $2$, $2$ and $4$, and half of the difference is $1$.
3. It returns the same word and the number $0$. No part has $5$ letters, and the word is reduced. So $aca^{-1}c^{-1} \neq 1$, and $a$ and $c$ do not commute.
:::

## Exercises

::: solution exr:hypg-cycle
Two points of the circle have at most the distance $3$. Let $p$ lie on the side $[x, y]$ of a triangle. Then $d(p, x) + d(p, y) = d(x, y) \leq 3$, so $p$ is within $\frac32$ of $x$ or of $y$. These two points lie on the other sides. So $\delta = \frac32$ is enough.

Now let $x = 0$ and $y = z = 3$. Take one half of the circle as $[x, y]$, the other half as $[z, x]$, and the point $3$ as $[y, z]$. The middle of $[x, y]$ has the distance $\frac32$ from the ends of this side, and all other points of the other half are farther away. So no smaller $\delta$ is possible.
:::

::: solution exr:hypg-three-words
The common beginning of $abba^{-1}$ and $aba$ is $ab$, so $(g \mid h)_1 = 2$. The word $k$ begins with $b$, so $(h \mid k)_1 = (g \mid k)_1 = 0$. The products at the two corners $1$ and $g$ add up to $|g| = 4$, so $(1 \mid h)_g = 2$.

By the definition, $g^{-1}h = ab^{-2}a^{-1}aba = ab^{-1}a$ has the length $3$. So $(g \mid h)_1 = \frac12(4 + 3 - 3) = 2$ and $(1 \mid h)_g = \frac12(4 + 3 - 3) = 2$.
:::

::: solution exr:hypg-two-words
Letters $2$ to $9$ of the first word are $b^{-1}cdc^{-1}d^{-1}aba^{-1}$. This is a cyclic conjugate of $aba^{-1}b^{-1}cdc^{-1}d^{-1}$: start at its fourth letter. We delete it and get $dd^{-1}$, which is empty. So the first word is $1$.

In the second word the letters $1$ to $7$ are $aba^{-1}b^{-1}cdc^{-1}$. The rest of the relator is $d^{-1}$, so they are equal to $d$. We get $d\,d\,c^{-1}d^{-1}$. This word is reduced and has only $4$ letters, so it has no part with $6$ letters of a relator. By @lem:hypg-surface-dehn the second word is not $1$.
:::

::: solution exr:hypg-four-groups
$\mathbb{Z}$ is free, so it is hyperbolic. $\mathbb{Z} \times \mathbb{Z}/2$ has the subgroup $\mathbb{Z}$ of index $2$. The inclusion is a quasi-isometry (@prop:qiso-first), so this group is hyperbolic by @cor:hypg-invariant. $\mathbb{Z}^2$ is not hyperbolic by @ex:hypg-lattice. If $x$ is an element of a basis of $F_2$ and $z$ generates $\mathbb{Z}$, then $\langle x, z \rangle \cong \mathbb{Z}^2$ is a subgroup of $F_2 \times \mathbb{Z}$. By @cor:hypg-no-plane this group is not hyperbolic.
:::

::: solution exr:hypg-tree-morse
If $p$ is in the image of $\gamma$, there is nothing to show. Else $T \setminus \{ p \}$ is not connected, and $\gamma(a)$ and $\gamma(b)$ lie in different components, since the only geodesic between them passes through $p$. Let $U$ be the component of $\gamma(a)$, and let $s$ be the supremum of all $t$ with $\gamma(t) \in U$. Let $\epsilon > 0$. Then there are $t \leq s \leq t'$ with $t' - t \leq \frac{\epsilon}{L}$, $\gamma(t) \in U$ and $\gamma(t') \notin U$. If $\gamma(s) \in U$, take $t = s$ and $t'$ a little larger. If not, take $t' = s$ and $t$ a little smaller. The geodesic from $\gamma(t)$ to $\gamma(t')$ passes through $p$, so
$$ d(\gamma(t), p) + d(p, \gamma(t')) = d(\gamma(t), \gamma(t')) \leq L(t' - t) + C \leq C + \epsilon . $$
One of the two numbers on the left is at most $\frac12(C + \epsilon)$.

*Example.* Let $C > 0$ and $T = \mathbb{R}$. Let $\gamma \colon [0, C] \to T$ be $0$ on $[0, \frac C2)$ and $C$ on $[\frac C2, C]$. All distances in $[0, C]$ and in the image are between $0$ and $C$, so $\gamma$ is a quasi-geodesic with the constants $(1, C)$. The point $p = \frac C2$ has the distance $\frac C2$ from the image.
:::

::: solution exr:hypg-finite-index
Let $H$ be a subgroup of finite index. By @prop:qiso-first, $H$ is finitely generated and the inclusion $H \to G$ is a quasi-isometry. A Cayley graph is quasi-isometric to its group with the word metric, so the Cayley graphs of $H$ and $G$ are quasi-isometric geodesic spaces. By @cor:hypg-invariant one is hyperbolic exactly if the other is. The projection $G \to G/N$ is also a quasi-isometry by @prop:qiso-first, and the same proof works.
:::

::: solution exr:hypg-bs
The two maps satisfy the relation, since $\frac nm \bigl( \frac mn u + m \bigr) = u + n$. So $BS(m, n)$ acts on $\mathbb{R}$, and $a^k$ acts by $u \mapsto u + k$. So $a$ has infinite order. Suppose that $BS(m, n)$ is a subgroup of a hyperbolic group.

If $m \neq n$, then $ta^mt^{-1} = a^n$ contradicts part 3 of @thm:hypg-centralizer.

If $m = n$, then $a^m$ and $t$ commute. Also $a \mapsto (1, 0)$ and $t \mapsto (0, 1)$ respects the relation, so it defines a homomorphism $BS(m, m) \to \mathbb{Z}^2$. It maps $a^{mi}t^j$ to $(mi, j)$. So $a^{mi}t^j = 1$ only for $i = j = 0$, and $\langle a^m, t \rangle \cong \mathbb{Z}^2$. This contradicts @cor:hypg-no-plane.
:::

::: solution exr:hypg-index
Here $a^n(x, y) = (x + 3ny, y)$ and $b^n(x, y) = (x, y + 3nx)$. Let $A$ be the set with $|x| > 1.4|y|$ and $B$ the set with $|y| > 1.4|x|$. They are disjoint. Let $(x, y) \neq (0, 0)$ not lie in $A$, and let $n \neq 0$. Then $y \neq 0$ and $|x + 3ny| \geq 3|y| - 1.4|y| > 1.4|y|$, so $a^n(x, y) \in A$. In the same way $b^n$ with $n \neq 0$ maps each vector $\neq 0$ outside $B$ into $B$. In particular the ping-pong lemma applies, and $a$ and $b$ are a basis of a free group $F$.

The index is infinite. Let $C$ be the set of the vectors $\neq 0$ outside $A \cup B$. Let $w \neq 1$ be a reduced word in $a$ and $b$. Its last power maps $C$ into $A$ or $B$, and each earlier power maps the set reached so far into the other one. So $w(C) \subseteq A \cup B$, and $w(C)$ is disjoint from $C$. For $n \geq 3$ the vector $v_n = (n, n + 1)$ lies in $C$, since $\frac{n+1}{n} \leq \frac43 < 1.4$. So $w(v_n) \neq v_m$ for all $w \in F \setminus \{ 1 \}$ and all $m, n \geq 3$.

The matrix $g_n = \begin{pmatrix} n & -1 \\ n + 1 & -1 \end{pmatrix}$ has determinant $1$ and maps $(1, 0)$ to $v_n$. If the index were finite, two of these matrices would lie in the same coset, so $g_m = wg_n$ with $w \in F$ and $m \neq n$. Then $w(v_n) = v_m \neq v_n$, so $w \neq 1$, a contradiction.
:::

::: solution exr:hypg-fixed-points
By @thm:hypg-centralizer the map $s \mapsto g^{\lfloor s \rfloor}$ is a quasi-geodesic on $\mathbb{R}$. Let $R$ be the number of @thm:hypg-morse for it. By @cor:hypg-rays there are rays $c_+$ and $c_-$ from $1$ such that each point of $c_{\pm}$ is within $R + 1$ of some $g^{\pm n}$ with $n \geq 0$, and conversely. Let $\xi_+$ and $\xi_-$ be their classes.

*They are different.* Suppose that $c_+$ and $c_-$ are equivalent. Then they are within $4\delta$ of each other, by @lem:hypg-rays. So each $g^n$ with $n \geq 0$ is within $2R + 2 + 4\delta$ of some $g^{-k}$ with $k \geq 0$, and $|g^{n + k}|$ is bounded for all $n$. This contradicts part 1 of @thm:hypg-centralizer.

*They are fixed.* Each point of $c_+$ is within $R + 1$ of some $g^n$. So the same point of $gc_+$ is within $R + 1$ of $g^{n+1}$, which has the distance $|g|$ from $g^n$. So $d(gc_+(t), c_+(t)) \leq 2R + 2 + |g|$ for all $t$. The same holds for $c_-$.

*There is no third one.* Let $\xi$ be a fixed point with $\xi \neq \xi_{\pm}$, and let $r$ be a ray from $1$ in the class $\xi$. We claim that the numbers $(r(s) \mid g^N)_1$ for $s \geq 0$ and $N \in \mathbb{Z}$ are bounded. If not, they are unbounded for the $N$ of one sign, say for $N > 0$. For each $t \geq 0$ choose $s$ and $N$ such that the product is at least $t$. By @lem:hypg-product $r(t)$ is within $4\delta$ of a point of $[1, g^N]$. This point is within $R$ of a power $g^n$ with $n \geq 0$, which is within $R + 1$ of a point of $c_+$. The bound does not depend on $t$. By @lem:hypg-rays, $r$ and $c_+$ are equivalent, so $\xi = \xi_+$, a contradiction.

Let $m$ be a bound for these products, let $\eta = 3\delta$, and fix $N$ with $|g^N| > 2m + 2\eta$. Let $s > 2m + 2\eta$. We apply @lem:hypg-broken to the points $r(s)$, $1$, $g^N$, $g^Nr(s)$. The product at $1$ is $(r(s) \mid g^N)_1 \leq m$. The product at $g^N$ is $(1 \mid g^Nr(s))_{g^N} = (g^{-N} \mid r(s))_1 \leq m$. So
$$ d(r(s), g^Nr(s)) \geq 2s + |g^N| - 4(m + \eta) . $$
This tends to $\infty$ for $s \to \infty$. But $g^N\xi = \xi$, so the rays $r$ and $g^Nr$ are equivalent, and this distance is bounded. This is a contradiction.
:::

::: solution exr:hypg-free-product
Let $G = A * B$ with the generating set $S$ of all elements $\neq 1$ of $A$ and $B$. We use the simple Cayley graph (Section 1.3), with one edge between two neighbours. The distances between elements are the same, so it is quasi-isometric to the Cayley graph and has the same boundary. Each $g \in G$ is in exactly one way a product $s_1s_2 \cdots s_n$ of elements of $S$ that lie in $A$ and $B$ by turns, and $|g| = n$.

*$G$ is hyperbolic.* For $g, h \in G$ let $p$ be the number of factors in the longest common beginning. In $g^{-1}h$ these factors cancel. The next two factors lie in different groups, or one of them is missing, or both lie in one group and give one factor of $g^{-1}h$. So $|g^{-1}h|$ is $|g| + |h| - 2p$ or $|g| + |h| - 2p - 1$, and $(g \mid h)_1$ is $p$ or $p + \frac12$. If $g, h$ have a common beginning with $p$ factors and $h, k$ one with $q$ factors, then $g, k$ have one with $\min(p, q)$ factors. So @eq:hypg-four-points holds at $1$ with $\eta = \frac12$ for all elements of $G$, and by left multiplication at each element. Each point of the Cayley graph is within $\frac12$ of an element. If we move the points by at most $\frac12$, each distance changes by at most $1$ and each product by at most $\frac32$. So @eq:hypg-four-points holds in the Cayley graph with $\eta = \frac12 + 3$. By @prop:hypg-four-points it is hyperbolic.

*The rays.* A ray $c$ from $1$ passes through elements $c(n)$ with $|c(n)| = n$. So $c$ is the same as an infinite sequence $s_1, s_2, \dots$ in $S$ with elements of $A$ and $B$ by turns. If two sequences agree in exactly $p$ terms at the beginning, then the distance of $c(n)$ and $c'(n)$ is at least $2n - 2p - 1$, so the rays are not equivalent. So $\pi \colon \mathcal{R}_1 \to \partial G$ is a continuous bijection from a compact space to a Hausdorff space, and it is a homeomorphism (@thm:tcpt-homeomorphism). In $\mathcal{R}_1$ sequences converge exactly if each term is constant after some time.

*The Cantor set.* Let $q = (|A| - 1)(|B| - 1)$. By the hypothesis $q \geq 2$. In a sequence that begins with an element of $A$ we take the terms in pairs. There are $q$ possible pairs, and each sequence of pairs occurs. Code the pairs by $0, 10, 110, \dots, 1 \cdots 10, 1 \cdots 11$. As in @ex:hypg-boundaries this gives a homeomorphism to $\{ 0, 1 \}^{\mathbb{N}}$. The same holds for the sequences that begin with an element of $B$. Write one more $0$ or $1$ at the beginning for the two cases. So $\partial G \cong \{ 0, 1 \}^{\mathbb{N}}$, which is a Cantor set (@thm:tych-cantor-cube).
:::

::: solution exr:hypg-conjugacy
Let $x$ be a shortest element with $u = x^{-1}vx$, let $n = |x|$, and let $M = \max(|u|, |v|)$. Let $t \mapsto x(t)$ be a geodesic from $1$ to $x$. Then $t \mapsto vx(t)$ is a geodesic from $v$ to $vx = xu$.

*The two geodesics stay together.* We show $d(x(t), vx(t)) \leq c$ for $0 \leq t \leq n$. In the quadrilateral $1, x, xu, v$ the point $x(t)$ is within $2\delta$ of a point $w$ on another side.

- Let $w = vx(t')$. Since $|x(t)| = t$ and $|vx(t')|$ differs from $t'$ by at most $|v|$, we have $|t - t'| \leq |v| + 2\delta$. So $d(x(t), vx(t)) \leq 2\delta + |v| + 2\delta \leq c$.
- Let $w \in [1, v]$. Then $t \leq |v| + 2\delta$, and $d(x(t), vx(t)) \leq t + |v| + t \leq 3|v| + 4\delta \leq c$.
- Let $w \in [x, xu]$. Then $n - t \leq |u| + 2\delta$, and in the same way the distance is at most $2(n - t) + |u| \leq c$.

*Counting.* For $t = 0, 1, \dots, n$ the elements $x(t)^{-1}vx(t)$ lie in $B(c)$. Suppose that two of them are equal, for $y = x(t)$ and $z = x(t')$ with $t < t'$. Then $x' = yz^{-1}x$ satisfies
$$ x'^{-1}vx' = x^{-1}z(y^{-1}vy)z^{-1}x = x^{-1}z(z^{-1}vz)z^{-1}x = u , $$
and $|x'| \leq t + (n - t') < n$, a contradiction. So $n + 1$ is at most the number of elements of $B(c)$.

*The algorithm.* The group, $\delta$ and a Dehn presentation are fixed. Let two words be given, and let $M$ be the larger number of letters. The ball $B(4\delta + 3M)$ has at most $N = \sum_{i \leq 4\delta + 3M} (2|S|)^i$ elements. For each word $x$ of at most $N$ letters test with @alg:hypg-dehn-algorithm if $x^{-1}vxu^{-1} = 1$. If no $x$ passes, the elements are not conjugate. If $u$ and $v$ are not of the least length for their elements, the bound is still right, since $M$ got larger.
:::

::: solution exr:hypg-cone-types
1. Let $T(g)$ be the set of all $h \in B(k)$ with $|gh| < |g|$, and let $T(g) = T(g')$. We show by induction on $|h|$: if $h$ is in the cone type of $g$, then it is in the cone type of $g'$. By symmetry the cone types are then equal. For $h = 1$ this is true. Let $h = h_1s$ with $|h_1| = |h| - 1$ and $s \in S^{\pm1}$. From $|gh| = |g| + |h|$ we get $|gh_1| = |g| + |h_1|$. So by induction $|g'h_1| = |g'| + |h_1|$. Suppose that $h$ is not in the cone type of $g'$. Then $|g'h| \leq |g'| + |h| - 1$, and $|g'h| \geq |g'h_1| - 1 \geq |g'| - 1$.

Let $p$ be the element with $|p| = |g'| - 1$ on a geodesic $\sigma$ from $1$ to $g'h$. (For $g' = 1$ all $h$ are in the cone type.) Then $d(p, g'h) \leq |h|$. The element $g'$ lies on a geodesic from $1$ to $g'h_1$. This is a side of a triangle with the other sides $\sigma$ and an edge from $g'h_1$ to $g'h$. So $g'$ is within $\delta + 1$ of a point $q \in \sigma$. Then $|q|$ and $|g'|$ differ by at most $\delta + 1$, so $d(q, p) \leq \delta + 2$ and $d(g', p) \leq 2\delta + 3 \leq k$. So $f = g'^{-1}p$ is in $T(g') = T(g)$. Hence $|gf| < |g|$, and
$$ |gh| \leq |gf| + |f^{-1}h| < |g| + d(p, g'h) \leq |g| + |h| . $$
This contradicts $|gh| = |g| + |h|$. The ball $B(k)$ is finite, so there are finitely many sets $T(g)$ and finitely many cone types.

2. *Minimal words.* Add to the letters $S^{\pm1}$ a letter $e$ with the value $1$. Order the letters such that $e$ is the first, and order words of equal length as in a dictionary. Write $w'$ for words with all letters, and $w$ for words without $e$. Call $w$ minimal if there is no $w' < w$ with the same length and the same value. If $w$ is not geodesic, then we can write some letters $e$ in front of a shorter word, and $w$ is not minimal. So the minimal words are the geodesic words that are the first ones among all geodesic words with their value. Each element $g$ has exactly one minimal word, and its length is $|g|$. Each beginning of a minimal word is minimal, since we could replace the beginning. So $s_n$ is the number of minimal words of length $n$.

*The states.* Write $w(i)$ for the value of the first $i$ letters of $w$. Let $K \geq 4\delta + 6$ be an integer. For a word $w$ of length $n$ let $E(w)$ be the set of all $h \in B(K)$ for which there is a word $w' < w$ of length $n$ with the value $w(n)h$ and with $d(w(i), w'(i)) \leq K$ for all $i \leq n$. For the empty word this set is empty. We have $w's' < ws$ exactly if $w' < w$, or $w' = w$ and $s' < s$. So
$$ E(ws) = B(K) \cap \bigl( \{ s^{-1}hs' : h \in E(w), \; s' \text{ a letter} \} \cup \{ s^{-1}s' : s' < s \} \bigr) . $$
So $E(ws)$ depends only on $E(w)$ and $s$.

*Claim: let $w$ be minimal of length $n$ and let $s \neq e$ be a letter. Then $ws$ is minimal exactly if $1 \notin E(ws)$.* If $1 \in E(ws)$, then $ws$ is not minimal by the definition. Let $ws$ not be minimal, and let $v$ be the minimal word with the value of $ws$. Then $n - 1 \leq \ell(v) \leq n + 1$. Write $j = n + 1 - \ell(v)$ letters $e$ in front of $v$ to get a word $w'$ of length $n + 1$. We have $w' < ws$: for $j > 0$ since the first letter of $ws$ is not $e$, and for $j = 0$ since then $ws$ is geodesic and $v$ is the first geodesic word. We must show that the two paths stay within $K$. The words $w$ and $v$ are geodesic, and their ends have the distance $1$. So $(w(n) \mid v(\ell(v)))_1 \geq \frac12(n + n - 1 - 1) = n - 1$. By @lem:hypg-product $d(w(i), v(i)) \leq 4\delta$ for $i \leq n - 1$. For $i = n$ and $n + 1$ each path makes at most two more steps, and the letters $e$ shift the time by at most $2$. So $d((ws)(i), w'(i)) \leq 4\delta + 4 + 2 \leq K$ for all $i$, and $1 \in E(ws)$.

*The series.* The machine starts with the state $\emptyset$. In the state $E$ it reads a letter $s \neq e$ and computes the next set $E'$ by the formula. If $1 \in E'$, it stops. By the claim it reads exactly the minimal words to the end. The states are subsets of $B(K)$, so there are finitely many. Let $M$ be the matrix in which the entry for the states $E$ and $E'$ is the number of letters that lead from $E$ to $E'$. Then $s_n$ is the sum of the entries of $M^n$ in the row of $\emptyset$. So $\sum_n s_nt^n$ is the sum of the entries of $(1 - tM)^{-1}$ in this row. By Cramer's rule each entry is a rational function with the denominator $\det(1 - tM)$, which is $1$ for $t = 0$.

For $F_2$ and a basis we have $s_n = 4 \cdot 3^{n-1}$ for $n \geq 1$, and the series is $\frac{1 + t}{1 - 3t}$.
:::

::: solution exr:hypg-octagon-constant
The program gives $0$ for $B(1)$ with $9$ points and for $B(2)$ with $65$ points. So each four points give it. These balls have the distances of a tree: a reduced word with at most $4$ letters is geodesic, since no reduced word with fewer than $8$ letters is $1$, except the empty one.

For $B(3)$ the program gives $\eta = 2$. It checks $\binom{457}{4} \approx 1.8 \cdot 10^9$ sets of four points, in a few minutes. Take the eight octagons around one corner of the tiling. Their centres form a cycle of length $8$ in the Cayley graph. Number them by $-3, -2, \dots, 4$ such that the number $0$ is the element $1$. The points $-3, -1, 1, 3$ lie in $B(3)$. Neighbours among them have the distance $2$, and the two opposite pairs have the distance $4$. The three sums are $4$, $4$ and $8$, so $\eta \geq 2$.

For the whole group $\Gamma$ these numbers give only the lower bound $\eta \geq 2$. No finite ball gives an upper bound. That some $\eta$ works for all of $\Gamma$ follows from @thm:qiso-octagon and @cor:hypg-invariant.
:::

::: solution exr:hypg-lean-sinh
By the definition $\sinh x = \frac12(e^x - e^{-x})$. For $x = \log(1 + \sqrt2)$ this is $\frac12 \bigl( 1 + \sqrt2 - \frac{1}{1 + \sqrt2} \bigr)$, and $\frac{1}{1 + \sqrt2} = \sqrt2 - 1$.

```lean
import Mathlib

example : Real.sinh (Real.log (1 + √2)) = 1 := by
  have h : (0 : ℝ) < 1 + √2 := by positivity
  have h2 : √2 * √2 = (2 : ℝ) := Real.mul_self_sqrt (by norm_num)
  rw [Real.sinh_eq, Real.exp_neg, Real.exp_log h]
  field_simp
  linarith
```
:::
