---
title: Solutions
---

## Check yourself

::: answer chk:rmvl-opening
1. Take two sets of 4 points with two triples in each, for example $123$, $124$, $567$, $568$. Any three of the triples come from both sets of 4 points. They contain both triples of one set, with 4 points, and one more triple with 3 other points. So they cover 7 points.
2. The progression is $1 + 3 \equiv 2 \cdot 2$. We need $a = 1$, $b = 3$ and $c = 2$ in the proof of @prop:rmvl-construction. With $x = 0$ in $X$ the triangle has the points $y = 1$ in $Y$ and $z = 4$ in $Z$. The three triples are $\{0, 1, 2\}$, $\{7, 1, 4\}$ and $\{0, 2, 4\}$, each written in the order $X, Y, Z$. They cover 0 and 7 in $X$, 1 and 2 in $Y$, and 2 and 4 in $Z$, which are 6 points.
3. Each triple contains 3 pairs of points, and no pair is in two triples. There are $\binom{n}{2}$ pairs, so there are at most $\frac{1}{3} \binom{n}{2}$ triples.
:::

::: answer chk:rmvl-triangle-removal
1. The regularity of $(Y, Z)$ gives the density between the two sets of neighbors of $x$. The densities are at least $2\varepsilon$, so these sets have at least $\varepsilon \lvert Y \rvert$ and $\varepsilon \lvert Z \rvert$ vertices. For smaller sets regularity says nothing.
2. All three can. The edges inside a part can form a triangle. If the pairs $(V_1, V_2)$, $(V_1, V_3)$, $(V_2, V_3)$ are all of small density, or all not regular, they can contain triangles too. So all three types must be deleted.
3. Delete one edge from each triangle. These are at most $5n$ deletions, which is less than $\varepsilon n^2$ for $n > \frac{5}{\varepsilon}$.
:::

::: answer chk:rmvl-ruzsa-szemeredi
1. The $t$ triangles have no common edges. So one deletion destroys at most one of them.
2. It gives $\frac{9 \cdot 5}{64} \approx 0.7$, so at least one triple. The true value is 6. The constant $\frac{1}{64}$ is chosen for a short proof.
3. We have $r_3(3k) \le k \, r_3(3) = 2k$. So $r_3(3k + 1) \le 2k + 1$ and $r_3(3k + 2) \le 2k + 2$. For $n = 3k$, $3k + 1$, $3k + 2$ the number $\frac{2n + 2}{3}$ is $2k + \frac{2}{3}$, $2k + \frac{4}{3}$ and $2k + 2$.
:::

::: answer chk:rmvl-corners
1. The lines $x = 2$, $y = 3$ and $x + y = 5$. Any two of them are adjacent, so they give three edges.
2. For $s \in S$ there are $8 - s$ points $(s + y, y)$ in $[8]^2$. So $\lvert A \rvert = 7 + 6 + 4 = 17$. The proof uses only $n \lvert S \rvert = 12$ of them.
3. If $d = 0$, then $s = a + b$, and all three lines go through the point $(a, b)$.
:::

::: answer chk:rmvl-graph-removal
1. Here $\Delta = 2$, and the condition is $(\frac{1}{2} - \varepsilon)^2 \ge 4 \varepsilon$. For $\varepsilon = \frac{1}{20}$ it says $0.2025 \ge 0.2$, which is true. For $\varepsilon = \frac{1}{10}$ it says $0.16 \ge 0.4$, which is false.
2. It says that the number $e(V_1, V_2)$ differs from $d \lvert V_1 \rvert \lvert V_2 \rvert$ by at most $\varepsilon \lvert V_1 \rvert \lvert V_2 \rvert$. In fact the two numbers are equal by the definition of the density.
3. There are 8: we can begin at each of 4 vertices and go in 2 directions.
:::

::: answer chk:rmvl-erdos-stone
1. In the step with Turán's theorem. More than $\frac{n^2}{4}$ edges give only a triangle, and for $r > 2$ we need a $K_{r+1}$.
2. Then $r = 1$, and $T_1(n)$ has no edges. The theorem says that every $H$-free graph on $n \ge n_0$ vertices has at most $\varepsilon n^2$ edges.
3. A cycle lies in one block of the graph. The blocks here are the triangle, which has only 3 vertices, and a bipartite graph, which has no odd cycle.
:::

::: answer chk:rmvl-critical
1. All 10 edges. For an edge of the rim see @ex:rmvl-critical-list. For the edge between the hub and a vertex $v$ of the rim, color the rim with 3 colors such that only $v$ has the color 3. Without this edge the hub can have the color 3 too.
2. No. It is 3-colorable, and it has two disjoint 5-cycles, so an odd cycle survives each deletion. So $\operatorname{ex}(n, H) \ge \lfloor \frac{n^2}{4} \rfloor + 1$ for all $n > 2$.
3. In the bound for the vertices outside $V_1$ that are not adjacent to $u$ or to $v$. Without it the common neighborhoods $N_j$ could be small.
:::

::: answer chk:rmvl-testing
1. It needs exactly $n$ deletions, so it is $\varepsilon$-far if and only if $n > \varepsilon n^2$, that is, $\varepsilon < \frac{1}{n}$. For large $n$ and fixed $q$ the test accepts nearly always, since a sample contains one of the triangles with probability at most $\binom{q}{3} \cdot \frac{6n}{n^3}$.
2. The first is not hereditary: a graph with an edge has an induced subgraph with one vertex and no edge. The second is hereditary.
3. We need $2 e^{-q/20000} \le \frac{1}{3}$, so $q \ge 20000 \ln 6$. This gives $q = 35\,836$.
:::

