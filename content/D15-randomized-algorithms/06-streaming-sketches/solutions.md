---
title: Solutions
---

## Check yourself

::: answer chk:skch-opening

1. $f_{\mathtt{a}} = 3$ and $f_{\mathtt{b}} = 1$, so $F_2 = 10$.
2. The stream with each letter $4$ times, with $F_2 = 80$. By the inequality of the means, no other counts with the sum $20$ have a smaller sum of squares.
3. No. A majority needs more than $10$ places, and $\mathtt{a}$ fills $9$.
:::

::: answer chk:skch-model

1. $f = (5, 0, 1)$, so $F_0 = 2$ and $F_2 = 26$. One update is negative, so this is the turnstile model, although the counts stay at least $0$.
2. Two orders of $S$ may lead to different states. A fixed order makes the state depend only on $S$.
3. $r = \lfloor 8/4 \rfloor = 2$ and $V = 1 + 8 + 28 = 37$. Since $2^8/37 \approx 6.92$, the code has at least $7$ words.
:::

::: answer chk:skch-ams

1. $Z = -9 + 4 + 3 + 2 - 2 = -2$.
2. Only the terms $s_i s_j s_k s_l$ with four distinct indices need 4-wise independence. The terms with an index three times and another once, or with one index twice and two others once, vanish under pairwise independence. The terms $s_i^4$ and $s_i^2 s_k^2$ are $1$.
3. $\ell = \lceil 16/0.04 \rceil = 400$. Since $8\ln 20 = 23.97$, the least odd $g$ is $25$.
:::

::: answer chk:skch-count-min

1. In row $1$ it shares the cell $0$ with $\mathtt{a}$, and in row $2$ the cell $1$ with $\mathtt{b}$.
2. $w = \lceil 271.83 \rceil = 272$ and $d = \lceil 6.91 \rceil = 7$.
3. A colliding item adds $s(i)s(j)f_j$, which can be negative. So a row can be below $f_i$, and so can the median.
:::

::: answer chk:skch-misra-gries

1. $\{(\mathtt{a}, 1)\}$, $\{(\mathtt{a}, 2)\}$, $\{(\mathtt{a}, 1)\}$, the empty set, and $\{(\mathtt{a}, 1)\}$.
2. $N/(k+1) \le N/100$ needs $k = 99$ counters.
3. The arriving item is not stored either, so it is the unit number $k + 1$.
:::

::: answer chk:skch-distinct

1. It reports $7/0.01 = 700$.
2. It never holds $k$ values, so it keeps all $F_0$ of them and reports their number.
3. @prop:skch-kmv-mean, for the beta law, the mean and the variance. Chebyshev's inequality and the median trick need nothing more.
:::

::: answer chk:skch-morris

1. $X_1 = 1$, and $X_2$ is $1$ or $2$ with probability $1/2$ each. So $\mathbb{E}\,2^{X_2} = (2 + 4)/2 = 3$.
2. $\ell \ge 2/\varepsilon^2 = 200$ counters.
3. $X$ starts at $0$ and grows by at most $1$ for each item.
:::

::: answer chk:skch-known

1. A randomized estimate of $F_6$ within $0.1F_6$ needs $\Omega(n^{1/6})$ bits, since $1 - 5/6 = 1/6$. For $F_0$, $O(\varepsilon^{-2} + \log n)$ bits suffice.
2. Proposition 3.7 of Alon, Matias and Szegedy: a deterministic estimate of $F_2$ within $0.1F_2$ needs $\Omega(n)$ bits. @thm:skch-ams uses $O(\log n + \log N)$ bits for fixed $\varepsilon$ and $\delta$.
3. It decides with its own coins when an item arrives. A later copy is removed and decided again, so the copies need no common random value.
:::

## Exercises

::: solution exr:skch-moments-small
The stream has $f = (2, 2, 5, 1)$. So $F_0 = 4$, $F_1 = 10$, $F_2 = 4 + 4 + 25 + 1 = 34$ and $F_\infty = 5$. A majority needs more than $5$ of the $10$ places, and $\mathtt{c}$ has exactly $5$, so there is no majority item.
:::

