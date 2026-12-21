---
title: Solutions
---

## Check yourself

::: answer chk:smm-opening
1. @eq:smm-second-moment gives $\mathbb{P}(X = 0) \le 20/100 = 0.2$. With $\varepsilon = 1/2$, @eq:smm-concentration gives $\mathbb{P}(\lvert X - 10 \rvert \ge 5) \le 20/25 = 0.8$, so $\mathbb{P}(5 < X < 15) \ge 0.2$.
2. The events are independent, so the empty relation is allowed. Then $\mu = mq$ and $\Delta = 0$, and the bound is $\operatorname{Var} X \le mq$, so $\mathbb{P}(X = 0) \le 1/(mq)$. The true variance is $mq(1 - q)$.
3. The two copies share the three edges of the common triangle. If $A_S$ occurs, these edges are present, so $\mathbb{P}(A_T \mid A_S) = p^3$, which is more than $\mathbb{P}(A_T) = p^6$ for $0 < p < 1$.
:::

::: answer chk:smm-paley
1. Here $\operatorname{Var} X = 18 - 9 = 9$. @eq:smm-second-moment gives $9/9 = 1$, which says nothing. @eq:smm-pz-zero gives $9/18 = 1/2$.
2. The last step squares $(1 - \theta) \, \mathbb{E} X \le \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(B)}$. This needs $(1 - \theta) \, \mathbb{E} X \ge 0$, which holds since $X \ge 0$. For the constant $X = -1$ the inequality fails: $\mathbb{P}(X > -\theta) = 0$.
3. $\mathbb{P}(A_1 \cap A_2) = 1/(n(n - 1))$, while $\mathbb{P}(A_1) \mathbb{P}(A_2) = 1/n^2$. If $\sigma$ fixes 1, then $\sigma(2)$ is uniform among $n - 1$ values, not $n$.
:::

::: answer chk:smm-hardy-ramanujan
1. $360 = 2^3 \cdot 3^2 \cdot 5$, so $\omega(360) = 3$ and $\Omega(360) = 6$. $1024 = 2^{10}$, so $\omega(1024) = 1$ and $\Omega(1024) = 10$.
2. The covariances add up to at most $2K^2/N$, and this is small only when $K$ is much smaller than $\sqrt{N}$. With $K = N^{1/10}$ the count $X$ still differs from $\omega(n)$ by at most 9.
3. The probability that $p$ divides $n$ is $\lfloor N/p \rfloor / N$, not $1/p$. Because of the rounding, $\lfloor N/(pq) \rfloor / N$ is not exactly the product of the two probabilities. The proof bounds the error by $2/N$.
:::

::: answer chk:smm-subset-sums
1. The sums of $\{2, 3, 4\}$ are 0, 2, 3, 4, 5, 6, 7 and 9, all different, so yes. For $\{2, 3, 5\}$ we have $2 + 3 = 5$, so no.
2. Each subset has the probability $2^{-k}$. Since the sums are different, each value is the sum of at most one subset.
3. For $k = 10$ the bound is $2045 / (3 \sqrt{30}) \approx 124.5$, while the counting bound is $1023/10 = 102.3$. The true value is 309 for the sets of Conway and Guy, and no better set is known.
:::

::: answer chk:smm-k4
1. We need $\binom{1000}{4} p^6 = 1$. With $\binom{1000}{4} \approx 4.142 \cdot 10^{10}$ this gives $p \approx 0.0170$, which is $1.700 \, n^{-2/3}$, since $n^{2/3} = 100$.
2. Two 4-sets with at most one common vertex have no common pair. So their events depend on disjoint sets of edges, they are independent, and the covariance is 0.
3. Both terms are of the order $n^{-3/2}$: the first is $72 n^{-3/2}$ and the second is about $96 n^{-3/2}$. So the pairs that share a triangle give the larger term.
:::

::: answer chk:smm-clique
1. $f(10) = f(9) \cdot 91 / (10 \cdot 2^9) = 27.68 \cdot 91 / 5120 \approx 0.492$.
2. Two $k$-sets with at most one common vertex have no common pair, so the events that they are cliques are independent.
3. The complement of $G(n, 1/2)$ has the law of $G(n, 1/2)$, since each pair is a non-edge with probability $1/2$, independently. An independent set of $G$ is a clique of its complement. So $\alpha(G(n, 1/2))$ has the law of $\omega(G(n, 1/2))$.
:::

