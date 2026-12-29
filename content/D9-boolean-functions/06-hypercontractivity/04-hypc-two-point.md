---
title: The two-point inequality
---

For general exponents the proof starts again with one bit. A function on $\{-1, 1\}$ is $f = a + b x$, and $T_\rho f = a + \rho b x$. Its $r$-norm is the mean over the two points:
$$ \lVert a + b x \rVert_r = \Big( \frac{\lvert a + b \rvert^r + \lvert a - b \rvert^r}{2} \Big)^{1/r} . $$
Take $p = 2$, $q = 4$ and $f = 1 + x$, with the values $2$ and $0$. Then $\lVert f \rVert_2 = \sqrt{2} \approx 1.414$. For $\rho = 1/\sqrt{3}$ the values of $T_\rho f$ are $1.577$ and $0.423$, and $\lVert T_\rho f \rVert_4 \approx 1.328$. For $\rho = 0.7$ the values are $1.7$ and $0.3$, and $\lVert T_\rho f \rVert_4 \approx 1.430$, which is too large. In this section, $\rho^* = \sqrt{(p - 1)/(q - 1)}$, the number that separates the two cases.

::: theorem thm:hypc-two-point (The two-point inequality) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $1 < p < q < \infty$, let $a$ and $b$ be real numbers, and let $x$ be a uniform sign.

1. If $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$, then $\lVert a + \rho b x \rVert_q \le \lVert a + b x \rVert_p$. Equality holds if $b = 0$.
2. If $\rho > \sqrt{(p - 1)/(q - 1)}$, then $\lVert 1 + \rho \varepsilon x \rVert_q > \lVert 1 + \varepsilon x \rVert_p$ for all small $\varepsilon > 0$.
:::

This is the **two-point inequality**. The values $a + b$ and $a - b$ may have any signs, and the theorem covers each such case. The proof has four steps.

1. Reduce to $\rho = \rho^*$, $a = 1$ and $b = \varepsilon$ with $0 < \varepsilon < 1$.
2. For $1 < p < q \le 2$, expand both sides in powers of $\varepsilon^2$, and compare the series term by term.
3. For $2 \le p < q$, pass to the conjugate exponents, which lie in $(1, 2]$, by duality.
4. For $p < 2 < q$, write $\rho^*$ as a product of two correlations, one for $(p, 2)$ and one for $(2, q)$.

::: proof
*Step 1.* Fix $a$ and $b$, and let $\varphi(t) = \lVert a + t b x \rVert_q$. By Minkowski's inequality (@thm:lsp-minkowski), $\varphi$ is convex: for $0 \le \lambda \le 1$, $a + ((1 - \lambda) s + \lambda t) b x$ is the sum of $(1 - \lambda)(a + s b x)$ and $\lambda (a + t b x)$. Since $-x$ has the law of $x$, $\varphi(-t) = \varphi(t)$. For $0 \le s \le t$ with $t > 0$, write $s = \lambda t + (1 - \lambda)(-t)$ with $\lambda = (1 + s/t)/2$. Then $\varphi(s) \le \lambda \varphi(t) + (1 - \lambda) \varphi(-t) = \varphi(t)$. So $\varphi$ is nondecreasing on $[0, \infty)$, and it is enough to prove part 1 for $\rho = \rho^*$.

If $b = 0$, both sides are $\lvert a \rvert$. If $a = 0$, the left side is $\rho \lvert b \rvert$ and the right side is $\lvert b \rvert$, and $\rho^* < 1$. So let $a \ne 0$ and $b \ne 0$. Both sides change by the factor $\lvert c \rvert$ if $a$ and $b$ are multiplied by $c$. With $c = 1/a$ we may take $a = 1$ and $b = \varepsilon \ne 0$. If $\varepsilon < 0$, replace $x$ by $-x$, which does not change the law. So let $\varepsilon > 0$.

Let $\varepsilon > 1$ and $\delta = 1/\varepsilon < 1$. The values of $\lvert \delta + x \rvert$ are $1 + \delta$ and $1 - \delta$, the values of $1 + \delta x$, so $\lVert 1 + \varepsilon x \rVert_p = \varepsilon \lVert \delta + x \rVert_p = \varepsilon \lVert 1 + \delta x \rVert_p$. On the left side, $\lVert 1 + \rho \varepsilon x \rVert_q = \varepsilon \lVert \delta + \rho x \rVert_q$. Now compare $\delta + \rho x$ with $1 + \rho \delta x$ at the two points, for $0 \le \rho \le 1$:
$$ \begin{aligned} (1 + \rho \delta) - (\delta + \rho) &= (1 - \rho)(1 - \delta) \ge 0 , \\ (1 - \rho \delta) - \lvert \delta - \rho \rvert &= \min\big( (1 + \rho)(1 - \delta), (1 - \rho)(1 + \delta) \big) \ge 0 . \end{aligned} $$
So $\lvert \delta + \rho x \rvert \le \lvert 1 + \rho \delta x \rvert$ at both points, and the case $\delta < 1$ gives $\lVert \delta + \rho x \rVert_q \le \lVert 1 + \rho \delta x \rVert_q \le \lVert 1 + \delta x \rVert_p$. Multiply by $\varepsilon$. For $\varepsilon = 1$, both sides are continuous in $\varepsilon$, so the inequality for $\varepsilon < 1$ passes to the limit. So it is enough to treat $0 < \varepsilon < 1$.

