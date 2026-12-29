---
title: Exercises
---

::: exercise exr:skch-moments-small {level=1}
Find $f$, $F_0$, $F_1$, $F_2$ and $F_\infty$ for the stream $\mathtt{cabccacdcb}$ over the items $\mathtt{a}, \dots, \mathtt{d}$. Is there a majority item?
:::

::: exercise exr:skch-exact-count {level=1}
Show that a deterministic algorithm that reports the exact length of every stream of at most $N$ items needs at least $\lceil \log_2(N+1) \rceil$ bits, and that this many bits suffice.
:::

::: exercise exr:skch-boyer-moore {level=1}
Show that @alg:skch-misra-gries with $k = 1$ is the majority vote of @sec:skch-misra-gries. Prove directly that if an item has more than $N/2$ arrivals, it is the candidate at the end.
:::

::: exercise exr:skch-morris-small {level=1}
Find the laws of $X_2$ and $X_3$ for the Morris counter, and check $\mathbb{E}\,2^{X_2} = 3$ and $\mathbb{E}\,2^{X_3} = 4$.
:::

::: exercise exr:skch-cm-never-less {level=1}
Show that in the cash register model the Count-Min estimate satisfies $\hat f_i \ge f_i$ for every choice of the hash functions. Show also that $\hat f_i = f_i$ when no other item with a positive count shares a cell with $i$ in some row.
:::

::: exercise exr:skch-three-wise {level=2}
Let $s_1, s_2, s_3$ be independent uniform signs and $s_4 = s_1 s_2 s_3$. Show that the four signs are 3-wise independent. For $f = (1, 1, 1, 1)$, find the law of $Z = \sum_i s_i f_i$ and $\mathrm{Var}(Z^2)$. Compare with the bound $2F_2^2$ of @lem:skch-ams-moments.
:::

::: exercise exr:skch-inner-product {level=2}
Two streams over $[n]$ have the count vectors $f$ and $g$. Use the same 4-wise independent signs for both, and let $Z_f = \sum_i s_i f_i$ and $Z_g = \sum_i s_i g_i$. Show that $\mathbb{E}[Z_f Z_g] = \sum_i f_i g_i$ and
$$
\mathrm{Var}(Z_f Z_g) = F_2(f)F_2(g) + (f \cdot g)^2 - 2\sum_i f_i^2 g_i^2
    \le 2F_2(f)F_2(g) .
$$
:::

::: exercise exr:skch-turnstile-cm {level=2}
Let the counts have both signs, and recall $\lVert f \rVert_1 = \sum_j |f_j|$. Give counts and hash functions for which the Count-Min estimate of @def:skch-count-min is $f_i - \lVert f \rVert_1 + 1$. Then show: if each row has width $w = \lceil 4/\varepsilon \rceil$, the median over $d$ rows, with $d$ odd and $d \ge 8\ln(1/\delta)$, is within $\varepsilon\lVert f \rVert_1$ of $f_i$ with probability at least $1 - \delta$.
:::

::: exercise exr:skch-beta-moments {level=2}
Let $V_{(k)}$ be the $k$-th smallest of $m$ independent uniform values on $(0, 1)$. Use @prop:skch-kmv-mean and @prop:cl-beta-moments to find $\mathbb{E}V_{(k)}$ and $\mathrm{Var}V_{(k)}$. For $m = 5$ and $k = 2$, compute both and $\mathbb{P}(V_{(2)} \le 1/2)$.
:::

::: exercise exr:skch-zipf-compute {level=2 compute=true}
Use `Zipf` of the chapter code to draw a stream of $N = 10^6$ items from the law $\mathbb{P}(i) \propto 1/i$ on $[10^4]$, with the generator `rand.NewPCG(2026, 6)`. For each run $r = 1, \dots, 100$, take a generator `rand.NewPCG(r, 6)` and use it in this order.

1. AMS over $\mathbb{F}_{2^{16}}$: the median of $5$ means of $64$ copies. Report the relative errors of $F_2$.
2. Count-Min with $d = 3$, $w = 272$ and $p = 2^{31} - 1$. Report the share of items with an error above $0.01N$ and the largest error.
3. Nine copies of the sketch of @def:skch-kmv with $k = 66$, each with a key drawn from the generator. Report the relative error of the median.

Compare the results with the bounds of the chapter.
:::

