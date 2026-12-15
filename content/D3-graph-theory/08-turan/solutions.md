---
title: Solutions
---

## Check yourself

::: answer chk:tur-mantel
1. $\operatorname{ex}(5, K_3) = \lfloor 25/4 \rfloor = 6$, and the only extremal graph is $K_{2,3}$.
2. In the step $\deg v \le \alpha$: the set $N(v)$ is independent only because no edge inside it closes a triangle with $v$.
3. @prop:tur-triangle-count gives at least $10 \cdot (40 - 36)/18 = 20/9 > 2$ triangles, so at least three.
:::

::: answer chk:tur-turan
1. $t_3(7) = 21 - 3 - 2 \cdot 1 = 16$, from the parts $3, 2, 2$. $t_4(7) = 21 - 3 \cdot 1 = 18$, from the parts $2, 2, 2, 1$.
2. Remove a vertex of a largest part of $T_r(n)$. What is left is $T_r(n - 1)$, and the vertex had $n - \lceil n/r \rceil$ neighbours.
3. If $u$ is adjacent to $v$, then $u$ is in $N(v)$ and cannot be joined to itself. Also, a clique of the new graph could contain both $u$ and $v$, and then $v$ cannot take the place of $u$.
:::

::: answer chk:tur-more-proofs
1. The bound is $\frac{1}{n+1} + \frac{n}{2}$, while $\alpha(K_{1,n}) = n$. The bound is poor when the degrees are far apart.
2. With $n = rq$, every degree is $n - q$, so the bound is $\frac{n}{n - q + 1}$. The parts are the largest independent sets, so $\alpha = q$, and the bound is at most $q$.
3. Put $\frac{1}{2}$ on the two ends of one edge. Since $\omega(C_5) = 2$, @thm:tur-motzkin-straus says that $\frac{1}{4}$ is the maximum.
:::

::: answer chk:tur-stability
1. The proof uses that $C$ has no chord and that the cycle through $w$ is not shorter than $C$. Both need a shortest odd cycle.
2. The Petersen graph has girth 5, so it has no triangle, and its 5-cycles show that it is not bipartite. Its minimum degree is $3 \le 2 \cdot 10/5 = 4$.
3. Take $C_5 = v_1 \dots v_5$ and a vertex $w$ joined to $v_1$ and $v_3$.
:::

::: answer chk:tur-bipartite
1. It gives $\operatorname{ex}(n, K_{1,t}) \le \frac{(t-1)n}{2}$. A graph with no $K_{1,t}$ has all degrees at most $t - 1$, and a $(t-1)$-regular graph reaches the bound.
2. The points are $100, 010, 001, 110, 101, 011, 111$. The edges are the triangle $100, 010, 001$, the edges $100$-$011$, $010$-$101$, $001$-$110$, and the edges from $111$ to the three absolute points $110, 101, 011$: nine edges.
3. Two nonzero vectors are dependent only if one is a multiple of the other, and then they name the same point.
:::

::: answer chk:tur-erdos-stone
1. $\chi(W_5) = 4$, since the 5-cycle needs three colors and the centre a fourth, so $\pi(W_5) = \frac{2}{3}$. $Q_3$ is bipartite, so $\pi(Q_3) = 0$.
2. $\chi(K_{3,3,3}) = 3$, so $\operatorname{ex}(n, K_{3,3,3}) = (\frac{1}{2} + o(1)) \frac{n^2}{2}$, and the limit is $\frac{1}{4}$.
3. $K_4$ minus an edge has a triangle and $\chi = 3$.
:::

## Exercises

::: solution exr:tur-small
For $n = 1, \dots, 8$: $t_2(n) = 0, 1, 2, 4, 6, 9, 12, 16$; $t_3(n) = 0, 1, 3, 5, 8, 12, 16, 21$; $t_4(n) = 0, 1, 3, 6, 9, 13, 18, 24$.
:::

::: solution exr:tur-saturated
Since $n \ge r$ and the part sizes differ by at most 1, every part is nonempty. Let the new edge join $u$ and $v$ in one part. Take one vertex from each of the other $r - 1$ parts. With $u$ and $v$ they form a $K_{r+1}$.
:::