::: solution exr:skch-exact-count
For $0 \le j \le N$, the stream of $j$ copies of the item $1$ needs the output $j$. So these $N + 1$ streams lead to different states, and $2^s \ge N + 1$. Since $s$ is an integer, $s \ge \lceil \log_2(N+1) \rceil$. A binary counter with this many bits holds every length $0, \dots, N$.
:::

::: solution exr:skch-boyer-moore
For $k = 1$, the set $T$ is empty or holds one pair $(x, \hat f_x)$. Step 3 raises the counter when $x$ arrives, step 4 starts a pair when $T$ is empty, and step 5 lowers the counter and empties $T$ at $0$. These are the cases of the majority vote, with "count $0$" in place of "$T$ empty".

Direct proof. A decrement step removes the arriving item and one earlier copy of the candidate, which are two different items. At the end, the units not removed are copies of the candidate. If $x$ is not the candidate at the end, or $T$ is empty, then each copy of $x$ lies in a removed pair. Each pair holds at most one copy of $x$, and there are at most $N/2$ pairs, so $f_x \le N/2$.
:::

::: solution exr:skch-morris-small
After one item, $X_1 = 1$. Then $X_2$ is $1$ or $2$ with probability $1/2$ each, and $\mathbb{E}\,2^{X_2} = 3$. From $1$ the counter rises with probability $1/2$, and from $2$ with probability $1/4$. So
$$
\mathbb{P}(X_3 = 1) = \tfrac14, \quad
    \mathbb{P}(X_3 = 2) = \tfrac14 + \tfrac12 \cdot \tfrac34
    = \tfrac58, \quad
    \mathbb{P}(X_3 = 3) = \tfrac18 ,
$$
and $\mathbb{E}\,2^{X_3} = \frac{2}{4} + \frac{4 \cdot 5}{8} + \frac{8}{8} = 4$.
:::

::: solution exr:skch-cm-never-less
At the end, $C[r, h_r(i)] = f_i + \sum f_j$, summed over the items $j \ne i$ with $h_r(j) = h_r(i)$. Every $f_j$ is at least $0$, so each row is at least $f_i$, and so is the minimum. If in some row no item $j \ne i$ with $f_j > 0$ shares the cell of $i$, that row equals $f_i$, so the minimum equals $f_i$.
:::

::: solution exr:skch-three-wise
Given $s_1$ and $s_2$, the sign $s_4 = s_1 s_2 s_3$ is uniform, since $s_3$ is uniform and independent of them. So $s_1, s_2, s_4$ are independent, and the other triples are alike.

Let $t$ be the number of signs $-1$ among $s_1, s_2, s_3$. Then $s_4 = (-1)^t$, and $Z$ is $4$, $0$, $0$, $-4$ for $t = 0, 1, 2, 3$. So $Z$ takes the values $4$, $0$, $-4$ with the probabilities $1/8$, $3/4$, $1/8$. Then $\mathbb{E}Z^2 = 4 = F_2$, $\mathbb{E}Z^4 = 64$ and $\mathrm{Var}(Z^2) = 48 > 2F_2^2 = 32$. The cause is $\mathbb{E}[s_1 s_2 s_3 s_4] = 1$: the $24$ ordered terms with four distinct indices add $24$ to the value $\mathbb{E}Z^4 = 40$ under 4-wise independence.
:::

::: solution exr:skch-inner-product
By pairwise independence, $\mathbb{E}[Z_f Z_g] = \sum_i f_i g_i$. Next, $\mathbb{E}[(Z_f Z_g)^2] = \sum f_i g_j f_k g_l\, \mathbb{E}[s_i s_j s_k s_l]$, and as in the proof of @lem:skch-ams-moments, a term survives exactly when each index occurs an even number of times. Let $R = \sum_i f_i^2 g_i^2$. The terms with $i = j = k = l$ give $R$. The pairings $i = j \ne k = l$ and $i = l \ne j = k$ give $(f \cdot g)^2 - R$ each, and $i = k \ne j = l$ gives $F_2(f)F_2(g) - R$. So
$$
\mathbb{E}[(Z_f Z_g)^2] = F_2(f)F_2(g) + 2(f \cdot g)^2 - 2R ,
$$
and subtracting $(f \cdot g)^2$ gives the variance. The Cauchy-Schwarz inequality, $(f \cdot g)^2 \le F_2(f)F_2(g)$, gives the bound. The tests check the formula over all $4096$ seeds of the field with $8$ elements.
:::