::: answer chk:rmvl-computing
1. Here $w = r_3(4) + 1 = 4$. The search looks at $\{5\}$ and $\{4, 5\}$. It cannot add 3, because of $3, 4, 5$. It continues with $\{2, 4, 5\}$ and $\{1, 2, 4, 5\}$, which has 4 members. It never has to go back.
2. Otherwise it would be a set in $\{1, \dots, m - 1\}$ with more than $r_3(m - 1)$ members.
3. The system has $17 \cdot 5 = 85$ triples on 51 points, so $f(51; 6, 3) \ge 85$.
:::

## Exercises

::: solution exr:rmvl-half
1. The lemma gives the part $0.8 \cdot 0.4^3 = 0.0512$. A random graph has about $\frac{1}{8} = 0.125$.
2. The theorem says that the part is at least $\frac{1}{8} - 3 \cdot \frac{1}{10} < 0$, which is no information. The bound $\frac{1}{8} - 3 \varepsilon$ is positive for $\varepsilon < \frac{1}{24}$.
:::

::: solution exr:rmvl-five-nine
The set $\{1, 2, 4, 8, 9\}$ is an example. The sums of two different members are $3, 5, 6, 9, 10, 10, 11, 12, 13, 17$, and no one is the double of a member.

Suppose that a set $S \subseteq \{1, \dots, 8\}$ has 5 members and no progression. Four consecutive numbers contain at most $r_3(4) = 3$ members. So one half contains 3 members and the other half 2. The map $x \mapsto 9 - x$ exchanges the halves, so let $\{1, 2, 3, 4\}$ contain 3 members. They are $\{1, 2, 4\}$ or $\{1, 3, 4\}$, since the other choices are progressions.

- With $1, 2, 4$ the numbers 6 and 7 are impossible because of $2, 4, 6$ and $1, 4, 7$. So $5, 8 \in S$, but $2, 5, 8$ is a progression.
- With $1, 3, 4$ the numbers 5 and 7 are impossible because of $3, 4, 5$ and $1, 4, 7$. So $6, 8 \in S$, but $4, 6, 8$ is a progression.
:::

::: solution exr:rmvl-small-corners
In $[2]^2$ the only corner is $(1,1), (2,1), (1,2)$. So the answer is 3. In $[3]^2$ the corners $(1,1), (2,1), (1,2)$ and $(2,2), (3,2), (2,3)$ are disjoint, so at most $9 - 2 = 7$ points are possible. The set of 7 points in @pit:rmvl-corner-sign has no corner. So the answer is 7.
:::

::: solution exr:rmvl-which-critical
- $K_4$: each edge is critical, and $\operatorname{ex}(n, K_4) = t_3(n)$ for all $n$.
- $C_6$: the chromatic number is 2, and it stays 2 without an edge. There is no critical edge.
- $C_7$: each edge is critical, and $\operatorname{ex}(n, C_7) = t_2(n) = \lfloor \frac{n^2}{4} \rfloor$ for large $n$.
- The wheels with a rim of 4 or 6 vertices have no critical edge by @ex:rmvl-critical-list.
- The wheel with a rim of 5 vertices has chromatic number 4 and critical edges, so its extremal number is $t_3(n)$ for large $n$.

In a wheel with an odd rim the edges at the hub are critical too. Color the rim with 3 colors such that one vertex $v$ is the only one with the color 3. Without the edge between the hub and $v$ the hub can have the color 3.
:::

::: solution exr:rmvl-fano
1. Any two of the three lines have one common point, and these three points are different. So the lines cover $9 - 3 = 6$ points.
2. By part 1, any three of the chosen lines must have a common point. Two of the lines have exactly one common point $p$. So all others go through $p$, and there are at most 3 lines. Three lines through $p$ cover 7 points, so they satisfy the condition. The answer is 3.
3. We have $f(7; 6, 3) = 3$, so three lines through a point are the best system on 7 points, also among the systems that are not linear. The seven lines of the plane are the largest linear system, since $\frac{1}{3} \binom{7}{2} = 7$. The six-point condition costs more than one half of them.
:::

::: solution exr:rmvl-one-triangle
Part 1 follows from part 2 and @thm:rmvl-ruzsa-szemeredi. For part 2 let $G$ be a graph with $g(n)$ edges in which each edge is in exactly one triangle. Let $S$ be the set of its triangles. Then $S$ is linear, $\lvert S \rvert = \frac{g(n)}{3}$, and $G$ is the graph of the triples of $S$. Each triangle of $G$ is in $S$. So $S$ satisfies the six-point condition by @prop:rmvl-triangles, and $\frac{g(n)}{3} \le f(n; 6, 3)$.

Now let $S$ be a system with $f(n; 6, 3)$ triples. By @lem:rmvl-linear it has a linear subset $S'$ with at least $f(n; 6, 3) - \frac{n}{4}$ triples. In the graph of $S'$ each edge is in exactly one triangle, and it has $3 \lvert S' \rvert$ edges. So $3 \lvert S' \rvert \le g(n)$, and $f(n; 6, 3) \le \frac{g(n)}{3} + \frac{n}{4}$.
:::

