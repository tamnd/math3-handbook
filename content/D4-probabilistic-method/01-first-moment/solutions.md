---
title: Solutions
---

## Check yourself

::: answer chk:fmm-opening
1. No. The top player beats everyone, so no player beats the set of the top player.
2. Each of the other 5 players beats both with probability $1/4$, independently, so the answer is $(3/4)^5 = 243/1024 \approx 0.237$.
3. They depend on disjoint sets of games, the games between $v$ and $K$ and those between $w$ and $K$, and the coins of distinct games are independent.
:::

::: answer chk:fmm-principle
1. Each point is fixed with probability $1/n$, so $\mathbb{E} X = n \cdot 1/n = 1$.
2. $\mathbb{P}(X > 0) \le 0.3$, so $\mathbb{P}(X = 0) \ge 0.7$.
3. $\binom{5}{3} \cdot 2 \cdot 2^{-3} = 2.5$. It does not prove $R(3,3) > 5$, since the mean is not below 1. The bound is still true: the pentagon and its complement show it.
:::

::: answer chk:fmm-property-b
1. No. An edge with one point is monochromatic in every coloring.
2. Here $k = 4$ and $2^{k-1} = 8 > 7$, so @thm:fmm-property-b-lower applies.
3. $v = 4$, $u = 2$ and $p = 2\binom{2}{2}/\binom{4}{2} = 1/3$. Then $m = \lfloor 4 \ln 2 \cdot 3 \rfloor + 1 = \lfloor 8.32 \rfloor + 1 = 9$.
:::

::: answer chk:fmm-set-pairs
1. The order on $\{1, \dots, 5\}$ is uniform, and $2! \, 3!$ of its $5!$ orders put $1, 2$ first. So the answer is $12/120 = 1/10$.
2. $A_i \cap B_i = \emptyset$, and $A_i \cap B_j = \{j\}$ for $i \ne j$.
3. Every vertex has degree 2, so the bound is $5/3$, and an independent set of 2 vertices exists. Also $\alpha(C_5) = 2$.
:::

::: answer chk:fmm-list
1. $3 < 2^{3-1} = 4$, so $K_{3,3}$ is 3-choosable and $\operatorname{ch}(K_{3,3}) \le 3$.
2. A coloring from smaller lists is a coloring from the original lists.
3. The two splits that send all six colors to one side. Then all four vertices of the other side are bad.
:::

::: answer chk:fmm-sum-free
1. $\{1, 4\}$: the sums $2$, $5$ and $8$ are not in the set. The sets $\{1, 3\}$, $\{2, 3\}$ and $\{3, 4\}$ also work.
2. Here $p = 5 = 3 \cdot 1 + 2$ and $k = 1$. The sums $4$, $5 \equiv 0$ and $6 \equiv 1$ are not in $\{2, 3\}$.
3. For $x = 1$ the residues are $2, 3, 5, 7, 11, 13$, and $7$ and $11$ lie in $C$.
:::

::: answer chk:fmm-limits
1. $4!/2^3 = 3$.
2. Yes. Let $X = 10\,000$ with probability $0.01$ and $X = 0$ otherwise. Then $\mathbb{E} X = 100$ and $\mathbb{P}(X = 0) = 0.99$.
3. $H$ is $K_4$ with a pendant vertex, so it contains $K_4$. If $X > 0$, then $G$ contains $H$ and so $K_4$, and $Y > 0$. So the event $\{X > 0\}$ lies inside $\{Y > 0\}$.
:::

## Exercises

::: solution exr:fmm-triangles-k6
A triangle is monochromatic with probability $2 \cdot 2^{-3} = 1/4$, so the mean is $\binom{6}{3}/4 = 5$. The mean does not prove that every coloring has one. It shows only that some coloring has at least 5. That every coloring has one is $R(3,3) = 6$, proved by the pigeonhole principle in D1.
:::

::: solution exr:fmm-three-players
Each of the other $n - 3$ players beats all three with probability $1/8$, independently, so the probability is $(7/8)^{n-3}$. For $n = 19$ the mean is $\binom{19}{3} (7/8)^{16} = 969 \cdot 0.118 \approx 114.4$. The union bound fails here by far, yet $Q_{19}$ has no failing 3-set. The union bound is a sufficient condition and often a weak one.
:::

::: solution exr:fmm-count-ksets
Each ordered list of $k$ distinct elements gives one $k$-set, and each $k$-set comes from $k!$ lists. So there are $n(n-1)\cdots(n-k+1)/k! \le n^k/k!$ of them. Since $e^k = \sum_j k^j/j! \ge k^k/k!$, we get $1/k! \le (e/k)^k$. For $n = 21$ and $k = 2$: $\binom{21}{2} = 210$, $n^2/2 = 220.5$ and $(21e/2)^2 \approx 814.7$.
:::

