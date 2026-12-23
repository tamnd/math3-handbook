---
title: Lévy's modulus of continuity
---

Put
$$ g(h) = \sqrt{2 h \log(1/h)} , \qquad 0 < h < 1 . $$ {#eq:bpth-g}
On $(0, 1/e)$ the function $g$ increases, since the derivative of $h \log(1/h)$ is $\log(1/h) - 1$. We need the Gaussian tail from both sides.

::: lemma lem:bpth-tails (Gaussian tails from both sides)
Let $Z \sim N(0, 1)$ with the density $\varphi$. For $x > 0$,
$$ \frac{x}{1 + x^2} \, \varphi(x) \le \mathbb{P}(Z \ge x) \le \frac{\varphi(x)}{x} . $$
In particular, for $x \ge 1$ we have $\mathbb{P}(Z \ge x) \ge \varphi(x) / (2x)$ and $2 \, \mathbb{P}(Z \ge x) \le e^{-x^2/2}$.
:::

::: proof
The upper bound is @prop:brown-gaussian-tail. The derivative of $\varphi(u)/u$ is $-\varphi(u) (1 + u^{-2})$, so
$$ \frac{\varphi(x)}{x} = \int_x^\infty \varphi(u) \Big(1 + \frac{1}{u^2}\Big) \, du \le \Big(1 + \frac{1}{x^2}\Big) \, \mathbb{P}(Z \ge x) , $$
which is the lower bound. For $x \ge 1$ use $1 + x^2 \le 2x^2$ and $2 / \sqrt{2\pi} < 1$.
:::

::: lean lem:bpth-tails
:::

The answer to the first question of @sec:bpth-opening is **Lévy's modulus of continuity theorem**.

::: theorem thm:bpth-levy-modulus (Lévy's modulus of continuity) {lean="none: Lévy's modulus needs a long dyadic argument on top of the Gaussian tail bounds, which is not in Lean yet"}
Let $B$ be a Brownian motion. Almost surely
$$ \lim_{h \downarrow 0} \; \sup_{0 \le t \le 1 - h} \frac{\lvert B_{t+h} - B_t \rvert}{g(h)} = 1 \qquad \text{and} \qquad \lim_{h \downarrow 0} \; \sup_{\substack{0 \le s < t \le 1 \\ t - s \le h}} \frac{\lvert B_t - B_s \rvert}{g(h)} = 1 . $$
:::

::: proof
Let $\omega(h)$ be the largest $\lvert B_t - B_s \rvert$ over $s, t \in [0, 1]$ with $\lvert t - s \rvert \le h$, and $M(h)$ the largest one with $\lvert t - s \rvert = h$. So $M(h) \le \omega(h)$. Let $0 < \varepsilon < 1$. We show that almost surely $\omega(h) \le (1 + 2\varepsilon) g(h)$ and $M(h) \ge (1 - 2\varepsilon) g(h)$ for all small $h$. The two limits follow from this for $\varepsilon = \frac1k$, $k = 2, 3, \ldots$, outside of one null event.

*Step 1: grid times.* Choose $\delta \in (0, \frac12)$ with $(1 - \delta)(1 + \varepsilon)^2 > 1 + \delta$. For $n \ge 2$ let $K_n$ be the set of the pairs $0 \le i < j \le 2^n$ with $k = j - i \le 2^{n\delta}$. There are at most $2^n \cdot 2^{n\delta}$ pairs. For one pair, @lem:bpth-tails gives
$$ \begin{aligned} \mathbb{P}\Big( \lvert B_{j 2^{-n}} - B_{i 2^{-n}} \rvert > (1 + \varepsilon) \, g(k 2^{-n}) \Big) &= 2 \, \mathbb{P}\Big( Z > (1 + \varepsilon) \sqrt{2 \log(2^n / k)} \Big) \\ &\le \Big(\frac{k}{2^n}\Big)^{(1 + \varepsilon)^2} \le 2^{-n (1 - \delta)(1 + \varepsilon)^2} . \end{aligned} $$
The lemma applies, since $2 \log(2^n/k) \ge 2 n (1 - \delta) \log 2 \ge n \log 2 \ge 1$. The sum of these bounds over $K_n$ is at most $2^{n (1 + \delta) - n (1 - \delta)(1 + \varepsilon)^2}$, and this has a finite sum over $n$. By @thm:borel-cantelli-first, almost surely there is an $N$ such that
$$ \lvert B_{j 2^{-n}} - B_{i 2^{-n}} \rvert \le (1 + \varepsilon) \, g\big((j - i) 2^{-n}\big) \qquad \text{for all } n \ge N \text{ and } (i, j) \in K_n . $$ {#eq:bpth-grid-pairs}
The case $j = i + 1$ bounds each step of the level $l \ge N$ by $2 g(2^{-l})$.

*Step 2: all times.* Fix a path with @eq:bpth-grid-pairs. Let $0 \le s < t \le 1$, let $h = t - s$ be small, and choose $n$ with
$$ 2^{-(n+1)(1 - \delta)} \le h < 2^{-n (1 - \delta)} . $$
Let $i 2^{-n}$ be the smallest grid time at or after $s$, and $j 2^{-n}$ the largest one at or before $t$. If $h$ is small, then $n \ge N$ and $h 2^n \ge 2^{n\delta - 1} \ge 2$, so $i < j$ and $j - i \le h 2^n < 2^{n\delta}$. So $(i, j) \in K_n$. Since $g$ increases near $0$, the increment between the two grid times is at most $(1 + \varepsilon) g(h)$.

For $l \ge n$ let $s_l$ be the smallest multiple of $2^{-l}$ with $s_l \ge s$. Then $s_n = i 2^{-n}$, $s_l \downarrow s$, and $s_l - s_{l+1}$ is $0$ or $2^{-(l+1)}$. By the continuity of the path
$$ \lvert B_{s_n} - B_s \rvert \le \sum_{l > n} 2 g(2^{-l}) \le 14 \, g(2^{-n}) . $$
For the last step note that $g(2^{-l-1}) / g(2^{-l}) = \sqrt{(l+1)/(2l)} \le \sqrt{3/4}$ for $l \ge 2$, so the sum of $g(2^{-l})$ over $l > n$ is at most $7 g(2^{-n})$. The same bound holds at the end $t$. So
$$ \lvert B_t - B_s \rvert \le (1 + \varepsilon) \, g(h) + 28 \, g(2^{-n}) . $$
Now $g(2^{-n})^2 = 2 n 2^{-n} \log 2$, and $g(h)^2 = 2h \log(1/h) \ge 2^{-n(1 - \delta)} \, n (1 - \delta) \log 2$, since $h \ge \frac12 2^{-n(1 - \delta)}$. So $g(2^{-n})^2 / g(h)^2 \le 2 \cdot 2^{-n\delta} / (1 - \delta)$, which tends to $0$ as $h \downarrow 0$. This gives $\lvert B_t - B_s \rvert \le (1 + 2\varepsilon) g(t - s)$ for all $s < t$ in $[0, 1]$ with $t - s \le h_0$, where $h_0$ depends on the path. As $g$ increases near $0$, $\omega(h) \le (1 + 2\varepsilon) g(h)$ for all small $h$.

*Step 3: the lower bound for $h = \frac1m$.* The $m$ increments $B_{(k+1)/m} - B_{k/m}$, $0 \le k < m$, are independent with the law $N(0, \frac1m)$. Let $x_m = (1 - \varepsilon) \sqrt{2 \log m}$ and $p_m = \mathbb{P}(Z > x_m)$. If $m$ is large, then $x_m \ge 1$, and @lem:bpth-tails gives
$$ m \, p_m \ge \frac{m}{2 \sqrt{2\pi} \, x_m} \, m^{-(1 - \varepsilon)^2} \ge m^{\varepsilon/2} , $$
since $1 - (1 - \varepsilon)^2 \ge \varepsilon$. So
$$ \mathbb{P}\Big( M\big(\tfrac1m\big) \le (1 - \varepsilon) \, g\big(\tfrac1m\big) \Big) \le (1 - p_m)^m \le e^{-m p_m} \le e^{-m^{\varepsilon/2}} . $$
These numbers have a finite sum. By the first Borel-Cantelli lemma, almost surely for all large $m$ some step from $\frac{k}{m}$ to $\frac{k+1}{m}$ is larger than $(1 - \varepsilon) g(\frac1m)$.

*Step 4: the lower bound for all $h$.* Let $\frac{1}{m+1} < h \le \frac1m$, and take the step of Step 3 for this $m$. With $t = \frac{k}{m}$ we have $t + h \le 1$, and $t + h$ and $\frac{k+1}{m}$ are at most $\frac1m - \frac{1}{m+1} \le \frac{1}{m^2}$ apart. By Step 2, for all large $m$,
$$ M(h) \ge \lvert B_{t+h} - B_t \rvert \ge (1 - \varepsilon) \, g\big(\tfrac1m\big) - \omega\big(\tfrac{1}{m^2}\big) \ge (1 - \varepsilon) \, g(h) - 3 \, g\big(\tfrac{1}{m^2}\big) . $$
Here $g(m^{-2}) = 2 \sqrt{\log m} / m$, and $g(h) \ge g(\frac{1}{m+1}) = \sqrt{2 \log(m+1) / (m+1)}$. So the last term is smaller than $\varepsilon g(h)$ for all large $m$.
:::

The upper bound is uniform: one random $h_0$ serves all pairs $s, t$. A bound at each fixed pair would only need the size $\sqrt h$. The factor $\sqrt{\log(1/h)}$ is the price for the choice of the worst among about $1/h$ places.

@fig:bpth-modulus compares the theorem with five simulated paths. The quotient does not tend to $1$ fast.

::: figure fig:bpth-modulus {fig=p4-bpth-modulus width=1.0 panels=2}
The largest increment $M(h)$ over the grid times for five simulated paths with $2^{20}$ steps, from the numpy seeds $1$ to $5$, at $h = 2^{-j}$ for $j = 2, \ldots, 20$. (a) $M(h) / \sqrt h$ against $j$, with the prediction $\sqrt{2 \log(1/h)}$ as a dashed curve. (b) The quotient $M(h) / g(h)$. For $10 \le j \le 18$ all values lie between $0.93$ and $1.23$.
:::

::: example ex:bpth-disjoint (How slow is the limit?)
Take the $n = 1/h$ disjoint steps only. The largest $\lvert \text{step} \rvert / \sqrt h$ is at most $x$ with the probability $(1 - 2 \, \mathbb{P}(Z > x))^n$. This is $\frac12$ at $x = 4.972$ for $n = 2^{20}$, against the prediction $\sqrt{2 \log n} = 5.266$. The quotient is $0.944$, close to the $0.933$ in the last row of the table in @sec:bpth-opening. For $n = 2^{100}$ the quotient is still $0.983$. The error decreases only like $\log \log n / \log n$ (@exr:bpth-median). For $h = 2^{-16}$ and overlapping windows, the Go test finds quotients between $0.952$ and $1.147$ on $100$ paths with $2^{20}$ steps.
:::

There are random times at which the path moves as fast as $g$ along a sequence $h \downarrow 0$ (@exr:bpth-levy1948). At a fixed time it is slower, and the next section says how fast it is there.

::: check chk:bpth-modulus
1. Compute $g(10^{-6})$, and compare it with the typical size $10^{-3}$ of the increment.
2. Why does the theorem imply that no path of $B$, outside of a null event, is Hölder continuous of order $\frac12$ on $[0, 1]$?
3. Which step of the proof uses independent increments, and which one uses the continuity of the path?
:::
