---
title: The diameter of a polyhedron
---

A polygon with $n$ edges has two vertices at distance $\lfloor n/2 \rfloor$. An unbounded polygon with $n$ edges is a path of $n - 1$ vertices, and its two end vertices are at distance $n - 2$. Can the distance in dimension $d$ also be bounded by a function of $n$ and $d$ only? This section proves the bound $(n - d)^{\log_2 d}$.

In this section and the next, a polyhedron $P = \{ x : A x \le b \}$ lies in $\mathbb{R}^d$, the system has $m$ rows, and $n$ counts facets, as in the papers of Todd and Santos.

::: definition def:lpcx-diameter (Graph and diameter) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $P$ be a polyhedron with a vertex. Its graph $G(P)$ has the vertices of $P$ as nodes and an edge between each two adjacent vertices. For vertices $u$ and $w$, $\delta(u, w)$ is the least number of edges of a walk from $u$ to $w$ in $G(P)$, and $\delta(P)$ is the largest $\delta(u, w)$. For $1 \le d \le n$, $\Delta(d, n)$ is the largest $\delta(P)$ over all polyhedra $P \subseteq \mathbb{R}^d$ of dimension $d$ with a vertex and at most $n$ facets. Bounded and unbounded $P$ both count. The polyhedron $P$ is simple if each vertex lies in exactly $d$ facets.
:::

We show next that $G(P)$ is connected, so $\delta(P)$ is finite. By @prop:lpcx-facets an irredundant system for $P$ has at most $n$ rows. Each vertex solves $d$ independent tight rows, so $P$ has at most $\binom{n}{d}$ vertices and $\Delta(d, n) < \binom{n}{d}$. The tight rows at a vertex have rank $d$, so $P$ has at least $d$ facets. With $n = d$ there is only one vertex, so $\Delta(d, d) = 0$. Todd counts polyhedra with exactly $n$ facets [@todd2014]. With "at most $n$", $\Delta(d, n)$ grows with $n$, and the bound below is the same, since it grows with $n$.

An affine bijection between two affine spaces maps faces to faces. So a facet of a polyhedron in $\mathbb{R}^d$ counts as a polyhedron in $\mathbb{R}^{d - 1}$. By the remark after @prop:lpcx-facets it has at most $n - 1$ facets, and it has a vertex, since it has no line. Its edges are edges of $P$ by part (4) of @prop:lpcx-faces, so distances in a facet are at least the distances in $P$.

::: lemma lem:lpcx-connected (Improving neighbors) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $v$ be a vertex of $P$, and let $c^{\mathsf T} x$ be bounded above on $P$. If $v$ does not maximize $c^{\mathsf T} x$ on $P$, then $v$ has an adjacent vertex $v'$ with $c^{\mathsf T} v' > c^{\mathsf T} v$. So $G(P)$ is connected.
:::

