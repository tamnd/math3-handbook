---
title: Solutions
---

## Check yourself

::: answer chk:skch-opening

1. The counts are $f_{\mathtt{a}} = 3$ and $f_{\mathtt{b}} = 1$, so $F_2 = 9 + 1 = 10$.
2. The stream in which each of the five letters occurs $4$ times. Then $F_2 = 5 \cdot 16 = 80$, and by the inequality of the means no other count vector with sum $20$ has a smaller sum of squares.
3. No. A majority needs more than $10$ of the $20$ places, and $\mathtt{a}$ fills $9$.
:::

::: answer chk:skch-model

1. The counts are $f = (5, 0, 1)$, so $F_0 = 2$ and $F_2 = 26$. One update is negative, so this is the turnstile model, although the counts stay at least $0$.
2. The algorithm reads a sequence, not a set, and two orders of $S$ may lead to different states. A fixed order makes $\sigma_S$ one stream for each set, so that the state depends only on $S$. Any fixed order would do.
3. We get $d = \lfloor 8/4 \rfloor + 1 = 3$ and $r = 2$. The ball has $V = 1 + 8 + 28 = 37$ words, and $2^8/37 \approx 6.92$, so the code has at least $7$ words.
:::

::: answer chk:skch-ams

1. $Z = -9 + 4 + 3 + 2 - 2 = -2$.
2. Only the terms $s_i s_j s_k s_l$ with four distinct indices need 4-wise independence. The terms with an index three times and another once, or with one index twice and two others once, vanish under pairwise independence. The terms $s_i^4$ and $s_i^2 s_k^2$ are $1$ and need nothing.
3. $c = \lceil 16/0.04 \rceil = 400$. Since $8\ln 20 = 23.97$, the least odd $g$ is $25$.
:::

::: answer chk:skch-count-min

1. In row $1$ the letter $\mathtt{c}$ shares the cell $0$ with $\mathtt{a}$. In row $2$ it shares the cell $1$ with $\mathtt{b}$.
2. $w = \lceil e/0.01 \rceil = \lceil 271.83 \rceil = 272$ and $d = \lceil \ln 1000 \rceil = \lceil 6.91 \rceil = 7$.
3. Each row adds the signed counts $s(i)s(j)f_j$ of the colliding items. These terms can be negative, so a row can be below $f_i$, and so can the median.
:::

::: answer chk:skch-misra-gries

1. The states are $\{(\mathtt{a}, 1)\}$, $\{(\mathtt{a}, 2)\}$, $\{(\mathtt{a}, 1)\}$, the empty set, and $\{(\mathtt{a}, 1)\}$.
2. We need $N/(k+1) \le N/100$, so $k = 99$ counters.
3. The arriving item is not stored either. So the step removes one unit from each of the $k$ counters and the one unit of the new item.
:::

::: answer chk:skch-distinct

1. It reports $7/0.01 = 700$.
2. If $F_0 < k$, the sketch never has $k$ distinct values, so it keeps all $F_0$ of them. It then reports their number, which is $F_0$.
3. @prop:skch-kmv-mean needs the $m$ values to be independent and uniform, both for the beta law and for the mean and the variance. Chebyshev's inequality and the median trick need nothing more.
:::

::: answer chk:skch-morris

1. The first item gives $X_1 = 1$. Then $X_2 = 2$ with probability $1/2$ and $X_2 = 1$ with probability $1/2$. So $\mathbb{E}\,2^{X_2} = (2 + 4)/2 = 3$.
2. $m \ge 2/\varepsilon^2 = 200$ counters.
3. $X$ grows by at most $1$ for each item and starts at $0$.
:::

::: answer chk:skch-known