::: exercise exr:skch-equality-reduction {level=2}
Let $L = \lfloor n/2 \rfloor$, and let a deterministic streaming algorithm on $[n]$ compute $F_0$ exactly with $s$ bits. For $x \in \{0, 1\}^L$ let $S_x$ be the stream of the items $2j - 1 + x_j$, for $j = 1, \dots, L$. Build a deterministic protocol (@def:fing-protocol) for equality on strings of $L$ bits with cost $s + 1$. Deduce from @prop:fing-equality-lower that $s \ge L$.
:::

::: exercise exr:skch-copies {level=2}
For $\varepsilon = 0.1$, count the sketches that @thm:skch-ams uses for $\delta = 0.01$ and for $\delta = 10^{-6}$. Compare with the number of copies that one mean needs if Chebyshev's inequality, with no median, must give the failure probability $\delta$.
:::

::: exercise exr:skch-base {level=3}
Let $0 < a \le 1$. A counter with base $1 + a$ adds $1$ to $X$ with probability $(1 + a)^{-X}$ and reports $((1 + a)^X - 1)/a$. Show that the report has the mean $n$ and the variance $a\,n(n-1)/2$. How many bits does $X$ need with high probability?
:::

::: exercise exr:skch-least-hash {level=3}
Keep only the least hash value $V_{(1)}$ of the $m = F_0$ distinct items, with a fully random hash. Show that $\mathbb{E}[1/V_{(1)}]$ is infinite. Show that $\mathbb{P}(V_{(1)} \le 1/(2m)) \ge 1 - e^{-1/2}$ and that $\mathbb{P}(V_{(1)} \ge \lambda/m) \le e^{-\lambda}$ for $\lambda > 0$. What does one copy of the least value tell you about $m$?
:::

::: exercise exr:skch-cvm {level=4}
This exercise proves the estimator of @sec:skch-known. Let $N \ge 1$, $0 < \varepsilon, \delta < 1$, and $T = \lceil (12/\varepsilon^2)\log_2(8N/\delta) \rceil$. Run the algorithm with the buffer size $T$ on a stream of $N$ items, with $F_0$ distinct ones. It reports failure if the buffer is still full after a halving.

1. Show that one halving leaves the buffer full with probability $2^{-T}$. Deduce that failure has probability at most $N2^{-T} \le \delta/8$.
2. From now on drop the failure rule. Give each arrival its own sequence of fair coins. Let $Y_{k,j}$ be the set of the items among $a_1, \dots, a_j$ whose last arrival has $k$ heads as its first $k$ coins. Show that each such item is in $Y_{k,j}$ independently with probability $2^{-k}$. Show that the coins can drive the run so that $X = Y_{k,j}$ whenever $p = 2^{-k}$ after item $j$.
3. If $F_0 < T$, the buffer never fills, and the report is exact. Let $F_0 \ge T$, and let $\kappa$ be the largest $k$ with $F_0/2^k \ge T/4$. If $p$ falls below $2^{-\kappa}$ at item $j$, then $|Y_{\kappa,j}| = T$, while $\mathbb{E}|Y_{\kappa,j}| < T/2$. Use @thm:bins-chernoff and the union bound to show that this has probability at most $\delta/4$.
4. For $q \le \kappa$, use @cor:bins-chernoff-forms to bound the probability that $|2^q|Y_{q,N}| - F_0| > \varepsilon F_0$. Sum over $q$, a geometric sum, and get at most $\delta/2$.
5. Conclude that the report is within $\varepsilon F_0$ with probability at least $1 - \delta$. Compute $T$ for $\varepsilon = 0.1$, $\delta = 0.01$ and $N = 10^6$.
:::

::: exercise exr:skch-lean {level=2 lean=true}
Prove in Lean the step of @prop:skch-morris for a law $p$ on $\{0, \dots, K\}$: the mean of $2^{X'}$ is the mean of $2^X$ plus $1$.

```lean
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

open Finset

theorem morris_step (K : ℕ) (p : ℕ → ℝ)
    (hp : ∑ k ∈ range (K + 1), p k = 1) :
    ∑ k ∈ range (K + 1),
        p k * ((1 - (1 / 2 : ℝ) ^ k) * 2 ^ k + (1 / 2 : ℝ) ^ k * 2 ^ (k + 1))
      = ∑ k ∈ range (K + 1), p k * 2 ^ k + 1 := by
  sorry
```
:::

## Talk about it

- A friend says that a sketch of $1600$ counters cannot know $F_2$ of a stream of a billion items. What does @thm:skch-ams promise, and what does it not promise?
- Count-Min, Count Sketch and Misra-Gries all answer point queries. For a stream of web requests, which would you choose, and why?
