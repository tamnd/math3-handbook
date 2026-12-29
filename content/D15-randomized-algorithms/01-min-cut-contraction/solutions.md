---
title: Solutions
---

## Check yourself

::: answer chk:mcut-kinds

1. It is a Monte Carlo algorithm: it stops after one step and its answer can be wrong. It is right when it picks the largest entry, so $q(n) = 1/n$.
2. The answer "composite" is always correct, since the algorithm gives it only for composite numbers. The answer "prime" can be wrong for a composite number. The error is one-sided.
3. Each vertex of $K_4$ has degree 3, and each cut has $s(4 - s) \ge 3$ edges, where $s$ is the size of one side. So $\lambda(K_4) = 3$. The method computes $n - 1 = 3$ flows, from a fixed vertex to each other vertex.
:::

::: answer chk:mcut-amplify

1. By @thm:markov-inequality the probability is at most $100/1000 = 1/10$.
2. The bound asks for $k \ge 3 \ln 1000 \approx 20.72$, so 21 runs. The exact form asks for $k \ge \ln 1000/\ln(3/2) \approx 17.04$, so 18 runs.
3. The mean time is at most $(10 + 5)/(1/4) = 60$ steps.
:::

::: answer chk:mcut-contraction

1. The middle multigraph has the vertices $ab$, $c$ and $d$, two edges between $ab$ and $c$, two between $ab$ and $d$, and the edge $cd$. The contraction of $cd$ removes it and leaves 4 parallel edges between $ab$ and $cd$. They form the cut with the sides $\{a, b\}$ and $\{c, d\}$, which has 4 edges and is not a minimum cut.
2. For $n = 5$ the bound is $2/(5 \cdot 4) = 1/10$, and for $n = 20$ it is $2/(20 \cdot 19) = 1/190$.
3. At least $10 \cdot 4/2 = 20$ edges.
:::

::: answer chk:mcut-count

1. $C_5$ has $\binom{5}{2} = 10$ minimum cuts. The cut with the sides $\{1, 2\}$ and $\{3, 4, 5\}$ consists of the edges $23$ and $51$, so it is one of them. Each of the 10 comes out with probability exactly $1/10$.
2. Here $r = 4$, and the bound is $(2^3 - 1)\binom{10}{4} = 7 \cdot 210 = 1470$, against $10^4 = 10000$.
3. Since a run returns one cut, the events "the run returns $C$" for different cuts $C$ are disjoint. So their probabilities add up to at most 1, and the number of cuts is at most 1 divided by the least of the probabilities.
:::

::: answer chk:mcut-karger-stein

1. The sizes are $30, 23, 18, 14, 11, 9, 8, 7, 6$, so $D = 8$.
2. $q_1 = \frac{1}{15} - \frac14 \cdot \frac{1}{225} = \frac{60 - 1}{900} = \frac{59}{900}$.
3. Each cut of $H$ is a cut of $G$ with the same edges, so $\lambda(H) \ge \lambda(G)$. If no minimum cut of $G$ survives, then each cut of $H$ is a cut of $G$ that is not minimum, and so is the smallest cut of $H$. If one survives, then $\lambda(H) = \lambda(G)$, and each minimum cut of $H$ has $\lambda(G)$ edges in $G$.
:::

::: answer chk:mcut-kruskal

1. Kruskal goes on after place 7: the edges at the places 8 and 9 lie in the right tree and are dropped, and the edge $12$ at place 10 joins the two trees. So the tree has the edge $12$ as its last and heaviest edge, and the two trees miss exactly this edge.
2. A set of edges of $C_n$ contains a cycle only if it has all $n$ edges. So Kruskal takes each of the first $n - 2$ edges of the order, and then two trees are left. The cut consists of the two edges at the places $n - 1$ and $n$. In a uniform order this pair is a uniform pair of edges, so a fixed minimum cut comes out with probability $1/\binom{n}{2}$.
3. The contraction to $t$ groups, the function `Contract` with this $t$, which is line 5 of @alg:mcut-karger-stein. The proof of @prop:mcut-kruskal gives the same law for the groups.
:::