::: answer chk:smm-limits
1. The exponents are $5 - 7 \cdot 0.7 = 0.1$ and $4 - 6 \cdot 0.7 = -0.2$.
2. There is no such band. $H'$ has 4 vertices and 4 edges, so $\mathbb{E} X_{H'}$ is of the order $(np)^4$, and the triangle has the mean of the order $(np)^3$. Both have the threshold $1/n$, since the triangle has the same density as $H'$.
3. By @eq:smm-pz-zero, $\mathbb{E}[X^2] / (\mathbb{E} X)^2 \ge 1/\mathbb{P}(X > 0)$, which tends to infinity. Subtract 1.
:::

## Exercises

::: solution exr:smm-triangle-variance
1. Any two of the 4 triples of $\{1, 2, 3, 4\}$ share two vertices, so their triangles share one edge. With $p = 1/2$: $\mu = 4p^3 = 0.5$, and the 12 ordered pairs give $\Delta = 12 p^5 = 0.375$. The exact variance is
$$ \operatorname{Var} T = 4 p^3 (1 - p^3) + 12 (p^5 - p^6) = 0.4375 + 0.1875 = 0.625 . $$
2. $K_5$ has 10 triangles. Two triangles share an edge exactly when they share two vertices. Each edge lies in 3 triangles, which gives $3 \cdot 2 = 6$ ordered pairs, and there are 10 edges, so 60 ordered pairs. Then $\mu = 1.25$, $\Delta = 60/32 = 1.875$ and $\operatorname{Var} T = 10 \cdot (1/8)(7/8) + 60 (1/32 - 1/64) = 2.03125$.
3. The bounds are $0.875 \ge 0.625$ and $3.125 \ge 2.03125$. The ratio $\operatorname{Var} T / \mu^2$ is $2.5$ and $1.3$, so @thm:smm-second-moment says nothing for these small $n$.
:::

::: solution exr:smm-fixed-points-small
The identity has 3 fixed points, the three transpositions have 1 each, and the two cycles of length 3 have none. So $\mathbb{E} F = (3 + 1 + 1 + 1)/6 = 1$, $\mathbb{E}[F^2] = (9 + 1 + 1 + 1)/6 = 2$ and $\mathbb{P}(F \ge 1) = 4/6 = 2/3$. Since $D_3 = 2$, also $1 - D_3/3! = 2/3$. The bound $1/2$ of @prop:smm-fixed-points holds.
:::

::: solution exr:smm-clique-f100
$f(8) \approx 693.2$, $f(9) \approx 27.68$ and $f(10) \approx 0.492$, so $k_0 = 9$. The ratio is $(100 - 9)/(10 \cdot 2^9) = 91/5120 \approx 0.0178$, and $27.68 \cdot 0.0178 \approx 0.492$. The first moment gives $\mathbb{P}(\omega \ge 10) \le 0.492$, which says that $\omega \le 9$ with probability at least about one half. It gives $\mathbb{P}(\omega \ge 11) \le f(11) \approx 0.0039$.
:::

::: solution exr:smm-binomial-zero
$\mathbb{E} X = 5$, $\operatorname{Var} X = 100 \cdot 0.05 \cdot 0.95 = 4.75$ and $\mathbb{E}[X^2] = 29.75$. @eq:smm-second-moment gives $4.75/25 = 0.19$ and @eq:smm-pz-zero gives $4.75/29.75 \approx 0.160$. The true value is $0.95^{100} \approx 0.0059$. Both bounds are far from it. They use only two moments, while the true value is exponentially small in the mean.
:::

::: solution exr:smm-zero-bound
1. Since $X \ge 0$, $X = X \mathbf{1}[X > 0]$. Cauchy and Schwarz give $\mathbb{E} X \le \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(X > 0)}$. Square both sides, which are at least 0, and divide by $\mathbb{E}[X^2]$.
2. If $\mathbb{P}(X = a) = q$ and $\mathbb{P}(X = 0) = 1 - q$, then $\mathbb{E} X = aq$ and $\mathbb{E}[X^2] = a^2 q$, so $(\mathbb{E} X)^2 / \mathbb{E}[X^2] = q = \mathbb{P}(X > 0)$.
3. $\mathbb{P}(X = 0) \le 1 - (\mathbb{E} X)^2 / \mathbb{E}[X^2] = \operatorname{Var} X / \mathbb{E}[X^2]$, and $\mathbb{E}[X^2] = \operatorname{Var} X + (\mathbb{E} X)^2$. This is at most $\operatorname{Var} X / (\mathbb{E} X)^2$, and it is less than 1.
:::