*Step 2.* Let $1 < p < q \le 2$ and $0 < \varepsilon < 1$. For $r > 0$ and $0 \le t < 1$ the binomial series (@thm:binomial-series) gives
$$ \frac{(1 + t)^r + (1 - t)^r}{2} = \sum_{k \ge 0} \binom{r}{2k} t^{2k} , $$
since the odd terms cancel. The cited theorem is for rational $r$, and we need it for real $r$. If $r$ is a natural number, it is the binomial theorem. Otherwise the series converges for $\lvert x \rvert < 1$ by @lem:ps-binomial-radius. The first step of the proof of the cited theorem holds for real $r$, so the sum $S(x)$ has $(1 + x) S'(x) = r S(x)$ on $(-1, 1)$. By @eq:elem-xr-derivative, $S(x) (1 + x)^{-r}$ has the derivative $0$, and its value at $0$ is $1$. So $S(x) = (1 + x)^r$. For $1 < r \le 2$ and $k \ge 1$,
$$ \binom{r}{2k} = \frac{r (r - 1)}{(2k)!} \prod_{j=2}^{2k-1} (r - j) = \frac{r (r - 1)}{(2k)!} \prod_{j=2}^{2k-1} (j - r) \ge 0 , $$
since the product has $2k - 2$ factors, an even number, and each $j - r \ge 0$. Put $A = \sum_{k \ge 1} \binom{p}{2k} \varepsilon^{2k}$ and $B = \sum_{k \ge 1} \binom{q}{2k} (\rho^* \varepsilon)^{2k}$. Then $A, B \ge 0$, $\lVert 1 + \varepsilon x \rVert_p^p = 1 + A$ and $\lVert 1 + \rho^* \varepsilon x \rVert_q^q = 1 + B$. We must show $(1 + B)^{p/q} \le 1 + A$.

For $0 < \theta \le 1$ and $s \ge 0$, $(1 + s)^\theta \le 1 + \theta s$: the difference $1 + \theta s - (1 + s)^\theta$ is $0$ at $s = 0$ and has the derivative $\theta (1 - (1 + s)^{\theta - 1}) \ge 0$. With $\theta = p/q$, it is enough to show $\frac{p}{q} B \le A$, and we compare the terms of the two series. For $k = 1$, with $\binom{r}{2} = r (r - 1)/2$,
$$ \frac{p}{q} \binom{q}{2} \rho^{*2} = \frac{p}{q} \cdot \frac{q (q - 1)}{2} \cdot \frac{p - 1}{q - 1} = \binom{p}{2} . $$
For $k \ge 2$, insert the product formula and $\rho^{*2k} = (p - 1)^k / (q - 1)^k$, and cancel $p (p - 1)/(2k)!$. The term inequality becomes
$$ \frac{\prod_{j=2}^{2k-1} (j - q)}{(q - 1)^{k-1}} \le \frac{\prod_{j=2}^{2k-1} (j - p)}{(p - 1)^{k-1}} , \quad \text{that is,} \quad \prod_{j=2}^{2k-1} \frac{j - q}{\sqrt{q - 1}} \le \prod_{j=2}^{2k-1} \frac{j - p}{\sqrt{p - 1}} , $$
since there are $2k - 2$ factors. For $j \ge 2$ the function $r \mapsto (j - r)/\sqrt{r - 1}$ is at least $0$ and nonincreasing on $(1, 2]$: its numerator decreases and is at least $0$, and its denominator increases. Since $p < q$, each factor on the left is at most the matching factor on the right, and all factors are at least $0$. Sum over $k$.

*Step 3.* Let $2 \le p < q$, and write $T$ for $T_{\rho^*}$ on one bit. The conjugate exponents $p' = p/(p - 1)$ and $q' = q/(q - 1)$ satisfy $1 < q' < p' \le 2$ and
$$ \frac{q' - 1}{p' - 1} = \frac{1/(q - 1)}{1/(p - 1)} = \frac{p - 1}{q - 1} = \rho^{*2} . $$
So Steps 1 and 2 for the pair $q' < p'$ give $\lVert T g \rVert_{p'} \le \lVert g \rVert_{q'}$ for each $g = c + d x$. Let $F = T f$ with $f = a + b x$, and let $F \ne 0$. Put $g = \operatorname{sgn}(F) \lvert F \rvert^{q-1} / \lVert F \rVert_q^{q-1}$, a function on one bit. Since $(q - 1) q' = q$, we have $\mathbb{E}[F g] = \lVert F \rVert_q$ and $\lVert g \rVert_{q'} = 1$. The mean of $(a + \rho^* b x)(c + d x)$ is $a c + \rho^* b d$, so $\mathbb{E}[(T f) g] = \mathbb{E}[f \, T g]$. By Hölder's inequality (@thm:lsp-holder),
$$ \lVert F \rVert_q = \mathbb{E}[f \, T g] \le \lVert f \rVert_p \, \lVert T g \rVert_{p'} \le \lVert f \rVert_p \, \lVert g \rVert_{q'} = \lVert f \rVert_p . $$
If $F = 0$, there is nothing to prove.