## Exercises

::: solution exr:mcut-cycle-four
Each cut of $C_4$ has an even number of edges, at least 2, so $\lambda(C_4) = 2$. The first contraction turns $C_4$ into a triangle, and the second turns the triangle into two vertices joined by two parallel edges. So each run returns a cut with 2 edges, a minimum cut. The 6 minimum cuts have the sides $\{1\}$, $\{2\}$, $\{3\}$, $\{4\}$, $\{1, 2\}$ and $\{2, 3\}$, one for each pair of edges. By @thm:mcut-karger each has probability at least $1/6$. The 6 probabilities add up to 1, so each is exactly $1/6$.
:::

::: solution exr:mcut-tree
A tree is connected, so $\lambda(T) \ge 1$. For an edge $e$, the forest $T - e$ has two components, and the cut between them is $\{e\}$. So $\lambda(T) = 1$. A cut with only the edge $e$ has no other edge between its sides, so each component of $T - e$ lies on one side, and the sides are the two components. So the minimum cuts match the $n - 1$ edges.

A contraction of an edge $uv$ of a tree is a tree. It makes no parallel edges, since two edges $uz$ and $vz$ would form a cycle with $uv$. So the last two vertices are joined by one edge, and each run returns a minimum cut. In the view of @prop:mcut-kruskal, Kruskal never drops an edge of a tree. It takes the first $n - 2$ edges of the order, and the cut is the last edge of the order. In a uniform order this edge is uniform, so each minimum cut comes out with probability $1/(n - 1)$.
:::

::: solution exr:mcut-complete
A side with $s$ vertices, $1 \le s \le n - 1$, gives a cut with $s(n - s)$ edges. Now $s(n - s) - (n - 1) = (s - 1)(n - s - 1) \ge 0$, with equality exactly when $s = 1$ or $s = n - 1$. So $\lambda(K_n) = n - 1$, and the minimum cuts are those with one vertex on one side. For $n \ge 3$ these are $n$ different cuts, one for each vertex. $K_2$ has one cut, and it is minimum; there the two vertices give the same cut. The bound $\binom{n}{2}$ of @cor:mcut-count is larger than $n$ for $n \ge 4$, and equal to it for $n = 3$, where $K_3 = C_3$.
:::

::: solution exr:mcut-runs-fifty
Here $\binom{50}{2} = 1225$. The bound $e^{-k/1225} \le 10^{-6}$ asks for $k \ge 1225 \ln 10^6 \approx 16924.0004$, so 16925 runs. The exact form asks for $k \ge \ln 10^6/(-\ln(1 - 1/1225)) \approx 16917.1$, so 16918 runs. Our program computes both numbers.
:::

::: solution exr:mcut-stop-time
Let $T$ be the running time on the input, so $T \ge 0$ and $\mathbb{E}[T] = \tau$. The algorithm fails when $T > c\tau$. By @thm:markov-inequality, $\mathbb{P}(T > c\tau) \le \mathbb{P}(T \ge c\tau) \le \tau/(c\tau) = 1/c$. The value $c = 2$ gives the error $1/2$ of @prop:mcut-stop-early.
:::

::: solution exr:mcut-product

1. For $n = 2$ both sides are 1. If the formula holds for $n$, then
$$ \prod_{i=3}^{n+1} \Bigl(1 - \frac{2}{i}\Bigr) = \frac{2}{n(n - 1)} \cdot \frac{n - 1}{n + 1} = \frac{2}{(n + 1)n} . $$
2. The factor for $i$ is $(i - r)/i$. The numerators run from $1$ to $n - r$, and the denominators from $r + 1$ to $n$. So the product is $(n - r)! \, r!/n! = 1/\binom{n}{r}$.
:::

::: solution exr:mcut-st-cut