::: solution exr:smm-pz-fourth
1. $\mathbb{E}[\varepsilon_i \varepsilon_j] = 0$ for $i \ne j$, so $\mathbb{E}[S^2] = \sum_i a_i^2 = s^2$. In $\mathbb{E}[S^4]$ only the products with each index an even number of times remain: $\mathbb{E}[S^4] = \sum_i a_i^4 + 3 \sum_{i \ne j} a_i^2 a_j^2 = 3 s^4 - 2 \sum_i a_i^4 \le 3 s^4$.
2. Apply @thm:smm-paley-zygmund to $X = S^2$ with $\theta = 1/4$: $\mathbb{P}(S^2 > s^2/4) \ge (3/4)^2 s^4 / \mathbb{E}[S^4] \ge (9/16)/3 = 3/16$. The event $S^2 > s^2/4$ is the event $\lvert S \rvert > s/2$.
:::

::: solution exr:smm-two-cycles
1. A pair $\{i, j\}$ is a cycle of $\sigma$ when $\sigma(i) = j$ and $\sigma(j) = i$, with probability $(n - 2)!/n!$. There are $\binom{n}{2}$ pairs, so $\mathbb{E} C = \binom{n}{2} / (n(n - 1)) = 1/2$. The number $C(C - 1)$ counts the ordered pairs of distinct 2-cycles, which are disjoint. There are $\binom{n}{2} \binom{n - 2}{2}$ ordered pairs of disjoint pairs, each with probability $(n - 4)!/n!$, so $\mathbb{E}[C(C - 1)] = 1/4$.
2. $\mathbb{E}[C^2] = 1/4 + 1/2 = 3/4$, so $\mathbb{P}(C \ge 1) \ge (1/4)/(3/4) = 1/3$. @thm:smm-second-moment gives $\operatorname{Var} C / (\mathbb{E} C)^2 = (1/2)/(1/4) = 2$, which says nothing. The true limit is $1 - e^{-1/2} \approx 0.393$.
:::

::: solution exr:smm-triangle-threshold
The mean is $\mu = \binom{n}{3} p^3 \le (np)^3/6$, which tends to 0 when $np \to 0$. Then $\mathbb{P}(T > 0) \le \mu \to 0$.

Let $np \to \infty$. Then $\mu \ge (n - 2)^3 p^3 / 6 \to \infty$. Two triangles are dependent when they share an edge, so two vertices, and then their union has 5 edges. There are $\binom{n}{3} \cdot 3 \cdot (n - 3)$ such ordered pairs. So
$$ \frac{\Delta}{\mu^2} = \frac{3 (n - 3)}{\binom{n}{3} p} = \frac{18 (n - 3)}{n (n - 1)(n - 2) \, p} \le \frac{18}{n^2 p} , $$
since $n (n - 3) \le (n - 1)(n - 2)$. Here $n^2 p = n \cdot np \to \infty$. By @prop:smm-variance-indicators, $\mathbb{P}(T = 0) \le 1/\mu + \Delta/\mu^2 \to 0$.
:::

::: solution exr:smm-lambda-best
1. The proof gives $1 - 1/\lambda^2 \le (\lambda n \sqrt{k} + 1)/2^k$ for each $\lambda > 1$. Solve for $n$.
2. Let $g(\lambda) = \lambda^{-1} - \lambda^{-3}$. Then $g'(\lambda) = -\lambda^{-2} + 3 \lambda^{-4}$, which is 0 at $\lambda^2 = 3$, positive before and negative after. The maximum is $g(\sqrt{3}) = 2/(3\sqrt{3}) \approx 0.385$. For large $k$ the term $-1$ is small against $2^k$, so $\lambda = \sqrt{3}$ gives the best bound.
:::

::: solution exr:smm-subset-sums-search
The search of @alg:smm-subset-sums, or the program `MinLargest`, gives the largest elements 1, 2, 4, 7, 13, 24 and 44. Sets with these largest elements are $\{1\}$, $\{1, 2\}$, $\{2, 3, 4\}$, $\{3, 5, 6, 7\}$, $\{6, 9, 11, 12, 13\}$, $\{11, 17, 20, 22, 23, 24\}$ and $\{20, 31, 37, 40, 42, 43, 44\}$. For $k = 5$ there are exactly two sets with the largest element 13: $\{3, 6, 11, 12, 13\}$ and $\{6, 9, 11, 12, 13\}$.
:::