::: solution exr:fmm-ramsey-ten
$2^{-1/10} \cdot 10 \cdot 2^5/(e\sqrt 2) \approx 0.933 \cdot 320/3.844 \approx 77.7$. So $R(10,10) > 77$, against $R(10,10) > 2^5 = 32$. The exact mean gives $R(10,10) > 100$.
:::

::: solution exr:fmm-size-sk
The numbers of players beating each player add up to $\binom{n}{2}$, so their mean is $(n-1)/2$, and some $v$ is beaten by at most $(n-1)/2$ players. Let $K \subseteq W$ have $k - 1$ players. The set $K \cup \{v\}$ has a common winner $w$ outside it. Then $w$ beats $v$, so $w \in W$, and $w$ beats all of $K$. Also $|W| \ge k$: otherwise $W \cup \{v\}$ lies in a $k$-set $K'$, and the common winner of $K'$ beats $v$, so it lies in $W \subseteq K'$, which is impossible. So the tournament on $W$ has $S_{k-1}$.

Let $f(k)$ be the least number of players of a tournament with $S_k$. One or two players never have $S_1$, so $f(1) \ge 3$. The argument gives $f(k-1) \le (n-1)/2$, so $f(k) \ge 2f(k-1) + 1$. By induction $f(k) \ge 2^{k+1} - 1$. For $k = 2$ this is 7, which $Q_7$ attains.
:::

::: solution exr:fmm-r-colors
Color each point by one of $r$ colors uniformly, independently. An edge is monochromatic with probability $r \cdot r^{-k} = r^{1-k}$. The mean number of monochromatic edges is $|E| r^{1-k} < 1$, and @eq:fmm-first-moment gives a coloring with none.
:::

::: solution exr:fmm-m-k-strict
Let $|E| = 2^{k-1}$, and let $X$ count the monochromatic edges of a random coloring. Then $\mathbb{E} X = 1$. The coloring with all points red has $X = 2^{k-1} \ge 2$. If $X \ge 1$ held in every coloring, then $\mathbb{E} X > 1$, since every coloring has probability $2^{-|V|} > 0$. So some coloring has $X = 0$. With @thm:fmm-property-b-lower, every $k$-uniform hypergraph with at most $2^{k-1}$ edges has property B.
:::

::: solution exr:fmm-cyclic-triangles
In a random tournament a set of 3 players is cyclic in 2 of the 8 outcomes of its 3 games, so with probability $1/4$. The mean number of cyclic triangles is $\binom{n}{3}/4$, and some tournament has at least that many by @prop:dp-first-moment.
:::

::: solution exr:fmm-bipartite-half
Put each vertex in one of two sides by a fair coin. An edge has its ends on different sides with probability $1/2$, so the mean number of such edges is $m/2$. Some split has at least $m/2$ of them, and these edges form a bipartite subgraph. This is the proof of @prop:large-cut in other words.
:::

::: solution exr:fmm-sum-free-real
For a nonzero integer $b$, the number $\alpha b$ is uniform on an interval of length $|b|$ with integer ends, so its fractional part is uniform on $[0, 1)$. It lies in $(1/3, 2/3)$ with probability $1/3$. The mean number of kept elements is $n/3$, and some $\alpha$ keeps at least $n/3$. If $b + b' = b''$ for kept elements, the fractional parts satisfy $\{\alpha b\} + \{\alpha b'\} \equiv \{\alpha b''\} \pmod 1$. The left side lies in $(2/3, 4/3)$, which modulo 1 is $(2/3, 1) \cup [0, 1/3)$, so it misses $(1/3, 2/3)$. Hence the kept set is sum-free. This proof gives $\ge n/3$ and not $> n/3$.
:::

::: solution exr:fmm-property-b-best-v
The proof of @thm:fmm-property-b-upper uses only that each random $k$-set is monochromatic under each coloring with probability at least $p_v$. So $2^v e^{-p_v m} < 1$ for $m = \lfloor v \ln 2/p_v \rfloor + 1$, and $m(k) \le m$. For $k = 3$ the bounds for $v = 6, \dots, 12$ are $42, 34, 39, 38, 42, 42, 46$. The best is $v = 7$, where $p_7 = (1 + 4)/35 = 1/7$ and $m = \lfloor 49 \ln 2 \rfloor + 1 = 34$. The true value is $m(3) = 7$.
:::