::: solution exr:tur-path-caro-wei
The two ends have degree 1 and the other $n - 2$ vertices degree 2, so the bound is $1 + \frac{n-2}{3} = \frac{n+1}{3}$. But $\alpha(P_n) = \lceil n/2 \rceil$. For $n = 8$ the bound is 3 and $\alpha = 4$.
:::

::: solution exr:tur-triangle-count
Let the new edge be $uv$ inside the side $A$. A triangle must use $uv$, since the rest of the graph is bipartite. Its third vertex is a common neighbour of $u$ and $v$, and these are the $n/2$ vertices of the other side. @prop:tur-triangle-count gives $(n^2 + 4)/(3n)$, about $n/3$.
:::

::: solution exr:tur-path-p4
Let $H$ be a connected graph with no $P_4$. If $H$ has a cycle, the cycle is a triangle, since a longer cycle contains $P_4$, and $H$ has no other vertex, since a vertex joined to the triangle gives a $P_4$. If $H$ is a tree, any two edges share a vertex, so $H$ is a star. So a component with $k$ vertices has at most $k$ edges, with equality only for $K_3$. So $\operatorname{ex}(n, P_4) = n$ if $3 \mid n$, reached only by disjoint triangles. Otherwise some component is a star, and $\operatorname{ex}(n, P_4) = n - 1$, reached by disjoint triangles and one star.
:::

::: solution exr:tur-mantel-cs
Equality in $e(G) \le n^2/4$ forces equality in @eq:tur-cs-degrees, so all degrees equal $2e(G)/n = n/2$. It also forces $\deg u + \deg v = n$ for each edge $uv$, so $N(u)$ and $N(v)$ split $V$ into two sets of size $n/2$. Both are independent. A vertex $x \in N(u)$ has no neighbour in $N(u)$, so $N(x) \subseteq N(v)$, and $|N(x)| = n/2$ gives $N(x) = N(v)$. In the same way every vertex of $N(v)$ is adjacent to all of $N(u)$.
:::

