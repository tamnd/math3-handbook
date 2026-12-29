---
title: Zonotopes, permutations and matrices
---

## Sums of segments

The six permutations of $(1, 2, 3)$ are the vertices of a regular hexagon. With $a_{ij} = (e_i - e_j)/2$, it is also the sum $(2, 2, 2) + \sum_{i < j} [-a_{ij}, a_{ij}]$. For example, for $u = (1, 2, 3)$ each $\langle a_{ij}, u \rangle$ is negative, and $(2, 2, 2) - a_{12} - a_{13} - a_{23} = (1, 2, 3)$.

::: definition def:pltp-zonotope (Zonotope) {lean="none: Mathlib has no zonotopes"}
Let $c, a_1, \dots, a_k \in \mathbb{R}^n$. The set $Z = c + [-a_1, a_1] + \dots + [-a_k, a_k]$ is a **zonotope**. It is a polytope by @cor:pltp-operations.
:::

::: proposition prop:pltp-zonotope (Faces of a zonotope) {lean="none: Mathlib has no zonotopes"}
For all $u \in \mathbb{R}^n$,
$$ h_Z(u) = \langle c, u \rangle + \sum_{i=1}^k |\langle a_i, u \rangle| , \qquad F(Z, u) = c + \sum_{\langle a_i, u \rangle > 0} a_i - \sum_{\langle a_i, u \rangle < 0} a_i + \sum_{\langle a_i, u \rangle = 0} [-a_i, a_i] . $$
So $Z = 2c - Z$, and each nonempty face of $Z$ is a zonotope.
:::

::: proof
The face of $[-a, a]$ in the direction $u$ is $\{a\}$, $\{-a\}$ or $[-a, a]$ as $\langle a, u \rangle$ is positive, negative or zero, and $h_{[-a, a]}(u) = |\langle a, u \rangle|$. Now use @prop:cbod-support-rules, and @cor:cbod-face-sum for $u \ne 0$. For $u = 0$ both sides are $Z$. Since $[-a, a] = -[-a, a]$, we get $Z - c = c - Z$.
:::

## The permutahedron

For $x \in \mathbb{R}^n$ with distinct coordinates, the rank of $x_i$ is $1$ plus the number of $j$ with $x_j < x_i$. The **permutahedron** $\Pi_n$ is the convex hull of the $n!$ points $(\sigma(1), \dots, \sigma(n))$, $\sigma \in S_n$. An ordered partition $(B_1, \dots, B_r)$ of $\{1, \dots, n\}$ is a list of disjoint nonempty sets with this union.

::: proposition prop:pltp-permutahedron (The permutahedron) {lean="none: Mathlib has no permutahedron"}
Let $\mathbb{1} = (1, \dots, 1)$ and $a_{ij} = (e_i - e_j)/2$.

1. $\Pi_n = \frac{n + 1}{2} \mathbb{1} + \sum_{i < j} [-a_{ij}, a_{ij}]$. If $u$ has distinct coordinates, then $F(\Pi_n, u)$ is the point whose coordinate $i$ is the rank of $u_i$.
2. The nonempty faces of $\Pi_n$ correspond to the ordered partitions, and the face of $(B_1, \dots, B_r)$ has dimension $n - r$. So $\dim \Pi_n = n - 1$, $f_0 = n!$, $f_1 = n!(n - 1)/2$, and $\Pi_n$ has $2^n - 2$ facets.
:::

::: proof
Let $Z$ be the zonotope of part 1, and let $u$ have distinct coordinates. Then $\langle a_{ij}, u \rangle = (u_i - u_j)/2 \ne 0$. If $u_k$ has rank $\rho$, then by @prop:pltp-zonotope coordinate $k$ of $F(Z, u)$ is $\frac{n+1}{2} + \frac{1}{2}((\rho - 1) - (n - \rho)) = \rho$.