::: solution exr:rmvl-easy-few
1. Delete one edge from each triangle. These are at most $Cn \le \varepsilon n^2$ deletions if $n \ge \frac{C}{\varepsilon}$. The argument works as long as the graph has at most $\varepsilon n^2$ triangles.
2. $G$ has $\binom{k}{3}$ triangles, which is about $\frac{1}{6} n^{2.7}$. A triangle-free subgraph of $K_k$ has at most $\frac{k^2}{4}$ edges. So $\binom{k}{2} - \lfloor \frac{k^2}{4} \rfloor$ deletions are necessary and enough, which is about $\frac{1}{4} n^{1.8}$. The argument of part 1 gives only the bound $\frac{1}{6} n^{2.7}$, which is more than the number of all edges. In $K_k$ one edge is in $k - 2$ triangles, so one deletion destroys many of them.
:::

::: solution exr:rmvl-both-signs
1. A set without the three points for all $d \ne 0$ has no corner, so $c^*(n) \le c(n)$. Now let $A \subseteq [n]^2$ have $c(n)$ points and no corner. For a pair of whole numbers $z$ let $A_z = A \cap (z - A)$. The sum of all $\lvert A_z \rvert$ is $\lvert A \rvert^2$, and at most $(2n - 1)^2$ of these sets are not empty. So some $A_z$ has at least $\frac{c(n)^2}{(2n - 1)^2}$ points. If $A_z$ contained the three points with some $d < 0$, then the map $p \mapsto z - p$ would give a corner in $A_z \subseteq A$ with $-d > 0$. So $A_z$ has no such points for any $d \ne 0$, and $\lvert A_z \rvert \le c^*(n)$. This gives $c(n)^2 \le (2n - 1)^2 c^*(n)$.
2. If $c^*(n) \le \varepsilon^2 n^2$ for large $n$, then $c(n) \le 2n \cdot \varepsilon n = 2 \varepsilon n^2$.
3. In $[2]^2$ there are two triples of points to avoid: the corner $(1,1), (2,1), (1,2)$ and the triple $(2,2), (1,2), (2,1)$ with $d = -1$. The set $\{(1,1), (1,2), (2,2)\}$ avoids both, so $c^*(2) = 3$. In $[3]^2$ the corner $(1,1), (3,1), (1,3)$ and the triples $(2,2), (1,2), (2,1)$ and $(3,3), (2,3), (3,2)$ with $d = -1$ are disjoint. So $c^*(3) \le 6$, and the 6 points with $x \ne y$ show that 6 is possible. The negative $d$ costs one point.
:::

::: solution exr:rmvl-roth-modulo
1. Let $A$ be a set of residues without a progression modulo $m$, and write its members as numbers in $\{1, \dots, m\}$. An equation $x + y = 2z$ is also a congruence. So the numbers have no progression, and $\varrho(m) \le r_3(m)$. For the other bound let $q = \frac{m+1}{2}$ and take a set in $\{1, \dots, q\}$ with $r_3(q)$ members and no progression. As in the proof of @prop:rmvl-lower it has no progression modulo $m$. By @cor:rmvl-roth we get $\varrho(m) \le r_3(m) = o(m)$.
2. The set $\{0, 1, 3\}$ works: the sums are $1, 3, 4$ and the doubles are $0, 2, 6$. So $\varrho(7) \ge 3$. Suppose that $A$ has 4 residues. Each of the 6 pairs $x, y$ in $A$ has a middle $z$ with $x + y \equiv 2z$, and $z$ is one of the 3 residues that are not in $A$. For $z \notin A$ the other two residues $u, v \notin A$ lie in one or two of the three pairs $\{z - d, z + d\}$. So at most two of these pairs are in $A$, and exactly two only if $\{u, v\}$ is the third pair. Since $6 = 3 \cdot 2$, we have $u + v \equiv 2z$ for each choice of $z$. Then also $z + v \equiv 2u$. The difference is $u - z \equiv 2z - 2u$, so $3(u - z) \equiv 0$ and $u = z$, a contradiction.
:::

::: solution exr:rmvl-pentagon-five
1. The graph $K_4$ with one more vertex and one more edge has 7 edges. It has no $C_5$, because the fifth vertex has degree 1. For the upper bound let $G$ be $K_5$ without two edges $e$ and $f$. The graph $K_5$ has $\frac{4!}{2} = 12$ cycles of length 5, and each edge is in $\frac{12 \cdot 5}{10} = 6$ of them. If $e$ and $f$ have a common vertex, two of the cycles contain both: the path $e, f$ can be closed through the other two vertices in two orders. So at least $12 - 6 - 6 + 2 = 2$ cycles avoid $e$ and $f$. If $e$ and $f$ are disjoint, even more cycles contain both, namely 4. So $G$ contains $C_5$. A graph with 8 or more edges contains such a $G$.
2. A cycle lies in one block, and each block has only 4 vertices. $G$ has $6b$ edges. The Turán graph has $\lfloor \frac{(3b+1)^2}{4} \rfloor$ edges. For $b = 1$ this is $4 < 6$, and for $b = 2$ it is $12 = 12$. For $b \ge 3$ we have $\frac{(3b+1)^2}{4} \ge 6b + 1$, because $9b^2 - 18b - 3 \ge 24$. So $T_2(n)$ has more edges for all $b \ge 3$.
:::