::: solution exr:smm-lean-chebyshev
The set where $X = 0$ is part of the set where $\mathbb{E} X \le \lvert X - \mathbb{E} X \rvert$, since there $\lvert 0 - \mathbb{E} X \rvert = \mathbb{E} X$. Chebyshev's inequality with $c = \mathbb{E} X$ bounds the measure of the larger set.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsFiniteMeasure μ]
    {X : Ω → ℝ} (hX : MemLp X 2 μ) (hpos : 0 < μ[X]) :
    μ {ω | X ω = 0} ≤ ENNReal.ofReal (variance X μ / (μ[X]) ^ 2) := by
  calc μ {ω | X ω = 0} ≤ μ {ω | μ[X] ≤ |X ω - μ[X]|} := by
        apply measure_mono
        intro ω hω
        simp only [Set.mem_setOf_eq] at hω ⊢
        rw [hω, zero_sub, abs_neg, abs_of_pos hpos]
    _ ≤ ENNReal.ofReal (variance X μ / (μ[X]) ^ 2) := meas_ge_le_variance_div_sq hX hpos
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:smm-prime-set
Follow the proof of @thm:smm-hardy-ramanujan with $K = N^{1/10}$ and $X = \sum_{p \in P, \, p \le K} X_p$. As there, $\omega_P(n) - 9 \le X \le \omega_P(n)$. The mean is $\mathbb{E} X = S(K) + O(1)$, and $S(N) - S(K) \le \sum_{K < p \le N} 1/p = \ln 10 + o(1)$ by @eq:smm-mertens, so $\mathbb{E} X = S(N) + O(1)$. The covariances are bounded as before, so $\operatorname{Var} X \le S(K) + 2 N^{-4/5} = S(N) + O(1)$. If $\lvert \omega_P(n) - S(N) \rvert > g \sqrt{S(N)}$, then $\lvert X - \mathbb{E} X \rvert > \frac12 g \sqrt{S(N)}$ for large $N$, and Chebyshev's inequality bounds the probability by $4 (S(N) + O(1)) / (g^2 S(N)) \to 0$. For the primes $p \equiv 1 \pmod 4$, a theorem of the same kind as Mertens's gives $S(x) = \frac12 \ln \ln x + O(1)$.
:::

::: solution exr:smm-subset-vectors
Let $Y = \sum_i \varepsilon_i v_i$ with independent fair $\varepsilon_i \in \{0, 1\}$. Each coordinate $Y_c$ has the variance $\sigma_c^2 = \frac14 \sum_i v_{i,c}^2 \le k n^2 / 4$. By Chebyshev's inequality and the union bound, the probability that $\lvert Y_c - \mathbb{E} Y_c \rvert > \lambda \sigma_c$ for some $c$ is at most $d/\lambda^2$. This holds also when $\sigma_c = 0$, since then $Y_c$ is constant. Take $\lambda = \sqrt{2d}$, so this is at most $1/2$. The closed box $\{ y : \lvert y_c - \mathbb{E} Y_c \rvert \le \lambda \sigma_c \text{ for all } c \}$ has probability at least $1/2$. It contains at most $\prod_c (2 \lambda \sigma_c + 1) \le (\sqrt{2dk} \, n + 1)^d$ integer points, and $Y$ takes each value with probability $2^{-k}$ or 0. So $1/2 \le 2^{-k} (\sqrt{2dk} \, n + 1)^d$.
:::

::: solution exr:smm-c4-threshold
Each 4-set carries 3 cycles of length 4, so $\mu = 3 \binom{n}{4} p^4 \le (np)^4/8$. This tends to 0 when $np \to 0$.

Let $np \to \infty$. Then $\mu \to \infty$. Two distinct 4-cycles $C$ and $C'$ are dependent when they share an edge. Let $F$ be their common subgraph, with $v_F$ vertices and $e_F \ge 1$ edges. The union has $8 - v_F$ vertices and $8 - e_F$ edges. The types of $F$ are one edge ($v_F = 2$, $e_F = 1$) and one edge with a third common vertex ($3$, $1$). The others are a path with two edges ($3$, $2$), and two opposite edges when $C$ and $C'$ have the same 4 vertices ($4$, $2$). The number of pairs of each type is $O(n^{8 - v_F})$, so its part of $\Delta / \mu^2$ is $O(n^{8 - v_F} p^{8 - e_F} / (n^8 p^8)) = O(1 / (n^{v_F} p^{e_F}))$. In each case $e_F \le v_F$, so $n^{v_F} p^{e_F} \ge (np)^{e_F} \to \infty$, using $n \ge 1$. So $\Delta = o(\mu^2)$, and $Y > 0$ whp.
:::

