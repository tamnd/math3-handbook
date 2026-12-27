---
title: Quantiles
---

A sample quantile is not a function of finitely many means. It is still nearly a mean, by a look at the empirical distribution function $F_n(x) = P_n \mathbf{1}\{X \le x\}$ near the quantile.

For $0 < p < 1$ the sample quantile is $\hat q = \inf \{ x : F_n(x) \ge p \}$. This is the value with the rank $\lceil np \rceil$ in the ordered sample. We have $\hat q \le x$ if and only if $F_n(x) \ge p$. Let $F(q) = p$. Near $q$ the function $F_n$ has almost the slope $f(q) = F'(q)$. So if $F_n(q)$ is too small by the amount $p - F_n(q)$, we must go to the right by about this amount divided by $f(q)$ (@fig:dlth-quantile-expansion).

::: theorem thm:dlth-bahadur (Bahadur representation) {lean="none: Mathlib has no sample quantiles"}
Let $X_1, X_2, \ldots$ be independent with the distribution function $F$. Let $F(q) = p$ with $0 < p < 1$, and let $F$ have at the point $q$ a derivative $f(q) > 0$. Let $p_n \in (0, 1)$ with $\sqrt n \, (p_n - p) \to 0$, and let $\hat q_n = \inf \{ x : F_n(x) \ge p_n \}$. Then
$$ \hat q_n = q + \frac{p - F_n(q)}{f(q)} + o_P \big( n^{-1/2} \big) . $$ {#eq:dlth-bahadur}
:::

::: proof
Let $A_n = \sqrt n \, (\hat q_n - q)$ and $B_n = \sqrt n \, (p - F_n(q))/f(q)$. For a real $t$ let $q_t = q + t/\sqrt n$ and
$$ Z_n(t) = \frac{\sqrt n \, \big( F(q_t) - F_n(q_t) \big)}{f(q)} , \qquad t_n = \frac{\sqrt n \, \big( F(q_t) - p_n \big)}{f(q)} . $$
Then $A_n \le t$ if and only if $F_n(q_t) \ge p_n$, that is, if and only if $Z_n(t) \le t_n$. The derivative at $q$ gives $t_n \to t$.

*One value of $t$.* The difference $f(q) \, (B_n - Z_n(t))/\sqrt n$ is the mean of $n$ independent terms $\pm(\mathbf{1}\{X_i \in J\} - P(X_i \in J))$, where $J$ is the interval between $q$ and $q_t$. So $B_n - Z_n(t)$ has the mean $0$ and a variance of at most $\lvert F(q_t) - F(q) \rvert/f(q)^2 \to 0$. Hence $B_n - Z_n(t) = o_P(1)$. For each $\varepsilon > 0$ this gives
$$ \begin{aligned} P(A_n \le t , \; B_n \ge t + \varepsilon) &\le P(B_n - Z_n(t) \ge t + \varepsilon - t_n) \to 0 , \\ P(A_n \ge t + \varepsilon , \; B_n \le t) &\to 0 . \end{aligned} $$ {#eq:dlth-ghosh}
For the second line let $s = t + \frac\varepsilon2$. The event lies in $\{ Z_n(s) > s_n , \; B_n \le t \}$, and $s_n - t \to \frac\varepsilon2$.

*All values.* $B_n$ converges in law, so $B_n = O_P(1)$. Let $\eta > 0$, and let $M$ be a multiple of $\varepsilon$ with $P(\lvert B_n \rvert \ge M) \le \eta$ for all $n$. Suppose $\lvert B_n \rvert < M$ and $\lvert A_n - B_n \rvert > 2 \varepsilon$. Let $j \varepsilon \le B_n < (j + 1) \varepsilon$ with an integer $j$. Then $A_n \ge (j + 2) \varepsilon$ or $A_n \le (j - 1) \varepsilon$. This is one of finitely many events of the form @eq:dlth-ghosh. So $\limsup P(\lvert A_n - B_n \rvert > 2 \varepsilon) \le \eta$, for every $\eta > 0$.
:::

This is the **Bahadur representation** of the sample quantile. An error $o_P(n^{-1/2})$ from the derivative at one point is due to J. K. Ghosh [@ghosh1971]. Bahadur proved more under stronger conditions. If $F$ has a bounded second derivative near $q$ and $f(q) > 0$, then with probability $1$ the error in @eq:dlth-bahadur is $O(n^{-3/4} (\ln n)^{3/4})$ [@bahadur1966]. We state this rate without a proof.

The freedom in $p_n$ covers all usual definitions of a sample quantile. The two middle values of a sample of even size satisfy @eq:dlth-bahadur with $p = \frac12$, and so does their mean.

::: figure fig:dlth-quantile-expansion {fig=p7-dlth-quantile-expansion width=0.85}
The empirical distribution function (steps) of $40$ values from $N(0, 1)$ near the quartile $q = 0.6745$, and the distribution function $\Phi$ (thin curve). The dashed line starts at the point $(q, F_n(q))$ and has the slope $f(q)$. It meets the height $p = 0.75$ close to the sample quantile $\hat q$.
:::

::: corollary cor:dlth-quantiles (Several quantiles) {lean="none: rests on thm:dlth-bahadur"}
Let $0 < p_1 < \cdots < p_m < 1$, let $F(q_i) = p_i$, and let $F$ have a derivative $f(q_i) > 0$ at each $q_i$. Then the vector with the entries $\sqrt n \, (\hat q_i - q_i)$ converges in law to $N(0, C)$ with
$$ C_{ij} = \frac{p_i (1 - p_j)}{f(q_i) f(q_j)} \qquad \text{for } i \le j . $$ {#eq:dlth-quantile-covariance}
:::

::: proof
By @eq:dlth-bahadur each $\hat q_i$ is asymptotically linear with the function $g_i(x) = (p_i - \mathbf{1}\{x \le q_i\})/f(q_i)$. So the vector is asymptotically linear with $(g_1, \ldots, g_m)$. For $i \le j$ the covariance of the two indicators is $p_i - p_i p_j$.
:::

For $m = 1$ this proves @prop:sdist-quantile-asymptotic, with a derivative at the one point $q$ and no density near it.

::: example ex:dlth-quartiles (The quartile range as an estimate of sigma)
The quartiles of $N(\mu, \sigma^2)$ are $\mu \pm 0.6745 \sigma$, so the quartile range $\hat q_{3/4} - \hat q_{1/4}$ divided by $1.349$ estimates $\sigma$. The density at the quartiles is $0.3178/\sigma$. By @eq:dlth-quantile-covariance the variances of the two limits are $\frac{3}{16} \sigma^2/0.3178^2$ each, and the covariance is $\frac{1}{16} \sigma^2/0.3178^2$. So the limit law of the quartile range has the variance $\frac14 \sigma^2/0.3178^2$. After the division by $1.349^2$ this is $1.360 \, \sigma^2$.

For the sample standard deviation $S$ the variance of the limit is $\frac12 \sigma^2$, by @thm:dlth-delta and $\operatorname{Var} (X - \mu)^2 = 2 \sigma^4$. The ratio is $0.368$. For normal data the quartile range with $n$ values is as good as $S$ with about $0.37 n$ values. In return, wrong values in less than a quarter of the data cannot carry it to infinity.
:::

::: check chk:dlth-quantiles
1. Find the variance of the limit law of $\sqrt n \, \hat q$ for the median of the uniform law on $(0, 1)$.
2. Let $F(x) = \frac12$ for all $x$ in $[1, 2]$. Why has the sample median no limit then?
3. In which step of the proof is $f(q) > 0$ needed?
:::
