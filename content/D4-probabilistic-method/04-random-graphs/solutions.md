---
title: Solutions
---

## Check yourself

::: answer chk:gnp-opening
1. There are $N = 6$ pairs, so $G(4, 1/2)$ has no edge with probability $2^{-6} = 1/64$. The graph $G(4, 3)$ is uniform on the $\binom{6}{3} = 20$ graphs with 3 edges, and 4 of them are triangles, so the probability is $1/5$.
2. No, it is decreasing. Part 1 needs no monotonicity, so it applies. Part 2 is for increasing properties. Its proof with the roles of the two sides exchanged gives the same statement for decreasing properties with $p = (m + \omega \sqrt{m})/N$.
3. The skips are geometric: two pairs are skipped and the third is taken with probability $(1/2)^2 \cdot (1/2) = 1/8$.
:::

::: answer chk:gnp-monotone
1. "A vertex of degree 0" is decreasing: removing edges keeps an isolated vertex isolated. "A vertex of degree exactly 1" is neither. The empty graph does not have it, one edge gives it, and $K_n$ does not have it for $n \ge 3$.
2. The event is that each of the 3 pairs has $1/2 < U_e \le 3/4$, so its probability is $(1/4)^3 = 1/64$.
3. Here $\omega = 5$ and $k = 5$, so $\mathbb{P}_{0.05}(Q) \ge 1 - 2^{-5} = 31/32 \approx 0.969$.
:::

::: answer chk:gnp-subgraphs
1. The subgraphs of $P_4$ with the most edges for their vertices are the paths, with ratios $1/2$, $2/3$ and $3/4$. So $m(P_4) = 3/4$ and the threshold is $n^{-4/3}$.
2. $K_{2,3}$ has $d = 6/5$. A subgraph on 4 vertices has at most 4 edges, the 4-cycle, with ratio 1, and fewer vertices give less. A proper subgraph on all 5 vertices has fewer edges. So $K_{2,3}$ is strictly balanced, and its threshold is $n^{-5/6}$.
3. $m(K_4) = 3/2$, so the threshold is $n^{-2/3}$, and $n^{-1/2}$ is far above it: yes, whp. $m(K_5) = 2$, so $p = n^{-1/2}$ is at the threshold. By @rem:gnp-poisson-copies with $a = 1$ and $a_{K_5} = 120$, the probability of a $K_5$ tends to $1 - e^{-1/120} \approx 0.0083$. So no.
:::

::: answer chk:gnp-connectivity
1. Here $c = 2$, and the limit is $e^{-e^{-2}} \approx 0.873$.
2. By @eq:gnp-isolated-moment with $r = 2$, $\mathbb{E}[X^{\underline{2}}] = n(n - 1)(1 - p)^{2n - 3}$. At $p = \ln n / n$ it is $n^2 e^{-2 \ln n + o(1)}$, which tends to 1.
3. With $q = 1 - p$: $C_2 = 1 - q = p$, and $C_3 = 1 - q^2 - 2 C_2 q^2 = 1 - q^2 (1 + 2p) = 3p^2 - 2p^3$.
:::

::: answer chk:gnp-sparse
1. $\alpha(1/2) = 0.193$ and $\alpha(0.9) = 0.00536$. With $\ln 10^6 = 13.8$, the theorem allows components of up to about $71.5 K'$ and $2577 K'$ vertices, for every constant $K' > 1$.
2. For $k = 2$, @eq:gnp-tree-components gives $n c e^{-2c}/2$. The isolated edges have the mean $\binom{n}{2} \frac{c}{n} (1 - c/n)^{2n - 4} \sim \frac{n}{2} c \, e^{-2c}$, the same.
3. By @prop:gnp-cycles-poisson the number of 4-cycles has the limit law Poisson with mean $2^4/8 = 2$, so the limit is $e^{-2} \approx 0.135$.
:::