::: solution exr:tur-caro-wei-equality
For a union of cliques $K_{k_1}, \dots, K_{k_j}$, both sides equal $j$. For the converse, let $v$ have the least degree $d$, and let $G' = G - N[v]$, where $N[v] = N(v) \cup \{v\}$. Each vertex of $N[v]$ has degree at least $d$, so it adds at most $\frac{1}{d+1}$ to the bound, and the $d + 1$ of them add at most 1. Degrees in $G'$ are at most those in $G$. So by induction
$$ \alpha(G) \ge 1 + \alpha(G') \ge 1 + \sum_{x \in G'} \frac{1}{\deg_{G'} x + 1} \ge \sum_{x \in G} \frac{1}{\deg_G x + 1} . $$
If equality holds, then every vertex of $N[v]$ has degree $d$, and no edge joins $N(v)$ to $G'$. So $N[v]$ is a component in which all degrees are $|N[v]| - 1$, a clique. Equality holds for $G'$ too, and induction finishes the proof.
:::

::: solution exr:tur-turan-unique
Let $G$ have no $K_{r+1}$ and $t_r(n)$ edges, with $n > r$, and take $A$ as in the proof of @thm:tur-turan. All inequalities there are equalities. So each vertex outside $A$ misses exactly one vertex of $A$, and $e(G - A) = t_r(n - r)$. Let $A = \{a_1, \dots, a_r\}$, and let $Q_i$ be the set of outside vertices that miss $a_i$. Two vertices of $Q_i$ are not adjacent, or with $A \setminus \{a_i\}$ they would form a $K_{r+1}$. So $G - A$ is a subgraph of the complete $r$-partite graph with the parts $Q_i$. That graph has at most $t_r(n - r)$ edges by @prop:tur-edge-count, so $G - A$ equals it, and the $Q_i$ have sizes that differ by at most 1. So $G$ is complete $r$-partite with the parts $Q_i \cup \{a_i\}$, and it is $T_r(n)$.
:::

::: solution exr:tur-motzkin-straus
$f$ is continuous on the closed bounded set $\Delta$, so it has a maximum. Take a maximum point $x$ with the fewest nonzero entries. Suppose $u$ and $v$ are in the support and not adjacent. Let $g(s) = f(x + s(e_u - e_v))$ for $-x_u \le s \le x_v$. No term of $f$ contains $x_u x_v$, $x_u^2$ or $x_v^2$, so $g$ is linear in $s$. One end of the interval gives $g \ge f(x)$, so it is a maximum point, and it has one entry fewer. This is a contradiction. So the support $K$ is a clique, with $k \le \omega$ vertices. Then $f(x) = \frac{1}{2}\big(1 - \sum_{v \in K} x_v^2\big)$, and Cauchy-Schwarz gives $\sum_{v \in K} x_v^2 \ge \frac{1}{k}$. So $f(x) \le \frac{1}{2}(1 - \frac{1}{k}) \le \frac{1}{2}(1 - \frac{1}{\omega})$.
:::

::: solution exr:tur-odd-girth
Follow the proof of @thm:tur-andrasfai with a shortest odd cycle $C$, of length $\ell \ge 2k + 1 \ge 5$. The cycle has no chord, and each vertex outside $C$ has at most two neighbours on $C$, by the same argument. So $\sum_{v \in C} \deg v \le 2n$. But the sum is more than $\ell \cdot \frac{2n}{2k+1} \ge 2n$. In the blow-up of $C_{2k+1}$ with parts of size $t$, the shortest odd cycle has length $2k + 1$, and every degree is $2t = \frac{2n}{2k+1}$.
:::

::: solution exr:tur-polarity
The $z$ with $x \cdot z = 0$ form a subspace of dimension 2, with $p^2 - 1$ nonzero vectors, so they form $p + 1$ points. The neighbours of $x$ are these points other than $x$ itself. So $\deg x = p$ if $x$ is absolute, and $p + 1$ otherwise. The equation $x_1^2 + x_2^2 + x_3^2 = 0$ has $p^2 - 1$ nonzero solutions, which form $p + 1$ points. So there are $p + 1$ absolute points, and
$$ 2 e(\operatorname{ER}_p) = (p + 1)\, p + p^2 (p + 1) = p (p + 1)^2 . $$
:::

::: solution exr:tur-reiman
The sum $\sum_v \binom{\deg v}{2}$ counts the pairs $\{a, b\}$ with a common neighbour $v$, once for each such $v$. With no $C_4$, a pair has at most one common neighbour, so the sum is at most $\binom{n}{2}$. By @eq:tur-cs-degrees, $\sum_v (\deg v)^2 \ge 4m^2/n$, so $4m^2/n - 2m \le n(n-1)$. This quadratic inequality in $m$ gives $m \le \frac{n}{4}(1 + \sqrt{4n - 3})$. For $n = p^2 + p + 1$ we have $4n - 3 = (2p + 1)^2$, so the bound is $\frac{1}{2}(p+1)(p^2 + p + 1)$. The graph $\operatorname{ER}_p$ misses it by only $\frac{p+1}{2}$.
:::

::: solution exr:tur-erdos-stone-paper
The paper finds parts of a size that grows like an iterated logarithm of $n$. Its induction on $r$ takes a large complete $r$-partite graph and looks for many vertices joined to large pieces of all its parts. Later work raised the size to order $\log n$.
:::

::: solution exr:tur-andrasfai-paper
The theorem is the one in @rem:tur-andrasfai-general. The sharp graphs join a blow-up of $C_5$ with parts of size $a$ to a Turán graph with $r - 2$ parts of size $3a$.
:::

::: solution exr:tur-motzkin-straus-paper
The paper derives Turán's theorem as in @sec:tur-more-proofs. The maximum can also be reached at points whose support is not a clique. For the path $a b c$, every point $(s, \frac{1}{2}, \frac{1}{2} - s)$ gives $f = \frac{1}{4}$.
:::

::: solution exr:tur-kst-paper
A graph $G$ on $n$ vertices with no $K_{s,t}$ has an adjacency matrix with no $s \times t$ block of 1s. Such a block would have disjoint row and column sets, since the diagonal is 0, so it would give a $K_{s,t}$. The matrix has $2e(G)$ ones, and the bound of the paper, proved by the count of @thm:tur-kst over the columns, gives the theorem.
:::
