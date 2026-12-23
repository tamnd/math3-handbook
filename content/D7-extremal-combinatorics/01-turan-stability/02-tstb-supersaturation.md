---
title: One edge too many
---

Before we look below the maximum, we look above it. By @thm:tur-mantel a graph with $\lfloor n^2/4 \rfloor + 1$ edges has a triangle. Does it have one triangle or many? Add an edge $xy$ to the larger part of $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$. Then $xy$ forms a triangle with each of the $\lfloor n/2 \rfloor$ vertices of the other part, and there are no other triangles. @fig:tstb-rademacher shows this for $n = 10$.

::: figure fig:tstb-rademacher {fig=d7-tstb-rademacher width=0.62}
The Turán graph $T_2(10) = K_{5,5}$ with one more edge $xy$ in the lower part, 26 edges in all. The edge and its two ends form a triangle with each of the 5 upper vertices. The ten sides of these triangles that go up are drawn dark.
:::

Rademacher proved that no graph does better.

::: theorem thm:tstb-rademacher (Rademacher's theorem)
Let $n \ge 1$. Every graph with $n$ vertices and $\lfloor n^2/4 \rfloor + 1$ edges has at least $\lfloor n/2 \rfloor$ triangles.
:::

::: proof
Plan: we use induction on $n$ and delete a vertex $v$ of smallest degree. The number of edges is such that $v$ has degree at most $\lfloor n/2 \rfloor$. For odd $n$ the smaller graph already has enough triangles. For even $n$ one more triangle is missing, and we find it at $v$, or the graph has the form of @fig:tstb-rademacher.

For $n \le 2$ there is no graph with so many edges. For $n = 3$ the graph is a triangle. Let $n \ge 4$, let $G$ have $m = \lfloor n^2/4 \rfloor + 1$ edges, and assume the theorem for $n - 1$. Note that a graph on $n - 1$ vertices with more than $\lfloor (n-1)^2/4 \rfloor + 1$ edges has at least $\lfloor (n - 1)/2 \rfloor$ triangles too, since we can delete edges first. Let $v$ be a vertex of smallest degree $d(v)$.

*Case 1: $n = 2k + 1$.* Here $k \ge 2$ and $m = k^2 + k + 1$. The mean of the degrees is
$$ \frac{2m}{n} = \frac{2k^2 + 2k + 2}{2k + 1} = k + \frac{k + 2}{2k + 1} < k + 1 , $$
so $d(v) \le k$. The graph $G - v$ has $2k$ vertices and at least $k^2 + 1$ edges, so it has at least $k = \lfloor n/2 \rfloor$ triangles.

*Case 2: $n = 2k$.* Here $k \ge 2$ and $m = k^2 + 1$. The mean of the degrees is $k + \frac{1}{k} < k + 1$, so $d(v) \le k$. The graph $G - v$ has $2k - 1$ vertices, and $\lfloor (2k-1)^2/4 \rfloor = k^2 - k$.

If $d(v) \le k - 1$, then $G - v$ has at least $k^2 - k + 2$ edges. It has a triangle, and we delete one edge of this triangle. At least $k^2 - k + 1$ edges remain, so at least $k - 1$ triangles remain. Together with the destroyed triangle there are at least $k$.

If $d(v) = k$, then $G - v$ has $k^2 - k + 1$ edges and at least $k - 1$ triangles. If two neighbors of $v$ are adjacent, then $v$ lies in a triangle, and we have $k$ triangles. Otherwise $N(v)$ is an independent set of $k$ vertices. Each $u \in N(v)$ has $d(u) \ge d(v) = k$, and all its neighbors lie in the set $W$ of the $k$ other vertices. So $u$ is adjacent to all of $W$. This gives $k^2$ edges between $N(v)$ and $W$. The last edge of $G$ must lie inside $W$, and it forms a triangle with each of the $k$ vertices of $N(v)$.
:::

So the number of triangles jumps from 0 to $\lfloor n/2 \rfloor$ when one edge is added to the maximum.

## The inequality of Moon and Moser

For a graph $G$ let $k_s(G)$ be the number of complete subgraphs on $s$ vertices. We write $k_s$ if $G$ is fixed. So $k_1 = n$, $k_2 = m$, and $k_3$ is the number of triangles. If $k_s$ is large compared with $k_{s-1}$, then $k_{s+1}$ is large compared with $k_s$. The reason is a double count of pairs of complete subgraphs that differ in one vertex, as in @fig:tstb-moon-moser.

::: figure fig:tstb-moon-moser {fig=d7-tstb-moon-moser width=0.95}
The double count for $s = 3$. The triangle $A = \{a_1, a_2, a_3\}$ and a vertex $w$ outside it. (a) If $w$ is adjacent to all of $A$, then $w$ forms a triangle with each of the three sides of $A$. (b) If $w$ is adjacent to $a_2$ and $a_3$ only, it forms a triangle with one side, the shared face $\{a_2, a_3\}$. (c) If two edges are missing, there is no such triangle.
:::

::: theorem thm:tstb-moon-moser (The inequality of Moon and Moser)
Let $s \ge 2$, and let $G$ be a graph on $n$ vertices with $k_s(G) > 0$. Then
$$ \frac{k_{s+1}(G)}{k_s(G)} \ge \frac{1}{s^2 - 1} \left( \frac{s^2 k_s(G)}{k_{s-1}(G)} - n \right) . $$ {#eq:tstb-moon-moser}
:::

::: proof
Plan: we count in two ways the ordered pairs $(A, B)$ of complete subgraphs on $s$ vertices with exactly $s - 1$ common vertices. We go through the common part for a lower bound, and through $A$ and the new vertex for an upper bound.

As $k_s > 0$, also $k_{s-1} > 0$. For a complete subgraph $C$ on $s - 1$ vertices let $a(C)$ be the number of complete subgraphs on $s$ vertices that contain $C$. The common part $C$ of $A$ and $B$ determines $a(C)(a(C) - 1)$ ordered pairs, so the number of pairs is
$$ P = \sum_C a(C)^2 - \sum_C a(C) . $$
Each $A$ contains $s$ of the sets $C$, so $\sum_C a(C) = s k_s$. By the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz) $\sum_C a(C)^2 \ge (s k_s)^2 / k_{s-1}$. This gives
$$ P \ge \frac{s^2 k_s^2}{k_{s-1}} - s k_s . $$

For the upper bound fix $A$. A partner $B$ has one vertex $w$ outside $A$, and $w$ is adjacent to all vertices of $A$ except possibly one. If $w$ is adjacent to all of $A$, it gives $s$ partners. If it is adjacent to all but one, it gives one partner. Let $c(A)$ be the number of vertices adjacent to all of $A$. The other $n - s - c(A)$ vertices give at most one partner each, so $A$ has at most
$$ s\, c(A) + n - s - c(A) = (s - 1)\, c(A) + n - s $$
partners. Each complete subgraph on $s + 1$ vertices contains $s + 1$ sets $A$, so $\sum_A c(A) = (s + 1) k_{s+1}$. We get
$$ P \le (s - 1)(s + 1) k_{s+1} + (n - s) k_s . $$
The two bounds for $P$ together give $(s^2 - 1) k_{s+1} \ge s^2 k_s^2 / k_{s-1} - n k_s$. We divide by $(s^2 - 1) k_s$.
:::

::: example ex:tstb-26-edges (10 vertices and 26 edges)
Let $G$ have $n = 10$ vertices and $m = 26 = \lfloor 100/4 \rfloor + 1$ edges. By @thm:tstb-rademacher it has at least 5 triangles. Now use @eq:tstb-moon-moser with $s = 2$, $k_1 = 10$ and $k_2 = 26$:
$$ k_3 \ge \frac{26}{3} \left( \frac{4 \cdot 26}{10} - 10 \right) = \frac{26 \cdot 0.4}{3} = 3.46\ldots $$
The number of triangles is a whole number, so the inequality of Moon and Moser gives at least 4. It is weaker here. For many edges it is strong: the graph $K_{10}$ has $m = 45$, and the bound is $\frac{45}{3}(18 - 10) = 120 = \binom{10}{3}$.
:::

## Many complete subgraphs above the number of Turán

We can use the inequality again and again, from $s = 2$ up. The result is easy to write if we express the number of edges as $m = (1 - \frac{1}{x}) \frac{n^2}{2}$ with a real number $x \ge 1$. For a whole number $x$ that divides $n$ this is the number of edges of $T_x(n)$.

::: corollary cor:tstb-many-cliques (Complete subgraphs from the number of edges)
Let $r \ge 1$, and let $G$ be a graph with $n \ge 1$ vertices and $m = \left( 1 - \frac{1}{x} \right) \frac{n^2}{2}$ edges, where $x \ge r$ is a real number. Then
$$ k_{r+1}(G) \ge \left( \frac{n}{x} \right)^{r+1} \frac{x(x-1) \cdots (x - r)}{(r+1)!} . $$
:::

::: proof
Plan: the inequality of Moon and Moser turns a lower bound for $k_s/k_{s-1}$ into one for $k_{s+1}/k_s$, and we multiply these bounds.

If $x = r$, the right side is 0. Let $x > r$. We show by induction on $s$ that for $2 \le s \le r + 1$
$$ k_{s-1} > 0 \quad \text{and} \quad \frac{k_s}{k_{s-1}} \ge \frac{(x - s + 1)\, n}{s x} . $$ {#eq:tstb-ratio}
For $s = 2$ the left side is $m/n = \frac{(x - 1) n}{2x}$, so there is equality. Suppose that @eq:tstb-ratio holds for some $s \le r$. Then $x > r \ge s$, so the right side is positive and $k_s > 0$. By @eq:tstb-moon-moser
$$ \frac{k_{s+1}}{k_s} \ge \frac{n}{s^2 - 1} \left( \frac{s(x - s + 1)}{x} - 1 \right) = \frac{n}{s^2 - 1} \cdot \frac{(s - 1)(x - s)}{x} = \frac{(x - s)\, n}{(s + 1) x} . $$
This is @eq:tstb-ratio for $s + 1$. The product of the ratios for $s = 2, \dots, r + 1$ and of $k_1 = n = \frac{n}{x} \cdot x$ is the bound.
:::

Let $r \ge 1$ and $\varepsilon > 0$ be fixed, and let $G$ have at least $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ edges. Then $1/x \le 1/r - \varepsilon$, so $x$ exceeds $r$ by at least an amount that depends only on $r$ and $\varepsilon$. By the corollary $G$ has at least $c\, n^{r+1}$ complete subgraphs on $r + 1$ vertices, with a number $c > 0$ that depends only on $r$ and $\varepsilon$. This is the largest possible order, since $n$ vertices have only $\binom{n}{r+1}$ subsets of $r + 1$ vertices. The effect has the name **supersaturation of cliques**: above the number of Turán there is not only one $K_{r+1}$, but a positive share of all possible ones. Chapter 2 proves the same for every forbidden graph.

::: pitfall pit:tstb-one-more (One edge and a positive share)
Supersaturation with $c\, n^{r+1}$ copies needs $\varepsilon n^2/2$ more edges than the bound, not one. One more edge gives $\lfloor n/2 \rfloor$ triangles and not $c\, n^3$. The graph of @fig:tstb-rademacher shows that no better bound holds with one more edge.
:::

::: check chk:tstb-supersaturation
1. A graph has 8 vertices and 18 edges. What do @thm:tstb-rademacher and @eq:tstb-moon-moser say about its triangles?
2. Show that there is equality in @eq:tstb-moon-moser for the Turán graph $T_3(6)$ and $s = 2$.
3. Which bound does @cor:tstb-many-cliques give for the triangles of a graph with $0.3\, n^2$ edges?
:::