::: proof
Let $I = I(v)$. Some $x \in P$ has $c^{\mathsf T} x > c^{\mathsf T} v$, and $A_I (x - v) \le 0$. So $Q = \{ e : A_I e \le 0, \ c^{\mathsf T} e = 1 \}$ is not empty. A line in $Q$ has a direction $g \ne 0$ with $A_I g = 0$, which $\operatorname{rank} A_I = d$ excludes. So $Q$ has a vertex $r$ by @prop:cvxs-pointed. At $r$ the tight rows of $Q$ have rank $d$, so $T = \{ i \in I : a_i^{\mathsf T} r = 0 \}$ has rank at least $d - 1$, and rank $d$ would force $r = 0$. So $\operatorname{rank} A_T = d - 1$. Let $t^* = \sup \{ t \ge 0 : v + t r \in P \}$. The rows outside $I$ hold strictly at $v$, so $t^* > 0$. Since $c^{\mathsf T}(v + t r) = c^{\mathsf T} v + t$, $t^*$ is finite. At $v' = v + t^* r$ the rows of $T$ are tight, the rows of $I \setminus T$ are not, and some row $j \notin I$ with $a_j^{\mathsf T} r > 0$ is tight. Since $A_T r = 0$, $a_j$ is not in the row space of $A_T$, so $v'$ is a vertex. Also $I(v) \cap I(v') = T$ has rank $d - 1$, so $v$ and $v'$ are adjacent by part (5) of @prop:lpcx-faces, and $c^{\mathsf T} v' = c^{\mathsf T} v + t^*$.

For vertices $v$ and $w$, put $c = \sum_{i \in I(w)} a_i$. Then $c^{\mathsf T} x \le \sum_{i \in I(w)} b_i = c^{\mathsf T} w$ on $P$, with equality only if $A_{I(w)} x = b_{I(w)}$, that is, $x = w$. From $v$, move to improving neighbors. The values increase, and there are finitely many vertices, so the walk ends at the maximizer $w$.
:::

## Simple polyhedra

::: proposition prop:lpcx-simple (Reduction to simple polyhedra) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $P \subseteq \mathbb{R}^d$ have dimension $d$, a vertex and at most $n$ facets. Then there is a simple polyhedron $P'$ of dimension $d$ with a vertex, at most $n$ facets and $\delta(P') \ge \delta(P)$. So $\Delta(d, n)$ is the largest $\delta$ of a simple polyhedron.
:::

::: proof
Take an irredundant system for $P$ with $m \le n$ rows. For an index set $B$ of $d$ independent rows put $p_B(\varepsilon) = A_B^{-1}(b_B + \varepsilon \beta_B)$, for a vector $\beta > 0$ that we choose now. For $j \notin B$, the number $f_{B j}(\varepsilon) = a_j^{\mathsf T} p_B(\varepsilon) - b_j - \varepsilon \beta_j$ is affine in $\varepsilon$, and its slope is $a_j^{\mathsf T} A_B^{-1} \beta_B - \beta_j$. These finitely many slopes are nonzero outside finitely many hyperplanes in the space of $\beta$, so we choose $\beta > 0$ off them. Then each $f_{B j}$ has at most one zero. Let $\varepsilon_0 > 0$ be below all positive zeros, and fix $0 < \varepsilon < \varepsilon_0$. Put $P' = \{ x : A x \le b + \varepsilon \beta \}$.

$P'$ contains $P$, so it has dimension $d$. It has the recession cone $\{ e : A e \le 0 \}$ of $P$, and $\operatorname{rank} A = d$, so it has no line and has a vertex. A vertex $x$ of $P'$ has $d$ independent tight rows $B$, so $x = p_B(\varepsilon)$, and $f_{B j}(\varepsilon) \ne 0$ for $j \notin B$. So exactly $d$ rows are tight at $x$. Delete redundant rows of the system of $P'$. The tight rows at $x$ still have rank $d$, so exactly $d$ of them remain, and $x$ lies in exactly $d$ facets. So $P'$ is simple, and it has at most $m \le n$ facets.

If $p_B(\varepsilon)$ is a vertex of $P'$, then $f_{B j} \le 0$ on $(0, \varepsilon_0)$ for all $j \notin B$, so $f_{B j}(0) \le 0$, and $p_B(0)$ is a vertex of $P$. Put $\varphi(p_B(\varepsilon)) = p_B(0)$. Each vertex $y$ of $P$ is an image. Indeed, let $I = I(y)$. The set $\{ e : A_I e \le \beta_I \}$ contains $0$ and has no line, so it has a vertex $e^* = A_B^{-1} \beta_B$ with $B \subseteq I$. Then $p_B(\varepsilon) = y + \varepsilon e^*$ satisfies the rows of $I$, and also the rows $j \notin I$ for small $\varepsilon$, since $a_j^{\mathsf T} y < b_j$. The sign of $f_{B j}$ is constant on $(0, \varepsilon_0)$, so $p_B(\varepsilon) \in P'$ for our $\varepsilon$, and $\varphi(p_B(\varepsilon)) = y$.

