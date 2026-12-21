---
title: Solutions
---

## Check yourself

::: answer chk:drch-opening
1. Each vertex of $A$ is adjacent to $y_1$, and $y_1$ lies in $Y$. The graph $G$ is bipartite, so no vertex of $Y$ is adjacent to $y_1$.
2. For $t = 1$, $A = N(y_1)$, and $\mathbb{E} \lvert A \rvert$ is the mean degree of a vertex of $Y$, which is $e/n$. The bound @eq:drch-mean-bound is $n \cdot e/n^2 = e/n$, so it is sharp for $t = 1$.
3. $\mathbb{P}(A \ne \emptyset) = 2 \cdot 2^{-3} = 1/4$, and $\mathbb{E} \lvert A \rvert = 100 \cdot 2^{-3} = 12.5$.
:::

::: answer chk:drch-lemma
1. Each bad set inside $A$ lost one of its vertices. So no bad set lies inside $U$, and every $r$ vertices of $U$ have at least $m$ common neighbors.
2. The left side of @eq:drch-condition is $27 - 499\,500 \cdot 0.02^3 = 27 - 3.996 = 23.004$. So @thm:drch-lemma with $a = 23$ gives a set of at least 23 vertices. The number $\lvert A \rvert - Z$ is an integer at least $23.004$, so the proof gives 24.
3. Each step from $t$ to $t + 1$ multiplies the first term by $d/n < 1$. When the second term is already small, a larger $t$ makes the difference smaller. In @fig:drch-lemma the difference falls after $t = 3$.
:::

::: answer chk:drch-turan
1. The embedding sends $A$ into $U$ and then each vertex of $B$ to an unused common neighbor. At the last step $a + b - 1$ vertices are used. With only $a$ common neighbors, all of them can be used.
2. In the step that takes $s$ vertices of $U$. With $a = 1$ the set $U$ can have fewer than $s$ vertices, and then the property of $U$ holds for no reason (@pit:drch-small-u).
3. Here $a = 1$, $b = 2$ and $r = 1$, so $h = 3$ and $\operatorname{ex}(n, P_3) < 3n$. A graph with no path on 3 vertices has maximum degree at most 1, so it is a matching, and the truth is $\lfloor n/2 \rfloor$.
:::

::: answer chk:drch-ramsey
1. Let $H$ have $k$ vertices. Then $K_{k-1}$ has too few vertices for a copy of $H$, so no coloring of $K_{k-1}$ has a monochromatic copy. So $r(H) > k - 1$.
2. The set $S_w$ is the image of the neighbors of $w$ among $w_1, \dots, w_{i-1}$. The vertex $w$ has at most $d$ neighbors, and $w_i$ is one of them, outside this list.
3. $2^{3d} < d \, 2^{2d+3}$ exactly when $2^d < 8d$, that is, for $d \le 5$. For $Q_{10}$ the corollary gives $10 \cdot 2^{23} = 83\,886\,080$, and $2^{30} = 1\,073\,741\,824$. So the corollary is better.
:::

::: answer chk:drch-embedding
1. In the step that puts $S$ into a set $R$ of exactly $r$ vertices of $U$. The hypothesis speaks only of sets of $r$ vertices.
2. Each unused common neighbor of the images of the neighbors of $b_j$. The hypothesis holds for every $r$ vertices of $U$, so the proof needs no property of the map on $A$ beyond injectivity.
3. The neighbors of $b_3$ are $a_3$ and $a_1$, with images $u_3$ and $u_1$. The vertex $w_1$ is not adjacent to $u_3$. The vertex $w_2$ is a common neighbor, but $b_2$ uses it. So the first unused common neighbor is $w_3$.
:::

::: answer chk:drch-subdivisions
1. Each edge of the 1-subdivision joins a vertex of $F$ to a new vertex. So the vertices of $F$ form one part and the new vertices the other part. Each new vertex has degree 2.
2. A graph with $n$ vertices has at most $\binom{n}{2} < n^2/2$ edges, so $\varepsilon n^2 < n^2/2$. Since $0 < \varepsilon < 1$, the powers $\varepsilon^t$ tend to 0, and some $t$ has $\varepsilon^t \le \sqrt{2/n}$.
3. $\varepsilon^{3/2} \sqrt{n} = \frac{1}{8} \cdot 1000 = 125$. So the theorem gives the 1-subdivision of $K_k$ for each $k \le 125$.
:::

