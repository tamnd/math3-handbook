---
title: Solutions
---

## Check yourself

::: answer chk:brp-opening
1. All three lines die out with probability $(1 - s)^3$, so it is $1 - (1 - s)^3$.
2. The mean counts these men and the others with $0$ sons. So it is $1.1451/(1 - 0.4981) = 2.28$.
3. All the more than 1000 independent lines must die out. This has probability less than $0.88^{1000} < 10^{-55}$.
:::

::: answer chk:brp-criticality
1. $f(0) = 0$, so $q = 0$. The sizes never decrease, and $Z_n \to \infty$ almost surely.
2. It is $q^{10} = 0.8797^{10} = 0.278$.
3. For $p_0 = 0$ the chain must be able to leave $k$, and this needs $p_1 < 1$. For $p_0 > 0$ it holds anyway.
:::

::: answer chk:brp-critical
1. The probability is about $\frac{2}{0.5 \cdot 200} = 0.02$, and the mean size is then about 50.
2. Expand $f_n$: $\mathbb{P}(Z_n = k \mid Z_n > 0) = \frac{1}{n+1} \big( \frac{n}{n+1} \big)^{k-1}$ for $k \ge 1$, a geometric law.
3. It is $1 - (1 - \mathbb{P}(Z_n > 0))^n \to 1 - e^{-2/\sigma^2}$.
:::

::: answer chk:brp-martingale
1. $\hat p_2 = 1$. Each individual on the spine has exactly two children, and the sibling of the next one starts an ordinary line.
2. For $B < \infty$: the numbers $X_j$ grow at most like $e^{cj}$ with $c < \log m$, which is possible only for $\log m > 0$. The last step uses $m > 1$ again.
3. $W_n = Z_n \to 0$ almost surely under $\mathbb{P}$, so $\mathbb{E}[W] = 0$ and $\liminf_n Z_n = \infty$ almost surely under $\mathbb{Q}$. The tree with a spine grows to infinity.
:::

::: answer chk:brp-progeny
1. $S_3 = 2$ has 6 of the 27 outcomes, so $\mathbb{P}(N = 3) = \frac13 \cdot \frac{6}{27} = \frac{2}{27}$. The two trees are the path, with $p_1^2 p_0 = \frac{1}{27}$, and the founder with two children, with $p_2 p_0^2 = \frac{1}{27}$.
2. The sums $h_0, \ldots, h_4$ are $0, -1, 1, 0, -1$. The first minimum is at $r = 1$, and the shift is $(2, -1, -1, 0, -1)$.
3. The event $N = n$ depends only on $\xi_1, \ldots, \xi_n$. For $m > 1$ the probabilities have the sum $q < 1$.
:::

::: answer chk:brp-multitype
1. No: $M$ has rows $(0, 1)$ and $(1, 0)$, and its powers alternate. Every second generation is a critical process with 0 or 2 children, so the line dies out.
2. $q_1 < q_2$. The numbers are Poisson, and type 1 has the larger mean for each type of child. So $f_1(s) < f_2(s)$ for $s \ne (1, 1)$, and at $s = q$ this is $q_1 < q_2$.
3. In the conclusion $q_i \le 1 - \varepsilon u_i < 1$, which is needed for each $i$.
:::

::: answer chk:brp-epidemics
1. Yes. The difference is $0.0008$, far below the bound.
2. The probability is $1 - q^3 = 1 - 0.2032^3 = 0.992$.
3. Then the bound is the constant $R_0 + R_0^2$, which does not tend to $0$.
:::

## Exercises

::: solution exr:brp-one-quarter
$f(s) = \frac14 + \frac34 s^2 = s$ has the roots $\frac13$ and $1$, so $q = \frac13$. The iterates are $f_1(0) = \frac14$, $f_2(0) = \frac14 + \frac{3}{64} = \frac{19}{64} = 0.2969$ and $f_3(0) = \frac14 + \frac34 \big( \frac{19}{64} \big)^2 = 0.3161$.
:::

::: solution exr:brp-moments
Given $Z_n$, the variable $Z_{n+1}$ has the mean $m Z_n$ and the variance $\sigma^2 Z_n$. Hence $\operatorname{Var}(Z_{n+1}) = \mathbb{E}[\sigma^2 Z_n] + \operatorname{Var}(m Z_n)$. With $Z_0 = 1$ the solution is $\operatorname{Var}(Z_n) = \sigma^2 m^{n-1} (1 + m + \cdots + m^{n-1})$. For Lotka's law and $n = 10$ the mean is $3.88$, the variance is $170.8$ and the standard deviation is $13.1$. Most lines are extinct, and the mean comes from the few large ones: given $Z_{10} > 0$ it is $3.88/0.1535 = 25.3$.
:::