Let $x$ and $x'$ be adjacent vertices of $P'$ with the tight sets $B$ and $B'$. By part (5) of @prop:lpcx-faces, $B \cap B'$ has rank $d - 1$, so it has $d - 1$ independent rows. The points $\varphi(x)$ and $\varphi(x')$ lie in the face $F_{B \cap B'}$ of $P$, which has dimension at most $1$ by part (3) of @prop:lpcx-faces. If $\varphi(x) \ne \varphi(x')$, they are two vertices of this face, so it is the segment between them, an edge of $P$. Hence $\varphi$ maps each walk in $G(P')$ to a walk in $G(P)$ that is not longer, and $\delta(y, y') \le \delta(x, x')$ for preimages $x$ and $x'$ of $y$ and $y'$. So $\delta(P) \le \delta(P')$.
:::

## The recursion

Let $y$ be a vertex with exactly $d$ tight rows $I(y)$. For $i \in I(y)$ let $r_i$ solve $a_l^{\mathsf T} r_i = 0$ for $l \in I(y) \setminus \{ i \}$ and $a_i^{\mathsf T} r_i = -1$. Let $t_i$ be the largest $t$ with $y + t r_i \in P$, or $\infty$. If $t_i < \infty$, then $y + t_i r_i$ is a vertex, as in the proof of @lem:lpcx-connected, and it is adjacent to $y$. Each neighbor $y'$ of $y$ arises so. Indeed, $I(y) \cap I(y')$ has rank $d - 1$, so it is $I(y) \setminus \{ i \}$ for some $i$, and $y' - y$ is a positive multiple of $r_i$. The points $y + t r_i$ with $0 < t < t_i$ have only $d - 1$ tight rows, so $y' = y + t_i r_i$.

::: lemma lem:lpcx-recursion (Recursion) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $d \ge 2$.

1. If $d < n < 2d$, then $\Delta(d, n) \le \Delta(d - 1, n - 1)$.
2. If $d \le \lfloor n/2 \rfloor$, then $\Delta(d, n) \le \Delta(d - 1, n - 1) + 2 \Delta(d, \lfloor n/2 \rfloor) + 2$.
:::

::: proof
By @prop:lpcx-simple we may take $P$ simple, with an irredundant system of $m \le n$ rows, so the rows are the facets. Let $u$ and $w$ be vertices.

(1) The vertices $u$ and $w$ lie in $d$ facets each, and $2d > n \ge m$. So they share a facet $F$, and $\delta(u, w) \le \delta(F) \le \Delta(d - 1, n - 1)$.

(2) If $m \le \lfloor n/2 \rfloor$, then $\delta(P) \le \Delta(d, \lfloor n/2 \rfloor)$. Let $m > \lfloor n/2 \rfloor$. For a vertex $x$ let $R_k(x)$ be the set of facets that contain a vertex $y$ with $\delta(x, y) \le k$ (@fig:lpcx-recursion). Each facet has a vertex, and each vertex is within $\delta(P)$ of $x$, so $R_k(x)$ holds all $m$ facets for large $k$. Since $\lvert R_0(x) \rvert = d \le \lfloor n/2 \rfloor$, there is a largest $k_x$ with $\lvert R_{k_x}(x) \rvert \le \lfloor n/2 \rfloor$.