::: answer chk:drch-limits
1. Each subgraph of $C_6$ has maximum degree at most 2, so it has a vertex of degree at most 2. The 6-cycle is bipartite, and each vertex of one part has degree 2. So @thm:drch-turan-bipartite with $r = 2$ gives $\operatorname{ex}(n, C_6) < 6 n^{3/2}$.
2. Each vertex of a subgraph has at most its degree in the graph, so at most $\Delta$. So the minimum degree of the subgraph is at most $\Delta$.
3. $r(Q_6) \le 6 \cdot 2^{15} = 196\,608$. Lee's constant $c(r)$ depends on the degeneracy $r$, and $Q_d$ is $d$-degenerate. So the constant grows with $d$.
:::

## Exercises

::: solution exr:drch-numbers
The first term is $1000 \cdot 0.3^t$, and the second term is $499\,500 \cdot 0.01^t$. The differences are $300 - 4995 = -4695$ for $t = 1$, then $90 - 49.95 = 40.05$, $27 - 0.4995 = 26.5005$, $8.1 - 0.005 = 8.095$ and $2.43 - 0.00005 = 2.43$. So $t = 2$ is best. @thm:drch-lemma with $a = 40$ gives a set of at least 40 vertices in which every 2 vertices have at least 10 common neighbors. The proof gives 41.
:::

::: solution exr:drch-cube-degrees
The cube $Q_4$ has $2^4 = 16$ vertices, each of degree 4, and $16 \cdot 4/2 = 32$ edges. Each part has 8 vertices. @cor:drch-cube gives $r(Q_4) \le 4 \cdot 2^{11} = 8192$, and $2^{3d} = 2^{12} = 4096$. So the bound $2^{3d}$ is better for $Q_4$.
:::

::: solution exr:drch-subdivision-count
The 1-subdivision of $K_k$ has the $k$ vertices of $K_k$ and one new vertex on each of the $\binom{k}{2}$ edges. So it has $k + k(k-1)/2 = k(k+1)/2$ vertices. Each edge of $K_k$ becomes 2 edges, so it has $k(k - 1)$ edges. For $k = 5$ this gives 15 vertices and 20 edges, as in @fig:drch-subdivision. Finally $k(k+1)/2 \le k^2$ is the same as $k + 1 \le 2k$, which holds for $k \ge 1$.
:::

::: solution exr:drch-common-q3
Two vertices at distance 1 or 3 differ in an odd number of places, so they lie in different parts. A common neighbor would be in the part of each of them, which is not possible. So they have no common neighbors. Two vertices at distance 2 differ in two places, say $i$ and $j$. A common neighbor differs from each of them in one place. So it is one of the two words that differ from the first word only in place $i$ or only in place $j$, and there are exactly 2. The 4 words of even weight $000, 011, 101, 110$ differ in exactly 2 places for each pair, so each pair has exactly 2 common neighbors.
:::

::: solution exr:drch-embedding-tight
Send $A$ into $U$ by an injective map, and map $b_1, \dots, b_b$ in order. At step $j$ let $S = f(N(b_j))$, and let $R$ be a set of $r$ vertices of $U$ that contains $S$. Then $\lvert N(S) \rvert \ge \lvert N(R) \rvert \ge a + b - 1$. So far $a + j - 1$ vertices are used.

If $S$ is not empty, then no vertex of $S$ is in $N(S)$, since no vertex is adjacent to itself. The vertices of $S$ are used, so at most $a + j - 1 - \lvert S \rvert \le a + j - 2$ used vertices lie in $N(S)$. Since $j \le b$, this is less than $a + b - 1$, and $N(S)$ has an unused vertex. If $S$ is empty, then $N(S) = V(G)$. The set $R$ and its common neighbors are disjoint, so $G$ has at least $r + a + b - 1 \ge a + b > a + j - 1$ vertices. Again an unused vertex exists. The rest of the proof is unchanged.

For the example, let $H = K_2$ with $a = b = r = 1$, so that $a + b - 2 = 0$. Let $G$ have one vertex and no edge, and let $U = V(G)$. Then $\lvert U \rvert \ge \max(a, r)$, and each vertex of $U$ has at least 0 common neighbors. But $G$ has no edge, so it does not contain $K_2$.
:::