1. The side $\{s\}$ cuts the $n - 2$ edges at $s$. The $n - 2$ paths $s x t$ through the middle vertices $x$ have no common edge, and each $s$-$t$ cut contains an edge of each path. So $n - 2$ is the least size of an $s$-$t$ cut. Each middle vertex has degree 2, and each cut has at least 2 edges, so $\lambda(G) = 2$.
2. The run returns this cut exactly when it never picks an edge at $s$. Suppose that the first $j$ rounds have picked edges at $t$ only, so that the group of $t$ holds $t$ and $j$ middle vertices. Then $n - 2 - j$ edges join this group to the other middle vertices, and the $n - 2$ edges at $s$ are all still there. The next pick avoids $s$ with probability $(n - 2 - j)/(2n - 4 - j)$. So the probability is
$$ \prod_{j=0}^{n-3} \frac{n - 2 - j}{2n - 4 - j} = \frac{(n - 2)!}{(2n - 4)!/(n - 2)!} = \binom{2n-4}{n-2}^{-1} . $$
With $a = n - 2 \ge 2$, we have $\binom{2a}{a} = \prod_{j=1}^{a} \frac{a + j}{j}$, where each factor is at least 2 and the factor for $j = 1$ is larger. So $\binom{2a}{a} > 2^a$.
3. The degree bound fails. The proof uses that each vertex has degree at least the size of the cut, and here the middle vertices have degree $2 < n - 2$. So $G$ need not have $(n - j)(n - 2)/2$ edges: it has $2n - 4$ edges, and the first pick hits the cut with probability exactly $1/2$.
:::

::: solution exr:mcut-six-vertices
None exists. Our program goes through all $2^{15} = 32768$ simple graphs on the vertices $0, \dots, 5$, keeps the connected ones and counts their minimum cuts by a search over the 31 cuts. Exactly 60 graphs have 15 minimum cuts, and they are the 60 cycles through all six vertices, $6!/12 = 60$. Each other connected graph has at most 9 minimum cuts. The most is reached, for example, by the graph with the edges $02, 03, 04, 05, 14, 15, 23$, which has 9 cuts of size 2.

The cycle $C_6$ with each edge doubled is a multigraph with 15 minimum cuts. Each cut has twice the size it has in $C_6$, so the same 15 cuts are minimum. A graph that is not connected can have more cuts of the least size. The graph with 6 vertices and no edges has 31 cuts of size 0, which is why @cor:mcut-count asks for a connected multigraph.
:::

::: solution exr:mcut-ks-recurrence

1. Write $q = q_h = 4/(z_h + 1)$. Then
$$ q_{h+1} = q\Bigl(1 - \frac{q}{4}\Bigr) = \frac{4}{z_h + 1} \cdot \frac{z_h}{z_h + 1} , \qquad z_{h+1} = \frac{(z_h + 1)^2}{z_h} - 1 = z_h + 1 + \frac{1}{z_h} . $$
Here $z_0 = 59$. So the $z_h$ grow, each step adds between 1 and $1 + 1/59$, and $h + 59 \le z_h \le h + 59 + h/59$.
2. From $n_{d+1} = \lceil 1 + n_d/\sqrt{2} \, \rceil > n_d/\sqrt{2}$ we get $n_d \ge n/2^{d/2}$, with strict inequality for $d \ge 1$. For $D \ge 1$, $n_D \le 6$ gives $2^{D/2} > n/6$. For $D = 0$ we have $n \le 6$, and the bound holds since $\log_2(n/6) \le 0$.
3. By part 1, $q_D = 4/(z_D + 1)$ lies between $4/(D + 60 + D/59)$ and $4/(D + 60)$. By part 2 and the proof of @thm:mcut-karger-stein, $2\log_2 n - 2\log_2 6 \le D < 2\log_2 n + 6.09$. So $D/\log_2 n \to 2$, and $q_D \log_2 n \to 4/2 = 2$.
:::

::: solution exr:mcut-bridge-exact
The key of a row is the partition, written as the group of each vertex, with the groups numbered in the order of their first vertex. From each row with $k$ groups, the program counts the edges between each pair of groups, and moves the probability of the row to the merged partitions in proportion to these counts. After the level with two groups, each row is a cut.