1. Each permutation vector $p$ is $F(Z, p)$, so it is a vertex of $Z$. Conversely, let $v$ be a vertex of $Z$. The cone $N(Z, v)$ has dimension $n$ by @prop:pltp-fan, part 3, so it has an interior point $u$ off the hyperplanes $u_i = u_j$. Then $v \in F(Z, u)$ is a permutation vector. So $Z = \Pi_n$ by @prop:pltp-faces, part 4.
2. Each nonempty face is $F(Z, u)$ for some $u$. Let $B_1, \dots, B_r$ be the level sets of $u$ in the order of increasing values, and let $s_k = |B_1| + \dots + |B_k|$. By @prop:pltp-zonotope, $F(Z, u)$ is a point $q$ plus the sum of the segments $[-a_{ij}, a_{ij}]$ with $i, j$ in one block, and $q_l = (s_{k-1} + s_k + 1)/2$ for $l \in B_k$. The blocks use disjoint coordinates, so the face is a product of shifted permutahedra, one for each block, and its vertices are the products of vertices. So by part 1 for each block, the vertices of the face are the $x$ that map each $B_k$ onto $\{ s_{k-1} + 1, \dots, s_k \}$. These vertices give back $B_1$, the set of $i$ with $x_i = 1$ at some vertex, and then $B_2, B_3, \dots$ in the same way. Each ordered partition occurs, for example with $u = k$ on $B_k$. A sum of segments contains a translate of the sum over a basis of their span. So the face has the dimension of the span of the $e_i - e_j$ with $i, j$ in one block, which is $\sum_k (|B_k| - 1) = n - r$. Now $r = n$ gives $n!$ vertices, $r = n - 1$ gives $\binom{n}{2}(n-1)!$ edges, and $r = 2$ gives $2^n - 2$ facets.
:::

For $n = 4$ this gives $f = (24, 36, 14)$, and our program finds the same from the sum of six segments. The facets with blocks of sizes $1$ and $3$ are hexagons, and the six facets with two blocks of size $2$ are squares (@fig:pltp-permutahedron).

::: figure fig:pltp-permutahedron {fig=g26-pltp-permutahedron}
The permutahedron $\Pi_4$, projected from the space $x_1 + x_2 + x_3 + x_4 = 10$ onto the page. It has 8 hexagons and 6 squares as facets. The front facets are shaded, one hexagon and one square have a second color, and the edges at the back are dashed.
:::

## The Birkhoff polytope

A real $n \times n$ matrix is doubly stochastic if its entries are nonnegative and each row sum and each column sum is $1$. The **Birkhoff polytope** $B_n \subseteq \mathbb{R}^{n \times n}$ is the set of these matrices, with $\langle X, Y \rangle = \sum_{i,j} x_{ij} y_{ij}$. Its entries lie in $[0, 1]$, so it is a bounded H-polyhedron, that is, an H-polytope. The permutation matrix $P_\sigma$ has the entry $1$ at each $(i, \sigma(i))$ and $0$ elsewhere. We write $\sigma$ in one line as $(\sigma(1), \dots, \sigma(n))$, so $P_{(1, 2)}$ is the identity matrix of size $2$.

For $n = 3$ we have
$$ X = \frac{1}{6} \begin{pmatrix} 3 & 3 & 0 \\ 1 & 3 & 2 \\ 2 & 0 & 4 \end{pmatrix} = \frac{1}{2} P_{(1,2,3)} + \frac{1}{3} P_{(2,3,1)} + \frac{1}{6} P_{(2,1,3)} . $$
To find such weights, choose a permutation whose entries in $X$ are positive, take the least of these entries as its weight, subtract, and repeat. Such a permutation exists by @thm:pltp-birkhoff, part 1, applied to the rest divided by its row sum, and each step makes one more entry $0$. Our program finds the same weights.

::: theorem thm:pltp-birkhoff (Birkhoff polytope) {lean="none: Mathlib has part 1 as doublyStochastic_eq_convexHull_permMatrix and nothing on the dimension and facets"}

1. The vertices of $B_n$ are the $n!$ permutation matrices, and $B_n = \operatorname{conv}\{ P_\sigma : \sigma \in S_n \}$.
2. $\dim B_n = (n - 1)^2$.
3. For $n \ge 3$ the facets of $B_n$ are the $n^2$ sets $F_{ij} = \{ X \in B_n : x_{ij} = 0 \}$. For $n = 2$, $B_2$ is a segment.
:::

::: proof