::: solution exr:drch-kst-compare
For $s = 2$ the constant of @prop:drch-kst-again is $\frac{1}{2} (t^2/2 + 2)^{1/2}$.

| $t$ | @prop:drch-kst-again | $h = 2 + t$ | @thm:tur-kst |
| --- | --- | --- | --- |
| 2 | 1 | 4 | 0.5 |
| 3 | 1.275 | 5 | 0.707 |
| 10 | 3.606 | 12 | 1.5 |

The bound of Kővári, Sós and Turán is the best in each case, by a factor between 1.8 and 2.4 against the proposition. The general theorem loses a further factor of 3 to 4, since it does not use the structure of $K_{2,t}$.
:::

::: solution exr:drch-ramsey-families
For $k \ge 2$ the cycle $C_{2k}$ is bipartite, with $n = 2k$ vertices and maximum degree 2. The theorem gives $r(C_{2k}) \le 2 \cdot 2^5 \cdot 2k = 128 k$. The graph $K_{s,s}$ is bipartite, with $n = 2s$ vertices and maximum degree $s$. So $r(K_{s,s}) \le s \, 2^{s+3} \cdot 2s = s^2 \, 2^{s+4}$. This upper bound is larger than the lower bound $2s$ by the factor $s \, 2^{s+3}$, which is exponential in $s$.
:::

::: solution exr:drch-r-c4
*Upper bound.* Color the edges of $K_6$ in red and blue, and suppose that there is no monochromatic $C_4$. A vertex $v$ has 5 edges, so 3 of them have one color, say red, to $a$, $b$ and $c$. If two edges of the triangle $abc$ are red, say $ab$ and $ac$, then $v b a c$ is a red $C_4$. So at least two edges of the triangle are blue, and we can name them $ab$ and $ac$.

Let $x$ and $y$ be the other two vertices. If $x$ has red edges to two of $a, b, c$, say $p$ and $q$, then $v p x q$ is a red $C_4$. So $x$ has blue edges to at least two of $a, b, c$. If they go to $b$ and $c$, then $x b a c$ is a blue $C_4$. So $x$ has a blue edge to $a$ and to exactly one of $b, c$, and a red edge to the other. The same holds for $y$. If $x$ and $y$ have a blue edge to the same vertex $z \in \{b, c\}$, then $x a y z$ is a blue $C_4$. So we can assume that $xb$, $yc$ are blue and $xc$, $yb$ are red.

If $xy$ is blue, then $x y c a$ is a blue $C_4$. So $xy$ is red. If $vx$ is red, then $v x y b$ is a red $C_4$. If $vy$ is red, then $v y x c$ is a red $C_4$. So $vx$ and $vy$ are blue, and $v x a y$ is a blue $C_4$. In each case we have a contradiction, so $r(C_4) \le 6$.

*Lower bound.* The complement of the 5-cycle in $K_5$ is again a 5-cycle. Color one 5-cycle red and the other blue. Four vertices of a 5-cycle span a path with 3 edges, so a 5-cycle has no $C_4$. So $r(C_4) > 5$, and $r(C_4) = 6$.

The theorem with $n = 4$ and $\Delta = 2$ gives $r(C_4) \le 2 \cdot 2^5 \cdot 4 = 256$.
:::