1. Any randomized estimate of $F_6$ within $0.1F_6$ needs $\Omega(n^{1/6})$ bits, since $1 - 5/6 = 1/6$. For $F_0$ the sketches of @sec:skch-distinct need $O(\varepsilon^{-2}\log(1/\delta))$ values, and the algorithm of Kane, Nelson and Woodruff needs $O(\varepsilon^{-2} + \log n)$ bits.
2. Proposition 3.7 of Alon, Matias and Szegedy: a deterministic estimate of $F_2$ within $0.1F_2$ needs $\Omega(n)$ bits, while @thm:skch-ams uses $O(\log n + \log N)$ bits for fixed $\varepsilon$ and $\delta$.
3. It decides with its own coins whether to keep an item when the item arrives. A later copy of the item is first removed and then decided again, so copies do not need the same random value.
:::

## Exercises

::: solution exr:skch-moments-small
The stream $\mathtt{c\,a\,b\,c\,c\,a\,c\,d\,c\,b}$ has $f = (2, 2, 5, 1)$. So $F_0 = 4$, $F_1 = 10$, $F_2 = 4 + 4 + 25 + 1 = 34$ and $F_\infty = 5$. A majority needs more than $5$ of the $10$ places, and $\mathtt{c}$ has exactly $5$, so there is no majority item.
:::