```go file=examples/D15/mincut/mincut.go region=law
func Law(g Graph) map[uint64]*big.Rat {
    start := make([]byte, g.N)
    for v := range start {
        start[v] = byte(v)
    }
    level := map[string]*big.Rat{string(start): big.NewRat(1, 1)}
    for k := g.N; k > 2; k-- { // from k groups to k - 1 groups
        next := map[string]*big.Rat{}
        for key, p := range level {
            count := map[[2]byte]int64{} // the multiplicity of each pair of groups
            var m int64                  // the number of edges between groups
            for _, e := range g.Edges {
                a, b := key[e.U], key[e.V]
                if a != b {
                    count[[2]byte{min(a, b), max(a, b)}]++
                    m++
                }
            }
            if m == 0 {
                panic("mincut: Law needs a connected multigraph")
            }
            for pair, c := range count {
                q := new(big.Rat).Mul(p, big.NewRat(c, m))
                nk := merge(key, pair[0], pair[1])
                if old, ok := next[nk]; ok {
                    old.Add(old, q)
                } else {
                    next[nk] = q
                }
            }
        }
        level = next
    }
    law := map[uint64]*big.Rat{}
    for key, p := range level {
        var mask uint64
        for v := 0; v < g.N; v++ {
            if key[v] != key[0] {
                mask |= 1 << v
            }
        }
        law[mask] = p
    }
    return law
}
```

The row with the groups $\{0, 1, 2, 3\}$ and $\{4, 5, 6, 7\}$, the two copies of $K_4$, has the probability $6571/15015$. The test `TestBridge` checks this value with fractions.
:::

::: solution exr:mcut-weighted
The proof of @thm:mcut-karger goes through with weights. Let $C$ be a minimum cut, with $w(C) = \lambda_w(G) = k > 0$. Suppose that the first $j$ rounds have picked no edge of $C$, and let $H$ be the multigraph with weights after them. As before, $C$ is a cut of $H$, and each cut of $H$ is a cut of $G$ with the same weight, so $\lambda_w(H) \ge k$. For each vertex $z$ of $H$, the set $\{z\}$ is one side of a cut, so the sum of the weights at $z$ is at least $k$. The sum over the $n - j$ vertices counts each weight twice, so $W \ge (n - j)k/2$. The next round picks an edge of $C$ with probability $w(C)/W \le 2/(n - j)$. The rest is the product of the proof of @thm:mcut-karger.
:::

::: solution exr:mcut-cycle-near
Each cut of $C_n$ has an even number of edges, by the argument of Section 1.5. So a cut with at most $3k/2 = 3$ edges has exactly 2, and the count is the number $\binom{n}{2}$ of minimum cuts. For $\alpha = 3/2$ we have $r = 3$, and the bound is $(2^2 - 1)\binom{n}{3} = n(n - 1)(n - 2)/2$, which is less than $n^3$. The ratio of the count to the bound is $1/(n - 2)$, so the bound is exact for $n = 3$ and weak for large $n$.
:::

::: solution exr:mcut-kruskal-ties

1. Let $\pi$ be the order. For a fixed order $\sigma$ of the edges, look at the event $\pi = \sigma$. Rename the edges by a permutation $\rho$. The weights are independent and have the same law, so the renamed weights have the same joint law. The random order of the ties is uniform, so it also keeps its law. Hence $\mathbb{P}(\pi = \sigma) = \mathbb{P}(\pi = \sigma \circ \rho)$ for each $\rho$, and all $m!$ orders have the same probability.
2. Let $A$ be the event that the $m$ weights are distinct. Two fixed edges get the same weight with probability $1/K$, so $\mathbb{P}(A) \ge 1 - \binom{m}{2}/K$ by @thm:union-bound. Given $A$, the rule for ties is never used, and the order is uniform by the argument of part 1. So the run returns a fixed minimum cut with probability at least $\mathbb{P}(A) \cdot 2/(n(n - 1)) \ge 2/(n(n - 1)) - \binom{m}{2}/K$.
3. Take $K = 1$ and the triangle with the edges $12$, $23$ and $13$ in this fixed order. All weights are 1, so Kruskal takes $12$ and stops, and it always returns the cut with the side $\{3\}$. @alg:mcut-contract returns each of the three cuts with probability $1/3$.
:::