::: solution exr:rmvl-edge-test
1. The test accepts if $X \ge \frac{1}{4} - \frac{7}{8} \varepsilon$. By @prop:rmvl-sample with $\eta = \frac{7}{8} \varepsilon$ the number $X$ differs from $\mu = \frac{2m}{n^2}$ by $\eta$ or more with probability at most
$$ 2 e^{-q \eta^2 / 2} \le 2 e^{-245/128} < 0.3 . $$
If $G \in \mathcal{P}$, then $\mu \ge \frac{1}{4}$. The test rejects only if $X < \mu - \eta$. Now let $G$ be $\varepsilon$-far from $\mathcal{P}$. By adding edges we can reach a graph in $\mathcal{P}$ with $\lceil \frac{n^2}{8} \rceil$ edges, so $\lceil \frac{n^2}{8} \rceil - m > \varepsilon n^2$. So $m < \frac{n^2}{8} - \varepsilon n^2 + 1$. For $n \ge \frac{1}{\varepsilon}$ and $\varepsilon < \frac{1}{8}$ this gives
$$ \mu < \frac{1}{4} - 2 \varepsilon + \frac{2}{n^2} \le \frac{1}{4} - 2 \varepsilon + 2 \varepsilon^2 \le \frac{1}{4} - \frac{7}{4} \varepsilon . $$
The test accepts only if $X \ge \mu + \eta$. In both cases the error has probability less than $\frac{1}{3}$.
2. Let the test have one-sided error and look at $q$ vertices. Take $n \ge 2q + 2$ and $k = \lceil \frac{n}{2} \rceil + 1$. For a set $Q$ of at most $q$ vertices let $G$ be a complete graph on $k$ vertices outside $Q$, and let all other vertices be isolated. This is possible, since $n - k \ge q$. The graph has $\frac{k(k-1)}{2} \ge \frac{1}{2} \left( \frac{n}{2} + 1 \right) \frac{n}{2} > \frac{n^2}{8}$ edges, so it is in $\mathcal{P}$. The sample can be the set $Q$, and then the test sees no edge and must accept. This holds for each $Q$. So the test always accepts the graph with no edges. But this graph is $\varepsilon$-far from $\mathcal{P}$, since $\frac{n^2}{8} > \varepsilon n^2$.
:::

::: solution exr:rmvl-corner-search
The function `CornerFree` in `examples/D7/removal` looks for the smallest set of points that meets each corner. It takes a corner with no removed point and tries each of its points. It stops when the disjoint corners that are left need too many further points. The search through all subsets gives the same values for $n \le 4$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $c(n)$ | 1 | 3 | 7 | 11 | 17 | 22 |
| $c^*(n)$ | 1 | 3 | 6 | 10 | 14 | 20 |

The quotients $c(n)/n^2$ are 1, 0.75, 0.778, 0.688, 0.68 and 0.611. They do not decrease at each step: the value rises from $n = 2$ to $n = 3$. An optimal set for $n = 4$ need not be the set of the figure, but it has 11 points and misses exactly one point in each of the five corners of @ex:rmvl-grid-four. The one point outside these corners, $(4, 4)$, is always in an optimal set.
:::

::: solution exr:rmvl-lean-five
The first statement is a finite check over the 56 subsets with 5 members. The difference $d$ is at most 3, because $a + 2d \le 8$. The kernel of Lean evaluates it. The second statement is the claim.

```lean
import Mathlib.Data.Finset.Powerset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic

open Finset

/-- The finite check. -/
theorem fiveOfEight : ∀ S ∈ (Icc 1 8).powersetCard 5,
    ∃ a ∈ S, ∃ d ∈ Icc 1 3, a + d ∈ S ∧ a + 2 * d ∈ S := by
  decide +kernel

/-- A subset of {1, ..., 8} with 5 members has three terms in progression. -/
example (S : Finset ℕ) (hS : S ⊆ Icc 1 8) (h : #S = 5) :
    ∃ a d, 0 < d ∧ a ∈ S ∧ a + d ∈ S ∧ a + 2 * d ∈ S := by
  obtain ⟨a, ha, d, hd, h₁, h₂⟩ := fiveOfEight S (mem_powersetCard.mpr ⟨hS, h⟩)
  exact ⟨a, d, (mem_Icc.mp hd).1, ha, h₁, h₂⟩
```
:::

::: solution exr:rmvl-diameter-two
Let us call a pair $\{x, v\}$ *covered* if $x$ and $v$ are adjacent or have a common neighbor.

1. Let $e$ be an edge in a triangle. After the deletion of $e$ some pair $\{x, v\}$ is not covered. It is not the pair of the ends of $e$, since these have a common neighbor. So $x$ and $v$ are not adjacent in $G$, and each path with two edges between them uses $e$. Two such paths have no common edge, so there is only one. Its middle vertex is $y$, and $e$ is one of its two edges.
2. A pair in $Q$ determines its path $x, y, v$. So it is $\varphi(e)$ for one or two edges $e$. The number of edges outside $E_1$ is $\lvert Q \rvert + D$.
3. Let $T$ be the set of the $D$ triples $\{x, y, v\}$, where $\varphi(xy) = \varphi(yv) = \{x, v\}$. This set is linear. Suppose that two triples have two common points. If these points are adjacent in $G$, they form an edge $e$ in both triples, and $\varphi(e)$ determines the triple. If they are not adjacent, they are the pair $\{x, v\}$ of both triples, and this pair determines $y$.

   Put each vertex into one of three classes at random. A triple is kept if $y$ is in the second class and $x$, $v$ are in the first and third in some order. This has probability $\frac{2}{27}$. So for some choice at least $\frac{2}{27} D$ triples are kept. Let $x, y, v$ be a triangle of the graph of the kept triples, with the vertices in the first, second and third class. Then $xy$ and $yv$ are edges of $G$, and $\{x, v\}$ is a pair in $Q$ with exactly one common neighbor. This is $y$, so the triangle is a triple that was kept. By @prop:rmvl-triangles the kept triples satisfy the six-point condition. So $\frac{2}{27} D \le f(n; 6, 3) = o(n^2)$ by @thm:rmvl-ruzsa-szemeredi.
