---
title: Solutions
---

## Check yourself

::: answer chk:tstb-opening
1. With 9 edges only $K_{3,3}$, by the theorem of Mantel. A triangle-free graph on 6 vertices that is not bipartite has at most $\lfloor \frac{25}{4} \rfloor + 1 = 7$ edges. So with 8 edges the graph is bipartite, and its sides satisfy $k(6 - k) \ge 8$. It is $K_{2,4}$ or $K_{3,3}$ without one edge.
2. It needs $a^2 = 9$ deletions. It has 15 vertices and $5 \cdot 9 = 45$ edges, and $\lfloor \frac{225}{4} \rfloor = 56$.
3. Take $K_{3,3}$, delete an edge $xy$, and join a new vertex $w$ to $x$ and $y$. This has $9 - 1 + 2 = 10$ edges and no triangle. With an edge $x'y'$ in the rest, $w\,x\,y'\,x'\,y$ is a 5-cycle.
:::

::: answer chk:tstb-supersaturation
1. Here $\lfloor \frac{64}{4} \rfloor + 1 = 17$. The graph has a triangle. We delete one edge of it, and 17 edges are left, so at least 4 triangles are left. Rademacher's theorem gives at least $4 + 1 = 5$. The inequality of Moon and Moser gives $\frac{18}{3} \left( \frac{4 \cdot 18}{8} - 8 \right) = 6$, which is better here.
2. $T_3(6)$ has $n = 6$, $m = 12$ and $2 \cdot 2 \cdot 2 = 8$ triangles. The left side is $\frac{8}{12} = \frac{2}{3}$. The right side is $\frac{1}{3} \left( \frac{4 \cdot 12}{6} - 6 \right) = \frac{2}{3}$.
3. From $\frac{1}{2} \left( 1 - \frac{1}{x} \right) = 0.3$ we get $\frac{1}{x} = 0.4$, so $x = 2.5$. With $r = 2$ the bound is $\left( \frac{n}{2.5} \right)^3 \cdot \frac{2.5 \cdot 1.5 \cdot 0.5}{6} = 0.02\, n^3$.
:::

::: answer chk:tstb-majorization
1. $N(b) = \{a, c\}$, so $V_1 = \{b, d\}$ and $U_1 = \{a, c\}$. There is no edge inside $\{a, c\}$, so $V_2 = \{a, c\}$. The graph $H$ is the 4-cycle $a\,b\,c\,d$. It has the new edge $ad$.
2. A graph with no $K_2$ has no edge. Then $V_1 = V$, and $H$ has no edge. The theorem says $0 \ge 0$ for each degree.
3. $V_1$ has $n - \Delta$ vertices, since $x_1$ has $\Delta$ neighbors. For $r = 2$ the graph $H$ is $K_{n - \Delta, \Delta}$, so $e(G) \le e(H) = \Delta(n - \Delta)$.
:::

::: answer chk:tstb-furedi
1. $t_3(12) = 48$, so $t = 3$ and at most 3 deletions make it 3-partite.
2. In the number of parts. The vertices $x_1, x_2, \dots$ are pairwise adjacent, so there are at most $r$ of them. Then $H$ is $r$-partite and has at most $t_r(n)$ edges.
3. By @eq:tstb-inner $\sum_i e(V_i) \le e(H) - e(G)$. Here $V_1$ has $n - \Delta$ vertices and $V_2$ has $\Delta$ vertices, or it is missing for $\Delta = 0$. So $e(H) = \Delta(n - \Delta)$, and we delete the edges inside the parts.
:::

::: answer chk:tstb-stability
1. $T_2(4)$ is a 4-cycle. The center of $K_{1,3}$ has degree 2 in each copy of the 4-cycle, so at most 2 edges are common, and 2 are possible. The distance is $3 + 4 - 2 \cdot 2 = 3$.
2. $\delta = \min \left( \frac{0.02}{6}, \frac{0.0004}{4} \right) = 0.0001$. For $n = 1000$ this is $0.0001 \cdot 10^6 = 100$ missing edges.
3. At least $D = 101$ edges must be deleted. @lem:tstb-far gives at least $\frac{100}{6}(2450 + 101 - 2500) = \frac{100 \cdot 51}{6} = 850$ triangles.
:::