::: solution exr:skch-turnstile-cm
Take $f_1 = 1$ and $f_2 = -K$ with $K \ge 1$, and let the two items share a cell in every row. Then every row holds $1 - K$, which is $f_1 - \lVert f \rVert_1 + 1$.

For the median, let $X_r = C[r, h_r(i)] - f_i$, the sum of the $f_j$ with $j \ne i$ and $h_r(j) = h_r(i)$. Each collision has probability at most $1/w$, so $\mathbb{E}|X_r| \le \lVert f \rVert_1/w \le \varepsilon\lVert f \rVert_1/4$. If $f = 0$, all is exact. Otherwise Markov's inequality gives $\mathbb{P}(|X_r| > \varepsilon\lVert f \rVert_1) \le 1/4$. The rows are independent, so @prop:bins-median-trick, with $\theta = f_i$ and accuracy $\varepsilon\lVert f \rVert_1$, gives the failure probability at most $e^{-d/8} \le \delta$.
:::

::: solution exr:skch-beta-moments
By @prop:skch-kmv-mean, $V_{(k)} \sim \operatorname{Beta}(k, m - k + 1)$, so $\alpha + \beta = m + 1$. By @prop:cl-beta-moments,
$$
\mathbb{E}V_{(k)} = \frac{k}{m+1}, \qquad
    \mathrm{Var}V_{(k)} = \frac{k(m + 1 - k)}{(m+1)^2(m+2)} .
$$
For $m = 5$ and $k = 2$ these are $1/3$ and $2 \cdot 4/(36 \cdot 7) = 2/63$. Also $V_{(2)} \le 1/2$ exactly when at least two of the five values are at most $1/2$, so $\mathbb{P}(V_{(2)} \le 1/2) = 1 - 6/32 = 13/16$.
:::

::: solution exr:skch-zipf-compute
The test `TestZipfCompute` of the chapter code makes these runs, in about a minute on our test machine. The stream has $F_0 = 10\,000$ and $F_2 = 1.72594 \cdot 10^{10}$, with $f_1 = 102\,716$ and $f_{10} = 10\,175$.

1. AMS: over the $100$ runs, the relative error of $F_2$ has the mean $0.0603$, the median $0.0549$ and the largest value $0.1966$. A mean of $64$ copies has $\varepsilon = 0.5$ in @thm:skch-ams, so the bound of Chebyshev's inequality is far from tight here.
2. Count-Min: with $w = 272 = \lceil e/0.01 \rceil$ and $d = 3$, @thm:skch-count-min bounds the probability of an error above $0.01N$ by $e^{-3} = 0.0498$ for each item. The observed share, averaged over the runs, is $0.00009$, and the largest error is $0.0351N$. No estimate is below its count.
3. KMV: $k = 66 = \lceil 4/0.25^2 \rceil + 2$. The relative error of the median has the mean $0.0340$, the median $0.0248$ and the largest value $0.1225$, below $0.25$ in every run.
:::

::: solution exr:skch-equality-reduction
Alice holds $x$ and Bob holds $y$ in $\{0, 1\}^L$. Alice runs the algorithm on $S_x$, whose items lie in $[2L] \subseteq [n]$, and sends its state in $s$ bits. Bob continues the run with $S_y$ and gets $F_0$ of the stream $S_x S_y$. He sends $1$ if $F_0 = L$ and $0$ otherwise. In the tree, the first $s$ levels belong to Alice and the last level to Bob.