4. Let $c$ be a neighbor of $a$ in $F$ with $c \in N(b)$. If $ac \in E_1$, then $a, b, c$ would be a triangle with an edge of $E_1$, which is impossible. So $\{a, c\} \in Q$, and $b$ is its common neighbor. There are $q_b(a)$ such $c$. All other neighbors of $a$ in $F$ are among the $n - d(b)$ vertices outside $N(b)$.
5. The sum of $q_b(a)$ over all $b$ is at most $n$, since each pair has one common neighbor. So the mean over $b \in N(a)$ gives
$$ d_F(a) \le n - \frac{1}{d(a)} \sum_{b \in N(a)} d(b) + \frac{n}{d(a)} . $$
Let $W$ be the set of all $a$ with $d(a) \ge \sqrt{n}$. For $a \in W$ the last term is at most $\sqrt{n}$. For $a \notin W$ we use $d_F(a) \le n$. The edges with both ends in $W$ occur twice in the double sum, with $\frac{d(b)}{d(a)} + \frac{d(a)}{d(b)} \ge 2$. At most $n \sqrt{n}$ edges have an end outside $W$. So
$$ 2 \lvert F \rvert = \sum_a d_F(a) \le n^2 - 2 \bigl( e(G) - n^{3/2} \bigr) + n^{3/2} = n^2 - 2 e(G) + 3 n^{3/2} . $$
The pairs in $Q$ are not adjacent in $G$, so $\lvert F \rvert = \lvert E_1 \rvert + \lvert Q \rvert = e(G) - D$. So $4 e(G) \le n^2 + 2D + 3 n^{3/2}$, and this is $(1 + o(1)) n^2$ by part 3.

Z. Füredi proved that for large $n$ the maximum is exactly $\lfloor \frac{n^2}{4} \rfloor$ [@furedi1992]. His proof also uses the theorem of Ruzsa and Szemerédi.
:::

::: solution exr:rmvl-two-graphs
1. Let $\delta_i$ be the number of @thm:rmvl-graph-removal for $H_i$ and $\frac{\varepsilon}{2}$, and let $\delta = \min(\delta_1, \delta_2)$. There is a set $D_i$ of at most $\frac{\varepsilon}{2} n^2$ edges of $G$ whose deletion destroys all copies of $H_i$. Delete $D_1 \cup D_2$. A deletion creates no copies, so the result contains neither $H_1$ nor $H_2$.
2. We may assume that $\varepsilon \le 1$. Let $k = \lceil \frac{2}{\varepsilon} \rceil$. Let $\delta$ be the smallest of the numbers of @thm:rmvl-graph-removal for $C_3, C_5, \dots, C_{2k+1}$ and $\frac{\varepsilon}{2k}$. As in part 1 we destroy all these cycles with at most $\frac{\varepsilon}{2} n^2$ deletions. Then, as long as there is a vertex whose degree is positive and less than $\frac{\varepsilon n}{2}$, delete all edges at this vertex. Each vertex is used at most once, so these are at most $\frac{\varepsilon}{2} n^2$ more deletions. In the new graph $G'$ each degree is 0 or at least $\frac{\varepsilon n}{2}$.

   Suppose that $G'$ has an odd cycle, and let $C$ be a shortest one, with length $\ell \ge 2k + 3 \ge 5$. No vertex has more than two neighbors on $C$. For a vertex of $C$ a third neighbor gives a chord. The chord divides $C$ into two cycles whose lengths have the sum $\ell + 2$, and one of them is odd and shorter than $\ell$. Now let $v$ be outside $C$ with at least three neighbors on $C$. They divide $C$ into at least three arcs with the sum of lengths $\ell$, so some arc has an odd length $a$. With $v$ it forms an odd cycle of length $a + 2$. So $a \ge \ell - 2$, and the two or more other arcs have total length at most 2. So they have length 1, and one of them forms a triangle with $v$, a contradiction.

   So the sum of the degrees on $C$ is at most $2n$. It is also at least $\ell \cdot \frac{\varepsilon n}{2}$. So $\ell \le \frac{4}{\varepsilon} \le 2k$, a contradiction. So $G'$ has no odd cycle, and it is bipartite.
:::

