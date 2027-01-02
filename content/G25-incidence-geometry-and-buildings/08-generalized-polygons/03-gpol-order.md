---
title: Apartments, projections and the order
---

In this section we prove the basic facts about weak generalized polygons. Any two elements lie in a common apartment. Two elements at the largest distance $n$ have equally many neighbours. In a thick polygon this gives two numbers $s$ and $t$, the order, and from the order we count the points and the lines of a finite polygon. All proofs use @lem:gpol-paths.

## Opposite elements and apartments

::: definition def:gpol-opposite (Opposite elements) {lean="none: this library has not stated it yet"}
Two elements $x$ and $y$ of a weak generalized $n$-gon are **opposite elements**, or opposite, if $d(x, y) = n$.
:::

On a path, points and lines alternate. So if $n$ is odd, two opposite elements are a point and a line. If $n$ is even, they are two points or two lines. In a projective plane, a point and a line are opposite if the point is not on the line. In the quadrangle of @sec:gpol-opening, two points are opposite if they are pairs with one common letter, and two lines are opposite if they are splittings with no common pair. By @lem:gpol-far each element has an opposite element.

Recall from @sec:gpol-definition that an apartment is a subgraph that is a cycle of length $2n$. On an apartment $c_0, \dots, c_{2n - 1}$, with indices modulo $2n$, the distance in the graph between $c_i$ and $c_{i + k}$ is $k$ for $0 \le k \le n$. Indeed, $c_i, c_{i + 1}, \dots, c_{i + k}$ is a path without return of length $k \le n$, and part 3 of @lem:gpol-paths applies. So each vertex of an apartment has exactly one opposite vertex on it.

::: proposition prop:gpol-apartment (Apartments) {lean="none: this library has not stated it yet"}
Let $\mathcal{G}$ be a weak generalized $n$-gon.

1. Each path without return of length $n$ lies in an apartment.
2. Any two elements lie in a common apartment.
:::

::: proof
1. Let $P = x_0, x_1, \dots, x_n$ be a path without return, and let $x = x_0$ and $y = x_n$. By part 3 of @lem:gpol-paths, $d(x, y) = n$. By @lem:gpol-far the element $x$ has a neighbour $z_1 \ne x_1$. The distance $d(z_1, y)$ differs from $d(x, y) = n$ by exactly $1$, since the graph has no edge between two elements of the same kind. It is at most $n$, so it is $n - 1$. Take a shortest path $z_1, z_2, \dots, z_n = y$ from $z_1$ to $y$, and put $z_0 = x$. Then $Q = z_0, z_1, \dots, z_n$ is a path of length $n = d(x, y)$ from $x$ to $y$, so it is a shortest path, and $Q \ne P$ since $z_1 \ne x_1$.

    We show that $P$ and $Q$ have no common vertex other than $x$ and $y$. Let $x_i = z_j$ with $0 < i < n$ and $0 < j < n$. A part of a shortest path is a shortest path, so $d(x, x_i) = i$ and $d(x, z_j) = j$. So $i = j$. Then $x_0, \dots, x_i$ and $z_0, \dots, z_i$ are two paths of length $i < n$ from $x$ to $x_i$. By part 3 of @lem:gpol-paths they are equal, so $x_1 = z_1$. This is false. So the sequence
    $$ x_0, \ x_1, \ \dots, \ x_n = z_n, \ z_{n - 1}, \ \dots, \ z_1 $$
    has $2n$ different vertices. Consecutive vertices are neighbours, and so are $z_1$ and $x_0$. So it is an apartment, and it contains $P$.
2. Let $x$ and $y$ be elements, with $d = d(x, y) \le n$, and take a shortest path $x = x_0, \dots, x_d = y$. We extend it step by step to a path without return of length $n$. Let $x_0, \dots, x_k$ be built, with $k < n$. If $k = 0$, let $x_1$ be any neighbour of $x_0$. If $k \ge 1$, then $x_k$ has a neighbour other than $x_{k - 1}$, by @lem:gpol-far, and we take it as $x_{k + 1}$. The result is a path without return of length $n$ that contains $x$ and $y$. By part 1 it lies in an apartment.
:::

So a weak generalized $n$-gon is covered by copies of the ordinary $n$-gon, and any two elements see each other inside one copy. Tits first defined these geometries in an appendix of a paper on triality [@tits1959, §11.1]. His definition asks that any two elements are joined by a path of length at most $n$, and by at most one path without return of length less than $n$. By @lem:gpol-paths our weak polygons satisfy it. The notes of this chapter compare the definitions.

## Projections