::: solution exr:smm-clique-p
Let $b = 1/p$. The ratio is $f_p(k + 1)/f_p(k) = (n - k) p^k / (k + 1)$, at most $n^{-1/2}$ for $k \ge \frac32 \log_b n$. As in @prop:smm-clique-k0, $k_0 = 2 \log_b n - O(\log \log n)$. In the lemma, $h(i) = \binom{k}{i} \binom{n - k}{k - i} \binom{n}{k}^{-1} b^{\binom{i}{2}}$. For $i \le k/2$ we have $b^{(i - 1)/2} \le n^{1/2}$ when $k \le 2 \log_b n + 1$, and the sum is $O(k^4/n)$. For $i > k/2$, with $j = k - i$, the base is at most $k n \, b^{-(2k - j - 1)/2} \le \sqrt{b} \, k \, n^{-1/8}$, and the sum is at most $1/f_p(k)$ for large $n$. So $\mathbb{P}(\omega < k) \le 2/f_p(k) + O(k^4/n)$. The two cases of the proof of @thm:smm-clique-two-point then go through without change, and $k_0 / (2 \log_b n) \to 1$.
:::

::: solution exr:smm-longest-run
1. Let $m = \lceil (1 + \varepsilon) \log_2 n \rceil$. A run of $m$ heads starts at one of at most $n$ places, each with probability $2^{-m} \le n^{-1 - \varepsilon}$. The mean number of such places is at most $n^{-\varepsilon} \to 0$.
2. For $1 \le i \le n - k$, let $I_i$ be the indicator that toss $i$ is a tail and tosses $i + 1, \dots, i + k$ are heads, and let $Y = \sum_i I_i$. Then $\mathbb{P}(I_i = 1) = 2^{-k - 1}$, and $\mu = (n - k) 2^{-k - 1} \ge (n - k) n^{\varepsilon - 1}/2 \to \infty$. If $\lvert i - j \rvert > k$, then $I_i$ and $I_j$ depend on disjoint tosses. If $1 \le j - i \le k$, then toss $j$ must be a head for $I_i$ and a tail for $I_j$, so $\mathbb{P}(I_i I_j = 1) = 0$. So $\Delta = 0$, $\operatorname{Var} Y \le \mu$ and $\mathbb{P}(Y = 0) \le 1/\mu \to 0$. If $Y > 0$, then $R_n \ge k$.
:::

::: solution exr:smm-normal-order
Let $S = \sum_{p \le N} 1/p = \ln \ln N + O(1)$ and $L = \ln \ln N$. Count by primes: $\sum_{n \le N} \omega(n) = \sum_{p \le N} \lfloor N/p \rfloor \ge N S - N$, since there are at most $N$ primes up to $N$ and each floor loses less than 1. And
$$ \sum_{n \le N} \omega(n)^2 = \sum_{p \le N} \Bigl\lfloor \frac{N}{p} \Bigr\rfloor + \sum_{p \ne q, \, pq \le N} \Bigl\lfloor \frac{N}{pq} \Bigr\rfloor \le N S + N S^2 . $$
So
$$ \sum_{n \le N} (\omega(n) - L)^2 \le N S + N S^2 - 2L (NS - N) + N L^2 = N (S - L)^2 + N S + 2 N L = O(N L) . $$
:::

::: solution exr:smm-clique-k0
For $k$ near $2 \log_2 n$, $\binom{n}{k} = (1 + o(1)) \, n^k / k!$, since $k^2/n \to 0$. With Stirling's formula $k! = (1 + o(1)) (k/e)^k \sqrt{2 \pi k}$,
$$ \log_2 f(k) = k \Bigl( \log_2 n - \log_2 k + \log_2 e - \frac{k - 1}{2} \Bigr) - \frac12 \log_2 (2 \pi k) + o(1) . $$
Put $k = d(n) + x$. Then $\log_2 k = 1 + \log_2 \log_2 n + o(1)$ and $(k - 1)/2 = \log_2 n - \log_2 \log_2 n + \log_2 (e/2) + x/2$. The bracket becomes $-x/2 + o(1)$, so $\log_2 f(k) = -k x/2 + o(k)$. This tends to $-\infty$ for $x = \varepsilon$ and to $+\infty$ for $x = -\varepsilon$. Since $f$ falls with $k$ in this range, $k_0 = \lfloor d(n) + o(1) \rfloor$. The values of $d(n)$ are $9.71$, $11.30$, $15.18$ and $33.11$ for $n = 100$, 200, 1000 and $10^6$, and $k_0$ is 9, 11, 15 and 33.
:::