::: solution exr:rmvl-seven-four
1. Let four triples of $S$ lie on 7 points, and let $d_p$ be the number of these triples that contain the point $p$. The sum of the $d_p$ is 12. Any two triples have at most one common point, so $\sum_p \binom{d_p}{2}$ pairs of the triples meet. With 7 points and the sum 12 this is smallest if five $d_p$ are 2 and two are 1. So at least 5 of the 6 pairs meet. Let $T_1, T_2$ be the pair that may not meet. Then any two of $T_1, T_3, T_4$ meet. If their common points were different, the three triples would cover $9 - 3 = 6$ points. So they have a common point, which is the common point $p$ of $T_3$ and $T_4$. The same holds for $T_2, T_3, T_4$. So all four triples contain $p$, and they cover $1 + 4 \cdot 2 = 9$ points, a contradiction.
2. The systems in the proof of @prop:rmvl-lower are linear and have the six-point condition. By part 1 no 7 points contain 4 of their triples. Their size is at least $\frac{n \, r_3(n)}{64}$, and @eq:rmvl-behrend gives $n^{2 - \gamma}$.
3. A pair of points is in at most 3 triples of the system, because 4 triples with a common pair lie on 6 points. Count the pairs of a triple and a pair of points in it: $3 \lvert S \rvert \le 3 \binom{n}{2}$.
:::

::: solution exr:rmvl-pentagon-stability
1. Let $abc$ be a triangle. If no other vertex is adjacent to two of $a, b, c$, then the neighborhoods of $a$, $b$, $c$ outside the triangle are disjoint. So $3(\delta(G) - 2) \le n - 3$, which is false. So some $v$ is adjacent to two of them, say to $a$ and $b$. Now suppose that a vertex $w$ outside $\{a, b, c, v\}$ is adjacent to two of $a$, $c$, $v$. Then there is a $C_5$:
   - for $a$ and $c$ the cycle $w, a, v, b, c$;
   - for $a$ and $v$ the cycle $w, a, c, b, v$;
   - for $c$ and $v$ the cycle $w, c, a, b, v$.

   If there is no such $w$, then the neighborhoods of $a$, $c$, $v$ outside the four vertices are disjoint. Each has at least $\delta(G) - 3$ vertices. So $3 (\delta(G) - 3) \le n - 4$, and $\delta(G) \le \frac{n + 5}{3}$, a contradiction.
2. For $n \ge 15$ we have $\frac{9n}{20} \ge \frac{n+5}{3}$, since this means $7n \ge 100$. So $G$ has no triangle by part 1. As $\frac{9n}{20} > \frac{2n}{5}$, @thm:tstb-aes with $r = 2$ says that $G$ is bipartite.
3. Suppose that $s = \lceil \gamma n \rceil$ vertices are deleted, and let $G_m$ be the graph with the $m = n - s$ vertices that are left. We compare with $\frac{m^2}{4}$. As $\frac{n^2}{4} - \frac{m^2}{4} = \sum_{j=m+1}^{n} \left( \frac{j}{2} - \frac{1}{4} \right)$, we have
$$ e(G_m) - \frac{m^2}{4} \ge \sum_{j=m+1}^{n} \left( \frac{j}{2} - \frac{1}{4} - \frac{9j}{20} \right) - \frac{\gamma}{160} n^2 \ge \frac{sm}{20} - \frac{s}{4} - \frac{\gamma}{160} n^2 . $$
Here $m \ge \frac{n}{2} - 1$ and $\gamma n \le s \le \gamma n + 1$. So the right side is at least $\left( \frac{\gamma}{40} - \frac{\gamma}{160} \right) n^2$ minus a constant times $n$. For large $n$ this is at least $\frac{\gamma}{80} m^2$. So $G_m$ has at least $\left( \frac{1}{2} + \frac{\gamma}{40} \right) \frac{m^2}{2}$ edges. By @thm:esst-erdos-stone with $r = 2$ and $t = 2$ it contains $K_{2,2,2}$ for large $m$. This graph contains $C_5$, since $C_5$ has a coloring with 3 colors and at most 2 vertices of each color. This is a contradiction.
4. Let $\delta_1$ be the number of @thm:tstb-stability for $r = 2$ and $\frac{\varepsilon}{2}$. Let $\gamma = \min\left( \frac{\delta_1}{2}, \frac{\varepsilon}{2}, \frac{1}{2} \right)$ and $\delta = \frac{\gamma}{320}$. Let $G$ be $C_5$-free with at least $t_2(n) - \delta n^2$ edges. For large $n$ this is at least $\frac{n^2}{4} - \frac{\gamma}{160} n^2$. The deletions of part 3 stop after fewer than $\gamma n$ steps, at a graph on $m > \frac{n}{2} - 1$ vertices in which each degree is more than $\frac{9m}{20}$. By part 2 it is bipartite. Let $G'$ be $G$ without all edges at the deleted vertices. Then $G'$ is bipartite, and at most $\gamma n^2$ edges are missing. So $G'$ has at least $t_2(n) - (\delta + \gamma) n^2 \ge t_2(n) - \delta_1 n^2$ edges and distance at most $\frac{\varepsilon}{2} n^2$ from $T_2(n)$. So $G$ has distance at most $\left( \gamma + \frac{\varepsilon}{2} \right) n^2 \le \varepsilon n^2$.
:::