::: figure fig:gpol-projection {fig=g25-gpol-projection width=0.8}
The projection between two opposite lines of the quadrangle of @sec:gpol-opening. The lines $\{12, 34, 56\}$ and $\{13, 25, 46\}$ have no common point, so they are opposite. For each point of the first line there is exactly one point of the second line at distance $2$ from it, and the three dashed lines join these points.
:::

Let $x$ and $y$ be opposite. Start on an edge at $x$, at a neighbour $x'$ of $x$. There is exactly one way to walk to $y$ in $n - 1$ steps, and it arrives at $y$ along one edge, from a neighbour $y'$ of $y$. So each neighbour of $x$ points to one neighbour of $y$. @fig:gpol-projection shows this for two opposite lines of the quadrangle of @sec:gpol-opening.

::: lemma lem:gpol-projection (Projection) {lean="none: this library has not stated it yet"}
Let $x$ and $y$ be opposite elements of a weak generalized $n$-gon. For each neighbour $x'$ of $x$ there is exactly one neighbour $y'$ of $y$ with $d(x', y') = n - 2$. We write $y' = \pi(x')$. The map $\pi$ is a bijection from the set of the neighbours of $x$ onto the set of the neighbours of $y$. Its inverse maps each neighbour $y'$ of $y$ to the only neighbour $x'$ of $x$ with $d(x', y') = n - 2$.
:::

::: proof
Let $x'$ be a neighbour of $x$. As in the proof of @prop:gpol-apartment, $d(x', y) = n - 1$. By part 3 of @lem:gpol-paths there is exactly one path of length $n - 1$ from $x'$ to $y$. Let $y'$ be its vertex before $y$. Then $y'$ is a neighbour of $y$, and $d(x', y') = n - 2$, since a part of a shortest path is a shortest path. Let $y''$ be a second neighbour of $y$ with $d(x', y'') = n - 2$. A shortest path from $x'$ to $y''$, followed by $y$, is a path of length $n - 1$ from $x'$ to $y$. Its vertex before $y$ is $y'' \ne y'$, so it is a second path of length $n - 1$ from $x'$ to $y$. This is not possible. So $y'$ is unique.

The elements $y$ and $x$ are opposite too, so the same rule from $y$ gives a map $\rho$ from the neighbours of $y$ to the neighbours of $x$. If $y' = \pi(x')$, then $x'$ is a neighbour of $x$ with $d(x', y') = n - 2$, so $\rho(y') = x'$ by the uniqueness. So $\rho(\pi(x')) = x'$, and in the same way $\pi(\rho(y')) = y'$. So $\pi$ is a bijection, and $\rho$ is its inverse.
:::

Tits calls $\pi$ a perspectivity [@tits1959, §11.2]. For $n = 2$ the map $\pi$ is the identity: each point lies on each line, and $d(x', y') = 0$ means $y' = x'$. The projection has a first consequence at once: opposite elements have equally many neighbours. In the figure, the two lines have three points each. A second consequence is a test for thickness. A thick weak polygon contains a cycle that is a little longer than an apartment.

::: proposition prop:gpol-thick (Thickness by a long cycle) {lean="none: this library has not stated it yet"}
A weak generalized $n$-gon is thick if and only if its incidence graph has a cycle of length $2n + 2$.
:::

::: proof
Let $\mathcal{G}$ be thick. Take an apartment $C = c_0, c_1, \dots, c_{2n - 1}$. The vertex $c_0$ has a neighbour $u$ other than $c_1$ and $c_{2n - 1}$. This $u$ is not on $C$. Indeed, if $u = c_j$ with $2 \le j \le 2n - 2$, then $c_0, c_1, \dots, c_j$ is a cycle of length $j + 1 < 2n$. The path $u, c_0, c_1, \dots, c_{n - 1}$ is without return and has length $n$, so $d(u, c_{n - 1}) = n$ by @lem:gpol-paths. Let $\pi$ be the projection of @lem:gpol-projection from the neighbours of $u$ to the neighbours of $c_{n - 1}$. Then $\pi(c_0) = c_{n - 2}$, since $d(c_0, c_{n - 2}) = n - 2$ on the apartment. The vertex $c_{n - 1}$ has a neighbour $w$ other than $c_{n - 2}$ and $c_n$. Let $u' = \pi^{-1}(w)$. Then $u' \ne c_0$, since $\pi(c_0) \ne w$.