We show $k_x \le \Delta(d, \lfloor n/2 \rfloor)$. Put $k = k_x$, $R = R_k(x)$, and $Q = \{ z : A_R z \le b_R \}$. Then $Q \supseteq P$ has dimension $d$, at most $\lfloor n/2 \rfloor$ facets, and the vertex $x$. Let $y$ be a vertex of $P$ with $\delta(x, y) \le k - 1$. Its tight rows lie in $R$, so $y$ is a vertex of $Q$ with the same $d$ tight rows and the same $r_i$. Let $t_i$ and $t_i^Q$ be the numbers above for $P$ and $Q$, so $t_i \le t_i^Q$. If $t_i = \infty$, the ray lies in $P \subseteq Q$. If $t_i < \infty$, the row that stops $y + t r_i$ is tight at a vertex within $k$ of $x$, so it lies in $R$, and $t_i^Q = t_i$. So $y$ has the same neighbors in $G(P)$ and $G(Q)$. By induction on $j \le k$, the vertices within $j$ of $x$ are the same in $G(P)$ and $G(Q)$. Now $R_{k + 1}(x) \ne R_k(x)$, so some vertex is at distance $k + 1$ from $x$ in $G(P)$, and some vertex $y$ is at distance exactly $k$. It has the distance $k$ in $G(Q)$ as well. So $k \le \delta(Q) \le \Delta(d, \lfloor n/2 \rfloor)$.

Now $R_{k_u + 1}(u)$ and $R_{k_w + 1}(w)$ have at least $\lfloor n/2 \rfloor + 1$ facets each, and $2(\lfloor n/2 \rfloor + 1) > n \ge m$. So they share a facet $F$. It contains a vertex $u'$ with $\delta(u, u') \le k_u + 1$ and a vertex $w'$ with $\delta(w, w') \le k_w + 1$. So
$$ \delta(u, w) \le (k_u + 1) + \delta(F) + (k_w + 1) \le \Delta(d - 1, n - 1) + 2 \Delta(d, \lfloor n/2 \rfloor) + 2 . $$
:::

::: figure fig:lpcx-recursion {fig=c17-lpcx-recursion width=0.6}
A decagon, so $d = 2$, $n = 10$ and $\lfloor n/2 \rfloor = 5$. The set $R_1(u)$ has $4$ edges and $R_2(u)$ has $6$, so $k_u = 1$. The thick edges are $R_2(u)$ and $R_2(w)$, which share the two dashed edges.
:::

The proof needs simple polyhedra. Take the square pyramid with the apex $y = (0, 0, 1)$ and the base $[-1, 1]^2 \times \{ 0 \}$. Four facets meet at $y$. The facets $x_3 \le 1 - x_1$ and $x_3 \le 1 + x_1$ are opposite, and the two rows define a line through $y$ that leaves the pyramid at once. So a set of $d - 1$ tight rows need not give an edge, and the description of the neighbors before @lem:lpcx-recursion fails at $y$.

## The bound

The proof is an induction on $d$, and for each $d$ on $n$. Dimension $1$ and dimension $2$ are done by hand. For $d \ge 3$ and $n \ge 2d$, part (2) of @lem:lpcx-recursion and the induction bound reduce the claim to an inequality in $d$ and $m = n - d$. It holds for $m \ge 10$ if $d = 3$ and for $m \ge 8$ if $d \ge 4$, and a program checks the $17$ cases left.

::: theorem thm:lpcx-diameter (Kalai, Kleitman and Todd) {lean="none: the graph of a polyhedron is not in Mathlib"}
For $1 \le d \le n$, $\Delta(d, n) \le (n - d)^{\log_2 d}$, with $0^0 = 1$. In particular $\Delta(2, n) = n - 2$ for $n \ge 2$.
:::

::: proof
For $d = 1$, a polyhedron with a vertex is a ray or a segment, so $\Delta(1, n) \le 1$. For $n = d$, $\Delta(d, d) = 0$. Put $m = n - d \ge 1$.