::: solution exr:rmvl-group-corners
1. Let $M = \lvert \Gamma \rvert$. Take a graph with three classes that are copies of $\Gamma$. Its $3M$ vertices are the lines $x = a$, $y = b$ and $x + y = s$ with $a, b, s \in \Gamma$. Two lines of different kinds have exactly one common point in $\Gamma \times \Gamma$, and they are adjacent if this point is in $A$. The $\lvert A \rvert$ triangles of the points of $A$ have no common edges. So at least $\varepsilon M^2 > \frac{\varepsilon}{18} (3M)^2$ deletions are needed. With the number $\delta$ of @thm:rmvl-triangle-removal for $\frac{\varepsilon}{18}$ there are more than $27 \delta M^3$ triangles. For $M \ge N_0 = \lceil \frac{1}{27 \delta} \rceil$ this is at least $M^2 \ge \lvert A \rvert$. So there is a triangle of lines $x = a$, $y = b$, $x + y = s$ with $d = s - a - b \ne 0$. Its points $(a, b)$, $(a + d, b)$, $(a, b + d)$ are in $A$.
2. Let $m = 2n - 1$ and let $A \subseteq [n]^2$ have at least $\varepsilon n^2 \ge \frac{\varepsilon}{4} m^2$ points. Different points of $[n]^2$ stay different modulo $m$. For large $n$ part 1 gives points $(x, y)$, $(x', y)$, $(x, y')$ in $A$ with $x' - x \equiv y' - y \not\equiv 0 \pmod m$. Both differences lie between $-(n-1)$ and $n - 1$. So they differ by at most $2n - 2 < m$, and they are equal. Modulo $n$ this step fails: the differences could be $d$ and $d - n$.
3. By part 2, $c^*(n) = o(n^2)$, and by @exr:rmvl-both-signs $c(n) = o(n^2)$. This is @thm:rmvl-corners.
:::

::: solution exr:rmvl-fox
We follow the paper of Fox [@fox2011] in the form for triangles. Write $L = \frac{32}{\alpha^2}$, and let $e(B', C')$ be the number of pairs in $B' \times C'$ that are edges.

*Part 1, thin vertices.* The number of triples is $\sum_{a \in A} e(B_a, C_a)$. Each vertex that is not thin gives more than $\frac{\alpha^3}{256} \lvert B \rvert \lvert C \rvert$ of them, so there are fewer than $\frac{1}{8} \lvert A \rvert$ such vertices.

*The set $U$.* The process chooses $s \le L$ vertices, since each adds at least $\frac{1}{L}$ of all pairs. The vertices are thin, so at most
$$ L \cdot \frac{\alpha^3}{256} \lvert B \rvert \lvert C \rvert = \frac{\alpha}{8} \lvert B \rvert \lvert C \rvert $$
pairs in $U$ are edges. The sets $B_{a_i}$ divide $B$ into at most $2^s$ parts, where two vertices are in the same part if they lie in the same sets $B_{a_i}$. Divide $C$ in the same way with the sets $C_{a_i}$. Then $U$ is a union of products of parts. The products in $U$ with density at least $\alpha$ cover at most $\frac{1}{8} \lvert B \rvert \lvert C \rvert$ pairs. If $\lvert U \rvert \ge \frac{1}{4} \lvert B \rvert \lvert C \rvert$, then the products with density less than $\alpha$ cover at least $\frac{1}{8} \lvert B \rvert \lvert C \rvert$. So $(B, C)$ is $\alpha$-shattered.

*The set $C'$.* Let $\lvert U \rvert < \frac{1}{4} \lvert B \rvert \lvert C \rvert$. Each $c \in C \setminus C'$ has $\lvert U^c \rvert > \frac{1}{2} \lvert B \rvert$. So $\lvert C \setminus C' \rvert < \frac{1}{2} \lvert C \rvert$. If the set $A_0$ of all $a$ with fewer than $\alpha \lvert C' \rvert$ neighbors in $C'$ has at least $\frac{1}{4} \lvert A \rvert$ members, use the partitions into $A_0$, $A \setminus A_0$ and into $C'$, $C \setminus C'$. The pair $(A_0, C')$ has density less than $\alpha$ and covers at least $\frac{1}{8}$ of $A \times C$.

*Random vertices.* In the other case more than $\left( \frac{3}{4} - \frac{1}{8} \right) \lvert A \rvert = \frac{5}{8} \lvert A \rvert$ vertices $a$ are thin and have at least $\alpha \lvert C' \rvert$ neighbors in $C'$. Let $a$ be one of them. The process has stopped, so $B_a \times C_a$ has fewer than $\frac{\alpha^2}{32} \lvert B \rvert \lvert C \rvert$ pairs outside $U$. These pairs number $\sum_{c \in C_a} \lvert B_a \setminus U^c \rvert$. So fewer than
$$ \frac{\alpha^2}{32} \cdot \frac{8}{\alpha} \lvert C \rvert = \frac{\alpha}{4} \lvert C \rvert \le \frac{\alpha}{2} \lvert C' \rvert $$
vertices $c \in C_a$ have $\lvert B_a \setminus U^c \rvert > \frac{\alpha}{8} \lvert B \rvert$. At least $\frac{\alpha}{2} \lvert C' \rvert$ vertices $c \in C'$ are left, and we call them good for $a$. Choose $r = \lceil \frac{8}{\alpha} \rceil$ independent random vertices $c_1, \dots, c_r \in C'$. The probability that none is good for $a$ is at most $\left( 1 - \frac{\alpha}{2} \right)^r \le e^{-4} < \frac{1}{5}$. So the expected number of the $a$ with a good $c_j$ is at least $\frac{4}{5} \cdot \frac{5}{8} \lvert A \rvert = \frac{1}{2} \lvert A \rvert$. Take a choice that reaches this number.