::: answer chk:gnp-giant
1. $\beta_1 = 1 - e^{-2} = 0.8647$, $\beta_2 = 1 - e^{-1.7293} = 0.8226$, $\beta_3 = 1 - e^{-1.6452} = 0.8070$. The iterates decrease to $\beta(2) = 0.7968$.
2. For $c \le 1$, $1 - e^{-c\beta} < c\beta \le \beta$ for $\beta > 0$, so 0 is the only root. For $c = 1/2$ the only root in $[0, 1]$ is $\beta = 0$.
3. $\beta(3) = 0.9405$, so about $(1 - 0.9405) \cdot 10^6 \approx 59\,500$ vertices lie outside the giant. About $10^6 e^{-3} \approx 49\,800$ of them are isolated, by the Poisson limit of the degrees.
:::

::: answer chk:gnp-beyond
1. $A_z$ depends only on the pairs $\{z, x\}$ with $x \in U \cup W$. For different $z$ these sets of pairs are disjoint, and the edge indicators are independent.
2. The proof gives $z = 2^3 + 2^1 = 10$. The least witness is also 10: the numbers 3 to 9 all have a digit 1 at the place 1 or 4, or a digit 0 at the place 2.
3. The limit is 0. For each constant $c'$, $(\ln n + c)/n$ is below $(\ln n + \ln \ln n + c')/n$ for large $n$. By @prop:gnp-monotone-coupling and @prop:gnp-hamilton the upper limit is at most $e^{-e^{-c'}}$, and this tends to 0 as $c' \to -\infty$.
:::

## Exercises

::: solution exr:gnp-isolated-mean
The mean is $n (1 - p)^{n - 1}$. Its logarithm is $\ln n + (n - 1) \ln(1 - p) = \ln n - (n - 1)p + O(np^2) = O((\ln n)^2 / n)$, which tends to 0. So the mean tends to 1. It is $0.940$ for $n = 100$ and $0.983$ for $n = 1000$.
:::

::: solution exr:gnp-pendant-triangle
$H$ has 4 vertices and 4 edges, so $d(H) = 1$. The triangle has ratio 1, and every other subgraph has a lower ratio, so $m(H) = 1$. $H$ is balanced, but not strictly balanced, since the triangle has the same density. The threshold is $n^{-1/m(H)} = 1/n$.
:::

::: solution exr:gnp-beta-two
The iteration from 1 gives $0.8647, 0.8226, 0.8070, 0.8009, \dots$, and it settles at $\beta(2) = 0.797$. So about $0.797 \cdot 10^5 \approx 79\,700$ vertices lie in the giant component.
:::

::: solution exr:gnp-edges-chebyshev
The variance is $pN(1 - p) \le pN$. By Chebyshev's inequality, $\mathbb{P}(\lvert X - pN \rvert \ge 3\sqrt{pN}) \le pN / (9 pN) = 1/9$. For $G(100, 0.05)$, $pN = 247.5$ and $3\sqrt{pN} = 47.2$, so with probability at least $8/9$ the graph has between 201 and 294 edges.
:::

::: solution exr:gnp-union-coupling
If $p = 1$, then $p' = 1$ and both graphs are complete. Otherwise $r = 1 - (1 - p')/(1 - p)$ lies in $[0, 1]$. A pair is not an edge of the union exactly when it is not an edge of either graph, which has probability $(1 - p)(1 - r) = 1 - p'$. Different pairs are independent, so the union has the law of $G(n, p')$. It contains $G(n, p)$, so an increasing $Q$ that holds for $G(n, p)$ holds for the union, and $\mathbb{P}_p(Q) \le \mathbb{P}_{p'}(Q)$.
:::

::: solution exr:gnp-bt-decreasing
If $G \in Q^c$ and $G \subseteq G'$, then $G' \notin Q$, since otherwise $G \in Q$ as $Q$ is decreasing. So $Q^c$ is increasing, and it is nontrivial since $Q$ is. Let $p^*$ be a threshold of $Q^c$ by @thm:gnp-bollobas-thomason. Since $\mathbb{P}_p(Q) = 1 - \mathbb{P}_p(Q^c)$, $\mathbb{P}_p(Q) \to 1$ when $p / p^* \to 0$, and $\mathbb{P}_p(Q) \to 0$ when $p / p^* \to \infty$.
:::

::: solution exr:gnp-edges-poisson
The number of edges $X$ is binomial with $N$ trials, so $\mathbb{E}[X^{\underline{r}}] = N^{\underline{r}} p^r$. Here $Np = a(1 - 1/n) \to a$, and $N^{\underline{r}} / N^r \to 1$, so $\mathbb{E}[X^{\underline{r}}] \to a^r$ for each $r$. @prop:gnp-factorial-moments gives the Poisson limit with mean $a$.
:::

::: solution exr:gnp-degree-one
A vertex has degree 1 with probability $(n - 1) p (1 - p)^{n - 2}$. Here $(n - 1)p = (1 + o(1)) \ln n$ and $(1 - p)^{n - 2} = e^{-np + o(1)} = (1 + o(1)) \, e^{-c} / (n \ln n)$. So the mean is $(1 + o(1)) \, n \ln n \, e^{-c} / (n \ln n) \to e^{-c}$. The mean number of isolated vertices is $n (1 - p)^{n - 1} = (1 + o(1)) \, e^{-c} / \ln n \to 0$.
:::

::: solution exr:gnp-gilbert-small
The recursion with $n = 4$ has the terms $k = 1, 2, 3$:
$$ C_4 = 1 - q^3 - 3 C_2 q^4 - 3 C_3 q^3 = 1 - q^3 - 3p q^4 - 3(3p^2 - 2p^3) q^3 . $$
At $p = 1/2$ this is $1 - 1/8 - 3/32 - 3/16 = 19/32$. Of the 64 graphs on 4 labeled vertices, 16 are trees. All 15 graphs with 4 edges are connected, since 3 vertices hold at most 3 edges and two pairs of vertices hold at most 2. With the 6 graphs with 5 edges and $K_4$, there are $16 + 15 + 6 + 1 = 38$ connected graphs, and $38/64 = 19/32$.
:::

::: solution exr:gnp-cycles-mean
There are $n^{\underline{k}} / (2k)$ possible cycles of length $k$, each present with probability $p^k$. So the mean number of $k$-cycles is at most $c^k / (2k)$, and the mean number of all cycles is at most $\sum_{k \ge 1} c^k / (2k) = \frac{1}{2} \ln \frac{1}{1 - c}$. For $c = 1/2$ the bound is $0.347$. It does not grow with $n$, since the probability $c^k / n^k$ of a cycle cancels the $n^k$ choices of its vertices, and the series in $k$ converges for $c < 1$.
:::

::: solution exr:gnp-components-count
The paragraph after the proof of @thm:gnp-connectivity says that whp no component has between 2 and $n/2$ vertices. On this event each component is an isolated vertex or has more than $n/2$ vertices, and at most one component is large. Whp there are fewer than $n$ isolated vertices, so the large component exists and $K = X + 1$, with $X$ the number of isolated vertices. By @thm:gnp-isolated-poisson, $K - 1$ tends in law to the Poisson law with mean $e^{-c}$.
:::

::: solution exr:gnp-star-threshold
The property $X \ge 1$ is increasing. A vertex has degree at least 3 with probability at most $\binom{n - 1}{3} p^3 \le (np)^3/6$, so $\mathbb{E} X \le (n^{4/3} p)^3 / 6 \to 0$ when $n^{4/3} p \to 0$, and Markov's inequality gives $\mathbb{P}(X \ge 1) \to 0$.

Now let $n^{4/3} p \to \infty$. By monotonicity we may lower $p$ so that also $np \to 0$. Then a vertex has degree at least 3 with probability $(1 + o(1))(np)^3/6$, so $\mu = \mathbb{E} X \sim n (np)^3 / 6 \to \infty$. Write $X = \sum_v I_v$. For $u \ne v$, the indicators $I_u$ and $I_v$ are independent given the pair $\{u, v\}$. Let $a_1$ and $a_0$ be the probabilities that a binomial count with $n - 2$ trials is at least 2 and at least 3. Then
$$ \operatorname{Cov}(I_u, I_v) = p(1 - p)(a_1 - a_0)^2 \le p \, a_1^2 \le p (np)^4 . $$
So $\operatorname{Var} X \le \mu + n^2 p (np)^4$, and $\operatorname{Var} X / \mu^2 \le 1/\mu + 36 / (n^2 p) \to 0$, since $n^2 p \ge n^{4/3} p$. Chebyshev's inequality gives $\mathbb{P}(X = 0) \to 0$. The threshold $n^{-4/3}$ is $n^{-1/m}$ with $m(K_{1,3}) = 3/4$, as @thm:gnp-subgraph-threshold predicts.
:::

::: solution exr:gnp-unicyclic
A connected graph on $k$ vertices with $k$ edges is a spanning tree plus one more pair, so there are at most $k^{k - 2} \binom{k}{2} \le k^k / 2$ of them. A set of $k$ vertices is such a component only if one of these graphs is present and the $k(n - k)$ pairs that leave are absent. With $\binom{n}{k} \le n^k / k!$ and $k! \ge (k/e)^k$, the mean number of such components is at most
$$ \frac{n^k e^k}{k^k} \cdot \frac{k^k}{2} \cdot \frac{c^k}{n^k} \, e^{-ck} e^{ck^2/n} = \frac{1}{2} \big( c e^{1 - c} \big)^k e^{ck^2/n} . $$
For $k \le \ln^2 n$ the last factor is at most 2 for large $n$. So the mean number of vertices in these components is at most $\sum_{k \ge 3} k (c e^{1 - c})^k$, which is finite since $c e^{1 - c} < 1$ for $c \ne 1$.
:::

::: solution exr:gnp-rado-universal
1. Let $F$ have the vertices $x_1, \dots, x_k$. Map $x_1$ to any vertex. When $x_1, \dots, x_j$ are mapped, let $U$ be the images of the neighbors of $x_{j + 1}$ among them, and $W$ the images of the others. A witness $z$ for $(U, W)$ is new and has the right adjacencies, so map $x_{j + 1}$ to $z$. The image induces a copy of $F$.
2. Let $S$ be finite, and let $U$, $W$ be disjoint finite sets outside $S$. A witness in $R$ for $(U, W \cup S)$ lies outside $S$ and is a witness in $R - S$.
3. A witness in $R$ for $(W, U)$ is adjacent in the complement to all of $U$ and to none of $W$. So the complement is a Rado graph, and by @prop:gnp-rado it is isomorphic to $R$.
:::

::: solution exr:gnp-sprinkling
By @exr:gnp-union-coupling the union has the law of $G(n, c/n)$. Fix the graph $G_1 = G(n, p_1)$ with the assumed property, and let $L \ge 2 n^{2/3}$ be the number of vertices in its large components; if $L < 2n^{2/3}$ there is at most one of them. There are at most $L / n^{2/3}$ large components, so at most $2^{L / n^{2/3}}$ ways to split them into two nonempty groups $A$ and $B$. Each group has at least $n^{2/3}$ vertices, so $\lvert A \rvert \lvert B \rvert \ge n^{2/3} (L - n^{2/3}) \ge n^{2/3} L / 2$. These pairs are not edges of $G_1$, and $G(n, p_2)$ is independent of $G_1$. So no pair between $A$ and $B$ is an edge of $G(n, p_2)$ with probability at most $\exp(-p_2 n^{2/3} L / 2) = \exp(-L n^{-1/3} / (2 \ln n))$. By the union bound over the splits, the large components stay apart with probability at most
$$ \exp\Big( \frac{L}{n^{2/3}} \Big( \ln 2 - \frac{n^{1/3}}{2 \ln n} \Big) \Big) \le \exp\Big( 2 \ln 2 - \frac{n^{1/3}}{\ln n} \Big) \to 0 . $$
If no split stays apart, the edges of $G(n, p_2)$ join all large components into one.
:::

::: hint exr:gnp-evolution
Erdős and Rényi show that for $m \sim cn$ with $c > 1/2$ the largest component of $G(n, m)$ has about $G(c) \, n$ vertices, with $1 - G(c) = \frac{1}{2c} \sum_{k \ge 1} \frac{k^{k - 1}}{k!} (2c e^{-2c})^k$. In $G(n, p)$ this is $p \approx 2c/n$, and @prop:gnp-models moves the statement. The sum is the fraction of the vertices in tree components, from @eq:gnp-tree-components with $2c$ in place of $c$. With $t = 2c(1 - \beta)$ one checks $t e^{-t} = 2c \, e^{-2c}$, which gives $G(c) = \beta(2c)$. Their method counts the trees and the components with one cycle, as in @sec:gnp-sparse, and shows that the rest of the vertices form one component. The exploration finds the giant directly, and it gives the uniqueness by two runs.
:::

::: hint exr:gnp-bt-paper
The paper works with a finite set $X$ of $M$ elements and a nontrivial increasing family $\mathcal{A}$ of subsets of $X$. The random subset $X_p$ takes each element with probability $p$, independently, and $\mathbb{P}(X_p \in \mathcal{A})$ has a threshold. The proof is the union of independent copies, as in @lem:gnp-union. For graphs, $X$ is the set of the $N$ pairs of $[n]$, $X_p$ is the edge set of $G(n, p)$, and $\mathcal{A}$ is the set of the edge sets of the graphs in $Q$. Closure under isomorphism is not needed.
:::

::: solution exr:gnp-connected-compute
With the generator `rand.NewPCG(2026, 2)` and `Scan(1000, ps, 1000, Connected, rng)` for the three values of $p$ in turn, the program gives the following fractions.

| $c$ | estimate | $e^{-e^{-c}}$ |
| --- | --- | --- |
| $-1$ | 0.057 | 0.066 |
| $0$ | 0.372 | 0.368 |
| $1$ | 0.688 | 0.692 |

The standard errors of the estimates are about $0.008$, $0.015$ and $0.015$, so the differences are within the noise of 1000 samples. The test `TestConnectedScan` checks these values.
:::

::: solution exr:gnp-lean-apply
`G(V, p)` is the measure `binomialRandom V p` on `SimpleGraph V`, defined from the random set of pairs `setBer(Sym2.diagSetᶜ, p)`. The lemma `binomialRandom_apply` writes the probability of a set `S` with the product of one Bernoulli law for each pair `e : Sym2 V`. The law `Ber(¬ e.IsDiag, False, p)` gives the value `¬ e.IsDiag` with probability `p` and `False` otherwise. So a diagonal pair is never an edge, and every other pair is an edge with probability `p`, independently, as in @def:gnp-model.

```lean
import Mathlib.Probability.Combinatorics.BinomialRandomGraph.Defs

open MeasureTheory ProbabilityTheory unitInterval SimpleGraph

variable {V : Type*} [Finite V] (p : I)

/-- The probability of a set of graphs, by `binomialRandom_apply`. -/
example [Countable V] (S : Set (SimpleGraph V)) :
    G(V, p) S = Measure.infinitePi (fun e : Sym2 V ↦ Ber(¬ e.IsDiag, False, p))
      ((fun G e ↦ e ∈ G.edgeSet) '' S) :=
  binomialRandom_apply p S
```

The check of this code with Lean 4.36.0 and Mathlib is still open.
:::
