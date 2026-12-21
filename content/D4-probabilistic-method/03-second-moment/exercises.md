---
title: Exercises
---

::: exercise exr:smm-triangle-variance {level=1}
Let $T$ be the number of triangles in $G(n, p)$.

1. For $n = 4$, show that any two of the 4 triangles of $K_4$ share one edge. Compute $\mu$, $\Delta$ and $\operatorname{Var} T$ for $p = 1/2$, with the relation "share an edge".
2. Do the same for $n = 5$ and $p = 1/2$.
3. Compare $\operatorname{Var} T$ with the bound $\mu + \Delta$ of @prop:smm-variance-indicators in both cases. Is the bound of @thm:smm-second-moment useful here?
:::

::: exercise exr:smm-fixed-points-small {level=1}
List the 6 permutations of $\{1, 2, 3\}$ with their numbers of fixed points. Compute $\mathbb{E} F$, $\mathbb{E}[F^2]$ and $\mathbb{P}(F \ge 1)$, and check them against @prop:smm-fixed-points and the value $1 - D_3/3!$.
:::

::: exercise exr:smm-clique-f100 {level=1}
Let $n = 100$. Compute $f(k) = \binom{100}{k} 2^{-\binom{k}{2}}$ for $k = 8$, 9 and 10, and find $k_0$. Check the ratio of @eq:smm-clique-ratio between $f(9)$ and $f(10)$. What does the first moment say about $\mathbb{P}(\omega(G(100, 1/2)) \ge 10)$?
:::

::: exercise exr:smm-binomial-zero {level=1}
Let $X$ have the binomial law $B(100, 0.05)$. Compute the bounds of @eq:smm-second-moment and @eq:smm-pz-zero on $\mathbb{P}(X = 0)$, and compare them with the true value $0.95^{100}$.
:::

::: exercise exr:smm-zero-bound {level=2}
Let $X \ge 0$ with $0 < \mathbb{E}[X^2] < \infty$.

1. Write $X = X \mathbf{1}[X > 0]$, and use the inequality of Cauchy and Schwarz to prove $\mathbb{P}(X > 0) \ge (\mathbb{E} X)^2 / \mathbb{E}[X^2]$ directly.
2. Show that this bound is an equality when $X$ takes only the values 0 and $a > 0$.
3. Deduce that $\mathbb{P}(X = 0) \le \operatorname{Var} X / (\operatorname{Var} X + (\mathbb{E} X)^2)$, and compare it with @eq:smm-second-moment.
:::

::: exercise exr:smm-pz-fourth {level=2}
Let $a_1, \dots, a_m$ be real numbers, not all 0, and let $\varepsilon_1, \dots, \varepsilon_m$ be independent signs, each $+1$ or $-1$ with probability $1/2$. Let $S = \sum_i \varepsilon_i a_i$ and $s^2 = \sum_i a_i^2$.

1. Show that $\mathbb{E}[S^2] = s^2$ and $\mathbb{E}[S^4] \le 3 s^4$.
2. Apply @thm:smm-paley-zygmund to $S^2$ and show that $\mathbb{P}(\lvert S \rvert > s/2) \ge 3/16$.
:::

::: exercise exr:smm-two-cycles {level=2}
Let $C$ be the number of cycles of length 2 of a uniform random permutation of $[n]$, with $n \ge 4$.

1. Show that $\mathbb{E} C = 1/2$ and $\mathbb{E}[C (C - 1)] = 1/4$.
2. Use @thm:smm-paley-zygmund to show $\mathbb{P}(C \ge 1) \ge 1/3$. What does @thm:smm-second-moment give?
:::

::: exercise exr:smm-triangle-threshold {level=2}
Let $T$ be the number of triangles in $G(n, p)$. Prove that $T = 0$ whp when $np \to 0$, and that $T > 0$ whp when $np \to \infty$. Bound $\Delta / \mu^2$ as in the proof of @thm:smm-k4-threshold.
:::

::: exercise exr:smm-lambda-best {level=2}
In the proof of @thm:smm-subset-sums, keep $\lambda > 1$ free.

1. Show that $n \ge \bigl( 2^k (1 - 1/\lambda^2) - 1 \bigr) / (\lambda \sqrt{k})$.
2. Show that the function $(1 - 1/\lambda^2)/\lambda$ has its maximum at $\lambda = \sqrt{3}$, so the choice of the proof is the best one for large $k$.
:::