The path from $u$ to $u'$, then a shortest path from $u'$ to $w$, then the edge to $c_{n - 1}$, has the length $1 + (n - 2) + 1 = n = d(u, c_{n - 1})$. So it is a shortest path $u = g_0, g_1 = u', \dots, g_{n - 1} = w, g_n = c_{n - 1}$. Let $R$ be the path $c_0, g_0, g_1, \dots, g_n$. It has length $n + 1$ and it is without return, since $g_1 = u' \ne c_0$. So by part 1 of @lem:gpol-paths its vertices are different, as $n + 1 < 2n$. Let $A$ be the path $c_{n - 1}, c_n, \dots, c_{2n - 1}, c_0$ on $C$, also of length $n + 1$.

We show that no vertex $g_i$ with $0 \le i \le n - 1$ lies on $A$. The vertex $g_0 = u$ is not on $C$. Let $1 \le i \le n - 1$, and suppose $g_i = c_j$ with $n \le j \le 2n - 1$. On the shortest path, $d(g_i, c_{n - 1}) = n - i$. On the apartment, $d(c_j, c_{n - 1}) = j - n + 1$. So $i + j = 2n - 1$, and $j \le 2n - 2$ since $i \ge 1$. The paths $g_i, g_{i + 1}, \dots, g_n$ and $c_j, c_{j - 1}, \dots, c_{n - 1}$ both have the length $j - n + 1 < n$ and the same ends. By part 3 of @lem:gpol-paths they are equal. So their vertices before $c_{n - 1}$ are equal, and $w = c_n$. This is false. So $R$ and $A$ have only their ends $c_0$ and $c_{n - 1}$ in common. Together they form the cycle
$$ c_0, \ g_0, \ g_1, \ \dots, \ g_{n - 1}, \ c_{n - 1}, \ c_n, \ \dots, \ c_{2n - 1} $$
of length $2n + 2$.

Conversely, let $D = d_0, d_1, \dots, d_{2n + 1}$ be a cycle of length $2n + 2$, with indices modulo $2n + 2$. The path $d_0, d_1, \dots, d_n$ is without return and has length $n$, so $d_0$ and $d_n$ are opposite, by part 3 of @lem:gpol-paths. Let $\pi$ be the projection from the neighbours of $d_0$ to the neighbours of $d_n$. The path $d_1, \dots, d_{n - 1}$ has length $n - 2$, so $\pi(d_1) = d_{n - 1}$. Let $b = \pi(d_{2n + 1})$. Then $b \ne d_{n - 1}$, since $\pi$ is injective and $d_{2n + 1} \ne d_1$. Also $b \ne d_{n + 1}$: the path $d_{n + 1}, d_{n + 2}, \dots, d_{2n + 1}$ is without return of length $n$, so $d(d_{2n + 1}, d_{n + 1}) = n \ne n - 2$. So $d_n$ has the three different neighbours $d_{n - 1}$, $d_{n + 1}$ and $b$. We can start the numbering of $D$ at each vertex, so each vertex of $D$ has at least three neighbours.

Let $z$ be any element. By @lem:gpol-far, $z$ is opposite to some vertex $d_i$ of $D$. By @lem:gpol-projection, $z$ and $d_i$ have equally many neighbours. So $z$ has at least three neighbours, and $\mathcal{G}$ is thick.
:::

A cycle of length $2n + 2$ in the graph is an ordinary $(n + 1)$-gon in the geometry. For $n = 3$ this is a set of four points, no three on a line, as in the axiom P3 of a projective plane. For the quadrangle of @sec:gpol-opening it is an ordinary pentagon, and the first check at the end of this section asks for one.

## The order

::: theorem thm:gpol-order (Order) {lean="none: this library has not stated it yet"}
Let $\mathcal{G}$ be a generalized $n$-gon.

1. Any two lines have equally many points: there is a bijection from the set of the points of one line onto the set of the points of the other.
2. Any two points lie on equally many lines.
3. If $n$ is odd, then each line has as many points as each point has lines.
:::

::: proof
First let $x$ and $y$ be two different elements at distance $2$, with the common neighbour $m$. We show that $x$ and $y$ have equally many neighbours. Since $\mathcal{G}$ is thick, $m$ has a neighbour $w$ other than $x$ and $y$. By @lem:gpol-far we can extend $x, m, w$ to a path $x = p_0, p_1 = m, p_2 = w, \dots, p_n = z$ without return, as in the proof of @prop:gpol-apartment. Then the path $y, m, w, p_3, \dots, p_n$ is without return too, since $y \ne w$. Both paths have length $n$, so $z$ is opposite to $x$ and to $y$, by part 3 of @lem:gpol-paths. By @lem:gpol-projection, $x$ and $z$ have equally many neighbours, and so have $y$ and $z$. So $x$ and $y$ have equally many neighbours.