Let $d = 2$, and let $u$ and $w$ be vertices with $\delta = \delta(u, w) \ge 2$. A shortest walk $u = v_0, \dots, v_\delta = w$ has distinct vertices, and its edges $E_j = [v_{j - 1}, v_j]$ are facets. A $1$-dimensional face has at most two vertices, so the $E_j$ are distinct. Let $F_0 \ne E_1$ be a facet at $u$, and $F_{\delta + 1} \ne E_\delta$ a facet at $w$. If $F_0 = E_j$ with $j \ge 2$, then $u \in \{ v_{j - 1}, v_j \}$, which is false, and likewise $F_{\delta + 1} \ne E_j$ for $j < \delta$. If $F_0 = F_{\delta + 1}$, then $u$ and $w$ lie in one edge and $\delta \le 1$. So $F_0, E_1, \dots, E_\delta, F_{\delta + 1}$ are $\delta + 2$ distinct facets, and $\delta \le n - 2$. If $\delta = 1$, then $n \ge 3$, since $u$ and $w$ lie in two facets each, and two facets share at most one point. So $\delta \le n - 2$ always. The unbounded polygon of the opening shows $\Delta(2, n) = n - 2$.

Let $d \ge 3$. If $n < 2d$, part (1) of @lem:lpcx-recursion gives $\Delta(d, n) \le m^{\log_2(d - 1)} \le m^{\log_2 d}$. Let $n \ge 2d$, so $m \ge d$. Then $\lfloor n/2 \rfloor - d \le (m - d)/2$, and $(x/2)^{\log_2 d} = x^{\log_2 d}/d$. Part (2) and the induction give
$$ \Delta(d, n) \le \Delta(d - 1, n - 1) + \frac{2}{d} (m - d)^{\log_2 d} + 2 . $$ {#eq:lpcx-todd-step}
For $d = 3$ use $\Delta(2, n - 1) = m$ and $(m - 3)^{\log_2 3} < m^{\log_2 3}$. The right side is less than $m + 2 + \frac23 m^{\log_2 3}$, which is at most $m^{\log_2 3}$ if $m + 2 \le \frac13 m^{\log_2 3}$. This holds for $m = 10$, since $10^{\log_2 3} = 38.46 \ge 36$, and for $m \ge 10$ the derivative $\frac13 \log_2 3 \cdot m^{\log_2(3/2)}$ of the right side exceeds $1$. For $d \ge 4$ use $\Delta(d - 1, n - 1) \le m^{\log_2(d - 1)}$. Divide @eq:lpcx-todd-step by $m^{\log_2 d}$, and use $m^{\log_2((d - 1)/d)} = (1 - \frac1d)^{\log_2 m}$ and $m^{\log_2 d} = d^{\log_2 m}$. For $m \ge 8$ we have $\log_2 m \ge 3$, so the quotient is at most
$$ \Bigl( 1 - \frac1d \Bigr)^3 + \frac2d + \frac{2}{d^3} = 1 - \frac1d + \frac{3}{d^2} + \frac{1}{d^3} , $$
which is at most $1$ when $d^2 \ge 3d + 1$, that is, for $d \ge 4$. The cases left are $d = 3$ with $6 \le n \le 12$ and $4 \le d \le m \le 7$. A diameter is an integer. So we may replace each $\Delta$ on the right of part (2) by the integer part of its bound, and we call the new right side $\rho$. `TestTodd` computes $\rho$, and each value is below the bound:

| $d$ | $n$ | $\rho$ | $(n - d)^{\log_2 d}$ |
| --- | --- | --- | --- |
| $3$ | $6, 7, 8, 9$ | $5, 6, 9, 10$ | $5.70, 9, 12.82, 17.11$ |
| $3$ | $10, 11, 12$ | $15, 16, 21$ | $21.85, 27, 32.54$ |
| $4$ | $8, 9, 10, 11$ | $11, 14, 21, 25$ | $16, 25, 36, 49$ |
| $5$ | $10, 11, 12$ | $27, 38, 53$ | $41.97, 64.09, 91.68$ |
| $6$ | $12, 13$ | $66, 93$ | $102.68, 152.95$ |
| $7$ | $14$ | $154$ | $235.77$ |
:::

::: example ex:lpcx-todd-table (The size of the bound)
For $m = 2^k$ the bound is $m^{\log_2 d} = d^k$. So it is $m$ for $d = 2$ and $m^2$ for $d = 4$:

| $d$ | $m = 2$ | $m = 4$ | $m = 8$ | $m = 16$ | $m = 32$ |
| --- | --- | --- | --- | --- | --- |
| $2$ | $2$ | $4$ | $8$ | $16$ | $32$ |
| $3$ | $3$ | $9$ | $27$ | $81$ | $243$ |
| $4$ | $4$ | $16$ | $64$ | $256$ | $1024$ |
| $8$ | $8$ | $64$ | $512$ | $4096$ | $32768$ |

For $d = 8$ and $m = 32$ the bound $32768$ is far above $n - d = 32$. The bound grows faster than each polynomial in $n$ when $d$ grows with $n$, so it is quasi-polynomial and not polynomial. Kalai and Kleitman proved the first such bound, $\Delta(d, n) \le n^{\log d + 2}$, with the recursion of @lem:lpcx-recursion [@kalaikleitman1992]. The form above is due to Todd [@todd2014].
:::

## Polytopes with vertices in the cube

A $0/1$-polytope is a polytope whose vertices lie in $\{ 0, 1 \}^d$. A coordinate $j$ is constant on $P$ if all vertices have the same $x_j$.

::: proposition prop:lpcx-zero-one (Naddef) {lean="none: the graph of a polyhedron is not in Mathlib"}
Let $P$ be a $0/1$-polytope.

1. $\delta(P) \le \dim P$.
2. If $\dim P = d$ and $P$ has $n$ facets, then $\delta(P) \le n - d$.
:::

::: proof
(1) Induction on $\dim P$. If $P$ has one vertex, $\delta(P) = 0$. Let $u \ne w$ be vertices. Suppose first that $u_j = w_j$ for a coordinate $j$ that is not constant. Since $0 \le x_j \le 1$ on $P$, the set $F = \{ x \in P : x_j = u_j \}$ is a face: it minimizes $x_j$ or $-x_j$. It is a $0/1$-polytope, and $F \ne P$. So $\operatorname{aff} P$ does not lie in the hyperplane $x_j = u_j$, and $\dim F < \dim P$. By induction, $\delta(u, w) \le \dim F \le \dim P - 1$. Otherwise $u$ and $w$ differ in each coordinate that is not constant. Let $u'$ be a neighbor of $u$ (@lem:lpcx-connected). It differs from $u$ in a coordinate $j$ that is not constant, so $u'_j = w_j$. If $u' = w$, then $\delta(u, w) = 1$. Else the first case gives $\delta(u', w) \le \dim P - 1$, so $\delta(u, w) \le \dim P$.