::: solution exr:fmm-critical-graphs
Let $A_1, \dots, A_h$ be the edges, 2-sets of vertices, and let $B_i$ be a vertex cover of $b$ vertices of $G$ without $A_i$. Since $G$ has no cover of $b$ vertices, $B_i$ misses $A_i$. It meets every other edge $A_j$. So the pairs $(A_i, B_i)$ satisfy @thm:fmm-set-pairs with $a = 2$, and $h \le \binom{b+2}{2}$. The complete graph $K_{b+2}$ is sharp: its least cover has $b + 1$ vertices, and without one edge $\{x, y\}$ all vertices but $x$ and $y$ form a cover of $b$ vertices.
:::

::: solution exr:fmm-multipartite
Send each color to one of the $r$ parts, uniformly and independently. A vertex of part $j$ is bad when none of its $k$ colors went to part $j$, with probability $(1 - 1/r)^k$. The mean number of bad vertices is $rn(1 - 1/r)^k < 1$, so some assignment has none. Each vertex takes a color of its list sent to its own part. Adjacent vertices lie in different parts, so their colors differ. For $r = 2$ this is @thm:fmm-list-knn.
:::

::: solution exr:fmm-transitive
Let $t$ be the least integer above $2 \log_2 n + 1$; if $t > n$ there is nothing to prove. A transitive tournament on $t$ players has exactly one order in which each player beats all later ones. So the mean number of transitive subtournaments on $t$ players of a random tournament is $\binom{n}{t} t! \, 2^{-\binom{t}{2}} \le \big(n 2^{-(t-1)/2}\big)^t$. Since $t - 1 > 2 \log_2 n$, the base is below 1, and so is the mean. Some tournament has no transitive subtournament on $t$ players, and so none on more. For the lower bound, take a player who beats at least $\lfloor n/2 \rfloor$ others and repeat inside the set it beats.
:::

::: solution exr:fmm-tournament-constant
*Hint.* Let $n = c k^2 2^k$ with $c = (1 + \varepsilon) \ln 2$. As in the proof, the logarithm of the bound is at most $k \ln n - \ln k! - (n - k)2^{-k}$. Here $k \ln n = k^2 \ln 2 + 2k \ln k + O(k)$, $\ln k! = k \ln k - O(k)$ and $n 2^{-k} = c k^2$. So the logarithm is at most $-\varepsilon (\ln 2) k^2 + k \ln k + O(k)$, which is negative for large $k$. For larger $n$, the function decreases as before.
:::

::: solution exr:fmm-local-coloring
*Hint.* Color the points by fair coins, and let $A_e$ be the event that the edge $e$ is monochromatic, with $\mathbb{P}(A_e) = 2^{1-k}$. The event $A_e$ is independent of the events of the edges that do not meet $e$. Prove by induction on $|S|$ that $\mathbb{P}(A_e \mid \bigcap_{f \in S} \overline{A_f}) \le 1/(d+1)$ for every set $S$ of edges with $e \notin S$, splitting $S$ into the edges that meet $e$ and the others. Then $\mathbb{P}(\bigcap_e \overline{A_e}) \ge (1 - 1/(d+1))^{|E|} > 0$. Chapter 5 proves this local lemma in full.
:::

::: solution exr:fmm-compute-s2
The search finds 0 of the $32\,768$ tournaments on 6 players with $S_2$, and 240 of the $2\,097\,152$ on 7 players. The test of $Q_7$ returns true for $k = 2$ and false for $k = 3$; the second also follows from @exr:fmm-size-sk, since $S_3$ needs 15 players. The common winners of a pair $\{i, j\}$ are the $w$ with $i - w$ and $j - w$ nonzero squares. Each of the 7 players beats 3 others, which gives 3 pairs, so the 21 pairs and $7 \cdot 3 = 21$ such triples match one to one.
:::

::: solution exr:fmm-lean-union
Bound each term by $q$, then sum the constant.

```lean
open MeasureTheory

example {Ω ι : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (s : Finset ι) (A : ι → Set Ω)
    (q : ENNReal) (h : ∀ i ∈ s, μ (A i) ≤ q) :
    μ (⋃ i ∈ s, A i) ≤ s.card * q := by
  calc μ (⋃ i ∈ s, A i) ≤ ∑ i ∈ s, μ (A i) := measure_biUnion_finset_le s A
    _ ≤ ∑ i ∈ s, q := Finset.sum_le_sum h
    _ = s.card * q := by rw [Finset.sum_const, nsmul_eq_mul]
```
:::