Now let $x$ and $y$ be two points. The graph is connected, so there is a path $x = v_0, v_1, \dots, v_{2k} = y$. The elements $v_{2i}$ are points, and $v_{2i}$ and $v_{2i + 2}$ are equal or at distance $2$. By the first paragraph they have equally many neighbours, so $x$ and $y$ have equally many neighbours. This is part 2, and part 1 is the same argument for two lines. For part 3 let $n$ be odd, and let $p$ be a point. By @lem:gpol-far it has an opposite element $L$. Since $n$ is odd, $L$ is a line, and by @lem:gpol-projection the point $p$ lies on as many lines as $L$ has points.
:::

::: definition def:gpol-order (Order) {lean="none: this library has not stated it yet"}
A weak generalized polygon has an order $(s, t)$ if each line has exactly $s + 1$ points and each point lies on exactly $t + 1$ lines. The pair $(s, t)$ is the **order of a generalized polygon**. If the lines have infinitely many points, we say that $s$ is infinite, and in the same way for $t$. If $s = t$, we also say that the order is $s$.
:::

By @thm:gpol-order each generalized $n$-gon has an order $(s, t)$ with $s, t \ge 2$, and $s = t$ if $n$ is odd. A projective plane of order $q$ has the order $(q, q)$ as a generalized triangle, so the two uses of the word agree. The quadrangle of @sec:gpol-opening has the order $(2, 2)$. The dual of a polygon of order $(s, t)$ has the order $(t, s)$.

A weak polygon need not have an order. The grid $A \times B$ of @sec:gpol-definition with $|A| = 2$ and $|B| = 3$ has rows of three points and columns of two points. The near-pencil with four points has one line of three points and three lines of two points. The first part of the proof of @thm:gpol-order explains what goes wrong: a vertex $m$ with only two neighbours $x$ and $y$ does not force $x$ and $y$ to have equally many neighbours. The projection still works without thickness. So opposite elements always have equally many neighbours, and in a weak polygon with an order $(s, t)$ and odd $n$ we again get $s = t$.

## Counting

::: proposition prop:gpol-counts (Counts) {lean="none: this library has not stated it yet"}
Let $\mathcal{G}$ be a weak generalized $n$-gon with a finite order $(s, t)$, so $s, t \ge 1$.

1. If $n = 2m$ is even, then $\mathcal{G}$ has $(1 + s)(1 + st + (st)^2 + \dots + (st)^{m - 1})$ points and $(1 + t)(1 + st + (st)^2 + \dots + (st)^{m - 1})$ lines.
2. If $n$ is odd, then $s = t$, and $\mathcal{G}$ has $1 + s + s^2 + \dots + s^{n - 1}$ points and equally many lines.
:::

::: proof
Fix a point $p$, and let $D_i$ be the set of the elements at distance $i$ from $p$, for $0 \le i \le n$. Each element lies in one of these sets, since the diameter is $n$. The elements of $D_i$ are points for even $i$ and lines for odd $i$. A neighbour of an element of $D_i$ lies in $D_{i - 1}$ or in $D_{i + 1}$, since the distance changes by exactly $1$ along an edge.

Let $1 \le i \le n - 1$ and $v \in D_i$. Then $v$ has exactly one neighbour in $D_{i - 1}$. It has one, the vertex before $v$ on a shortest path from $p$. If it had two, we would have two shortest paths of length $i < n$ from $p$ to $v$, against part 3 of @lem:gpol-paths. So the other neighbours of $v$ lie in $D_{i + 1}$. There are $s$ of them if $v$ is a line, and $t$ of them if $v$ is a point.