(2) Induction on $d$. If $n \ge 2d$, then $\delta(P) \le d \le n - d$ by (1). If $n < 2d$, then two vertices $u$ and $w$ lie in at least $d$ facets each, so they share a facet $F$. Let $\operatorname{aff} F = v + L$. The restrictions of the coordinate functions to $L$ span its dual, so $d - 1$ of them form a basis of it. The projection onto these coordinates maps $\operatorname{aff} F$ onto $\mathbb{R}^{d - 1}$ by an affine bijection. It maps $F$ onto a $0/1$-polytope of dimension $d - 1$ with at most $n - 1$ facets and the same graph. By induction, $\delta(u, w) \le (n - 1) - (d - 1) = n - d$.
:::

Part (2) is due to Naddef [@naddef1989], as the survey of Santos reports [@santos2013, Section 4.5].

::: check chk:lpcx-diameter
1. Give a polyhedron in $\mathbb{R}^2$ with $5$ facets and diameter $3$.
2. In the decagon of @fig:lpcx-recursion, find $k_u$ if $\lfloor n/2 \rfloor$ is replaced by $7$.
3. For the simplex with the vertices $0, e_1, \dots, e_d$, compare $\delta(P)$, $\dim P$ and $n - d$ with @prop:lpcx-zero-one.
:::