::: solution exr:brp-lotka-mean
The 9999 boys have $\sum_k k \cdot (\text{boys with } k \text{ sons}) = 11450$ sons, so the mean is $11450/9999 = 1.1451$. A random son belongs to a family with $k$ sons with probability $\hat p_k$. So he has on average $\sum_k (k - 1) \hat p_k = \mathbb{E}[\xi^2]/m - 1 = 2.37$ brothers.
:::

::: solution exr:brp-gf-criticality
1. For $s \le q$ we have $f_n(0) \le f_n(s) \le f_n(q) = q$, and $f_n(0) \to q$. For $q < s < 1$ the function $f$ is strictly convex, because $q < 1$ and $p_1 < 1$ give $f$ a term with $k \ge 2$. So $f(s) < s$ on $(q, 1)$. Hence $f_n(s)$ decreases to a root of $f(x) = x$ in $[q, s]$, which is $q$.
2. For $0 < s < 1$, $s^K \, \mathbb{P}(1 \le Z_n \le K) \le \sum_{k \ge 1} \mathbb{P}(Z_n = k) s^k = f_n(s) - f_n(0) \to 0$.
3. It shows that at a late fixed time a moderate size is unlikely, so $Z_n \to \infty$ in probability on survival. It does not exclude that a path returns to moderate sizes again and again at rare times. The theorem excludes this almost surely, by transience.
:::

::: solution exr:brp-lotka-digits
We find $f(0.879) - 0.879 = 8.6 \cdot 10^{-5} > 0$ and $f(0.880) - 0.880 = -4.3 \cdot 10^{-5} < 0$. The function $f(s) - s$ is convex and is $0$ at $q$ and at $1$, so it is positive on $[0, q)$ and negative on $(q, 1)$. Hence $0.879 < q < 0.880$. One more value, $f(0.8795) - 0.8795 = 2.1 \cdot 10^{-5} > 0$, gives $0.8795 < q < 0.880$, so $q = 0.880$ to three digits.
:::

::: solution exr:brp-dwass-founders
*The lemma.* Exactly $k$ of the $n$ cyclic shifts have partial sums that reach $-k$ for the first time at $n$. Let $h_i$ be the partial sums, and continue the walk to all integers $i$ by $h_{i+n} = h_i - k$. The shift by $r$ is good exactly when $h_{r+n-l} > h_r - k$ for $1 \le l < n$, which is $h_{r-l} > h_r$. The earlier values are higher by $k, 2k, \ldots$, so the shift is good exactly when $h_r$ is below all values of the walk before $r$. The walk comes from $+\infty$, tends to $-\infty$ and goes down by at most 1 in each step. So for each integer level there is exactly one such place $r$, the first time at this level. If $r$ is the first time at the level $a$, then $r + n$ is the first time at $a - k$. So each period of $n$ places has exactly $k$ first times.

*The formula.* With $k$ founders the list has the length $k + S_j - j$ after $j$ steps, so $N$ is the first time at which $S_j - j = -k$. As in the proof of @prop:brp-dwass, the $n$ events $E_r$ have the same probability, and on the event $S_n - n = -k$ exactly $k$ of them happen. So $n \, \mathbb{P}(N = n) = k \, \mathbb{P}(S_n = n - k)$.
:::