1. Let $X \in B_n$ not be a permutation matrix. A matrix in $B_n$ with entries $0$ and $1$ only has one $1$ in each row and column, so it is some $P_\sigma$. So some entry lies in $(0, 1)$. Let $G$ be the graph with the rows and columns as nodes and an edge $\{i, j\}$ for each $x_{ij} \in (0, 1)$. A row with an entry in $(0, 1)$ has the sum $1$, so it has a second such entry, and the same holds for columns. So $G$ has a cycle, which passes rows and columns in turn. Let $E$ have the entries $+1$ and $-1$ in turn on the edges of the cycle and $0$ elsewhere. All row and column sums of $E$ are $0$, so $X \pm \varepsilon E \in B_n$ for a small $\varepsilon > 0$. So $X$ is not an extreme point, and not a vertex (@prop:pltp-faces, part 4). Conversely, $\langle P_\sigma, X \rangle = \sum_i x_{i \sigma(i)} \le n$ on $B_n$, with equality only for $X = P_\sigma$, so $F(B_n, P_\sigma) = \{ P_\sigma \}$. Now @prop:pltp-faces, part 4, gives $B_n = \operatorname{conv} \operatorname{vert} B_n$.
2. Let $T(X) \in \mathbb{R}^{2n}$ list the row sums and the column sums of $X$. The images $T(E_{1j}) = (e_1, e_j)$, $j = 1, \dots, n$, and $T(E_{i1}) = (e_i, e_1)$, $i = 2, \dots, n$, are independent: in a vanishing combination $\sum_j \alpha_j (e_1, e_j) + \sum_{i \ge 2} \beta_i (e_i, e_1)$, the first half gives $\beta_i = 0$, and then the second half gives $\alpha_j = 0$. Each image $(r, s)$ has $\sum r_i = \sum s_j$, so $\operatorname{rank} T = 2n - 1$, and $\dim \ker T = (n - 1)^2$ by @thm:rank-nullity. Let $J/n$ have all entries $1/n$. Then $B_n \subseteq A = J/n + \ker T$, and $J/n + Y \in B_n$ for $Y \in \ker T$ with all $|y_{ij}| < 1/n$. So $\dim B_n = \dim A = (n - 1)^2$.
3. Since $B_n = A \cap \{ x_{ij} \ge 0 \text{ for all } i, j \}$, each facet is some $F_{ij}$ by @thm:pltp-facets, part 2. Each $F_{ij} = F(B_n, -E_{ij})$ is a face, since $-x_{ij} \le 0$ on $B_n$ with equality at some $P_\sigma$. Fix $(i, j)$, and let $M$ be the mean of the $P_\sigma$ with $\sigma(i) \ne j$. Then $m_{ij} = 0$. For $(k, l) \ne (i, j)$ some such $\sigma$ has $\sigma(k) = l$: if $k = i$ or $l = j$, each $\sigma$ with $\sigma(k) = l$ works, and otherwise $\sigma(i)$ can take $n - 1 \ge 2$ values other than $l$, and one of them is not $j$. So $m_{kl} > 0$. Since $x_{ij}$ is $0$ at $M$ and $1$ at some $P_\sigma$, the affine space $A \cap \{ x_{ij} = 0 \}$ has dimension $(n-1)^2 - 1$, and a small ball about $M$ in it lies in $B_n$. So $F_{ij}$ is a facet. Also $M \notin F_{kl}$ for $(k, l) \ne (i, j)$, so these $n^2$ facets are distinct. For $n = 2$, part 1 gives the segment $[P_{(1,2)}, P_{(2,1)}]$.
:::

For $n = 3$ the theorem gives $6$ vertices, the dimension $4$ and $9$ facets. Our program computes $B_3$ from its rows and finds the dimension $4$ and $f = (6, 15, 18, 9)$.

::: check chk:pltp-examples

1. Find $h_Z$ and the vertices of $Z = [-e_1, e_1] + [-e_2, e_2] + [-(e_1 + e_2), e_1 + e_2]$.
2. Which ordered partition gives the face of $\Pi_4$ that contains $(2, 1, 3, 4)$ and $(1, 2, 3, 4)$?
3. Which of the four sets $F_{ij}$ of $B_2$ are equal?
:::