::: exercise exr:smm-subset-sums-search {level=2 compute=true}
Write a search that finds, for $k = 1, \dots, 7$, the least $n$ such that some $k$-subset of $[n]$ has distinct subset sums, as in @alg:smm-subset-sums. Print a set for each $k$, and check that the largest elements are 1, 2, 4, 7, 13, 24 and 44. How many sets with 5 elements and the largest element 13 are there?
:::

::: exercise exr:smm-lean-chebyshev {level=2 lean=true}
Use Chebyshev's inequality of Mathlib, `ProbabilityTheory.meas_ge_le_variance_div_sq`, to prove the first claim of @thm:smm-second-moment.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsFiniteMeasure μ]
    {X : Ω → ℝ} (hX : MemLp X 2 μ) (hpos : 0 < μ[X]) :
    μ {ω | X ω = 0} ≤ ENNReal.ofReal (variance X μ / (μ[X]) ^ 2) := by
  sorry
```
:::

::: exercise exr:smm-prime-set {level=3}
Let $P$ be a set of primes such that $S(x) = \sum_{p \in P, \, p \le x} 1/p$ tends to infinity, for example the primes $p \equiv 1 \pmod 4$. Let $\omega_P(n)$ be the number of primes of $P$ that divide $n$. Prove that, for each $g(N) \to \infty$, all but $o(N)$ of the $n \le N$ satisfy $\lvert \omega_P(n) - S(N) \rvert \le g(N) \sqrt{S(N)}$. Use the fact that $S(N) - S(N^{1/10})$ is bounded, which follows from @eq:smm-mertens.
:::

::: exercise exr:smm-subset-vectors {level=3}
Let $v_1, \dots, v_k$ be vectors in $\{0, 1, \dots, n\}^d$ whose $2^k$ subset sums are all different. Adapt the proof of @thm:smm-subset-sums: apply Chebyshev's inequality to each coordinate of a random subset sum, use a closed box, and use the union bound. Prove that $2^{k - 1} \le (\sqrt{2d k} \, n + 1)^d$.
:::

::: exercise exr:smm-c4-threshold {level=3}
Let $Y$ be the number of cycles of length 4 in $G(n, p)$. Prove that $n^{-1}$ is the threshold for $Y > 0$. List the ways in which two distinct 4-cycles can share edges, and bound the part of $\Delta$ that comes from each.
:::

::: exercise exr:smm-clique-p {level=3}
Let $0 < p < 1$ be fixed, and let $f_p(k) = \binom{n}{k} p^{\binom{k}{2}}$ be the mean number of cliques of size $k$ in $G(n, p)$. Let $k_0$ be the largest $k$ with $f_p(k) \ge 1$. Adapt @prop:smm-clique-k0, @lem:smm-clique-variance and @thm:smm-clique-two-point to prove that $\omega(G(n, p))$ takes one of two values whp, and that $\omega(G(n, p)) / (2 \log_{1/p} n) \to 1$ in probability.
:::

::: exercise exr:smm-longest-run {level=3}
Toss a fair coin $n$ times, and let $R_n$ be the length of the longest run of heads. Let $\varepsilon > 0$.

1. Use the first moment to show that $R_n \le (1 + \varepsilon) \log_2 n$ whp.
2. Let $k = \lfloor (1 - \varepsilon) \log_2 n \rfloor$. Count the places $i$ where a tail at $i$ is followed by $k$ heads. Use the second moment to show that $R_n \ge k$ whp.
:::

::: exercise exr:smm-normal-order {level=4 source=turan1934}
Prove Turán's bound
$$ \sum_{n \le N} \bigl( \omega(n) - \ln \ln N \bigr)^2 = O(N \ln \ln N) $$
for all $N \ge 3$, with the sum over all primes $p \le N$ and no cut at $N^{1/10}$. Expand the square. Bound $\sum_{n \le N} \omega(n)^2$ from above by a double sum over the primes, and $\sum_{n \le N} \omega(n)$ from below, and use @eq:smm-mertens in the weak form.
:::

::: exercise exr:smm-clique-k0 {level=4 source=bollobaserdos1976}
Let $d(n) = 2 \log_2 n - 2 \log_2 \log_2 n + 2 \log_2 (e/2) + 1$. Prove that $f(d(n) + \varepsilon) \to 0$ and $f(d(n) - \varepsilon) \to \infty$ for each fixed $\varepsilon > 0$, where $f$ is extended to real arguments by the Gamma function. Deduce that $k_0 = \lfloor d(n) + o(1) \rfloor$, and check it for $n = 100$, 200, 1000 and $10^6$.
:::