*Step 4.* Let $1 < p < 2 < q$. Put $\rho_1 = \sqrt{p - 1}$, the number $\rho^*$ of the pair $(p, 2)$, and $\rho_2 = 1/\sqrt{q - 1}$, the number of the pair $(2, q)$. Then $\rho^* = \rho_2 \rho_1$, and $T_{\rho^*} f = T_{\rho_2} (T_{\rho_1} f)$ by @prop:nstb-noise-operator. Step 3 for $(2, q)$ and Steps 1 and 2 for $(p, 2)$ give
$$ \lVert T_{\rho^*} f \rVert_q = \lVert T_{\rho_2} (T_{\rho_1} f) \rVert_q \le \lVert T_{\rho_1} f \rVert_2 \le \lVert f \rVert_p . $$
The three cases $q \le 2$, $p \ge 2$ and $p < 2 < q$ cover all pairs, and part 1 is proved.

*Part 2.* For $r > 1$ and $t \to 0$, the series of Step 2 gives $\lVert 1 + t x \rVert_r^r = 1 + \frac{r (r - 1)}{2} t^2 + O(t^4)$, so $\lVert 1 + t x \rVert_r = 1 + \frac{r - 1}{2} t^2 + O(t^4)$. Hence
$$ \lVert 1 + \rho \varepsilon x \rVert_q - \lVert 1 + \varepsilon x \rVert_p = \frac{(q - 1) \rho^2 - (p - 1)}{2} \, \varepsilon^2 + O(\varepsilon^4) , $$
and the coefficient of $\varepsilon^2$ is positive when $\rho > \rho^*$.
:::

@fig:hypc-two-point shows the three cases for $p = 2$ and $q = 4$. The curve of $\rho^* = 1/\sqrt{3}$ starts flat at the height $1$, since the terms in $\varepsilon^2$ cancel, as in the case $k = 1$ of Step 2. A larger $\rho$ fails near $\varepsilon = 0$, where $f$ is close to a constant. So small perturbations of constants decide the exact range of $\rho$.

::: figure fig:hypc-two-point {fig=d9-hypc-two-point width=0.85}
The ratio $\lVert 1 + \rho \varepsilon x \rVert_4 / \lVert 1 + \varepsilon x \rVert_2$ as a function of $\varepsilon \ge 0$, for $\rho = 0.5$, $\rho = 1/\sqrt{3}$ and $\rho = 0.7$. The two-point inequality says that the ratio is at most $1$. For $\rho = 1/\sqrt{3}$ the difference from $1$ is of order $\varepsilon^4$ near $\varepsilon = 0$. For $\rho = 0.7$ it rises above $1$ near $0$. For large $\varepsilon$ each ratio tends to $\rho$.
:::

::: remark rem:hypc-endpoints (End points)
For $p = 1$ the formula gives $\rho^* = 0$, and no $\rho > 0$ works for $q > 1$: for $0 \le \varepsilon \le 1$, $\lVert 1 + \varepsilon x \rVert_1 = 1$, while $\lVert 1 + \rho \varepsilon x \rVert_q = 1 + \frac{q - 1}{2} \rho^2 \varepsilon^2 + O(\varepsilon^4) > 1$ for small $\varepsilon$. For $q = \infty$ and $\rho > 0$, $\lVert 1 + \rho \varepsilon x \rVert_\infty = 1 + \rho \varepsilon$, while $\lVert 1 + \varepsilon x \rVert_p = 1 + O(\varepsilon^2)$, so again only $\rho = 0$ works. For $1 < p = q < \infty$ every $0 \le \rho \le 1$ works, on any number of bits, by @thm:hypc-main.
:::

::: check chk:hypc-two-point

1. Compute $\lVert 1 + x \rVert_2$ and $\lVert 1 + x/\sqrt{3} \rVert_4$, and check the numbers of the first paragraph.
2. Find $\rho^*$ for $(p, q) = (\frac{3}{2}, 3)$, and the two factors $\rho_1$ and $\rho_2$ of Step 4.
3. Show that $\binom{r}{4} \ge 0$ for $1 < r \le 2$, from the formula $\binom{r}{4} = r (r - 1)(r - 2)(r - 3)/24$.
:::