::: solution exr:mcut-any-alpha

1. The function $f(y) = (1 - y)^\theta$ has $f(0) = 1$, $f'(0) = -\theta$ and $f''(y) = \theta(\theta - 1)(1 - y)^{\theta - 2} \le 0$ for $0 \le y < 1$. So $f$ is concave and lies below its tangent $1 - \theta y$ at 0. At $y = 1$ we have $f(1) = 0 \le 1 - \theta$.
2. Let $C$ be an $\alpha$-minimum cut and $k = \lambda(G)$. As in the proof of @thm:mcut-karger, while $C$ survives and $i$ vertices are left, the multigraph has at least $ik/2$ edges. A pick hits $C$ with probability at most $\alpha k/(ik/2) = 2\alpha/i$. For $i \ge r + 1 > 2\alpha$, part 1 with $\theta = 2\alpha/r$ and $y = r/i$ gives $1 - 2\alpha/i \ge (1 - r/i)^{2\alpha/r}$. By @exr:mcut-product, part 2, $C$ survives to $r$ vertices with probability at least
$$ \prod_{i=r+1}^{n} \Bigl(1 - \frac{2\alpha}{i}\Bigr) \ge \Biggl(\prod_{i=r+1}^{n} \Bigl(1 - \frac{r}{i}\Bigr)\Biggr)^{2\alpha/r} = \binom{n}{r}^{-2\alpha/r} . $$
3. For $r = 2$: $1 < \sqrt{2}$. For $r = 3$: $3 < 6^{2/3} \approx 3.30$. For $r \ge 4$ we have $r! \ge 2^r$, by induction from $4! = 24 \ge 16$, so $(r!)^{(r-1)/r} \ge 2^{r-1}$.

   Now let $r \le n$. Stop at $r$ groups and pick one of the $2^{r-1} - 1$ cuts of the groups uniformly, as in @prop:mcut-near-minimum. This returns $C$ with probability at least $\binom{n}{r}^{-2\alpha/r}/(2^{r-1} - 1)$, and these events are disjoint for different cuts. With $\binom{n}{r} \le n^r/r!$, the number of $\alpha$-minimum cuts is at most
$$ (2^{r-1} - 1) \binom{n}{r}^{2\alpha/r} \le \frac{2^{r-1} - 1}{(r!)^{2\alpha/r}} \, n^{2\alpha} < n^{2\alpha} , $$
   since $2\alpha > r - 1$ and $(r!)^{2\alpha/r} \ge (r!)^{(r-1)/r} > 2^{r-1} - 1$.

   If $r > n$, then $2\alpha > r - 1 \ge n$. All cuts together are $2^{n-1} - 1 < n^{n-1} < n^{2\alpha}$.
:::

::: solution exr:mcut-matrix

1. The pair $\{u, v\}$ comes out with probability
$$ \frac{\deg(u)}{2m} \cdot \frac{M[u][v]}{\deg(u)} + \frac{\deg(v)}{2m} \cdot \frac{M[v][u]}{\deg(v)} = \frac{M[u][v]}{m} , $$
since $M$ is symmetric. Each of the $M[u][v]$ edges between $u$ and $v$ comes out with probability $1/m$.
2. To pick $u$, draw a uniform integer $x$ with $0 \le x < 2m$, and walk through the degrees until their sum passes $x$. To pick $v$, do the same with the row of $u$ and a uniform integer below $\deg(u)$. Each walk takes $O(n)$ steps. To contract $uv$, add the row of $v$ to the row of $u$ and the column of $v$ to the column of $u$, set $M[u][u] = 0$, and mark $v$ as removed. Then $\deg(u)$ becomes $\deg(u) + \deg(v) - 2M[u][v]$, with the old values, and $m$ becomes $m - M[u][v]$. The other degrees do not change. All this takes $O(n)$ steps.
3. A run makes $n - 2$ rounds of $O(n)$ steps each, so $O(n^2)$ steps. The table for $G$ is the input. A contraction from $n$ to $t$ vertices makes $n - t$ rounds, also $O(n^2)$ steps. To start the two branches of @alg:mcut-karger-stein, copy the table in $O(n^2)$ steps; to return a cut, keep the group of each vertex, which costs $O(n)$ steps for each merge.
:::

