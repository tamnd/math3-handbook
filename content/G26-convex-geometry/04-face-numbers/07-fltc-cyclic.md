---
title: Cyclic polytopes
---

## Points on the moment curve

Take the $7$ points $v_i = (i, i^2, i^3, i^4)$ for $i = 1, \dots, 7$ in $\mathbb{R}^4$, and let $P$ be their convex hull. Our program finds $f(P) = (7, 21, 28, 14)$. So each pair of points spans an edge. The $14$ facets are tetrahedra, and their sets of indices are the sets $\{i, i + 1, j, j + 1\}$ of two disjoint pairs of neighbours on a circle with the numbers $1, \dots, 7$, as in @fig:fltc-gale. This section proves both facts for all $n$ and $d$.

::: figure fig:fltc-gale {fig=g26-fltc-gale width=0.95}
The $14$ facets of the cyclic polytope with $7$ vertices in dimension $4$. In each small picture the numbers $1, \dots, 7$ sit on a circle, and the two thick links mark the two pairs of neighbours whose union is a facet.
:::

::: definition def:fltc-cyclic (Moment curve and cyclic polytope) {lean="none: Mathlib has no faces of polytopes"}
Let $d \ge 2$. The **moment curve** in $\mathbb{R}^d$ is the map $\gamma(t) = (t, t^2, \dots, t^d)$. For $n \ge d + 1$ real numbers $t_1 < t_2 < \dots < t_n$, the polytope $\operatorname{conv}\{ \gamma(t_1), \dots, \gamma(t_n) \}$ is a **cyclic polytope**.
:::

In this section $P$ is such a polytope and $v_i = \gamma(t_i)$. A polynomial $p(t) = c_0 + c_1 t + \dots + c_d t^d$ of degree at most $d$ is $p(t) = c_0 + \langle c, \gamma(t) \rangle$ with $c = (c_1, \dots, c_d)$. So $p$ gives the affine function $x \mapsto c_0 + \langle c, x \rangle$, and $p(t_i)$ is its value at $v_i$. @fig:fltc-moment shows this for $d = 3$.

::: figure fig:fltc-moment {fig=g26-fltc-moment width=0.7}
The moment curve $\gamma(t) = (t, t^2, t^3)$ for $-1.3 \le t \le 1.8$, drawn in a projection, and the plane $\tfrac{3}{4} - \tfrac{5}{4} x_1 - x_2 + x_3 = 0$. The plane meets the curve at $t = -1$, $0.5$ and $1.5$, the roots of $p(t) = (t + 1)(t - 0.5)(t - 1.5)$. The parts of the curve where $p > 0$ are drawn solid, and the parts where $p < 0$ are dashed.
:::

Each $d + 1$ points $\gamma(s_0), \dots, \gamma(s_d)$ with distinct $s_j$ are affinely independent. Indeed the square matrix with the rows $(1, s_j, s_j^2, \dots, s_j^d)$ has independent columns by @prop:lsq-vandermonde. So it is invertible, and its rows $(1, \gamma(s_j))$ are independent, which means that the points are affinely independent. So $\dim P = d$, and a hyperplane contains at most $d$ of the points $v_i$.

## Gale's evenness condition