::: answer chk:tstb-minimum-degree
1. Here $r = 4$, and $\frac{3r - 4}{3r - 1}\, n = \frac{8}{11} \cdot 20 = 14.5\ldots < 15$. So @thm:tstb-aes applies.
2. Let the pentagon be $1, 2, 3, 4, 5$. Then $v = 1$, $w_1 = 3$, $w_2 = 4$, $S = \{2\}$ and $T = \{5\}$. Here $k = 0$, and @eq:tstb-brandt says $\delta \le \left( 1 - \frac{3}{5} \right) n = \frac{2n}{5}$.
3. The proof uses $0 \le k \le r - 2$, which is impossible for $r = 1$. The statement is true for $r = 1$: a graph with no $K_2$ has no edge, so it is 1-partite.
:::

::: answer chk:tstb-bipartite-distance
1. $\min \left( 30, 60 - \frac{4 \cdot 3600}{400} \right) = \min(30, 24) = 24$. The conjecture says $\frac{400}{25} = 16$.
2. Let the pentagon be $0, 1, 2, 3, 4$, and let 5 be adjacent to 0. There are $m = 6$ edges, and the degrees of $0, \dots, 5$ are $3, 2, 2, 2, 2, 1$. With $e(R_v) = 6 - \sum_{u \in N(v)} d(u)$ we get $1, 1, 2, 2, 1, 3$. The mean is $\frac{10}{6}$, and the bound of the theorem is $6 - \frac{4 \cdot 36}{36} = 2$.
3. The difference is $\frac{n^2}{4} - 2m + \frac{4m^2}{n^2} = \left( \frac{n}{2} - \frac{2m}{n} \right)^2 \ge 0$. The two numbers are equal only for $m = \frac{n^2}{4}$. So for $r = 2$ @thm:tstb-efps is at least as good as @thm:tstb-furedi, if we round both bounds down to whole numbers.
:::

::: answer chk:tstb-computing
1. Let the pentagon be $0, 1, 2, 3, 4$, and let 5 be adjacent to 0. Then $x_1 = 0$ with degree 3, $V_1 = \{0, 2, 3\}$ and $U = \{1, 4, 5\}$. There is no edge inside $U$, so $V_2 = \{1, 4, 5\}$. One edge lies inside a part, the edge $23$.
2. They form a complete subgraph. If there are $k$ of them, then $G$ contains $K_k$. A larger complete subgraph can exist, since the choice is greedy.
3. A partition into two sides stays the same when the two sides are exchanged. So we can keep one vertex, here $n - 1$, on a fixed side.
:::

## Exercises

::: solution exr:tstb-turan-plus-edge
Let the edge $xy$ join two vertices of one part of $K_{4,4}$. Each triangle must contain $xy$, because $K_{4,4}$ has none, and the third vertex is any of the 4 vertices of the other part. So there are 4 triangles. Rademacher's bound is $\lfloor 8/2 \rfloor = 4$. The inequality of Moon and Moser gives $\frac{17}{3} \left( \frac{4 \cdot 17}{8} - 8 \right) = \frac{17}{6} = 2.83\ldots$, so 3.

In $T_3(9)$ each part has 3 vertices. A complete subgraph on 4 vertices must contain the new edge, and one vertex of each of the other two parts. There are $3 \cdot 3 = 9$ of them.
:::

::: solution exr:tstb-five-vertices
If the graph is not bipartite, its shortest odd cycle has length 5, since there is no triangle. This cycle has all 5 vertices and all 5 edges, so the graph is the pentagon. One deletion makes it bipartite.

If the graph is bipartite, its sides have 1 and 4 vertices or 2 and 3. In the first case there are at most 4 edges. In the second case the graph is $K_{2,3}$ without one of its 6 edges. All these edges look the same, so this is one graph. It needs no deletion.
:::

::: solution exr:tstb-prism
Both graphs have 9 edges. Let a copy of $K_{3,3}$ on the vertices of the prism have the sides $A$ and $B$. Each of the two triangles of the prism has two vertices on the same side, so it has an edge that is not in this copy. So at most $9 - 2 = 7$ edges are common, and the distance is at least $9 + 9 - 2 \cdot 7 = 4$.