::: solution exr:brp-borel-dual
From $q = e^{-m(1 - q)}$ we get $m' e^{-m'} = m q e^{-mq} = m e^{-m}$. By the convexity of $f$, $m' = m q = f'(q) < 1$. By @cor:brp-borel,
$$ \mathbb{P}(N = n \mid N < \infty) = \frac{(m e^{-m})^n n^{n-1}}{q m \, n!} = \frac{(m' e^{-m'})^n n^{n-1}}{m' \, n!} , $$
and this is the Borel law for $m'$. For $m = 2$, $m' = 0.4064$, and the mean is $\frac{1}{1 - m'} = 1.68$.
:::

::: solution exr:brp-vaccination
1. $1 - q = 0.797$ and $1 - q^3 = 0.992$.
2. An infective person infects susceptible people only, so the mean at the start is $R_0 (1 - v)$. It is at most 1 for $v \ge \frac12$, and in general for $v \ge 1 - \frac{1}{R_0}$.
3. The mean is $1.4$. The iteration for the Poisson law gives $q = 0.489$, so the probability is $0.511$.
:::

::: solution exr:brp-two-schools
The largest eigenvalue of $cM$ is $1.1 c$, so the line dies out exactly for $c \le \frac{1}{1.1} = 0.909$. With $a$ in the place of $0.9$, the polynomial $\lambda^2 - (a + 0.5) \lambda + 0.5 a - 0.12$ has its larger root at 1 for $1 - a - 0.5 + 0.5a - 0.12 = 0$, so $a = 0.76$. For $a \le 0.76$ the value at 1 is not negative and the sum of the roots is at most $1.26 < 2$, so both roots are at most 1.
:::

::: solution exr:brp-infinite-variance
Let $0 < s < t < 1$, and let $g$ be the function in the proof of @lem:brp-iterates. Taylor's theorem at the point $t$, with $f''$ increasing, gives $f(s) \ge f(t) + f'(t)(s - t) + \frac12 f''(s) (t - s)^2$. Let $t \uparrow 1$: $f(s) - s \ge \frac12 f''(s) (1 - s)^2$. Since $f(s) \ge s$, also $\frac{1 - s}{1 - f(s)} \ge 1$, so $g(s) \ge \frac12 f''(s)$. This tends to $\infty$ as $s \uparrow 1$, because $\mathbb{E}[\xi(\xi - 1)] = \infty$. As $g \ge 0$ and $f_j(0) \to 1$, the means $\frac1n \sum_{j < n} g(f_j(0))$ tend to $\infty$. This is $\frac{1}{n \mathbb{P}(Z_n > 0)} - \frac1n \to \infty$. The mean size given survival is $1/\mathbb{P}(Z_n > 0)$.
:::

::: solution exr:brp-kolmogorov-rate
Now $f'''$ is bounded on $[0, 1)$ by $\mathbb{E}[\xi(\xi-1)(\xi-2)]$. So $f(s) = s + \frac{\sigma^2}{2}(1 - s)^2 + O((1 - s)^3)$ and $\frac{1 - s}{1 - f(s)} = 1 + O(1 - s)$, which give $g(s) = \frac{\sigma^2}{2} + O(1 - s)$. By the theorem $1 - f_j(0) = \mathbb{P}(Z_j > 0) = O(1/j)$ for $j \ge 1$. Hence $\frac{1}{\mathbb{P}(Z_n > 0)} = 1 + \sum_{j < n} g(f_j(0)) = \frac{\sigma^2}{2} n + O\big( 1 + \sum_{1 \le j < n} \frac1j \big)$.
:::

::: solution exr:brp-growth-rate
*Upper bound.* For $\varepsilon > 0$ Markov's inequality gives $\mathbb{P}(Z_n > m^n e^{\varepsilon n}) \le e^{-\varepsilon n}$. The sum over $n$ is finite, so by the first lemma of Borel and Cantelli $\limsup_n \frac1n \log Z_n \le \log m + \varepsilon$.

*Lower bound.* Let $m_K = \mathbb{E}[\min(\xi, K)]$, which tends to $m$, and take $K$ with $m_K > 1$. The truncated process has a bounded offspring number. By @thm:brp-kesten-stigum it grows like a positive multiple of $m_K^n$, except with its extinction probability $q_K < 1$. If generation $j$ has $k$ members, their $k$ truncated lines are independent, and each is a part of the true line. So, given $Z_j = k$, the event $A = \{\liminf_n \frac1n \log Z_n < \log m_K\}$ has probability at most $q_K^k$. Hence $\mathbb{P}(A \cap \{Z_n \to \infty\}) \le \mathbb{P}(A, Z_j \ge k) + \mathbb{P}(Z_j < k, Z_n \to \infty) \le q_K^k + \mathbb{P}(Z_j < k, Z_n \to \infty)$. Let $j \to \infty$ and then $k \to \infty$: the probability is $0$. Now let $K \to \infty$.
:::

::: solution exr:brp-general-epidemic
$p_k = \int_0^\infty e^{-x} e^{-R_0 x} \frac{(R_0 x)^k}{k!} \, dx = \frac{1}{1 + R_0} \big( \frac{R_0}{1 + R_0} \big)^k$, a geometric law with the mean $R_0$ and $f(s) = \frac{1}{1 + R_0 (1 - s)}$. The roots of $f(s) = s$ are $1$ and $\frac{1}{R_0}$. So the process survives with probability $1 - \frac{1}{R_0}$ for $R_0 > 1$. For $R_0 = 2$ this is $0.5$, against $0.797$. In this epidemic the first person infects nobody with probability $\frac13$, against $e^{-2} = 0.135$. The number $R_0$ is only the mean, and the risk depends on the whole law.
:::

::: solution exr:brp-progeny-gf
1. Given $\xi = k$, $N = 1 + N_1 + \cdots + N_k$ with independent copies $N_i$ of $N$, and $s^N = 0$ for $N = \infty$ and $s < 1$. So $G(s) = \sum_k p_k \, s \, G(s)^k$, and the case $s = 1$ follows by continuity. Let $G_n$ be the same function for the number of members in the generations $0, \ldots, n$, on the event $Z_{n+1} = 0$. Then $G_{n+1} = s f(G_n)$ with $G_0 = s p_0 \ge 0$. If $x = s f(x)$ with $x \in [0, 1]$, then $G_0 = s f(0) \le x$, and induction gives $G_n \le x$. As $G_n \uparrow G$, $G(s) \le x$.
2. Condition on $\xi$, with $\mu = \mathbb{E}[N] = \frac{1}{1 - m}$. If $V = \operatorname{Var}(N)$ is finite, then $V = m V + \sigma^2 \mu^2$, so $V = \frac{\sigma^2}{(1 - m)^3}$. For the finiteness, let $V_n$ be the variance of $Z_0 + \cdots + Z_n$. In the same way $V_{n+1} \le m V_n + \sigma^2 \mu^2$ with $V_0 = 0$, so $V_n \le \frac{\sigma^2 \mu^2}{1 - m}$ for each $n$. By monotone convergence $\mathbb{E}[N^2] < \infty$.
:::

::: solution exr:brp-watson
1. Let $x = 1 - q > 0$ and $c = \mathbb{E}[\xi(\xi - 1)]$. Continue $f$ beyond 1 by $1 + m(s - 1) + \frac12 c (s - 1)^2$, as in the proof of @lem:brp-iterates. If $q > 0$, Taylor's theorem gives $q = f(1 - x) = 1 - m x + \frac12 f''(\theta) x^2 \le 1 - mx + \frac12 c x^2$. So $(m - 1) x \le \frac12 c x^2$, and we divide by $x$. For $q = 0$ use the point $s > 0$ in the place of $q$ and let $s \downarrow 0$: $f(0) = 0 \le 1 - m + \frac12 c$.
2. Here $f''(s) = m^2 e^{-m(1 - s)} \ge m^2 e^{-m(1 - q)} = m^2 q$ for $s \ge q$. The same formula gives $\varepsilon x \ge \frac12 m^2 q x^2$, so
$$ \frac{2}{m^2} \le \frac{1 - q}{\varepsilon} \le \frac{2}{m^2 q} . $$
For $s < 1$ the value $e^{-m(1 - s)}$ is smaller for a larger $m$, so $q$ decreases in $m$. Hence for $1 < m \le 2$ the number $q$ is at least its value $0.2032$ at $m = 2$. The right inequality now gives $1 - q \to 0$ as $\varepsilon \downarrow 0$. So both bounds tend to 2.
3. $c = \sigma^2 + m^2 - m = 2.7107$, and the bound is $0.107$. The true value is $0.120$. So the name survives with a chance of about one in eight, and the root 1 hides it.
:::

::: solution exr:brp-dying-lines
1. A finite tree $t$ has the probability $\prod_v p_{c(v)}$. The number of nodes is $1 + \sum_v c(v)$, so $\prod_v q^{c(v) - 1} = q^{-1}$. Hence the probability of $t$ given extinction, $\frac1q \prod_v p_{c(v)}$, is $\prod_v p_{c(v)} q^{c(v) - 1}$. The numbers $p_k q^{k-1}$ are a law, since $f(q)/q = 1$, and their generating function is $f(qs)/q$. So all finite trees have the probabilities of this branching process, and it dies out almost surely, because the probabilities have the sum 1.
2. The mean is $f'(q)$. The convex function $f(s) - s$ is $0$ at $q$ and at $1$ and negative between, and it is strictly convex, so $f'(q) < 1$. For Lotka's law $f'(q) = 0.871$.
3. They look like families with $0.871$ sons on average, and more men have no son: $p_0/q = 0.566$ instead of $0.498$. From such records one would conclude that all names must die out.
:::

::: solution exr:brp-compute
The iteration gives $q = 0.879662$. The simulation with seed 1 and the limit 1000 has 88 061 extinct lines, a fraction of $0.8806$. It should be close to $\mathbb{P}(Z_{50} = 0) = f_{50}(0) = 0.8796$, which is less than $q$ by only $0.0001$. The standard deviation of the fraction is $\sqrt{0.8796 \cdot 0.1204/10^5} = 0.0010$, and the fraction is one such deviation away. The program stopped 10 247 lines before generation 50, because they were above the limit. Each of them dies out with probability less than $q^{1000} < 10^{-55}$, so the limit changes nothing.
:::

::: solution exr:brp-lean-chord
Write $s = (1 - s) \cdot 0 + s \cdot 1$ and use the inequality in the definition of `ConvexOn`.

```lean
import Mathlib

theorem below_chord (f : ℝ → ℝ) (hf : ConvexOn ℝ (Set.Icc 0 1) f)
    {s : ℝ} (hs : s ∈ Set.Icc (0 : ℝ) 1) :
    f s ≤ (1 - s) * f 0 + s * f 1 := by
  have h := hf.2 (x := 0) (y := 1) (by simp) (by simp)
    (sub_nonneg.2 hs.2) hs.1 (by ring)
  simpa [smul_eq_mul] using h
```
:::