::: theorem thm:fltc-gale (Gale's evenness condition) {lean="none: Mathlib has no faces of polytopes"}
Let $P = \operatorname{conv}\{ v_1, \dots, v_n \}$ be a cyclic polytope in $\mathbb{R}^d$ as above. Then $P$ is simplicial. A set $S \subseteq \{1, \dots, n\}$ with $|S| = d$ is the set of vertices of a facet $\operatorname{conv}\{ v_k : k \in S \}$ if and only if **Gale's evenness condition** holds. It says that for all $i < j$ outside $S$ the number of $k \in S$ with $i < k < j$ is even. Each facet arises in this way.
:::

::: proof
Let $F$ be a facet. By @prop:pltp-faces, part 4, $F$ is the hull of the points $v_i$ in $F$, and these lie in the hyperplane $\operatorname{aff} F$. So at most $d$ of them lie in $F$. They must span a space of dimension $d - 1$, so there are exactly $d$ of them and they are affinely independent. So $F$ is a simplex, and $P$ is simplicial.

For $|S| = d$ let $p_S(t) = \prod_{k \in S} (t - t_k) = c_0 + \langle c, \gamma(t) \rangle$, with $c \ne 0$ since $c_d = 1$. The affine function $\phi_S(x) = c_0 + \langle c, x \rangle$ is $0$ at $v_k$ for $k \in S$ and not $0$ at the other $v_i$, since $p_S$ has no other roots. For $i \notin S$ the factor $t_i - t_k$ is negative exactly if $k > i$, so the sign of $\phi_S(v_i)$ is $(-1)^{N(i)}$ with $N(i) = |\{ k \in S : k > i \}|$. For $i < j$ outside $S$, $N(i) - N(j)$ is the number of $k \in S$ with $i < k < j$. So Gale's condition holds exactly if $\phi_S$ has the same sign $\sigma$ at all $v_i$ with $i \notin S$.

If it holds, then $\langle -\sigma c, v_i \rangle = \sigma c_0 - \sigma \phi_S(v_i) \le \sigma c_0$, with equality exactly for $i \in S$. Since $P = \operatorname{conv}\{ v_i \}$, @prop:pltp-faces, part 4, gives $F(P, -\sigma c) = \operatorname{conv}\{ v_k : k \in S \}$. Its $d$ vertices are affinely independent, so it is a facet. Conversely, let $F$ be a facet with the vertex set $\{ v_k : k \in S \}$, and $F = F(P, u)$ with $u \ne 0$. The hyperplane $\{ x : \langle u, x \rangle = h_P(u) \}$ and the zero set of $\phi_S$ are both the affine hull of the $d$ independent points $v_k$, $k \in S$. So $\langle u, x \rangle - h_P(u) = \lambda \phi_S(x)$ for some $\lambda \ne 0$. The left side is at most $0$ at each $v_i$, so $\phi_S$ has one sign at all $v_i$ with $i \notin S$, and Gale's condition holds.
:::

By @thm:pltp-facets, part 3, each proper face is the intersection of the facets that contain it. So the face lattice depends only on $n$ and $d$, not on the numbers $t_i$, and we write $C(n, d)$ for the cyclic polytope with $n$ vertices in dimension $d$. The theorem also shows that each $v_i$ is a vertex, since each $i$ lies in a set $S$ that satisfies the condition.

For $C(6, 3)$ the condition gives the $8$ facets $123$, $126$, $134$, $145$, $156$, $236$, $346$ and $456$, where $134$ means $\{1, 3, 4\}$. Let $d$ be even. The blocks of consecutive elements of $S$ that lie between two elements outside $S$ have even length. The first and the last block of $S$ then have the same parity, since $|S|$ is even, and if both are odd they join to one block through $n$ and $1$. So $S$ is a facet exactly if it is a union of $d/2$ disjoint pairs $\{i, i + 1\}$ of neighbours on a circle, with $n + 1$ read as $1$. For $d = 4$ there are $n(n - 3)/2$ such sets: choose a pair in $n$ ways and a second pair that misses it in $n - 3$ ways, and each set is counted twice.

## Neighborly polytopes

::: proposition prop:fltc-neighborly (Cyclic polytopes are neighborly) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a cyclic polytope with $n$ vertices in $\mathbb{R}^d$, and $1 \le k \le d/2$. For each set $S$ of $k$ vertices, $\operatorname{conv} S$ is a face of $P$ of dimension $k - 1$. So $f_{k-1}(C(n, d)) = \binom{n}{k}$.
:::

::: proof
Let $S = \{ v_i : i \in J \}$ with $|J| = k$, and $q(t) = \prod_{i \in J} (t - t_i)^2 = c_0 + \langle c, \gamma(t) \rangle$. This is possible since $\deg q = 2k \le d$. Then $q(t_i) = 0$ for $i \in J$ and $q(t_i) > 0$ for $i \notin J$. So $\langle -c, v_i \rangle \le c_0$, with equality exactly for $i \in J$, and $F(P, -c) = \operatorname{conv} S$ by @prop:pltp-faces, part 4. Its $k \le d + 1$ points are affinely independent, so it has dimension $k - 1$. Different sets $S$ give different faces, since a face has only one set of vertices. Conversely, $P$ is simplicial by @thm:fltc-gale, so each face of dimension $k - 1$ is a simplex with $k$ vertices, and it is $\operatorname{conv} S$ for its set $S$ of vertices.
:::

For $d = 4$ this gives all of $f(C(n, 4))$. Here $f_0 = n$, $f_1 = \binom{n}{2}$ and $f_3 = n(n - 3)/2$. Each facet is a tetrahedron with $4$ triangles, and each triangle is a ridge in two facets (@prop:pltp-ridge), so $f_2 = 2 f_3$. For $n = 6, 7, 8$ this gives $(6, 15, 18, 9)$, $(7, 21, 28, 14)$ and $(8, 28, 40, 20)$, and our program finds the same vectors from the coordinates. Euler's relation holds: $n - \binom{n}{2} + n(n - 3)/2 = 0$. By @sec:fltc-h-vector the h-vector of $C(7, 4)$ is $(1, 3, 6, 3, 1)$.

::: check chk:fltc-cyclic

1. Is $\{1, 2, 4, 5\}$ the vertex set of a facet of $C(7, 4)$? Is $\{1, 3, 4, 6\}$?
2. How many facets has $C(10, 4)$?
3. Why is $[v_2, v_9]$ an edge of the cyclic polytope with $9$ vertices in $\mathbb{R}^4$?
:::
