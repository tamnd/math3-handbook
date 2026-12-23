---
title: Subgroups of a hyperbolic group
---

In this section $G$ is a $\delta$-hyperbolic group for a finite generating set $S$, with the word metric $d(g, h) = |g^{-1}h|$. The geometry of its Cayley graph restricts which subgroups are possible.

## Finite subgroups

A finite group of motions of the plane fixes a point, the centre of a disc of least radius around an orbit. In a hyperbolic space such a centre is not unique, but the possible centres are close to each other.

::: lemma lem:hypg-quasi-centre (The quasi-centre)
Let $X$ be $\delta$-hyperbolic, and let $Y \subseteq X$ be bounded and not empty. Let $r_Y$ be the infimum of all $r$ such that $Y \subseteq B(x, r)$ for some $x \in X$. For $\epsilon > 0$ the set $C_\epsilon(Y) = \{ x \in X : Y \subseteq B(x, r_Y + \epsilon) \}$ is not empty, and any two of its points have a distance of at most $4\delta + 2\epsilon$.
:::

::: proof
Let $x, x' \in C_\epsilon(Y)$, and let $m$ be the midpoint of $[x, x']$. Let $y \in Y$. Then $m$ is within $\delta$ of a point $u$ of $[x, y]$ or $[x', y]$, say of $[x, y]$. So $d(x, u) \geq \frac12 d(x, x') - \delta$ and
$$ d(m, y) \leq \delta + d(x, y) - d(x, u) \leq r_Y + \epsilon + 2\delta - \tfrac12 d(x, x') . $$
This holds for all $y$, and no ball of radius less than $r_Y$ contains $Y$. So $\epsilon + 2\delta - \frac12 d(x, x') \geq 0$.
:::

::: theorem thm:hypg-finite-subgroups (Finite subgroups)
Each finite subgroup of $G$ is conjugate to a subgroup inside the ball $B(4\delta + 1)$. So $G$ has only finitely many conjugacy classes of finite subgroups.
:::

::: proof
Let $H$ be a finite subgroup, let $\epsilon > 0$, and let $x$ be a point of $C_\epsilon(H)$ in the Cayley graph. For $h \in H$ we have $hH = H$, so $hx \in C_\epsilon(H)$ too, and $d(x, hx) \leq 4\delta + 2\epsilon$. Let $g$ be a vertex with $d(g, x) \leq \frac12$. Then $|g^{-1}hg| = d(g, hg) \leq 4\delta + 2\epsilon + 1$. Lengths are integers, so for small $\epsilon$ we get $|g^{-1}hg| \leq 4\delta + 1$. This holds for all $h \in H$. The ball is finite, so it contains only finitely many subgroups.
:::

For a free group we may take $\delta = 0$, and $B(1)$ contains no finite subgroup but $\{ 1 \}$. This shows again that a free group has no torsion.

## Elements of infinite order

A path that is made of long geodesic pieces and never turns back too much makes steady progress. We write this with Gromov products.

::: lemma lem:hypg-broken (Broken geodesics)
Let $X$ be a metric space that satisfies @eq:hypg-four-points with $\eta$ at each base point. Let $m \geq 0$ and let $x_0, \dots, x_n \in X$ be points with $n \geq 1$, with $d(x_{i-1}, x_i) > 2m + 2\eta$ for $1 \leq i \leq n$ and with $(x_{i-1} \mid x_{i+1})_{x_i} \leq m$ for $1 \leq i < n$. Then
$$ d(x_0, x_n) \geq \sum_{i=1}^n d(x_{i-1}, x_i) - 2(n - 1)(m + \eta) > 0 . $$
:::

::: proof
We show $(x_0 \mid x_{i+1})_{x_i} \leq m + \eta$ for $1 \leq i < n$ by induction on $i$. For $i = 1$ this is given. Let it hold for $i - 1$. Since the products at two corners of a triangle add up to the side between them,
$$ (x_0 \mid x_{i-1})_{x_i} = d(x_{i-1}, x_i) - (x_0 \mid x_i)_{x_{i-1}} > m + \eta . $$
By @eq:hypg-four-points $m \geq (x_{i-1} \mid x_{i+1})_{x_i} \geq \min\bigl( (x_{i-1} \mid x_0)_{x_i}, (x_0 \mid x_{i+1})_{x_i} \bigr) - \eta$. The first of the two numbers is larger than $m + \eta$, so the second one is at most $m + \eta$. This is the claim for $i$. It says that $d(x_0, x_{i+1}) \geq d(x_0, x_i) + d(x_i, x_{i+1}) - 2(m + \eta)$. The sum over $i$ gives the result.
:::

Let us call $u \in G$ straight if $|u| > 2(u \mid u^{-1})_1 + 6\delta$. For the points $x_i = u^i$ we have $(u^{i-1} \mid u^{i+1})_{u^i} = (u^{-1} \mid u)_1$. By @prop:hypg-four-points we may take $\eta = 3\delta$ in the lemma. So a straight $u$ satisfies
$$ |u^n| \geq n \bigl( |u| - 2(u \mid u^{-1})_1 - 6\delta \bigr) \qquad \text{for } n \geq 1 , $$ {#eq:hypg-straight}
and it has infinite order.

::: proposition prop:hypg-infinite-order (Elements of infinite order)
Let $G$ be infinite and $\delta$-hyperbolic. Then $G$ has a straight element, so an element of infinite order.
:::

::: proof
Let $\eta = 3\delta$, and let $n \geq 1$ be an integer with $n > 5\eta$. Since $G$ is infinite and balls are finite, some element has the length $2n$. Write it as a geodesic word, and let $g^{-1}$ be the value of the first half and $h$ the value of the second half. Then $|g| = |h| = n$ and $|g^{-1}h| = 2n$, so $(g \mid h)_1 = 0$. All products in this proof are at $1$.

Suppose that $g$ and $h$ are not straight. Then $(g \mid g^{-1}) \geq \frac n2 - \eta > \eta$, and the same holds for $h$. From
$$ 0 = (g \mid h) \geq \min\bigl( (g \mid g^{-1}), (g^{-1} \mid h) \bigr) - \eta $$
we get $(g^{-1} \mid h) \leq \eta$, and in the same way $(g \mid h^{-1}) \leq \eta$. We show that $v = gh$ is straight. First, $|v| = d(g^{-1}, h) = 2n - 2(g^{-1} \mid h) \geq 2n - 2\eta$. Next,
$$ (v \mid g) = \tfrac12 \bigl( |v| + n - |h| \bigr) \geq n - \eta , \qquad (v^{-1} \mid h^{-1}) = \tfrac12 \bigl( |v| + n - |g| \bigr) \geq n - \eta . $$
From $\eta \geq (g \mid h^{-1}) \geq \min( (g \mid v), (v \mid h^{-1}) ) - \eta$ and $n - \eta > 2\eta$ we get $(v \mid h^{-1}) \leq 2\eta$. From $2\eta \geq (v \mid h^{-1}) \geq \min( (v \mid v^{-1}), (v^{-1} \mid h^{-1}) ) - \eta$ and $n - \eta > 3\eta$ we get $(v \mid v^{-1}) \leq 3\eta$. So
$$ |v| \geq 2n - 2\eta > 8\eta \geq 2(v \mid v^{-1}) + 2\eta . $$
:::

There are infinite groups with finitely many generators in which each element has finite order. Chapter 12 constructs one. By the proposition such a group is never hyperbolic.

## Centralizers

For $g \in G$ of infinite order let
$$ E(g) = \{ x \in G : xg^mx^{-1} = g^n \text{ for some integers } m, n \neq 0 \} . $$
This is a subgroup: if $xg^mx^{-1} = g^n$ and $yg^py^{-1} = g^q$, then $xyg^{mp}(xy)^{-1} = xg^{mq}x^{-1} = g^{nq}$. It contains the centralizer of $g$, the elements $x$ with $xgx^{-1} = g$.

::: theorem thm:hypg-centralizer (Centralizers in hyperbolic groups)
Let $G$ be a hyperbolic group and $g \in G$ an element of infinite order.

1. The map $n \mapsto g^n$ is a quasi-isometric embedding $\mathbb{Z} \to G$.
2. $\langle g \rangle$ has finite index in $E(g)$, so also in the centralizer of $g$.
3. If $xg^mx^{-1} = g^n$ with $x \in G$ and $m, n \neq 0$, then $|m| = |n|$.
:::

::: proof
1. We have $|g^n| \leq |n||g|$. If $u = g^p$ is straight for some $p \geq 1$, then @eq:hypg-straight gives a number $\epsilon_0 > 0$ with $|g^{pj}| \geq \epsilon_0 |j|$, and for $n = pj + i$ with $0 \leq i < p$ we get $|g^n| \geq \epsilon_0|j| - p|g|$. This is what we want.

Suppose that no $g^p$ with $p \geq 1$ is straight. Let $k$ be the number of elements of $B(8\delta)$, let $K$ be the largest of $|g^0|, |g^1|, \dots, |g^k|$, and let $t$ be the integer with $K + 2\delta < t \leq K + 2\delta + 1$. The powers of $g$ are different, so some $\ell = |g^N|$ with $N \geq 1$ is larger than $4K + 14\delta + 2$. Let $c \colon [0, \ell] \to \mathrm{Cay}(G, S)$ be a geodesic from $1$ to $g^N$.

*$g^N$ folds the geodesic.* The path $s \mapsto g^{-N}c(\ell - s)$ is a geodesic from $1$ to $g^{-N}$. Since $g^N$ is not straight, $(g^N \mid g^{-N})_1 \geq \frac{\ell}{2} - 3\delta$. By @lem:hypg-product
$$ d\bigl( g^Nc(s), c(\ell - s) \bigr) \leq 4\delta \qquad \text{for } 0 \leq s \leq \tfrac{\ell}{2} - 3\delta . $$

*$g^j$ shifts it only a little.* Let $0 \leq j \leq k$. The geodesic $g^jc$ goes from $g^j$ to $g^{N+j}$, and $d(1, g^j)$ and $d(g^N, g^{N+j})$ are both $|g^j| \leq K$. In the quadrilateral $1, g^N, g^{N+j}, g^j$ the point $c(t)$ is within $2\delta$ of another side. It is not one of the two short sides, since their points are within $K$ of $1$ or of $g^N$, and $K + 2\delta < t < \ell - K - 2\delta$. So $d(c(t), g^jc(t')) \leq 2\delta$ for some $t'$, and $|t' - t| \leq K + 2\delta$. So $0 \leq t' \leq 2K + 4\delta + 1 \leq \frac{\ell}{2} - 3\delta$. Now apply $g^N$, which commutes with $g^j$, and the first step for $t$ and $t'$. This gives
$$ d\bigl( c(\ell - t), g^jc(\ell - t') \bigr) \leq 4\delta + 2\delta + 4\delta = 10\delta . $$
The distance from $c(t)$ to $c(\ell - t)$ is $\ell - 2t$, and from $g^jc(t')$ to $g^jc(\ell - t')$ it is $\ell - 2t'$. These differ by at most $12\delta$, so $|t - t'| \leq 6\delta$ and $d(c(t), g^jc(t)) \leq 8\delta$.

*The contradiction.* Since $t$ is an integer, $c(t)$ is an element $v \in G$. The $k + 1$ different elements $v^{-1}g^jv$ with $0 \leq j \leq k$ all lie in $B(8\delta)$, which has only $k$ elements.

2. By part 1 the map $s \mapsto g^{\lfloor s \rfloor}$ on $\mathbb{R}$ is a quasi-geodesic. Let $R$ be the number of @thm:hypg-morse for it. Let $xg^mx^{-1} = g^n$ with $m, n \neq 0$. For $j = mi + r$ with $0 \leq r < |m|$ we have $xg^{mi} = g^{ni}x$. So $xg^j$ is within $T = |x| + |m||g|$ of $g^{ni}$. For $i \geq 1$ let $\sigma$ be a geodesic from $xg^{-i}$ to $xg^i$, and let $g^a$ and $g^b$ be powers of $g$ within $T$ of its ends. Some point $u \in \sigma$ is within $R$ of $x$, and $u$ is within $2\delta$ of one of the three other sides of the quadrilateral $xg^{-i}, xg^i, g^b, g^a$. For large $i$ the points $xg^{\pm i}$ are so far from $x$ that this side is $[g^a, g^b]$. Each point of it is within $R$ of a power of $g$. So $d(x, \langle g \rangle) \leq 2R + 2\delta$. So $x = g^ay$ for some $a$ and some $y \in B(2R + 2\delta)$, and each coset $\langle g \rangle x$ in $E(g)$ meets one finite ball, and there are finitely many cosets.

3. The group $E(g)$ acts on the finite set of the cosets $y\langle g \rangle$ in it. The kernel is a normal subgroup of finite index inside $\langle g \rangle$. So it is $\langle g^p \rangle$ for some $p \geq 1$. For $x \in E(g)$ the element $xg^px^{-1}$ generates it too, so it is $g^p$ or $g^{-p}$. Hence $g^{np} = xg^{mp}x^{-1} = g^{\pm mp}$, and $n = \pm m$.
:::

::: corollary cor:hypg-no-plane (No planes)
A hyperbolic group has no subgroup isomorphic to $\mathbb{Z}^2$.
:::

::: proof
Let $g$ and $h$ generate a subgroup isomorphic to $\mathbb{Z}^2$. It lies in the centralizer of $g$, and $\langle g \rangle$ has infinite index in it. This contradicts part 2 of the theorem.
:::

::: example ex:hypg-not-hyperbolic (Two groups that are not hyperbolic)
1. In the Heisenberg group $H(\mathbb{Z})$ the elements $x$ and $z$ generate a subgroup isomorphic to $\mathbb{Z}^2$. So $H(\mathbb{Z})$ is not hyperbolic. Part 1 of the theorem gives a second reason: $|z^k| \leq 4\sqrt{k} + 4$ by @prop:wmet-heisenberg-centre.
2. In $BS(1, 2)$ we have $tat^{-1} = a^2$, and $a$ has infinite order (@prop:wmet-bs-normal). By part 3 of the theorem, $BS(1, 2)$ is not hyperbolic, and it is not a subgroup of a hyperbolic group. This group has no subgroup $\mathbb{Z}^2$, as @chk:hypg-subgroups asks you to show.
:::

::: check chk:hypg-subgroups
1. Show that each element $u \neq 1$ of a free group is straight for a basis and $\delta = 0$. Write its reduced word as $xvx^{-1}$ with the longest possible $x$.
2. Find $E(g)$ for $g = a^2$ in $F(a, b)$.
3. Two maps $u \mapsto 2^ku + d$ and $u \mapsto 2^lu + e$ commute. Show that $BS(1, 2)$ has no subgroup isomorphic to $\mathbb{Z}^2$.
:::