Let $A_j$ be the set of these $a$ for which $c_j$ is the first good vertex. The sets $A_1, \dots, A_r$ and the rest form a partition of $A$ into at most $r + 1$ parts. The sets $U^{c_1}, \dots, U^{c_r}$ divide $B$ into at most $2^r$ parts. Both numbers are at most $2^r \le 2^L$, since $r \le \frac{9}{\alpha} \le L$. Let $W = \bigcup_j A_j \times (B \setminus U^{c_j})$. It is a union of products of parts. It has at least $\frac{1}{2} \lvert A \rvert \cdot \frac{1}{2} \lvert B \rvert$ pairs, and at most $\frac{\alpha}{8} \lvert A \rvert \lvert B \rvert$ of them are edges. As for $U$, the products in $W$ with density less than $\alpha$ cover at least $\frac{1}{4} - \frac{1}{8} = \frac{1}{8}$ of all pairs. So $(A, B)$ is $\alpha$-shattered.

*Part 2.* If $V_i$ and $V_j$ are divided, then $d = d(V_i, V_j)$ is a mean $\sum_c w_c x_c$ of the densities $x_c$ of the products, with weights $w_c \ge 0$ and $\sum w_c = 1$. The function $f$ is convex, so $\sum_c w_c f(x_c) \ge f(d)$, and $\Phi$ does not become smaller. For $d > 0$ the difference is
$$ \sum_c w_c f(x_c) - f(d) = \sum_c w_c \, g(x_c) , \qquad g(x) = x \log \frac{x}{d} - x + d . $$
We have $g \ge 0$, and $g$ decreases on $[0, d]$. The products with $x_c < \alpha \le \frac{d}{2}$ have total weight at least $\frac{1}{8}$. So the difference is at least
$$ \frac{1}{8} \, g\left( \frac{d}{2} \right) = \frac{d (1 - \log 2)}{16} > \frac{d}{60} . $$

*Part 3, the good triangles.* Take edge-disjoint triangles, as many as possible. The deletion of all their edges destroys all triangles, so $3t > \varepsilon n^2$. The graph $G_0$ has $3t$ edges. So $2 \varepsilon \le p \le 1$, and
$$ \sum_{i,j} \frac{\lvert V_i \rvert \lvert V_j \rvert}{n^2} \, d(V_i, V_j) = \frac{6t}{n^2} = p $$
for each partition, with the densities of $G_0$. We have $2 \alpha = \frac{p}{12}$. At most $\frac{1}{2} \cdot \frac{p}{12} n^2 = \frac{t}{4}$ edges of $G_0$ lie in pairs with a density below $2 \alpha$. The parts with fewer than $\frac{pn}{24k}$ vertices have fewer than $\frac{pn}{24}$ vertices together, so at most $\frac{pn^2}{24} = \frac{t}{4}$ edges have an end there. The triangles have no common edges. So at least $\frac{t}{2}$ of them, the good ones, avoid both kinds of edges.

*The step.* Suppose that $G_0$ has at most $\delta n^3$ triangles with
$$ 6 \delta n^3 \le \frac{\alpha^3}{2048} \left( \frac{pn}{24k} \right)^3 . $$
Let a good triangle have its vertices in $V_i, V_j, V_l$, where equal indices are allowed. By part 1 one of the three pairs of these parts is $\alpha$-shattered, and its density is at least $2 \alpha$. So at least $\frac{t}{2}$ edges of $G_0$ lie in such pairs. In the sum over ordered pairs these pairs give at least $\frac{2}{n^2} \cdot \frac{t}{2} = \frac{p}{6}$ to the mean density. Refine each $V_i$ by all partitions that shatter these pairs. By part 2 the number $\Phi$ increases by at least $\frac{1}{60} \cdot \frac{p}{6} = \frac{p}{360}$. Each part is divided by at most $k + 1$ partitions, since the pair $(V_i, V_i)$ can give two. So the new number of parts is at most $k \cdot 2^{(k+1)L}$.

*The number of steps.* By convexity $f(p) \le \Phi \le 0$, and $f(p) = -p \log \frac{1}{p}$. So there are at most $360 \log \frac{1}{p} \le 360 \log \frac{1}{2\varepsilon}$ steps. Start with one part. Let $y = 3Lk$. After a step the new number is $y' \le 3Lk \cdot 2^{(k+1)L} \le 2^{4Lk + L} \le 2^{2^y}$. So one step adds at most 2 to the height of a tower of twos above $y$. The first $y$ is $3L \le 13\,824 \, \varepsilon^{-2}$, since $\alpha = \frac{p}{24} \ge \frac{\varepsilon}{12}$. So the number of parts is always at most a number $K$ that is a tower of height $O(\log \frac{1}{\varepsilon})$. Now let
$$ \delta = \frac{1}{6 \cdot 2048} \left( \frac{\varepsilon}{12} \right)^3 \left( \frac{\varepsilon}{12 K} \right)^3 . $$
A graph with at most $\delta n^3$ triangles that needs more than $\varepsilon n^2$ deletions would allow a step for each partition with $k \le K$, which is impossible. The number $\frac{1}{\delta}$ is a polynomial in $K$ and $\frac{1}{\varepsilon}$, so it is also at most a tower of height $O(\log \frac{1}{\varepsilon})$.
:::
