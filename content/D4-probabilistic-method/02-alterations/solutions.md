---
title: Solutions
---

## Check yourself

::: answer chk:altr-opening
1. A coloring with $X = 0$ exists only when the mean is small. When $\mathbb{E}[X] \ge 1$ such a coloring may not exist, but a coloring with $X \le \mathbb{E}[X]$ always exists, and the repair step handles its bad sets.
2. One vertex, if it is a common vertex of the two sets. The program removes a vertex of the first set, and if this vertex lies in the second set, it removes nothing for the second set. In the worst case it removes two.
3. The values for $n = 6, 7, 8$ are $5.53$, $5.91$ and $5.81$, so $n = 7$ is best. The bound is $R(4, 4) > 5.9$, so $R(4, 4) \ge 6$. The true value is 18.
:::

::: answer chk:altr-independent
1. In the choice $p = 1/d$, which must be at most 1.
2. Here $d = 6$. The theorem gives $\alpha \ge 1000/12$, so $\alpha \ge 84$. Caro and Wei give $\alpha \ge 1000/7$, so $\alpha \ge 143$.
3. Removing the common vertex destroys both edges. The proof counts one removal for each edge, so it may remove fewer vertices than $Y$, and the bound still holds.
:::

::: answer chk:altr-girth
1. A cycle of length 4 in $K_5$ uses 4 of the 5 vertices, and 4 vertices carry 3 cycles. So there are $5 \cdot 3 = 15$. With $p = 1$, @eq:altr-cycles-mean gives $(5)_4 / 8 = 120 / 8 = 15$.
2. The example counts only edges, and removing one edge per cycle is cheaper than removing a vertex with all its edges. The proof of D3 needs $\alpha(G') < a$, and only an induced subgraph keeps the independent sets of $G$ independent.
3. The step that uses @lem:vcol-random-pairs. It needs a set $F$ of $\ell$ distinct pairs, so the probability is $p^\ell$.
:::

::: answer chk:altr-dominating
1. Here $\delta = 2$, so the bound is $30 (1 + \ln 3)/3 \approx 21.0$, and $\gamma(C_{30}) \le 20$. The truth 10 is half of this.
2. A vertex of $Y$ is not dominated by $X$. Removing vertices from a dominating set can leave vertices undominated, while adding vertices keeps a set dominating.
3. While some vertex $w$ is undominated, the choice $v = w$ has $c(w) \ge 1$. So the greedy choice has $c(v) \ge 1$, and it dominates at least one new vertex.
:::

::: answer chk:altr-crossing
1. For $K_{3,3}$ the bound is $9 - 18 + 6 = -3$, and for the Petersen graph it is $15 - 30 + 6 = -9$. So the bound says nothing, although both graphs are not planar. Graphs with no short cycle need the stronger bound of @exr:altr-crossing-bipartite.
2. In two places. A crossing has four distinct ends, which gives the probability $p^4$. And the drawing of $H$ is good, so its number of crossings is at least $\operatorname{cr}(H)$.
3. With all pairs, the edges on one line overlap, so the drawing is not good. Consecutive points give the count $m = I(P, L) - \lvert L \rvert$ and segments that meet only at common ends.
:::

::: answer chk:altr-codes
1. $V(10, 2) = 1 + 10 + 45 = 56$. The bound is $512 / 56 \approx 9.1$, so some code has at least 10 words.
2. Two words of a close pair cannot both be in the code, as the two ends of an edge cannot both be in an independent set. A code with minimum distance $d$ is an independent set of the graph of close pairs.
3. For $d = 1$ we have $V = 1$ and $q = 1$. So $S$ holds all words, no pair is close, and the proof gives $2^n$ words. The whole cube $\{0, 1\}^n$ is the best code.
:::

::: answer chk:altr-limits
1. In the bound $\mathbb{E}[J] \le n^{-a}$. It makes the base $n e^{-p(a - 1)/2}$ at most $1/n$.
2. The graph that remains is an induced subgraph. Two of its vertices are adjacent in it exactly when they are adjacent in the random graph.
3. For $k = 1000$, $k / \ln k \approx 144.8$. Then $(k / \ln k)^{3/2} \approx 1742$ and $(k / \ln k)^2 \approx 20957$, about 12 times more.
:::

## Exercises

::: solution exr:altr-ramsey-k6
The values for $n = 17, \dots, 22$ are $16.24$, $16.87$, $17.34$, $17.63$, $17.69$ and $17.45$. The largest is at $n = 21$, and $R(6, 6) > 17.69$, so $R(6, 6) \ge 18$. The mean $\binom{n}{6} 2^{-14}$ is $0.76$ for $n = 17$ and $1.13$ for $n = 18$. So the first moment method gives $R(6, 6) > 17$, the same bound. Erdős's bound gives $R(6, 6) > 8$. For $k = 6$ the deletion gains nothing. Its gain appears for larger $k$, as for $k = 10$ in @ex:altr-ramsey-k10.
:::

::: solution exr:altr-dominating-cubic
The bound is $(1 + \ln 4)/4 \approx 0.597$ of $n$. The Petersen graph has $n = 10$ and $\delta = \Delta = 3$, so $\gamma \le 5.97$, that is $\gamma \le 5$, and $\gamma \ge 10/4$, that is $\gamma \ge 3$. Take the vertices as the 2-subsets of $\{1, \dots, 5\}$, adjacent when disjoint. The set $D = \{12, 13, 23\}$ dominates. A vertex that meets all three pairs of $D$ has two elements of $\{1, 2, 3\}$, so it is in $D$. Any other vertex is disjoint from one pair of $D$. So $\gamma = 3$.
:::

::: solution exr:altr-crossing-k6
For $K_6$ the bound is $15 - 18 + 6 = 3$. The drawing in @fig:altr-crossing (b) has 3 crossings, so $\operatorname{cr}(K_6) = 3$. For $K_7$ the bound is $21 - 21 + 6 = 6$, while $H(7) = \tfrac{1}{4} \cdot 3 \cdot 3 \cdot 2 \cdot 2 = 9$, which is the crossing number of $K_7$.
:::

::: solution exr:altr-codes-15
$V(15, 4) = 1 + 15 + 105 + 455 + 1365 = 1941$. The deletion bound is $2^{14} / 1941 \approx 8.4$, so 9 words, and the greedy bound is $2^{15} / 1941 \approx 16.9$, so 17 words. With $t = 2$, the Hamming bound is $2^{15} / V(15, 2) = 32768 / 121 \approx 270.8$, so at most 270 words. The binary BCH code of length 15 with $d = 5$ has 128 words.
:::

::: solution exr:altr-independent-p
1. With $S$, $X$ and $Y$ as in the proof, $\mathbb{E}[X - Y] = np - mp^2$. Some outcome has $X - Y$ at least the mean, and the deletion of one end of each inner edge leaves an independent set of at least $X - Y$ vertices.
2. The derivative $n - 2mp$ is zero at $p = n/(2m)$, which gives $n^2/(2m) - n^2/(4m) = n^2/(4m)$. With $m = nd/2$ this is $n/(2d)$.
3. The best $p$ must lie in $[0, 1]$, and $n/(2m) \le 1$ exactly when $m \ge n/2$.
:::

::: solution exr:altr-hypergraph-independent
Put each vertex into $S$ with probability $p$. Let $X = \lvert S \rvert$ and let $Y$ be the number of edges inside $S$. An edge lies inside $S$ with probability $p^3$, so $\mathbb{E}[X - Y] = np - mp^3$. Take $p = \sqrt{n/(3m)}$, which is at most 1 since $m \ge n/3$. Then $mp^3 = mp \cdot n/(3m) = np/3$, and $\mathbb{E}[X - Y] = \tfrac{2}{3} np$. Fix an outcome with $X - Y \ge \tfrac{2}{3} np$, and remove one vertex from each edge inside $S$. The rest contains no edge and has at least $\tfrac{2}{3} n \sqrt{n/(3m)}$ vertices.
:::

::: solution exr:altr-short-cycles-count
1. There are $\binom{n}{4}$ sets of 4 vertices, and each spans a copy of $K_4$ when its 6 pairs are edges, with probability $p^6$ by @lem:vcol-random-pairs.
2. A cycle of length $\ell$ through 1 comes from the sequences $(1, v_2, \dots, v_\ell)$ of distinct vertices. There are $(n - 1)^{\underline{\ell - 1}}$ of them, and each cycle comes from two, one for each direction. Each cycle is present with probability $p^\ell$.
3. The sum is $n (n - 1)^{\underline{\ell - 1}} p^\ell / 2 = n^{\underline{\ell}} \, p^\ell / 2$. Each cycle has $\ell$ vertices, so the sum over the vertices counts each cycle $\ell$ times. Dividing by $\ell$ gives @eq:altr-cycles-mean.
:::

::: solution exr:altr-greedy-steps
1. After $t$ steps the set has $t$ vertices, and each later step dominates at least one of the $u_t$ undominated vertices. So at most $u_t$ steps follow.
2. This is the inequality $u_{i + 1} \le u_i (1 - (\delta + 1)/n)$ of the proof of @prop:altr-greedy-dominating, used $t$ times.
3. The values for $t = 21, 22, 23$ are $31.94$, $31.85$ and $31.86$, so $t = 22$ is best, and the greedy set has at most 31 vertices. @thm:altr-dominating gives $10 (1 + \ln 10) \approx 33.0$. The bound with $(1 - (\delta + 1)/n)^t$ is a little better than the one with the exponential.
:::

::: solution exr:altr-crossing-bipartite
1. A connected graph is covered by @prop:planar-edge-bound. Otherwise there are $c \ge 2$ components, with $n_1, \dots, n_c$ vertices. A component with $n_i \ge 3$ has at most $2 n_i - 4 \le 2 n_i - 2$ edges, and a component with $n_i \le 2$ has $n_i - 1 \le 2 n_i - 2$ edges. The sum is at most $2n - 2c \le 2n - 4$.
2. Remove one edge of each crossing of a good drawing with $\operatorname{cr}(G)$ crossings. The planar graph $H$ that remains has $n$ vertices and no triangle. By part 1 it has at most $2n - 4$ edges, so $m - \operatorname{cr}(G) \le 2n - 4$.
3. $K_{3,3}$ has $n = 6$ and $m = 9$, so $\operatorname{cr} \ge 1$. $K_{4,4}$ has $n = 8$ and $m = 16$, so $\operatorname{cr} \ge 4$. Both bounds are the true values.
:::

::: solution exr:altr-rich-lines
Let $L$ be the set of lines with at least $r$ points, and $\ell = \lvert L \rvert$. Then $r \ell \le I(P, L) \le 4 (n \ell)^{2/3} + 4n + \ell$, so $(r - 1) \ell \le 4 (n \ell)^{2/3} + 4n$. If $4n \ge 4 (n \ell)^{2/3}$, then $(r - 1) \ell \le 8n$ and $\ell \le 16 n / r$, since $r - 1 \ge r/2$. Otherwise $(r - 1) \ell \le 8 (n \ell)^{2/3}$, so $\ell^{1/3} \le 8 n^{2/3} / (r - 1)$ and $\ell \le 512 n^2 / (r - 1)^3 \le 4096 n^2 / r^3$. In both cases $\ell$ is at most the sum.
:::

::: solution exr:altr-dominating-exact
1. In the proof, $\mathbb{E}\lvert Y \rvert \le n (1 - p)^{\delta + 1}$ before the step $1 - p \le e^{-p}$.
2. The derivative $n - n (\delta + 1)(1 - p)^\delta$ is zero when $1 - p = (\delta + 1)^{-1/\delta}$. There $(1 - p)^{\delta + 1} = (\delta + 1)^{-1} (1 - p)$, and the value is $n \bigl( 1 - (1 - p) + (1 - p)/(\delta + 1) \bigr) = n \bigl( 1 - \tfrac{\delta}{\delta + 1} (\delta + 1)^{-1/\delta} \bigr)$.
3. For $\delta = 3$ this is $n (1 - 0.75 \cdot 4^{-1/3}) \approx 0.528 n$, against $0.597 n$ from @eq:altr-dominating.
:::

::: solution exr:altr-crossing-best-p
Let $g(p) = m/p^2 - 3n/p^3$. Then $g'(p) = -2m/p^3 + 9n/p^4$, which is zero at $p = 9n/(2m)$. This $p$ is at most 1 when $m \ge 9n/2$. There
$$ g(p) = \frac{4 m^3}{81 n^2} - \frac{3n \cdot 8 m^3}{729 n^3} = \frac{36 m^3 - 24 m^3}{729 n^2} = \frac{4 m^3}{243 n^2} . $$
The constant $4/243 \approx 1/60.75$ is a little larger than $1/64$, but it needs $m \ge 4.5 n$ in place of $m \ge 4n$.
:::

::: hint exr:altr-unit-circles
1. Remove the circles with at most two points of $P$. They give at most $2 \lvert C \rvert$ incidences. On each other circle, join consecutive points by arcs, so a circle with $k$ points gives $k$ edges. Two points lie on at most two unit circles, so each pair is joined at most twice. Keep one edge of each pair: at least half of the edges remain, and they form a graph. Two circles meet at most twice, and several arcs can pass through one point, so count pairs of arcs and not points. A crossing pair of edges lies on two distinct circles, and each pair of circles gives at most 2 crossing pairs of arcs. So the drawing has at most $2 \binom{\lvert C \rvert}{2} \le \lvert C \rvert^2$ crossing pairs of edges. The drawing need not be good, but by the fact quoted after @def:altr-crossing-number, $\operatorname{cr}(G)$ is at most this number. Apply the crossing lemma as in the proof of @thm:altr-szemeredi-trotter.
2. Take for $C$ the $n$ unit circles centered at the points of $P$. A pair at distance 1 gives two incidences, so their number is at most $I(P, C)/2 \le c'' n^{4/3}$.
:::

::: hint exr:altr-r4k
Let $p = n^{-1/2}$. The mean number of copies of $K_4$ is at most $n^4 p^6 / 24 = n/24$. With $a = \lceil 4 n^{1/2} \ln n \rceil + 1$ we get $p (a - 1)/2 \ge 2 \ln n$, so the mean number of independent $a$-sets is at most $n^{-a}$. Delete one vertex from each copy of $K_4$ and each independent $a$-set: more than $n/2$ vertices remain, so $R(4, a) > n/2$. Then invert $a \approx 4 n^{1/2} \ln n$ as in the proof of @prop:altr-r3k, which gives $n \ge c (k / \ln k)^2$.
:::

::: hint exr:altr-ajtai-averaging
Let $N = \binom{n}{s}$. A vertex lies in $\binom{n - 1}{s - 1}$ of the sets, an edge in $\binom{n - 2}{s - 2}$, and a crossing in $\binom{n - 4}{s - 4}$, since its four ends are distinct. So the average gives
$$ \operatorname{cr}(G) \frac{s^{\underline{4}}}{n^{\underline{4}}} \ge m \frac{s^{\underline{2}}}{n^{\underline{2}}} - 3s . $$
Take $s$ near $8 n^2 / m$, which lies between 4 and $n$ when $m \ge 8n$, and use $s^{\underline{4}} / n^{\underline{4}} \le (s/n)^4$ and $s^{\underline{2}} / n^{\underline{2}} \ge \bigl( (s - 1)/n \bigr)^2$. The case $4n \le m < 8n$ follows from $\operatorname{cr}(G) \ge m - 3n$, as then $m - 3n \ge m/4 \ge m^3 / (256 n^2)$.
:::

::: hint exr:altr-distinct-distances
Remove the circles with at most two points, which lose at most $2nt$ incidences out of $n(n - 1)$. Join consecutive points on each other circle. A pair of points $u, v$ is joined by an arc of a circle only if the center lies on the bisector line of $u v$. If the pair is joined more than $k$ times, then the bisector holds more than $k$ centers. Use @exr:altr-rich-lines to bound the number of bisectors with many centers, and delete the edges of high multiplicity. The rest form a graph with multiplicity at most $k$ and at least $c n^2$ edges. Each pair of circles meets at most twice, so, counting pairs of arcs as in @exr:altr-unit-circles, the drawing has at most $2 \binom{nt}{2} \le (nt)^2$ crossing pairs of edges, and $\operatorname{cr}$ is at most this number. A crossing lemma for multigraphs with multiplicity at most $k$ says that $\operatorname{cr} \ge m^3 / (64 k n^2)$ when $m \ge 4kn$. Here $m \ge c n^2 \ge 4kn$ for large $n$, since $k$ is much smaller than $n$. This gives $n^4 / k \le c \, n^2 t^2$, so $t \ge c \, n / \sqrt{k}$. With $k$ near $n^{2/5}$ this gives $t \ge c \, n^{4/5}$.
:::

::: solution exr:altr-dominating-compute
With the generator `rand.NewPCG(2026, 2)` and one graph for each $q$, the program gives the following sizes.

| $q$ | $\delta$ | bound | random, mean of 20 | greedy |
| --- | --- | --- | --- | --- |
| 0.02 | 2 | 279.8 | 161.8 | 67 |
| 0.05 | 10 | 123.6 | 90.2 | 33 |
| 0.10 | 25 | 65.5 | 53.0 | 20 |
| 0.20 | 58 | 34.4 | 27.9 | 11 |

The mean of the random method stays below the bound, as the proof says. The greedy method gives much smaller sets. The bound depends only on $\delta$, and a random graph has a few vertices of low degree and many of higher degree, so the bound is loose for it. @fig:altr-dominating-greedy shows the same comparison.
:::

::: solution exr:altr-lean-complement
In Mathlib, `G.IsIndepSet s` says that each two distinct vertices of `s` are not adjacent in `G`, and `Gᶜ.Adj u v` holds when `u ≠ v` and not `G.Adj u v`. So the two properties say the same thing about each pair. The lemma `SimpleGraph.isClique_compl` states it, and the second proof unfolds the definitions.

```lean
import Mathlib.Combinatorics.SimpleGraph.Clique

open SimpleGraph

variable {V : Type*} (G : SimpleGraph V) (s : Set V)

/-- An independent set of `G` is a clique of the complement `Gᶜ`, and back. -/
example : G.IsIndepSet s ↔ Gᶜ.IsClique s :=
  (isClique_compl G).symm

/-- The same fact, from the definitions. -/
example (h : G.IsIndepSet s) : Gᶜ.IsClique s := by
  intro u hu v hv huv
  exact ⟨huv, h hu hv huv⟩
```

The code was checked with Lean 4.36.0 and Mathlib. By @thm:altr-independent, $G$ has an independent set of at least $n/(2d)$ vertices, and by this fact it is a clique of $\overline{G}$.
:::