We count the edges between $D_i$ and $D_{i + 1}$. For $i + 1 \le n - 1$ each element of $D_{i + 1}$ is on exactly one of these edges. So $|D_{i + 1}| = |D_i| \, s$ if $i$ is odd, and $|D_{i + 1}| = |D_i| \, t$ if $i \ge 2$ is even. With $|D_0| = 1$ and $|D_1| = t + 1$ this gives
$$ |D_{2j}| = (t + 1) s^j t^{j - 1}, \qquad |D_{2j + 1}| = (t + 1) (st)^j, $$ {#eq:gpol-layers}
for $1 \le 2j \le n - 1$ and for $1 \le 2j + 1 \le n - 1$. The last set $D_n$ is different. Its elements have no neighbours in a set $D_{n + 1}$, so all their neighbours are in $D_{n - 1}$.

1. Let $n = 2m$. Then $D_n$ is a set of points, and each of them has $t + 1$ neighbours in $D_{n - 1}$. Each line of $D_{n - 1}$ has $s$ neighbours in $D_n$. So $|D_n| (t + 1) = |D_{n - 1}| \, s = (t + 1)(st)^{m - 1} s$, and $|D_n| = s^m t^{m - 1}$. For $1 \le j \le m - 1$ we split $|D_{2j}| = (t + 1) s^j t^{j - 1}$ into $(st)^j + s^j t^{j - 1}$. So the number of points is
$$ \sum_{j = 0}^{m} |D_{2j}| = \Big( 1 + \sum_{j = 1}^{m - 1} (st)^j \Big) + \Big( \sum_{j = 1}^{m - 1} s^j t^{j - 1} + s^m t^{m - 1} \Big) = \sum_{j = 0}^{m - 1} (st)^j + \sum_{j = 1}^{m} s^j t^{j - 1}. $$
The second sum is $s \sum_{j = 0}^{m - 1} (st)^j$. So the number of points is $(1 + s) \sum_{j = 0}^{m - 1} (st)^j$. The dual of $\mathcal{G}$ is a weak generalized $n$-gon of order $(t, s)$, and its points are the lines of $\mathcal{G}$. So $\mathcal{G}$ has $(1 + t) \sum_{j = 0}^{m - 1} (st)^j$ lines.
2. Let $n = 2m + 1$. Then $s = t$ by the remark after @def:gpol-order. Now $D_n$ is a set of lines, and each of them has $s + 1$ neighbours in $D_{n - 1} = D_{2m}$. Each point of $D_{2m}$ has $s$ neighbours in $D_n$. So $|D_n| (s + 1) = |D_{2m}| \, s = (s + 1) s^{2m - 1} s$, and $|D_n| = s^{2m}$. The number of points is
$$ 1 + \sum_{j = 1}^{m} (s + 1) s^{2j - 1} = 1 + \sum_{j = 1}^{m} (s^{2j - 1} + s^{2j}) = 1 + s + s^2 + \dots + s^{2m}. $$
The dual has the same order $(s, s)$, so the number of lines is the same.
:::

In the first part, the numbers of points and lines satisfy $(\text{points}) \cdot (t + 1) = (\text{lines}) \cdot (s + 1)$. Both sides count the flags, the pairs of a point and a line through it. @exr:gpol-lean-flags proves this count in Lean for each finite geometry.

::: example ex:gpol-counts (Small counts)
- For $n = 3$ and $s = q$ we get $1 + q + q^2$ points, as in @thm:rpp-counts. The layers from a point are $1, q + 1, (q + 1) q, q^2$. For the Fano plane this is $1, 3, 6, 4$, as in @ex:plax-heawood.
- For $n = 4$ and $s = t = 2$ we get $(1 + 2)(1 + 4) = 15$ points and $15$ lines. The layers from a point are $1, 3, 6, 12, 8$, as in @ex:gpol-pairs-layers.
- The grid over $\mathbb{F}_q$ is a weak quadrangle of order $(q, 1)$, with $(1 + q)(1 + q)$ points and $(1 + 1)(1 + q)$ lines. Its dual has the order $(1, q)$, with $2(q + 1)$ points and $(q + 1)^2$ lines. For $q = 2$ the layers from a point of the grid are $1, 2, 4, 4, 4$. The last layer is the set of the $s^2 t = 4$ points that are neither in the row nor in the column of the point.
- The ordinary $n$-gon has the order $(1, 1)$. The formulas give $2 \cdot m$ points for $n = 2m$, and $n$ points for odd $n$. Both are $n$.
:::

The program of this chapter builds the geometries of this section and computes the distances in their incidence graphs by a search in layers, as in the proof of @prop:gpol-counts. The function `Weak` tests the definition directly. It also tests that each vertex has two neighbours, which is not needed by @lem:gpol-far, but costs nothing. The program finds the layers of the example for the grids with $q = 2, 3$, for their duals, and for the Fano plane and the plane over $\mathbb{F}_3$.

```go file=examples/G25/polygon/polygon.go region=polygon
```

::: check chk:gpol-order
1. Find a cycle of length $10$ in the quadrangle of @sec:gpol-opening. Start with the points $12$, $34$ and $15$.
2. A generalized quadrangle has the order $(3, 3)$. How many points does it have, and how many points are opposite to a given point?
3. Let $x$ and $y$ be two opposite points of the grid over $\mathbb{F}_2$. What is the projection from the neighbours of $x$ to the neighbours of $y$?
:::