::: solution exr:drch-subdivision-turan
The 1-subdivision $F'$ is bipartite. One part is $V(F)$, with $a = f \ge 1$ vertices, and the other part holds the $q$ new vertices, each with 2 neighbors. So @thm:drch-turan-bipartite applies with $r = 2$ and $h = f + q$, and it gives $\operatorname{ex}(n, F') < (f + q) \, n^{3/2}$. For a fixed $F$ the factor $f + q$ is a constant, so $\operatorname{ex}(n, F') = O(n^{3/2})$.
:::

::: solution exr:drch-subdivision-random
1. The graph $K_{2t+2}$ has $2t + 2$ vertices and $\binom{2t+2}{2} = (t + 1)(2t + 1)$ edges. So the 1-subdivision has $v = (2t + 2) + (t + 1)(2t + 1) = (t + 1)(2t + 3)$ vertices and $e = 2 (t + 1)(2t + 1) = (2t + 2)(2t + 1)$ edges.
2. Each copy is the image of at least one injective map from the $v$ vertices into the $n$ vertices of $G(n, p)$ that sends edges to edges. There are at most $n^v$ such maps, and each one sends the $e$ edges to $e$ distinct pairs, which are all edges with probability $p^e$. So the mean number of copies is at most $n^v p^e$. The exponent of $n$ is
$$ v - e \, \frac{t + 1}{2t} = (t + 1) \left( 2t + 3 - \frac{(t + 1)(2t + 1)}{t} \right) = (t + 1) \cdot \frac{-1}{t} = -\frac{t + 1}{t} . $$
3. Let $X$ be the number of copies. By Markov's inequality, $\mathbb{P}(X \ge 1) \le \mathbb{E}[X] \le n^{-(t+1)/t}$. So $G(n, p)$ has no copy with probability at least $1 - n^{-(t+1)/t}$.
:::

::: solution exr:drch-lean-degrees
For part 1, `cliqueFree_of_card_lt` gives the first statement, and the second follows by contradiction. A copy of $H$ in $K_N$ needs $\lvert V(H) \rvert$ distinct vertices, in the same way as a clique, so $r(H) \ge \lvert V(H) \rvert$. For part 2, the lemma `pow_sum_div_card_le_sum_pow` of Mathlib states $\bigl( \sum_{i \in s} f(i) \bigr)^{t+1} / \lvert s \rvert^t \le \sum_{i \in s} f(i)^{t+1}$ for $f \ge 0$ on a finite set $s$. We apply it to the degrees on the set of all vertices.

```lean
import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Real.Basic

open SimpleGraph Finset

/-- A graph on fewer than `n` vertices has no clique with `n` vertices. -/
example {V : Type*} [Fintype V] (G : SimpleGraph V) (n : ℕ) (h : Fintype.card V < n) :
    G.CliqueFree n :=
  cliqueFree_of_card_lt h

/-- So a graph with a clique of `n` vertices has at least `n` vertices. -/
example {V : Type*} [Fintype V] (G : SimpleGraph V) (n : ℕ) (h : ¬ G.CliqueFree n) :
    n ≤ Fintype.card V := by
  by_contra hn
  exact h (cliqueFree_of_card_lt (not_le.mp hn))

/-- The Jensen step of the lemma: the sum of the `(t+1)`-th powers of the degrees is at least
`(∑ d(v))^(t+1) / n^t`. -/
example {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (t : ℕ) :
    (∑ v, (G.degree v : ℝ)) ^ (t + 1) / (Fintype.card V : ℝ) ^ t ≤
      ∑ v, (G.degree v : ℝ) ^ (t + 1) := by
  have h := pow_sum_div_card_le_sum_pow (s := (univ : Finset V))
    (f := fun v => (G.degree v : ℝ)) (fun v _ => by positivity) t
  simpa only [card_univ] using h

/-- With the degree sum: `(2 e)^(t+1) / n^t ≤ ∑ d(v)^(t+1)`. -/
example {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (t : ℕ) :
    (2 * (#G.edgeFinset : ℝ)) ^ (t + 1) / (Fintype.card V : ℝ) ^ t ≤
      ∑ v, (G.degree v : ℝ) ^ (t + 1) := by
  have h := pow_sum_div_card_le_sum_pow (s := (univ : Finset V))
    (f := fun v => (G.degree v : ℝ)) (fun v _ => by positivity) t
  have hs : (∑ v, (G.degree v : ℝ)) = 2 * (#G.edgeFinset : ℝ) := by
    exact_mod_cast G.sum_degrees_eq_twice_card_edges
  rw [card_univ, hs] at h
  exact h
```

The code was checked with Lean 4.36.0 and Mathlib. In the last statement, divide both sides by $n^{t+1}$, and write $t$ for $t + 1$. With $2e = nd$, the second statement becomes $\sum_v (d(v)/n)^t \ge d^t / n^{t-1}$. This is the step $\mathbb{E} \lvert A \rvert \ge d^t / n^{t-1}$ in the proof of @thm:drch-lemma, for $t \ge 1$.
:::

::: solution exr:drch-compute-t
The graph is drawn with the generator `rand.NewPCG(2026, 2)`, and it has 4890 edges. The set $T$ for seed $s$ is drawn with `rand.NewPCG(s, 2)`, for $s = 1, \dots, 40$. The program gives the following values.

| $t$ | bound @eq:drch-bipartite | mean of $\lvert A \rvert$ | mean of $\lvert U \rvert$ |
| --- | --- | --- | --- |
| 1 | $-446.10$ | 48.67 | 48.58 |
| 2 | $-25.59$ | 23.50 | 23.50 |
| 3 | 6.74 | 11.97 | 11.97 |
| 4 | 5.22 | 5.45 | 5.45 |
| 5 | 2.75 | 2.62 | 2.62 |

The value $t = 1$ gives the largest sets, and almost no vertex is removed. The bound is negative for $t = 1$ and $t = 2$, and it is largest at $t = 3$. So the bound is a poor guide to the best $t$. It counts every pair as if it were bad, and in this graph almost no pair has fewer than 10 common neighbors. For $t = 5$ the mean of 40 runs is a little below the bound. The bound is on the expectation, and the mean of 40 runs differs from it by chance.
:::

::: solution exr:drch-no-repetition
1. The set $S$ lies in $A$ exactly when $T \subseteq N(S)$. There are $\binom{\lvert N(S) \rvert}{t}$ such sets $T$ among $\binom{n}{t}$. Write $k = \lvert N(S) \rvert \le n$. Then
$$ \frac{\binom{k}{t}}{\binom{n}{t}} = \prod_{i=0}^{t-1} \frac{k - i}{n - i} \le \left( \frac{k}{n} \right)^t , $$
since $(k - i)/(n - i) \le k/n$ for $0 \le i < t$. If $k < t$, both sides of the first equality are 0.
2. A vertex $v$ lies in $A$ when $T \subseteq N(v)$, with probability $\binom{d(v)}{t} / \binom{n}{t}$. By linearity, $\mathbb{E} \lvert A \rvert = \sum_v \binom{d(v)}{t} / \binom{n}{t}$. A bad set has $\lvert N(S) \rvert < m$, so by part 1 it lies in $A$ with probability at most $(m/n)^t$. So $\mathbb{E}[Z] \le \binom{n}{r} (m/n)^t$. Fix $T$ with $\lvert A \rvert - Z \ge \mathbb{E} [\lvert A \rvert - Z]$, and remove one vertex from each bad set in $A$, as in the proof of @thm:drch-lemma.
3. For a $d$-regular graph, part 1 with $k = d$ gives $\sum_v \binom{d}{t} / \binom{n}{t} \le n (d/n)^t = d^t / n^{t-1}$. The second terms are the same. So the bound of the lemma, with repetition, is at least as large.
:::

::: solution exr:drch-bipartite-host
Apply @eq:drch-bipartite with $t = r$, $m = h$ and $a = h$. Since $e \ge 2h \, n^{2 - 1/r}$, the first term is $n (e/n^2)^r \ge n (2h)^r n^{-1} = (2h)^r$. The second term is at most $h^r / r!$. So the left side is at least $h^r (2^r - 1/r!) \ge h^r \ge h$. So $X$ has a set $U$ of at least $h$ vertices in which every $r$ vertices have at least $h = a + b$ common neighbors in $Y$.

Now follow the proof of @lem:drch-embedding. Since $\lvert U \rvert \ge h \ge a \ge r$, send $A$ into $U$. For each $b_j$ in turn, let $S$ be the set of images of its neighbors, and put $S$ into a set $R$ of $r$ vertices of $U$. Then $R$ has at least $a + b$ common neighbors in $Y$, and so has $S$. If $S$ is empty, take all of $Y$, which has at least $a + b$ vertices. Only $j - 1 < b$ vertices of $Y$ are used, so we can send $b_j$ to an unused one. The map is injective, $A$ goes into $X$ and $B$ goes into $Y$.
:::

::: solution exr:drch-cube-basic
Write $D$ for the average degree of $G$. The color with more edges has at least $\frac{1}{2} \binom{N}{2}$ edges, so $D \ge (N - 1)/2$. The left side of @eq:drch-condition grows with $D$. Since $t \le (3d + 1)/2$, its first term is at least
$$ \frac{1}{N^{t-1}} \left( \frac{N - 1}{2} \right)^t = N \, 2^{-t} \left( 1 - \frac{1}{N} \right)^t \ge 2^{(3d - 1)/2} \left( 1 - \frac{t}{N} \right) . $$
For $d \ge 2$ we have $t/N \le 3/64$, and $2^{(3d - 1)/2} = 2^{d-1} \, 2^{(d+1)/2} \ge 2^{d-1} \, 2^{3/2}$. So the first term is at least $2^{d-1} \cdot 2^{3/2} \cdot 61/64 > 2.69 \cdot 2^{d-1}$.

Since $t \ge 3d/2$, the second term is at most
$$ \frac{N^d}{d!} \left( \frac{2^d}{2^{3d}} \right)^t = \frac{2^{3d^2 - 2dt}}{d!} \le \frac{1}{d!} \le \frac{1}{2} . $$
So the left side is more than $2.69 \cdot 2^{d-1} - 1/2 \ge 2^{d-1}$, and @eq:drch-condition holds with $r = d$, $m = 2^d$ and $a = 2^{d-1}$.

By @thm:drch-lemma, $G$ has a set $U$ of at least $2^{d-1}$ vertices in which every $d$ vertices have at least $2^d$ common neighbors. Let $A$ be the words of even weight and $B$ the words of odd weight. Then $a = b = 2^{d-1}$, each vertex of $B$ has $d$ neighbors, and $a + b = 2^d$. Also $2^{d-1} \ge d$, so $\lvert U \rvert \ge \max(a, d)$. By @lem:drch-embedding, $G$ contains $Q_d$. So every 2-coloring of $K_N$ has a monochromatic $Q_d$, and $r(Q_d) \le 2^{3d}$.
:::

::: solution exr:drch-subdivision-general
Follow the proof of @thm:drch-subdivision with $r = 2$, $a = f$ and $m = f + q \le \varepsilon^3 n$. As there, $\varepsilon < 1/2$, and with the same $t$ and $y = \varepsilon^t$ the left side of @eq:drch-condition is at least $n y$. If $t = 1$, then $n y = \varepsilon n \ge \varepsilon \sqrt{n} \ge f$. If $t \ge 2$, then $n y > \varepsilon \sqrt{2n} > \varepsilon \sqrt{n} \ge f$. So @thm:drch-lemma gives a set $U$ of at least $f \ge 2$ vertices in which every 2 vertices have at least $f + q$ common neighbors. The 1-subdivision of $F$ is bipartite with parts of $f$ and $q$ vertices, and each new vertex has 2 neighbors. By @lem:drch-embedding, $G$ contains it.
:::

::: solution exr:drch-degenerate-embed
Let $H$ have parts $V_1$ and $V_2$. Since $H$ is $r$-degenerate, we can list its vertices so that each vertex has at most $r$ neighbors earlier in the list. To find the list, remove a vertex of degree at most $r$ again and again, and take the reverse order. Map the vertices in this order, those of $V_1$ into $U_1$ and those of $V_2$ into $U_2$.

Let $v \in V_k$ be the next vertex, and let $S$ be the set of images of its earlier neighbors. They lie in $V_{3-k}$, so $S \subseteq U_{3-k}$ and $\lvert S \rvert \le r$. By the hypothesis for $3 - k$, the set $S$ has at least $n$ common neighbors in $U_k$. This includes $S = \emptyset$, so $U_k$ has at least $n$ vertices. Fewer than $n$ vertices are used, so we can send $v$ to an unused common neighbor of $S$. Then each edge from $v$ to an earlier vertex goes to an edge of $G$, and each edge of $H$ is handled when its later end is mapped.
:::

::: hint exr:drch-tight-subdivision
For the first part, list the pairs of $U$ as $p_1, p_2, \dots$ in the order of the number of their common neighbors outside $U$, from small to large. If $p_i$ had fewer than $i$ of them, then $p_1, \dots, p_i$ would be $i$ pairs with fewer than $i$, which the hypothesis excludes. So $p_i$ has at least $i$ common neighbors outside $U$, and at most $i - 1$ of them are used by $p_1, \dots, p_{i-1}$. Choose an unused one as the middle vertex of $p_i$.

For the second part, choose $T$ as in the proof of @thm:drch-lemma. For each $i$, the expected number of pairs in $A$ with fewer than $i$ common neighbors is at most $\binom{n}{2} (i/n)^t$. Fox and Sudakov sum these counts with suitable weights and delete a few vertices [@foxsudakov2011, Theorem 8.1].
:::