The items $2j - 1 + x_j$ and $2j - 1 + y_j$ are equal exactly when $x_j = y_j$, and items for different $j$ differ. So $F_0 = L + \mathrm{dist}(x, y)$, which is $L$ exactly when $x = y$. The protocol has cost $s + 1$, so by @prop:fing-equality-lower, $s + 1 \ge L + 1$. This is half the bound of part 1 of @prop:skch-deterministic-lower.
:::

::: solution exr:skch-copies
For $\delta = 0.01$: $8\ln 100 = 36.84$, so $g = 37$, and with $\ell = 1600$ the theorem uses $g\ell = 59\,200$ sketches. For $\delta = 10^{-6}$: $8\ln 10^6 = 110.52$, so $g = 111$ and $g\ell = 177\,600$.

By Chebyshev's inequality, one mean of $\ell$ copies fails with probability at most $2/(\ell\varepsilon^2)$. So it needs $\ell \ge 2/(\varepsilon^2\delta)$, that is $20\,000$ copies for $\delta = 0.01$ and $2 \cdot 10^8$ for $\delta = 10^{-6}$. One mean is cheaper for $\delta = 0.01$. The median wins for small $\delta$, since its cost grows like $\ln(1/\delta)$ and not like $1/\delta$.
:::

::: solution exr:skch-base
Let $b = 1 + a$. As in the proof of @prop:skch-morris, the next state $X'$ after $X = x$ has
$$
\mathbb{E}\,b^{X'} = b^x + a, \qquad
    \mathbb{E}\,b^{2X'} = b^{2x} + (b^2 - 1)b^x .
$$
So $\mathbb{E}\,b^{X_n} = 1 + an$, and the report has the mean $n$. Then
$$
\mathbb{E}\,b^{2X_n} = 1 + (b^2 - 1)\sum_{j=0}^{n-1}(1 + aj)
    = 1 + (2a + a^2)\Bigl(n + \frac{a\,n(n-1)}{2}\Bigr) .
$$
Subtracting $(1 + an)^2$ leaves $a^2 n + (2 + a)a^2 n(n-1)/2 - a^2 n^2 = a^3 n(n-1)/2$. Dividing by $a^2$ gives the variance $a\,n(n-1)/2$.

By Markov's inequality, $\mathbb{P}(b^{X_n} \ge b^\lambda(1 + an)) \le b^{-\lambda}$ for $\lambda > 0$. So with probability at least $1 - b^{-\lambda}$, $X_n < \log_b(1 + an) + \lambda$, which fits in $\lceil \log_2(\log_b(1 + an) + \lambda + 1) \rceil$ bits. Since $\ln(1 + a) \ge a/2$ for $0 < a \le 1$, this is $\log_2\log_2 n + \log_2(1/a) + O(1)$ bits for fixed $\lambda$. The variance $\varepsilon^2 n^2/8$ needs $a = \varepsilon^2/4$, which costs $O(\log(1/\varepsilon))$ more bits than base $2$.
:::

::: solution exr:skch-least-hash
By @prop:skch-kmv-mean with $k = 1$, $V_{(1)}$ has the density $m(1 - x)^{m-1}$, which is at least $m2^{1-m}$ on $(0, 1/2]$. So $\mathbb{E}[1/V_{(1)}] \ge \int_0^{1/2} m2^{1-m} x^{-1}\,dx = \infty$.

All $m$ values exceed $t$ with probability $(1 - t)^m \le e^{-tm}$. So $\mathbb{P}(V_{(1)} \le 1/(2m)) = 1 - (1 - 1/(2m))^m \ge 1 - e^{-1/2} = 0.3935$. Also $\mathbb{P}(V_{(1)} \ge \lambda/m) \le e^{-\lambda}$ for $\lambda \le m$, and it is $0$ for $\lambda > m$. So one least value gives the order of magnitude of $m$ with constant probability, but no estimate within $1 \pm \varepsilon$. Flajolet and Martin averaged many copies; @thm:skch-kmv uses the $k$-th value instead.
:::

::: solution exr:skch-cvm
Step 1. A halving keeps all $T$ items with probability $2^{-T}$. There is at most one halving per item, so failure has probability at most $N2^{-T}$, which is at most $\delta/8$ since $T \ge \log_2(8N/\delta)$.

Step 2. If the rate is $2^{-k}$ when an item arrives, let it enter $X$ exactly when its first $k$ coins are heads. At a halving from $2^{-k}$ to $2^{-k-1}$, let an item of $X$ stay exactly when its coin number $k + 1$ is heads. Each step has the right probability. By induction on $j$, if $p = 2^{-k}$ after item $j$, then $X = Y_{k,j}$. Last arrivals of different items use different coins, so the items are in $Y_{k,j}$ independently, each with probability $2^{-k}$.

Step 3. Since $F_0 \ge T$, we have $\kappa \ge 2$ and $F_0/2^\kappa < T/2$. If $p$ first falls below $2^{-\kappa}$ at item $j$, then $p = 2^{-\kappa}$ and $|X| = T$ immediately before that halving, so $|Y_{\kappa,j}| = T$. Now $|Y_{\kappa,j}|$ is a sum of independent indicators with mean below $T/2$. By @thm:bins-chernoff with $\mu_H = T/2$ and $\delta = 1$,
$$
\mathbb{P}\bigl(|Y_{\kappa,j}| \ge T\bigr)
    \le \Bigl(\frac{e}{4}\Bigr)^{T/2} \le e^{-0.193\,T} .
$$
Since $T \ge 17.31\ln(8N/\delta)$, this is at most $(8N/\delta)^{-3.3} \le \delta/(8N)$. The union bound over $j$ gives at most $\delta/8 \le \delta/4$.

Step 4. Otherwise, at the end $p = 2^{-q}$ for some $q \le \kappa$, and the report is $2^q|Y_{q,N}|$. The sum $|Y_{q,N}|$ has independent terms and the mean $\mu_q = F_0/2^q \ge T/4$. By parts 1 and 3 of @cor:bins-chernoff-forms, it is off by more than $\varepsilon\mu_q$ with probability at most $2e^{-\varepsilon^2\mu_q/3}$. Let $x = e^{-\varepsilon^2\mu_\kappa/3} \le e^{-\varepsilon^2 T/12}$. Since $\mu_{\kappa - i} = 2^i\mu_\kappa$ and $2^i \ge i + 1$,
$$
\sum_{q=0}^{\kappa} 2e^{-\varepsilon^2\mu_q/3} \le \sum_{i \ge 0} 2x^{i+1}
    = \frac{2x}{1 - x} \le 4x .
$$
Since $\varepsilon^2 T/12 \ge \log_2(8N/\delta) \ge \ln(8N/\delta)$, we have $x \le \delta/(8N) \le 1/2$, so the sum is at most $\delta/2$.

Step 5. A run that does not fail agrees with the run of steps 2 to 4. So the report is off by more than $\varepsilon F_0$ with probability at most $\delta/8 + \delta/4 + \delta/2 < \delta$. For $\varepsilon = 0.1$, $\delta = 0.01$ and $N = 10^6$, $T = \lceil 1200\log_2(8 \cdot 10^8) \rceil = \lceil 35\,490.5 \rceil = 35\,491$.
:::

::: solution exr:skch-lean
First show $(1/2)^k 2^k = 1$, by `mul_pow` read backward and `norm_num`. After `pow_succ`, the bracket is a linear combination of that fact, and `linear_combination` checks that it equals $2^k + 1$. Then `mul_add`, `Finset.sum_add_distrib`, `mul_one` and `hp` give the right side.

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
  have key : ∀ k : ℕ, (1 / 2 : ℝ) ^ k * 2 ^ k = 1 := by
    intro k
    rw [← mul_pow]
    norm_num
  have inner : ∀ k : ℕ,
      (1 - (1 / 2 : ℝ) ^ k) * 2 ^ k + (1 / 2 : ℝ) ^ k * 2 ^ (k + 1)
        = 2 ^ k + 1 := by
    intro k
    rw [pow_succ]
    linear_combination key k
  simp only [inner, mul_add, mul_one, sum_add_distrib, hp]
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