Take $A = \{1, 2', 3'\}$ and $B = \{2, 3, 1'\}$. The edges of the prism inside the sides are $2'3'$ and $23$. So 7 edges are common, and the distance is 4.
:::

::: solution exr:tstb-23-edges
@thm:tstb-furedi gives $25 - 23 = 2$ deletions. @thm:tstb-efps gives $23 - \frac{4 \cdot 529}{100} = 1.84$, so 1 deletion. By @prop:tstb-nonbipartite a triangle-free graph on 10 vertices that is not bipartite has at most $\lfloor \frac{81}{4} \rfloor + 1 = 21$ edges. So the graph is bipartite, and no deletion is needed.
:::

::: solution exr:tstb-dense-conjecture
Let $c = m/n^2 \ge \frac{1}{5}$. By @thm:tstb-efps at most $(c - 4c^2)\, n^2$ deletions are enough. The function $c - 4c^2$ has the derivative $1 - 8c < 0$ in this range, so it is at most its value at $\frac{1}{5}$, and this is $\frac{1}{5} - \frac{4}{25} = \frac{1}{25}$. The function is strictly decreasing, so the full number $\frac{n^2}{25}$ comes only for $m = \frac{n^2}{5}$.
:::

::: solution exr:tstb-rademacher-sharp
1. Let $X$ be the larger part of $T_2(n)$, with $\lceil n/2 \rceil$ vertices, and $Y$ the other part. Choose $x \in X$ and join it to $q$ other vertices of $X$. This is possible for $q \le \lceil n/2 \rceil - 1$. The new edges form a star, and there is no triangle inside $X$. No triangle has two vertices in $Y$. So each triangle consists of a new edge and a vertex of $Y$, and there are $q \lfloor n/2 \rfloor$ of them. For $n \ge 3$ the value $q = 1$ is allowed, and it gives $\lfloor n/2 \rfloor$ triangles.
2. The new edge forms a triangle with each vertex of the larger part, so there are $\lceil n/2 \rceil = \lfloor n/2 \rfloor + 1$ triangles. This is one more than the minimum.
3. The graph $K_{2,2,2} = T_3(6)$ has 12 edges and $2 \cdot 2 \cdot 2 = 8 < 9$ triangles.
:::

::: solution exr:tstb-moon-moser-edges
1. For $s = 2$ the inequality is $\frac{k_3}{m} \ge \frac{1}{3} \left( \frac{4m}{n} - n \right)$. So $k_3 \ge \frac{m(4m - n^2)}{3n}$.
2. For $s = 2$ the sets $C$ are the single vertices, and $a(C)$ is the degree. The lower bound for $P$ uses the inequality of Cauchy and Schwarz for the degrees, with equality exactly when all degrees are equal. The upper bound uses that each vertex that is not adjacent to both ends of an edge $A$ gives at most one partner. There is equality exactly when each such vertex outside $A$ is adjacent to one end of $A$. The final inequality is an equality exactly when both bounds are.
3. In a complete multipartite graph with parts of equal size all degrees are equal. The two ends of an edge lie in different parts, so each other vertex is adjacent to one of them. Now let $G$ satisfy the two conditions of part 2. Suppose that $u$ and $v$ are not adjacent, that $v$ and $w$ are not adjacent, and that $u \ne w$. If $uw$ were an edge, then $v$ would be adjacent to one of its ends. So $u$ and $w$ are not adjacent. The relation "equal or not adjacent" is therefore an equivalence relation, and $G$ is complete multipartite. A vertex in a part of $p$ vertices has degree $n - p$, so all parts have the same size. There are at least 2 parts because $m \ge 1$.
:::

::: solution exr:tstb-majorizing-graphs
1. All degrees are 2, so $x_1$ can be any vertex $i$. Then $U_1 = \{i - 1, i + 1\}$, taken modulo 5, has no edge, and $H$ is the complete bipartite graph with the sides $\{i - 1, i + 1\}$ and the other three vertices. The five choices of $i$ give five different sets with two vertices, so there are 5 graphs. All are isomorphic to $K_{2,3}$.
2. All degrees in $G$ are 1. All degrees in $K_{1,3}$ and in $K_{2,2}$ are at least 1, so every copy of each of them majorizes $G$. In the construction $x_1$ has degree 1, so $V_1$ has 3 vertices and $H \cong K_{1,3}$. The graph $K_{2,2}$ does not occur.
3. The largest degree is 2. It occurs at the three vertices of the triangle and at the middle vertex of the path. If $x_1$ is the middle vertex, then $U_1$ consists of the two ends of the path, with no edge. So $H = K_{4,2}$ with 8 edges. If $x_1$ is in the triangle, then $U_1$ consists of two adjacent vertices, which give two parts. So $H = K_{4,1,1}$ with $4 + 4 + 1 = 9$ edges.
:::

::: solution exr:tstb-best-nonbipartite
1. Take $K_{p,q}$ with $p = \lfloor \frac{n-1}{2} \rfloor$ and $q = \lceil \frac{n-1}{2} \rceil$. Since $n \ge 5$, both numbers are at least 2. Delete one edge $xy$, add a new vertex $w$, and join it to $x$ and $y$. There are $n$ vertices and $pq - 1 + 2 = \lfloor \frac{(n-1)^2}{4} \rfloor + 1$ edges. A triangle would contain $w$, $x$ and $y$, but $x$ and $y$ are not adjacent. Choose $x' \ne x$ on the side of $x$ and $y' \ne y$ on the side of $y$. Then $w\,x\,y'\,x'\,y$ is a 5-cycle, so the graph is not bipartite.
2. The number of edges is $1 \cdot 2 + 2 \cdot 2 + 2 \cdot 2 + 2 \cdot 1 + 1 \cdot 1 = 13$, and $\lfloor \frac{49}{4} \rfloor + 1 = 13$. The degrees are the sums of the sizes of the two adjacent sets: $1 + 2 = 3$, $1 + 2 = 3$, $2 + 2 = 4$, $2 + 1 = 3$ and $2 + 1 = 3$. So the smallest degree is 3. In the graph of part 1 the vertex $w$ has degree 2.
:::

::: solution exr:tstb-pentagon-clique
1. A complete subgraph has at most 2 vertices in the 5-cycle and at most $r - 2$ in the rest, so there is no $K_{r+1}$. A coloring uses at least 3 colors on the 5-cycle and $r - 2$ other colors on $K_{r-2}$, so $G$ is not $r$-partite. A vertex of the 5-cycle has degree $2 + (r - 2) = r$. A vertex of $K_{r-2}$ has degree $n - 1 = r + 2$. So $\delta(G)/n = \frac{r}{r + 3}$. For $r = 2$ this is $\frac{2}{5} = \frac{3r - 4}{3r - 1}$. For $r \ge 3$ it is smaller, because $(3r - 4)(r + 3) - r(3r - 1) = 6r - 12 > 0$.
2. Let $\beta = b/a$. Then $n = (5 + (r - 2) \beta)\, a$. The two kinds of vertices have the degrees $(2 + (r - 2) \beta)\, a$ and $(5 + (r - 3) \beta)\, a$. Divided by $n$ they are
$$ 1 - \frac{3}{5 + (r - 2) \beta} \qquad \text{and} \qquad 1 - \frac{\beta}{5 + (r - 2) \beta} . $$
The first number increases with $\beta$. The second one decreases, since $\frac{\beta}{5 + (r - 2) \beta} = \frac{1}{5/\beta + r - 2}$ increases. For $\beta = 3$ both are $1 - \frac{3}{3r - 1} = \frac{3r - 4}{3r - 1}$. For $\beta \ne 3$ one of them is smaller than this, and so is $\delta(G)/n$.
3. With single vertices in the place of the independent sets we have $b = 1$, and $b = 3a$ is impossible. For $r \ge 3$ the ratio $\delta(G)/n$ is then smaller than the number in @thm:tstb-aes, and for large $a$ it is close to $\frac{2}{5}$. The sets of size $3a$ give exactly this number.
:::

::: solution exr:tstb-large-cut
1. A star has one bipartition: the center on one side and the leaves on the other. For each $W_i$ choose with probability $\frac{1}{2}$ which side goes to the left and which one to the right, independently for all $i$. A single vertex goes to the left or to the right. Each of the $f$ edges inside a set $W_i$ joins the two sides. An edge between two different sets joins the two sides with probability $\frac{1}{2}$, by independence. So the expected number of edges between the left and the right is $f + \frac{m - f}{2} = \frac{m + f}{2}$. Some choice gives at least this number of edges (@prop:dp-first-moment).
2. We use induction on $n$. For $n = 1$ take one single vertex. Let $n \ge 2$, and take a spanning tree with a root and a leaf $x$ at the largest distance from the root. Let $y$ be the parent of $x$. All children of $y$ are leaves, since a grandchild of $y$ would be farther from the root than $x$. If two children of $y$ are adjacent in $G$, we take them as a set $W_1$, and it is a star with one edge. If not, let $W_1$ consist of $y$ and all its children. Then $G[W_1]$ is a star with the center $y$. In both cases the rest of the tree is connected or empty. If it is not empty, we use the induction hypothesis for the graph on the rest.
3. A star with $w \ge 2$ vertices has $w - 1 \ge \frac{w}{2}$ edges. At most one vertex is not in a star, so $f \ge \frac{n - 1}{2}$. With part 1 there is a bipartite subgraph with at least $\frac{m}{2} + \frac{n - 1}{4}$ edges. For $K_n$ with odd $n$ this number is $\frac{n(n - 1)}{4} + \frac{n - 1}{4} = \frac{(n - 1)(n + 1)}{4}$. This is the product of $\frac{n-1}{2}$ and $\frac{n+1}{2}$, and no bipartite graph on $n$ vertices has more edges.
:::

::: solution exr:tstb-compute-distance
Call `Table(n)`, or go through the graphs of `TriangleFree(n)` and take the largest value of `Distance` for each number $m$ of edges.

| $n$ | largest number of deletions | for these $m$ | $\lfloor n^2/25 \rfloor$ |
| --- | --- | --- | --- |
| 1 to 4 | 0 | all | 0 |
| 5 | 1 | 5 | 1 |
| 6 | 1 | 5 to 7 | 1 |
| 7 | 1 | 5 to 10 | 1 |
| 8 | 2 | 10 to 12 | 2 |
| 9 | 2 | 10 to 16 | 3 |

The conjecture is true for all these $n$. For $n = 9$ it allows $\frac{81}{25} = 3.24$, but no graph needs 3 deletions. For the other $n$ the whole part of $\frac{n^2}{25}$ is reached. The largest $m$ with a positive value is, for $n \ge 5$, $\lfloor \frac{(n-1)^2}{4} \rfloor + 1$, as @prop:tstb-nonbipartite says.
:::

::: solution exr:tstb-lean-five
The function `turanNumber` is defined by the number of edges of a graph on a finite type, so Lean can compute it with `decide`. The theorem of Turán gives the bound with `Fintype.card V`, and we replace this by 5.

```lean
import Mathlib.Combinatorics.SimpleGraph.Extremal.Turan

open SimpleGraph Finset

/-- The Turán graph `T₂(5)` has 6 edges. -/
example : turanNumber 5 2 = 6 := by decide

/-- A graph on 5 vertices with no triangle has at most 6 edges. -/
example {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hV : Fintype.card V = 5) (h : G.CliqueFree 3) : #G.edgeFinset ≤ 6 := by
  have bound : #G.edgeFinset ≤ turanNumber (Fintype.card V) 2 :=
    CliqueFree.card_edgeFinset_le h
  rw [hV] at bound
  have six : turanNumber 5 2 = 6 := by decide
  omega
```
:::

::: solution exr:tstb-majorization-equality
1. Let $G$ be tight, and let $H$ be the graph of @thm:tstb-degree-majorization. It is $r$-partite and majorizes $G$, so it has the same degrees, and then $H = G$. So $G$ is complete multipartite with at most $r$ nonempty parts. Suppose that there are fewer than $r$. If a part has at least 2 vertices, we split it into two nonempty parts. The new complete multipartite graph has at most $r$ parts, it majorizes $G$, and some degrees are larger, a contradiction. So all parts have one vertex, and $G = K_n$ with $n < r$.
2. Let $V(v)$ be the part of $G$ that contains $v$, so $d_G(v) = n - \lvert V(v) \rvert$. Let $H$ be $r$-partite and majorize $G$, and fix a partition of $V$ into at most $r$ nonempty independent sets of $H$. With $W(v)$ as in the hint, $d_H(v) \le n - \lvert W(v) \rvert$. So $\lvert W(v) \rvert \le \lvert V(v) \rvert$ for each $v$. The vertices of one set $W$ contribute $\lvert W \rvert \cdot \frac{1}{\lvert W \rvert} = 1$ to the sum of the hint, so
$$ r \ge \sum_v \frac{1}{\lvert W(v) \rvert} \ge \sum_v \frac{1}{\lvert V(v) \rvert} = r . $$
So $\lvert W(v) \rvert = \lvert V(v) \rvert$ for each $v$, and $d_H(v) \le n - \lvert V(v) \rvert = d_G(v)$. With $d_H(v) \ge d_G(v)$ the degrees are equal.
3. Let $r = 2$, and let $G$ and $H$ be the 4-cycles $1\,2\,3\,4$ and $1\,3\,2\,4$. Both are copies of $K_{2,2}$ with all degrees 2. By part 2 $G$ is tight, and $H \neq G$ because $13$ is an edge only of $H$.
:::

::: solution exr:tstb-stability-k4
1. For $r = 3$ the theorem allows $\delta = \min \left( \frac{\varepsilon}{6}, \frac{\varepsilon^2}{6} \right)$, and this is $\frac{\varepsilon^2}{6}$ for $\varepsilon \le 1$. For $\varepsilon = 0.1$ and $n = 600$ it allows $\frac{0.01}{6} \cdot 360\,000 = 600$ missing edges, and $t_3(600) = 120\,000$.
2. The graph $H$ has $\frac{1}{2}(n^2 - (k + a)^2 - k^2 - (k - a)^2) = \frac{1}{2}(n^2 - 3k^2) - a^2$ edges, and the first term is $t_3(n)$. Let $A_1, A_2, A_3$ be the parts of $H$ in this order, let $B_1, B_2, B_3$ be the parts of a copy of $T_3(n)$, and let $x_{ij} = \lvert A_i \cap B_j \rvert$. The edit distance is also the number of pairs that are a non-edge in exactly one of the two graphs. Both graphs have non-edges only inside parts, so it is
$$ \sum_i \binom{\lvert A_i \rvert}{2} + 3 \binom{k}{2} - 2 \sum_{i,j} \binom{x_{ij}}{2} = 3k^2 + a^2 - \sum_{i,j} x_{ij}^2 . $$
The terms of degree 1 cancel, because the numbers $\lvert A_i \rvert$, the numbers $\lvert B_j \rvert$ and the numbers $x_{ij}$ have the sum $n$ each. The numbers $x_{1j}$ have the sum $k + a$, and each is at most $k$. If two of them lie strictly between 0 and $k$, then we can move 1 from the smaller one to the larger one, and the sum of the squares grows. So $\sum_j x_{1j}^2 \le k^2 + a^2$. Also $\sum_j x_{2j}^2 \le k^2$ and $\sum_j x_{3j}^2 \le (k - a)^2$. Therefore the edit distance is at least $3k^2 + a^2 - k^2 - a^2 - k^2 - (k - a)^2 = 2ak - a^2$. There is equality when we move $a$ vertices from $A_1$ to $A_3$.
3. Let $\alpha$ be a rational number with $9 \varepsilon < \alpha < 1$. Choose $k \ge 1$ such that $a = \alpha k$ is a whole number. The distance of $H$ from $T_3(n)$ is $(2 \alpha - \alpha^2) k^2 > \alpha k^2 > 9 \varepsilon k^2 = \varepsilon n^2$. As $H$ has no $K_4$ and the theorem holds for $\delta$, more than $\delta n^2$ edges are missing. So $\alpha^2 k^2 > 9 \delta k^2$, that is, $\delta < \frac{\alpha^2}{9}$. This holds for each $\alpha > 9 \varepsilon$ of this kind, so $\delta \le \frac{81 \varepsilon^2}{9} = 9 \varepsilon^2$.
:::

::: solution exr:tstb-turan-plus-one
1. A complete subgraph on $r + 1$ vertices has two vertices in one part, so it contains the new edge. It has one vertex in each of the other $r - 1$ parts, and each of these parts has $\frac{n}{r}$ vertices.
2. As $r$ divides $n$, $t_r(n) = \left( 1 - \frac{1}{r} \right) \frac{n^2}{2}$ by @prop:tur-edge-count. So $\frac{1}{x} \cdot \frac{n^2}{2} = \frac{1}{r} \cdot \frac{n^2}{2} - 1$, which gives the formula. From $n \ge 2r$ we get $\frac{2}{n^2} \le \frac{1}{2r^2} < \frac{1}{r}$. So $0 < \frac{1}{x} < \frac{1}{r}$ and $x > r$.
3. The bound of @cor:tstb-many-cliques is
$$ \frac{n^{r+1}}{(r+1)!} \prod_{j=1}^{r} \left( 1 - \frac{j}{x} \right) . $$
For $j < r$ the factor is at least $1 - \frac{j}{r} = \frac{r - j}{r}$. For $j = r$ it is $1 - r \left( \frac{1}{r} - \frac{2}{n^2} \right) = \frac{2r}{n^2}$. The product is at least $\frac{(r-1)!}{r^{r-1}} \cdot \frac{2r}{n^2}$. So
$$ k_{r+1}(G) \ge \frac{n^{r+1}}{(r+1)!} \cdot \frac{(r-1)!}{r^{r-1}} \cdot \frac{2r}{n^2} = \frac{2}{r + 1} \left( \frac{n}{r} \right)^{r-1} . $$
For $r = 2$ this is $\frac{2}{3} \cdot \frac{n}{2} = \frac{n}{3}$ triangles. The theorem of Rademacher gives the best number $\frac{n}{2}$. For each $r$ and all large $n$ that $r$ divides, the graph of part 1 has the smallest number of $K_{r+1}$ [@lovaszsimonovits1983]. We do not prove this here.
:::

::: solution exr:tstb-pentagon-map
1. Suppose that $G$ is not bipartite, and let $C$ be a shortest odd cycle, of length $\ell \ge 5$. Each vertex of $G$ has at most two neighbors on $C$, as in the proof of @prop:tstb-nonbipartite. So the sum of the degrees on $C$ is at most $2n$, and $\ell \cdot \frac{3n}{8} < 2n$. This gives $\ell < \frac{16}{3}$, so $\ell = 5$. A bipartite graph has a homomorphism to the 5-cycle: send one side to 1 and the other side to 2. So let $v_1 \dots v_5$ be a 5-cycle in $G$.
2. Let $x$ be a vertex of $G$. The vertices of the cycle that are adjacent to $x$ are pairwise not adjacent. So there are at most two of them, and two of them have the form $v_{i-1}, v_{i+1}$. The sets $A_i$ are therefore disjoint, and a vertex of $B$ has at most one neighbor on the cycle. The sum of the degrees of $v_1, \dots, v_5$ is at most $2(n - \lvert B \rvert) + \lvert B \rvert$ and more than $\frac{15n}{8}$, so $\lvert B \rvert < \frac{n}{8}$. The vertices of $A_i$ are not adjacent to $v_{i+2}$ or $v_{i+3}$. These two vertices are adjacent, so their neighborhoods are disjoint, and together they have more than $\frac{6n}{8}$ vertices. So $\lvert A_i \rvert < \frac{n}{4}$. Two vertices of $A_i$ have the common neighbor $v_{i+1}$, and so have a vertex of $A_i$ and one of $A_{i+2}$. Vertices with a common neighbor are not adjacent. So only edges between $A_i$ and $A_{i+1}$ are left.
3. Let $x$ be a vertex. The entries of the list that are adjacent to $x$ are pairwise not adjacent. At most two of them are among $v_1, \dots, v_5$. The vertex $b$ is adjacent to $a_1$ and $a_2$. So if $x$ is adjacent to more than one of $b, a_1, a_2$, then it is adjacent to $a_1$ and $a_2$ and not to $b$. The vertex $a_1$ is adjacent to $v_5$ and $v_2$, and $a_2$ is adjacent to $v_1$ and $v_3$. In this case $x$ can only be adjacent to $v_4$ on the cycle. So $x$ is adjacent to at most 3 entries in each case. This stays true if a vertex occurs two times in the list. Therefore the sum of the degrees of the 8 entries is at most $3n$. But it is more than $8 \cdot \frac{3n}{8} = 3n$, a contradiction. The same holds for $A_i$ and $A_{i+1}$ for each $i$.
4. Let $b \in B$. It has more than $\frac{3n}{8} - \frac{n}{8} = \frac{n}{4}$ neighbors outside $B$, so they do not all lie in one set $A_j$. By part 3 no two of the sets with neighbors of $b$ are consecutive. Among three of the five indices two are always consecutive, so there are exactly two such sets, $A_{i-1}$ and $A_{i+1}$. Let $f(b) = i$, and let $f(a) = i$ for $a \in A_i$. An edge between $b$ and a vertex outside $B$ then goes to consecutive numbers, and so does an edge outside $B$ by part 2.

   Let $bb'$ be an edge with both ends in $B$, and suppose that $f(b)$ and $f(b')$ are not consecutive. Then they are equal or differ by 2, and in both cases there is a set $A_j$ that contains neighbors of $b$ and of $b'$. We number the cycle so that $f(b) = 1$ and $j = 2$. So $b$ has neighbors $b_2 \in A_2$ and $b_5 \in A_5$, and $b'$ has a neighbor $b'_2 \in A_2$. Consider the list $b, b', b'_2, v_1, b_5, b_2, v_3, v_4$. The first five entries form a closed walk $b\,b'\,b'_2\,v_1\,b_5\,b$, and $x$ is adjacent to at most two of them, because no two consecutive ones are both adjacent to $x$. The last three form a path $b_2\,v_3\,v_4$, so $x$ is adjacent to at most two of them, and to two only if they are $b_2$ and $v_4$. In this case $x$ is not adjacent to $b$, $v_1$ and $b_5$, since $b_2$ is adjacent to $b$ and $v_1$, and $v_4$ is adjacent to $b_5$. The two entries $b'$ and $b'_2$ are adjacent, so $x$ is adjacent to at most one of them. So $x$ is adjacent to at most 3 entries in each case. This is the same contradiction as in part 3.