::: solution exr:skch-exact-count
For $0 \le L \le N$, let $\sigma_L$ be the stream of $L$ copies of the item $1$. Two streams $\sigma_L$ and $\sigma_{L'}$ with $L \ne L'$ need different outputs, so they lead to different states. Hence $|Q| \ge N + 1$ and $s \ge \log_2(N+1)$. Since $s$ is an integer, $s \ge \lceil \log_2(N+1) \rceil$. A binary counter with this many bits holds every length $0, \dots, N$, so the bound is exact.
:::

::: solution exr:skch-boyer-moore
For $k = 1$, the set $T$ is empty or holds one pair $(x, c)$. Step 3 of @alg:skch-misra-gries adds $1$ when $x$ arrives. Step 4 starts a new pair when $T$ is empty. Step 5 lowers $c$ when another item arrives, and empties $T$ when $c$ reaches $0$. These are the three cases of the majority vote, with "count $0$" in place of "$T$ empty".

Direct proof. Each decrement step removes two units of the stream: one earlier copy of the candidate and the arriving item, which differ. So the removed units form pairs of two different items, and each pair has at most one copy of a given item $x$. At the end, the units not removed are $c$ copies of the candidate. If $x$ is not the candidate, or if $c = 0$, then all $f_x$ copies of $x$ lie in distinct pairs, and there are at most $N/2$ pairs. So $f_x \le N/2$. Hence an item with $f_x > N/2$ is the candidate, with $c \ge 1$.
:::

::: solution exr:skch-morris-small
After one item, $X_1 = 1$. Then $\mathbb{P}(X_2 = 1) = \mathbb{P}(X_2 = 2) = 1/2$, and $\mathbb{E}\,2^{X_2} = 3$. From $X_2 = 1$ the counter rises with probability $1/2$, and from $X_2 = 2$ with probability $1/4$. So
$$
\mathbb{P}(X_3 = 1) = \tfrac14, \quad
    \mathbb{P}(X_3 = 2) = \tfrac14 + \tfrac12 \cdot \tfrac34
    = \tfrac58, \quad
    \mathbb{P}(X_3 = 3) = \tfrac18 .
$$
Then $\mathbb{E}\,2^{X_3} = \frac{2}{4} + \frac{4 \cdot 5}{8} + \frac{8}{8} = 4$, as @prop:skch-morris says.
:::

::: solution exr:skch-cm-never-less
At the end, $C[r, h_r(i)] = f_i + \sum f_j$, summed over the items $j \ne i$ with $h_r(j) = h_r(i)$. Every $f_j$ is at least $0$, so each row is at least $f_i$, and so is the minimum. If in some row no item $j \ne i$ with $f_j > 0$ shares the cell of $i$, that row equals $f_i$. Then the minimum is at most $f_i$, so it equals $f_i$.
:::

::: solution exr:skch-three-wise
Any three of the signs are independent. For $s_1, s_2, s_3$ this holds by assumption. For $s_1, s_2, s_4$: given $s_1$ and $s_2$, the sign $s_4 = s_1 s_2 s_3$ is uniform, since $s_3$ is uniform and independent of them. The other triples are alike.

Let $t$ be the number of signs $-1$ among $s_1, s_2, s_3$. Then $s_4 = (-1)^t$. For $t = 0$ we get $Z = 4$; for $t = 1$ and $t = 2$ we get $Z = 0$; for $t = 3$ we get $Z = -4$. So $Z$ takes the values $4$, $0$, $-4$ with the probabilities $1/8$, $6/8$, $1/8$. Then $\mathbb{E}Z^2 = 4 = F_2$ and $\mathbb{E}Z^4 = 64$, so $\mathrm{Var}(Z^2) = 48$. This exceeds $2F_2^2 = 32$, and also the value $4\sum_{i<k} f_i^2 f_k^2 = 24$ of @lem:skch-ams-moments. The reason is $\mathbb{E}[s_1 s_2 s_3 s_4] = 1$ in place of $0$. The $4! = 24$ ordered terms with four distinct indices add $24$ to $\mathbb{E}Z^4 = 40$.
:::

::: solution exr:skch-inner-product
By pairwise independence, $\mathbb{E}[Z_f Z_g] = \sum_{i,j} f_i g_j \mathbb{E}[s_i s_j] = \sum_i f_i g_i$. Next,
$$
\mathbb{E}[(Z_f Z_g)^2]
    = \sum_{i,j,k,l} f_i g_j f_k g_l\, \mathbb{E}[s_i s_j s_k s_l] .
$$
As in the proof of @lem:skch-ams-moments, a term survives exactly when each index occurs an even number of times. The terms with $i = j = k = l$ give $\sum_i f_i^2 g_i^2$. The pairings $i = j \ne k = l$ and $i = l \ne j = k$ each give $\sum_{i \ne k} f_i g_i f_k g_k = (f \cdot g)^2 - \sum_i f_i^2 g_i^2$. The pairing $i = k \ne j = l$ gives $\sum_{i \ne j} f_i^2 g_j^2 = F_2(f)F_2(g) - \sum_i f_i^2 g_i^2$. Adding,
$$
\mathbb{E}[(Z_f Z_g)^2] = F_2(f)F_2(g) + 2(f \cdot g)^2 -{}
    2\sum_i f_i^2 g_i^2 .
$$
Subtract $(f \cdot g)^2$ to get the variance. The Cauchy-Schwarz inequality gives $(f \cdot g)^2 \le F_2(f)F_2(g)$, so the variance is at most $2F_2(f)F_2(g)$. The tests of the chapter check the formula over all $4096$ seeds of the field with $8$ elements.
:::

::: solution exr:skch-turnstile-cm
Take two items with $f_1 = 1$ and $f_2 = -K$ for some $K \ge 1$, and hash functions with $h_r(1) = h_r(2)$ in every row. Then every row holds $1 - K$, so $\hat f_1 = 1 - K$. Since $F_1 = 1 + K$, this is $f_1 - F_1 + 1$.

For the median, fix $i$ and a row $r$, and let $X_r = C[r, h_r(i)] - f_i = \sum f_j$, summed over the items $j \ne i$ with $h_r(j) = h_r(i)$. Then
$$
\mathbb{E}|X_r| \le \sum_{j \ne i} |f_j|\,
    \mathbb{P}\bigl(h_r(j) = h_r(i)\bigr)
    \le \frac{F_1}{w} \le \frac{\varepsilon F_1}{4} .
$$
If $F_1 = 0$ all is exact. Otherwise Markov's inequality gives $\mathbb{P}(|X_r| > \varepsilon F_1) \le 1/4$. The rows are independent, so @prop:bins-median-trick with $\theta = f_i$ and accuracy $\varepsilon F_1$ shows that the median is within $\varepsilon F_1$ of $f_i$ with probability at least $1 - e^{-d/8} \ge 1 - \delta$.
:::

::: solution exr:skch-beta-moments
By @prop:skch-kmv-mean, $V_{(k)} \sim \operatorname{Beta}(k, m - k + 1)$, and $\alpha + \beta = m + 1$. By @prop:cl-beta-moments,
$$
\mathbb{E}V_{(k)} = \frac{k}{m+1}, \qquad
    \mathrm{Var}V_{(k)} = \frac{k(m + 1 - k)}{(m+1)^2(m+2)} .
$$
For $m = 5$ and $k = 2$ these are $2/6 = 1/3$ and $2 \cdot 4/(36 \cdot 7) = 2/63$. Further, $V_{(2)} \le 1/2$ exactly when at least two of the five values are at most $1/2$. So $\mathbb{P}(V_{(2)} \le 1/2) = 1 - (1 + 5)/32 = 13/16$.
:::

::: solution exr:skch-zipf-compute
The test `TestZipfCompute` of the chapter code makes these runs; it takes about a minute on our test machine. The stream has $F_0 = 10\,000$ and $F_2 = 1.72594 \cdot 10^{10}$, with $f_1 = 102\,716$, $f_2 = 51\,059$, $f_{10} = 10\,175$ and $f_{100} = 1016$.

1. AMS: over the $100$ runs, the relative error of $F_2$ has the mean $0.0603$, the median $0.0549$, the $90$th smallest value $0.1189$ and the largest value $0.1966$. A mean of $64$ copies has $\varepsilon = 0.5$ in @thm:skch-ams, and no run is off by more than $0.5F_2$. The errors are much smaller than $\varepsilon$, since Chebyshev's inequality is far from tight here.
2. Count-Min: $w = 272 = \lceil e/0.01 \rceil$ and $d = 3$, so @thm:skch-count-min bounds the probability of an error above $0.01N$ by $e^{-3} = 0.0498$ for each item. The observed share of such items, averaged over the runs, is $0.00009$. The largest error over all items and runs is $0.0351N$; some items do exceed $0.01N$, as the theorem allows. No estimate is below its count.
3. KMV: $k = 66 = \lceil 4/0.25^2 \rceil + 2$, so a copy is within $0.25F_0$ with probability at least $3/4$. The relative error of the median has the mean $0.0340$, the median $0.0248$, the $90$th smallest value $0.0761$ and the largest value $0.1225$. No run is off by more than $0.25F_0$.
:::

::: solution exr:skch-equality-reduction
Alice holds $x \in \{0, 1\}^m$ and Bob holds $y \in \{0, 1\}^m$. Alice runs the algorithm on $S_x$, whose items lie in $[2m] \subseteq [n]$. She sends its state, as a string of $s$ bits, one bit at a time. Bob continues the run with $S_y$ from that state and gets $F_0$ of the stream $S_x S_y$. He sends the bit $1$ if $F_0 = m$ and $0$ otherwise. As a tree, the first $s$ levels belong to Alice, with the bits of the state as functions of $x$. The last level belongs to Bob, and each leaf carries the bit he sent.

For each $j$, the items $2j - 1 + x_j$ and $2j - 1 + y_j$ are equal if $x_j = y_j$ and different otherwise. Items for different $j$ are different. So $F_0 = m + \mathrm{dist}(x, y)$, and $F_0 = m$ exactly when $x = y$. The protocol computes $\mathrm{EQ}$ with cost $s + 1$. By @prop:fing-equality-lower, $s + 1 \ge m + 1$, so $s \ge m = \lfloor n/2 \rfloor$. This is half the bound of part 1 of @prop:skch-deterministic-lower, but it uses the lower bound for equality as a black box.
:::

::: solution exr:skch-copies
For $\delta = 0.01$: $8\ln 100 = 36.84$, so $g = 37$, and $c = 1600$; the sketch uses $gc = 59\,200$ counters. For $\delta = 10^{-6}$: $8\ln 10^6 = 110.52$, so $g = 111$ and $gc = 177\,600$.

One mean of $c$ copies has the variance at most $2F_2^2/c$. Chebyshev's inequality gives the failure probability at most $2/(c\varepsilon^2)$, and this is at most $\delta$ for $c \ge 2/(\varepsilon^2\delta)$. That is $20\,000$ copies for $\delta = 0.01$ and $2 \cdot 10^8$ for $\delta = 10^{-6}$. So for $\delta = 0.01$ one mean is cheaper than the theorem's count. The median wins for small $\delta$, since its cost grows like $\ln(1/\delta)$ and not like $1/\delta$. With the constant $8$ in place of $16$, each mean has probability $3/4$, enough for the median trick, and the counts halve.
:::

::: solution exr:skch-base
Let $b = 1 + a$. As in the proof of @prop:skch-morris,
$$
\begin{aligned}
    \mathbb{E}[b^{X'} \mid X = x]
    &= b^x(1 - b^{-x}) + b^{x+1}b^{-x} = b^x + a, \\
    \mathbb{E}[b^{2X'} \mid X = x] &= b^{2x}(1 - b^{-x}) + b^{2x+2}b^{-x}
    = b^{2x} + (b^2 - 1)b^x .
    \end{aligned}
$$
So $\mathbb{E}\,b^{X_n} = 1 + an$, and the report $(b^{X_n} - 1)/a$ has the mean $n$. Then
$$
\mathbb{E}\,b^{2X_n} = 1 + (b^2 - 1)\sum_{j=0}^{n-1}(1 + aj)
    = 1 + (2a + a^2)\Bigl(n + \frac{a\,n(n-1)}{2}\Bigr) .
$$
Subtracting $(1 + an)^2$ leaves $a^2 n + (2 + a)a^3 n(n-1)/2 - a^2 n^2 = a^3 n(n-1)/2$. Dividing by $a^2$, the report has the variance $a\,n(n-1)/2$.

By Markov's inequality, $\mathbb{P}(b^{X_n} \ge b^c(1 + an)) \le b^{-c}$. So with probability at least $1 - b^{-c}$, $X_n < \log_b(1 + an) + c$, which fits in $\lceil \log_2(\log_b(1 + an) + c + 1) \rceil$ bits. Since $\log_b y = \ln y/\ln(1 + a)$ and $\ln(1 + a) \ge a/2$ for $0 < a \le 1$, this is $\log_2\log n + \log_2(1/a) + O(1)$ bits for fixed $c$. For the variance $\varepsilon^2 n^2/8$, one counter with $a = \varepsilon^2/4$ suffices; it costs $O(\log(1/\varepsilon))$ more bits than base $2$.
:::

::: solution exr:skch-least-hash
By @prop:skch-kmv-mean with $k = 1$, $V_{(1)}$ has the density $m(1 - x)^{m-1}$ on $(0, 1)$. For $x \le 1/2$ the density is at least $m2^{1-m}$, so $\mathbb{E}[1/V_{(1)}] \ge \int_0^{1/2} m2^{1-m} x^{-1}\,dx = \infty$.

All $m$ values exceed $t$ with probability $(1 - t)^m$. With $1 - t \le e^{-t}$,
$$
\mathbb{P}\bigl(V_{(1)} \le \tfrac{1}{2m}\bigr)
    = 1 - \bigl(1 - \tfrac{1}{2m}\bigr)^m
    \ge 1 - e^{-1/2} = 0.3935 ,
$$
and $\mathbb{P}(V_{(1)} \ge c/m) = (1 - c/m)^m \le e^{-c}$ for $c \le m$; for $c > m$ it is $0$. So $1/V_{(1)}$ is at least $2m$ with probability at least $0.39$, and it is below $m/c$ with probability at most $e^{-c}$. One least value gives the order of size of $m$ with constant probability, but no estimate within a factor $1 \pm \varepsilon$. Flajolet and Martin averaged many such copies; @thm:skch-kmv uses the $k$-th value instead.
:::

::: solution exr:skch-cvm
Step 1. A halving keeps each of the $T$ items with probability $1/2$, independently, so all stay with probability $2^{-T}$. There is at most one halving per item, so the union bound gives at most $m2^{-T}$. Since $T \ge \log_2(8m/\delta)$, this is at most $\delta/8$.

Step 2. Suppose that the rate is $2^{-k}$ when an item arrives. Then it enters $X$ exactly when its first $k$ coins are heads. At a halving from $2^{-k}$ to $2^{-k-1}$, an item of $X$ stays exactly when its coin number $k + 1$ is heads. Each step has the right probability, so these coins drive the run. By induction on $j$, if $p = 2^{-k}$ after item $j$, then $X$ is the set of items whose last arrival has $k$ heads first, that is $X = Y_{k,j}$. The last arrivals of different items use different coins, so the items are in $Y_{k,j}$ independently, each with probability $2^{-k}$. This holds for every $k$ at once, whatever the run does.

Step 3. Since $F_0 \ge T$, we have $\ell \ge 2$, and $F_0/2^{\ell+1} < T/4$, so $F_0/2^\ell < T/2$. If $p$ first falls below $2^{-\ell}$ at item $j$, then $p = 2^{-\ell}$ and $|X| = T$ immediately before the halving, so $|Y_{\ell,j}| = T$. Now $|Y_{\ell,j}|$ is a sum of independent indicators with mean at most $F_0/2^\ell < T/2$. By @thm:bins-chernoff with $\mu_H = T/2$ and $\delta = 1$,
$$
\mathbb{P}\bigl(|Y_{\ell,j}| \ge T\bigr) \le \Bigl(\frac{e}{4}\Bigr)^{T/2}
    \le e^{-0.193\,T} .
$$
Since $T \ge 12\log_2(8m/\delta) = 17.31\ln(8m/\delta)$, this is at most $(8m/\delta)^{-3.3} \le \delta/(8m)$. The union bound over $j$ gives at most $\delta/8 \le \delta/4$.

Step 4. If $p$ never falls below $2^{-\ell}$, then at the end $p = 2^{-q}$ for some $q \le \ell$, and the report is $2^q|Y_{q,m}|$. The sum $|Y_{q,m}|$ has independent terms and the mean $\mu_q = F_0/2^q \ge T/4$. By parts 1 and 3 of @cor:bins-chernoff-forms, it is off by more than $\varepsilon\mu_q$ with probability at most $2e^{-\varepsilon^2\mu_q/3}$. Let $x = e^{-\varepsilon^2\mu_\ell/3} \le e^{-\varepsilon^2 T/12}$. Since $\mu_{\ell - i} = 2^i\mu_\ell$ and $2^i \ge i + 1$,
$$
\sum_{q=0}^{\ell} 2e^{-\varepsilon^2\mu_q/3} \le \sum_{i \ge 0} 2x^{i+1}
    = \frac{2x}{1 - x} \le 4x .
$$
Since $\varepsilon^2 T/12 \ge \log_2(8m/\delta) \ge \ln(8m/\delta)$, we have $x \le \delta/(8m) \le 1/2$, so the sum is at most $\delta/(2m) \le \delta/2$.

Step 5. If the run does not fail, it agrees with the run of steps 2 to 4. So the report is off by more than $\varepsilon F_0$ with probability at most $\delta/8 + \delta/4 + \delta/2 < \delta$. For $\varepsilon = 0.1$, $\delta = 0.01$ and $m = 10^6$, we get $T = \lceil 1200\log_2(8 \cdot 10^8) \rceil = \lceil 35\,490.5 \rceil = 35\,491$.
:::

::: solution exr:skch-lean
First show that $(1/2)^k 2^k = 1$, by `mul_pow` read backward and `norm_num`. Then the bracket equals $2^k + 1$: after `pow_succ`, it is a linear combination of that fact, and `linear_combination` checks it. Finally `mul_add`, `Finset.sum_add_distrib`, `mul_one` and the hypothesis `hp` turn the sum into the right side.

```lean
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

open Finset

theorem morris_step (m : ℕ) (p : ℕ → ℝ)
    (hp : ∑ k ∈ range (m + 1), p k = 1) :
    ∑ k ∈ range (m + 1),
        p k * ((1 - (1 / 2 : ℝ) ^ k) * 2 ^ k + (1 / 2 : ℝ) ^ k * 2 ^ (k + 1))
      = ∑ k ∈ range (m + 1), p k * 2 ^ k + 1 := by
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