::: solution exr:mcut-sampling
This solution follows the proof of Theorem 2.1 of [@karger1999], with other constants.

1. Let $C$ have $s$ edges. Then $X_C$ is a sum of $s$ independent coins with mean $\mu = ps$. The two bounds give $\mathbb{P}(|X_C - \mu| > \varepsilon\mu) \le e^{-\varepsilon^2\mu/3} + e^{-\varepsilon^2\mu/2} \le 2e^{-\varepsilon^2\mu/3}$.
2. Each cut has at least $k > k/2$ edges, so it lies in exactly one group $r \ge 2$. A cut in the group $r$ has at most $(r/2)k$ edges, so it is an $(r/2)$-minimum cut. Here $2 \cdot (r/2) = r$ is an integer and $r/2 \ge 1$, so by @prop:mcut-near-minimum the group $r$ has fewer than $n^r$ cuts.
3. A cut $C$ in the group $r$ has $\mu = p|C| > p(r - 1)k/2 \ge 12(r - 1)\ln n/\varepsilon^2$. By part 1 it fails with probability less than $2e^{-4(r - 1)\ln n} = 2n^{-4(r-1)}$. By @thm:union-bound, the group $r$ fails with probability less than $n^r \cdot 2n^{-4(r-1)} = 2n^{4 - 3r}$. Over all groups this is at most
$$ 2\bigl(n^{-2} + n^{-5} + n^{-8} + \cdots\bigr) = \frac{2n^{-2}}{1 - n^{-3}} \le \frac{16}{7n^2} < \frac{4}{n^2} . $$

Karger states the result with $p = 3(d + 2)\ln n/(\varepsilon^2 k)$ for $\varepsilon \le 1$ and an error of $O(n^{-d})$ [@karger1999, Corollary 2.4]. His proof puts the cuts in the order of their sizes in place of the groups. He uses the sample to find cuts, flows and other structures in a smaller graph.
:::

::: solution exr:mcut-lean-product
The proof goes by induction on $n$ from 2, with `Nat.le_induction`. The base case is the empty product, which `norm_num` checks. In the step, `Finset.prod_Icc_succ_top` splits off the last factor, and the induction hypothesis replaces the rest. After that the goal is an equation of fractions in $\mathbb{Q}$. The lemmas `one_sub_div`, `div_mul_div_comm` and `div_eq_div_iff` turn it into an equation of polynomials, which `ring` proves. The denominators are not zero since $n \ge 2$.

```lean
import Mathlib

theorem prod_one_sub_two_div (n : ℕ) (hn : 2 ≤ n) :
    ∏ i ∈ Finset.Icc 3 n, (1 - 2 / (i : ℚ)) = 2 / ((n : ℚ) * (n - 1)) := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    rw [Finset.prod_Icc_succ_top (by omega), ih]
    have h0 : (2 : ℚ) ≤ n := by exact_mod_cast hn
    have h1 : (n : ℚ) - 1 ≠ 0 := by intro h; linarith
    have h2 : (n : ℚ) ≠ 0 := by intro h; linarith
    have h3 : (n : ℚ) + 1 ≠ 0 := by intro h; linarith
    have h4 : (n : ℚ) + 1 - 1 ≠ 0 := by intro h; linarith
    push_cast
    rw [one_sub_div h3, div_mul_div_comm,
      div_eq_div_iff (mul_ne_zero (mul_ne_zero h2 h1) h3) (mul_ne_zero h3 h4)]
    ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