5. All degrees are $3 = \frac{3 \cdot 8}{8}$. Let $f$ be a homomorphism to the 5-cycle. The vertices $i, i + 1, \dots, i + 4$ form a 5-cycle. Its image is a closed walk of 5 steps of $+1$ or $-1$ modulo 5. The sum of the steps is odd, between $-5$ and $5$, and divisible by 5, so all steps are equal. So $f(j + 1) - f(j)$ is the same for $j = i, \dots, i + 3$. This holds for each $i$, so it is one number $\pm 1$ for all $j$ modulo 8. Then the sum of the 8 steps around the outer cycle is $\pm 8$, which is not divisible by 5, a contradiction.
:::

::: solution exr:tstb-book
1. Each triangle has 3 edges, so it is counted 3 times in $\sum_e t_e$. The sum $\sum_{e = uv} t_e(d(u) + d(v))$ goes over all pairs of a triangle and one of its edges. In a triangle each vertex lies on two edges, so each triangle contributes $2(d(x) + d(y) + d(z))$. The sum over all triangles of $d(x) + d(y) + d(z)$ is $\sum_v t(v) d(v) = S$.
2. Let a vertex $w$ be adjacent to $j$ of the three vertices $x, y, z$. It contributes $j$ to the left side. To the right side it contributes $1 + \binom{j}{2}$, which is $1, 1, 2, 4$ for $j = 0, 1, 2, 3$. So the right side is not smaller. The sum over all triangles gives $S \le nT + \sum_e t_e^2$, since $t_e$ occurs in $t_e$ triangles.
3. The first factor is not negative by the choice of $b$. For $e = uv$ exactly $t_e$ vertices are adjacent to both ends, so $d(u) + d(v) - t_e$ vertices are adjacent to at least one end. This number is at most $n$, so the second factor is not negative.
4. The sum $\sum_{e = uv} (d(u) + d(v))$ is $\sum_v d(v)^2$. With part 1 the sum of part 3 is
$$ b \left( nm + 3T - \sum_v d(v)^2 \right) - 3nT - \sum_e t_e^2 + 2S . $$
By part 2 this is at most $b \left( nm - \sum_v d(v)^2 \right) + 3bT - nT + \sum_e t_e^2$. As $t_e \le b$, we have $\sum_e t_e^2 \le 3bT$. The result is $b \left( nm - \sum_v d(v)^2 \right) + (6b - n) T$, and it is at least the sum of part 3, which is not negative.
5. By the inequality of Cauchy and Schwarz $\sum_v d(v)^2 \ge \frac{4m^2}{n} > nm$, because $4m > n^2$. The graph has a triangle, so $b \ge 1$, and the first term in part 4 is negative. So $(6b - n) T > 0$, and $b > \frac{n}{6}$.
:::
