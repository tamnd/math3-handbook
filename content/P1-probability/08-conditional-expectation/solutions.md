---
title: Solutions
---

## Check yourself

::: answer chk:ce-discrete
1. Given $X = 0$, the last two tosses decide $Y$, so $Y$ has the values 0, 1, 2 with the probabilities $\frac14, \frac12, \frac14$. Given $Y = 3$, the joint probabilities are $\mathbb{P}(X = 1, Y = 3) = \frac12 \cdot \frac14 = \frac18$ and $\mathbb{P}(X = 2, Y = 3) = \frac14 \cdot \frac12 = \frac18$, so $X$ is 1 or 2 with the probabilities $\frac12$ each.
2. The six pairs $(1, 6), \ldots, (6, 1)$ have the sum 7 and equal probabilities, so $p_{X \mid S}(x \mid 7) = \frac16$ for $x = 1, \ldots, 6$, and $\mathbb{E}[X \mid S = 7] = 3.5$.
3. No. The sum over $y$ is 1 for each $x$, but the sum over $x$ need not be. In @fig:ce-table, $p_{Y \mid X}(0 \mid x)$ is $\frac14, 0, 0$ for $x = 0, 1, 2$, with the sum $\frac14$.
:::

::: answer chk:ce-densities
1. $f_X(x) = \int_0^x 2 \, dy = 2x$ for $0 < x < 1$. So $f_{Y \mid X}(y \mid x) = \frac{2}{2x} = \frac1x$ for $0 < y < x$: given $X = x$, the variable $Y$ is uniform on $(0, x)$, and $\mathbb{E}[Y \mid X = x] = \frac x2$.
2. $f_{X,Y}(x, y) = f_X(x) f_{Y \mid X}(y \mid x) = \frac1x$ for $0 < y < x < 1$. Then $f_Y(y) = \int_y^1 \frac{dx}{x} = -\ln y$ for $0 < y < 1$.
3. $\mathbb{P}(K = 1) = \int_0^1 p \, dp = \frac12$ and $\mathbb{P}(K = 0) = \int_0^1 (1 - p) \, dp = \frac12$.
:::

::: answer chk:ce-tower
1. $\mathbb{E}[XY] = \mathbb{E}[\mathbb{E}[XY \mid X]] = \mathbb{E}[X \, \mathbb{E}[Y \mid X]] = \mathbb{E}[X(X + 1)]$. Here $X$ is binomial with $n = 2$ and $p = \frac12$, so $\mathbb{E}[X] = 1$ and $\mathbb{E}[X^2] = \frac12 + 1 = \frac32$. So $\mathbb{E}[XY] = \frac52$.
2. Given $N = n$, the mean of the sales is $20n$, so $\mathbb{E}[\text{sales}] = \mathbb{E}[20N] = 1000$ euros.
3. By linearity and the tower rule, $\mathbb{E}[Y - \mathbb{E}[Y \mid X]] = \mathbb{E}[Y] - \mathbb{E}[\mathbb{E}[Y \mid X]] = \mathbb{E}[Y] - \mathbb{E}[Y] = 0$.
:::

::: answer chk:ce-variance
1. Soil A: the mean is 3 and the squared deviations are 1, 0, 0, 1, so the variance is $\frac12$. Soil B: the mean is 6 and the squared deviations are 4, 1, 1, 4, so the variance is $\frac52$. Soil C: the mean is 9 and the squared deviations are 9, 1, 1, 9, so the variance is 5. The within part is $\frac13 (\frac12 + \frac52 + 5) = \frac83$. The between part is $\frac13 (9 + 0 + 9) = 6$. The twelve squared deviations from 6 add up to 104, so the total is $\frac{104}{12} = \frac{26}{3} = \frac83 + 6$.
2. $\mathbb{E}[Y \mid X] = \frac X2$ and $\operatorname{Var}(Y \mid X) = \frac{X^2}{12}$. So $\operatorname{Var}(Y) = \mathbb{E}[\frac{X^2}{12}] + \operatorname{Var}(\frac X2) = \frac{1}{36} + \frac{1}{48} = \frac{7}{144}$.
3. For independent $X$ and $Y$, $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$ is constant, so its variance is 0. The equality holds only when $\operatorname{Var}(Y) = 0$, that is, when $Y$ is constant with the probability 1.
:::

::: answer chk:ce-best-predictor
1. The best predictor is $\mathbb{E}[Y \mid X] = X + 1$. Its mean square error is $\mathbb{E}[\operatorname{Var}(Y \mid X)] = \frac12$, because the last two tosses have the variance $\frac12$ whatever $X$ is.
2. $\mathbb{E}[Y \mid X = 2] = 0.5 \cdot 2 = 1$, with the mean square error $1 - 0.25 = 0.75$. By symmetry $\mathbb{E}[X \mid Y = 2] = 1$ too.
3. The best linear predictor is the best one in the smaller family of functions $a + bX$. In the disc, $\operatorname{Cov}(X, Y) = 0$, so the best linear predictor is the constant $\mathbb{E}[Y] = \frac{4}{3\pi}$, with the error $\operatorname{Var}(Y) \approx 0.0699$. The curve $\frac12 \sqrt{1 - x^2}$ has the error $\frac{1}{16} = 0.0625$.
:::

::: answer chk:ce-general
1. For $B = \{x\}$, property 2 says $\mathbb{E}[Y \mathbf{1}_{\{X = x\}}] = g(x) \, p_X(x)$. Divide by $p_X(x) > 0$: $g(x) = \mathbb{E}[Y \mathbf{1}_{\{X = x\}}] / \mathbb{P}(X = x) = \mathbb{E}[Y \mid X = x]$.
2. The map $x \mapsto x^3$ has the continuous inverse $t \mapsto t^{1/3}$, so the functions of $X$ and the functions of $X^3$ are the same, and so are the events $\{X \in B\}$ and $\{X^3 \in B'\}$. The map $x \mapsto x^2$ loses the sign. For $X = \pm 1$ with the probabilities $\frac12$ and $Y = X$, $\mathbb{E}[Y \mid X] = X$ but $\mathbb{E}[Y \mid X^2] = 0$.
3. The band has the probability $\frac{1}{4\pi} \cdot 2\pi \int_{-\varepsilon}^{\varepsilon} \cos \varphi \, d\varphi = \sin \varepsilon$. The two wedges have the probability $\frac{1}{4\pi} \cdot 4\varepsilon \int_{-\pi/2}^{\pi/2} \cos \varphi \, d\varphi = \frac{2\varepsilon}{\pi}$.
:::

::: answer chk:ce-random-sums
1. The takings are $2N$, with the mean 60 euros and the variance $4 \cdot 25 = 100$. With 2 or 3 euros, $\mu = 2.5$ and $\sigma^2 = 0.25$, so @thm:wald-identity gives the mean $30 \cdot 2.5 = 75$ and the variance $30 \cdot 0.25 + 6.25 \cdot 25 = 163.75$.
2. Let $N$ be the toss of the first head, a stopping time with $\mathbb{E}[N] = 2$. The number of tails is $S = X_1 + \cdots + X_N$, and Wald's identity gives $\mathbb{E}[S] = 2 \cdot \frac12 = 1$.
3. To know that toss $n$ comes right before the first head, we must see toss $n + 1$. The event $\{N = n\}$ is not decided by $X_1, \ldots, X_n$.
:::

## Exercises

::: solution exr:ce-table
1. The row $x = 0$ has the sum 0.4, so $p_{Y \mid X}(\cdot \mid 0)$ gives $\frac14, \frac12, \frac14$ to $y = 0, 1, 2$. The row $x = 1$ has the sum 0.6, so $p_{Y \mid X}(\cdot \mid 1)$ gives $\frac13, \frac16, \frac12$.
2. $\mathbb{E}[Y \mid X = 0] = \frac12 + 2 \cdot \frac14 = 1$ and $\mathbb{E}[Y \mid X = 1] = \frac16 + 2 \cdot \frac12 = \frac76$. So $\mathbb{E}[Y \mid X] = 1 + \frac X6$. The tower rule gives $0.4 \cdot 1 + 0.6 \cdot \frac76 = 1.1$, and directly $\mathbb{E}[Y] = 0.3 + 2 \cdot 0.4 = 1.1$.
3. The column $y = 2$ has the sum 0.4, so $p_{X \mid Y}(0 \mid 2) = \frac14$ and $p_{X \mid Y}(1 \mid 2) = \frac34$.
4. No: the two conditional laws in part 1 differ. For example, $\mathbb{P}(X = 0, Y = 0) = 0.1$, but $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 0) = 0.4 \cdot 0.3 = 0.12$.
:::

::: solution exr:ce-density
1. $f_X(x) = \int_0^1 (x + y) \, dy = x + \frac12$, so $f_{Y \mid X}(y \mid x) = \frac{x + y}{x + 1/2}$ for $0 \le y \le 1$.
2. $\mathbb{E}[Y \mid X = x] = \frac{\int_0^1 y(x + y) \, dy}{x + 1/2} = \frac{x/2 + 1/3}{x + 1/2} = \frac{3x + 2}{6x + 3}$. The tower rule gives $\int_0^1 (\frac x2 + \frac13) \, dx = \frac14 + \frac13 = \frac{7}{12}$. Directly, $f_Y(y) = y + \frac12$ and $\mathbb{E}[Y] = \frac13 + \frac14 = \frac{7}{12}$.
3. $\mathbb{P}(Y > \frac12 \mid X = 0) = \int_{1/2}^1 2y \, dy = \frac34$ and $\mathbb{P}(Y > \frac12 \mid X = 1) = \frac23 \int_{1/2}^1 (1 + y) \, dy = \frac23 \cdot \frac78 = \frac{7}{12}$.
:::

::: solution exr:ce-dice
1. $X_2$ is independent of $X_1$, so $\mathbb{E}[S \mid X_1] = X_1 + \mathbb{E}[X_2] = X_1 + \frac72$, and $\operatorname{Var}(S \mid X_1) = \operatorname{Var}(X_2) = \frac{35}{12}$.
2. The pairs $(3, 6), (4, 5), (5, 4), (6, 3)$ have the sum 9 and equal probabilities. So given $S = 9$, $X_1$ is uniform on $\{3, 4, 5, 6\}$.
3. The pairs $(X_1, X_2)$ and $(X_2, X_1)$ have the same joint law, and $S$ is the same function of both. So $X_1$ and $X_2$ have the same conditional law given $S = s$, and the same conditional mean. Then $2 \, \mathbb{E}[X_1 \mid S] = \mathbb{E}[X_1 + X_2 \mid S] = S$.
:::

::: solution exr:ce-two-heads
1. If the first toss is a tail, we start again after one toss: the mean is $1 + m$. If the first two tosses are heads, $T = 2$. If they are head, tail, we start again after two tosses: the mean is $2 + m$. These cases have the probabilities $\frac12, \frac14, \frac14$. So $m = \frac12 + \frac m2 + \frac12 + \frac12 + \frac m4$, so $\frac m4 = \frac32$ and $m = 6$.
2. The pairs of tosses $(1, 2), (3, 4), \ldots$ are independent, and each pair is two heads with the probability $\frac14$. If $T > 2k$, then none of the first $k$ pairs is two heads, so $\mathbb{P}(T > 2k) \le (\frac34)^k$. By @prop:tail-formula, $\mathbb{E}[T] = \sum_{n \ge 0} \mathbb{P}(T > n) \le 2 \sum_{k \ge 0} (\frac34)^k = 8$.
3. Wait for the first head (mean 2), then for the first tail (mean 2 more): the mean is 4. For head, head, a tail after a head loses the progress; for head, tail, a second head keeps it.
4. With $q = 1 - p$, the same argument gives $m = q(1 + m) + 2p^2 + pq(2 + m)$. Then $m(1 - q - pq) = q + 2p^2 + 2pq = 1 + p$, and $1 - q - pq = p^2$. So $\mathbb{E}[T] = \frac{1 + p}{p^2}$, which is 6 for $p = \frac12$.
:::

::: solution exr:ce-normal-regression
1. In standard units, $x = \frac{189 - 175}{7} = 2$, so the son has the mean $175 + 0.5 \cdot 2 \cdot 7 = 182$ cm. The conditional standard deviation is $7 \sqrt{1 - 0.25} \approx 6.06$ cm.
2. $\mathbb{P}(Y > 189 \mid X = 189) = 1 - \Phi\big(\frac{7}{6.06}\big) \approx 1 - \Phi(1.15) \approx 0.125$.
3. The law is symmetric in $X$ and $Y$, so the father has the mean 182 cm too.
4. The two regression lines $y - 175 = 0.5(x - 175)$ and $x - 175 = 0.5(y - 175)$ are different lines, and both pull towards the mean, because $|\rho| < 1$. The spread of the heights stays the same, because the conditional laws have their own spread.
:::

::: solution exr:ce-binning-sim
1. The event $\{a \le X < b\}$ has the probability $\frac2\pi \int_a^b \sqrt{1 - x^2} \, dx$. And $\mathbb{E}[Y \mathbf{1}_{\{a \le X < b\}}] = \frac2\pi \int_a^b \int_0^{\sqrt{1 - x^2}} y \, dy \, dx = \frac2\pi \int_a^b \frac{1 - x^2}{2} \, dx$. Divide the second by the first. This is `BinExact` in the package.
2. With the seed of the tests, the largest error against `BinExact` is about 0.05 for $10^3$ points and about 0.002 for $10^5$ points. Each bin mean is a mean of independent terms, so its standard deviation is $\sigma / \sqrt{\text{count}}$ by @thm:variance-of-sum. A hundred times more points gives errors about ten times smaller; this seed was a little lucky.
3. A bin has about a fifth of the points, so the errors grow by about $\sqrt 5$, to about 0.01. The largest error against `BinExact` falls in a middle bin, where $Y$ spreads most. Against the curve at the centre of the bin, the end bins are worst, because the curve is steep there.
4. Bin by `y`, with `j := int(y * float64(k))` for $0 \le y < 1$, and add `math.Abs(x)` to `sum[j]`. Given $Y = y$, the variable $X$ is uniform on $(-\sqrt{1 - y^2}, \sqrt{1 - y^2})$, so $|X|$ is uniform on $(0, \sqrt{1 - y^2})$ and $\mathbb{E}[\,|X| \mid Y = y] = \frac12 \sqrt{1 - y^2}$. It is the same function as before, because the half disc of the points $(|X|, Y)$ does not change when we swap the axes.
:::

::: solution exr:ce-lean-tower
The theorem in Mathlib is

```lean
theorem MeasureTheory.integral_condExp (hm : m ≤ m₀) [hμm : SigmaFinite (μ.trim hm)] :
    ∫ x, (μ[f | m]) x ∂μ = ∫ x, f x ∂μ
```

A probability measure is finite, so its restriction to `m` is finite and so σ-finite; Lean finds this instance. The proof is one line:

```lean
  exact integral_condExp hm
```

The theorem needs no integrability of `Y`: when `Y` is not integrable, both sides are 0 by the conventions of Mathlib.
:::

::: solution exr:ce-prediction
1. Write $\mu_X, \mu_Y$ for the means. For a fixed $b$, the best $a$ is the mean of $Y - bX$ by @exr:exp-best-constant, so $a = \mu_Y - b \mu_X$. Then the error is $\mathbb{E}[((Y - \mu_Y) - b(X - \mu_X))^2] = \operatorname{Var}(Y) - 2b \operatorname{Cov}(X, Y) + b^2 \operatorname{Var}(X)$. This quadratic in $b$ is smallest at $b = \operatorname{Cov}(X, Y) / \operatorname{Var}(X)$, with the value $\operatorname{Var}(Y) - \operatorname{Cov}(X, Y)^2 / \operatorname{Var}(X) = \operatorname{Var}(Y)(1 - \rho^2)$.
2. The tower rule gives $\mu_Y = \alpha + \beta \mu_X$. With @prop:ce-take-out, $\mathbb{E}[XY] = \mathbb{E}[X(\alpha + \beta X)] = \alpha \mu_X + \beta \mathbb{E}[X^2]$. Subtract $\mu_X \mu_Y = \alpha \mu_X + \beta \mu_X^2$: $\operatorname{Cov}(X, Y) = \beta \operatorname{Var}(X)$. So $\beta = b$ and $\alpha = a$.
3. $\mathbb{E}[Y \mid X] = X + 1$ is linear, so by part 2 the best linear predictor is $1 + X$. Check: $\operatorname{Cov}(X, Y) = \operatorname{Var}(X) = \frac12$, so $b = 1$ and $a = 2 - 1 = 1$.
:::

::: solution exr:ce-poisson-split
1. $\mathbb{P}(K = k, L = l) = \mathbb{P}(N = k + l) \binom{k + l}{k} p^k q^l = e^{-\lambda} \frac{\lambda^{k + l}}{(k + l)!} \cdot \frac{(k + l)!}{k! \, l!} p^k q^l$. Write $e^{-\lambda} = e^{-p\lambda} e^{-q\lambda}$ to get the formula. It is a product of a function of $k$ and a function of $l$, so $K$ and $L$ are independent and Poisson with the means $p\lambda$ and $q\lambda$.
2. Given $N = n$, $K$ is binomial with $n$ and $p$, so $\mathbb{E}[K \mid N] = pN$. And $N = K + L$ with $L$ independent of $K$, so $\mathbb{E}[N \mid K] = K + q\lambda$.
:::

::: solution exr:ce-general-check
1. Let $B$ be a Borel set. The event $\{W \in B\}$ is the union of $\{U \le \frac12\}$, if $\frac12 \in B$, and of $\{U > \frac12, U \in B\}$. On the second event $g(W) = W = U$, so the two sides of property 2 agree there. On the first event, $\mathbb{E}[U \mathbf{1}_{\{U \le 1/2\}}] = \int_0^{1/2} u \, du = \frac18$ and $\mathbb{E}[g(W) \mathbf{1}_{\{U \le 1/2\}}] = \frac14 \cdot \frac12 = \frac18$.
2. Yes. $\mathbb{P}(W = 0.7) = \mathbb{P}(U = 0.7) = 0$, so $\tilde g(W) = g(W)$ with the probability 1, and the means in property 2 do not change.
3. No. The set $B = \{\frac12\}$ gives $\frac18 = g(\frac12) \cdot \frac12$, so $g(\frac12) = \frac14$ is forced, because $\mathbb{P}(W = \frac12) = \frac12 > 0$.
:::

::: solution exr:ce-variance-zero
1. Let $g(x) = \mathbb{E}[Y \mid X = x]$. In the discrete case, $\mathbb{E}[\operatorname{Var}(Y \mid X)] = \sum_x p_X(x) \sum_y (y - g(x))^2 p_{Y \mid X}(y \mid x) = \sum_{x, y} (y - g(x))^2 p_{X,Y}(x, y) = \mathbb{E}[(Y - g(X))^2]$. With a density, replace the sums by integrals. This is the tower rule for $h(X, Y) = (Y - g(X))^2$.
2. By @thm:total-variance, the equality holds exactly when $\mathbb{E}[\operatorname{Var}(Y \mid X)] = 0$, that is, when $\mathbb{E}[(Y - \mathbb{E}[Y \mid X])^2] = 0$ by part 1. A nonnegative variable has the mean 0 only when it is 0 with the probability 1, by @thm:markov-inequality.
:::

::: hint exr:ce-slice-limit
Write $\mathbb{P}(Y \le y, \, x \le X \le x + h) = \int_x^{x + h} F(s) \, ds$ and $\mathbb{P}(x \le X \le x + h) = \int_x^{x + h} f_X(s) \, ds$. Divide both by $h$. By continuity at $x$, the two quotients tend to $F(x)$ and $f_X(x) > 0$, and $\frac{F(x)}{f_X(x)} = \int_{-\infty}^{y} \frac{f(x, t)}{f_X(x)} \, dt$.
:::

::: hint exr:ce-random-sum-variance
1. For the Poisson law, $\mathbb{E}[N] = \operatorname{Var}(N) = \lambda$, so @thm:wald-identity gives $\lambda \sigma^2 + \mu^2 \lambda = \lambda \, \mathbb{E}[X_1^2]$.
2. $\{N = n\}$ is the event that $X_1 = \cdots = X_{n-1} = 0$ and $X_n = 1$. The sum of the first $N$ indicators counts the heads up to the first head, so $S = 1$ and $\operatorname{Var}(S) = 0$. With $\mu = \frac12$, $\sigma^2 = \frac14$, $\mathbb{E}[N] = 2$ and $\operatorname{Var}(N) = 2$, the formula gives $\frac12 + \frac12 = 1$.
3. The proof uses that, given $N = n$, the terms keep their law. Here, given $N = n$, the first $n$ terms are fixed.
:::

::: hint exr:ce-wald-proof
1. $\{N \ge i\}$ is the complement of $\{N \le i - 1\}$, which is decided by $X_1, \ldots, X_{i-1}$. These are independent of $X_i$.
2. By part 1, $\mathbb{E}[X_i \mathbf{1}_{\{N \ge i\}}] = \mu \, \mathbb{P}(N \ge i)$. Add over $i \le m$ and use @prop:tail-formula: $\sum_{i \ge 1} \mathbb{P}(N \ge i) = \mathbb{E}[N]$.
3. $\min(N, m)$ is a bounded stopping time, so $\mathbb{E}[X_1 + \cdots + X_{\min(N, m)}] = \mu \, \mathbb{E}[\min(N, m)]$. Both sides increase with $m$. On the right, the limit is $\mu \, \mathbb{E}[N]$ by the tail formula. On the left, the sums increase to $S$, and the means converge to $\mathbb{E}[S]$ by the monotone convergence theorem, which N6 proves.
:::

::: hint exr:ce-mean-independence
1. This is @prop:independent-conditioning.
2. $\mathbb{E}[XY] = \mathbb{E}[X \, \mathbb{E}[Y \mid X]] = \mathbb{E}[X] \, \mathbb{E}[Y]$ by @prop:ce-take-out.
3. $\operatorname{Cov}(X, X^2) = \mathbb{E}[X^3] - 0 = 0$, but $\mathbb{E}[Y \mid X] = X^2$ is not constant. Given $Y = 1$, $X = \pm 1$ with the probabilities $\frac12$, and given $Y = 0$, $X = 0$. So $\mathbb{E}[X \mid Y] = 0 = \mathbb{E}[X]$, and $X$ is mean independent of $Y$.
4. In that example $\mathbb{E}[Y \mid X] = 0 = \mathbb{E}[Y]$, but $\mathbb{P}(X = 0, Y = 0) = \frac13 \ne \frac13 \cdot \frac13$.
:::

::: hint exr:ce-conditional-jensen
1. For each $x$ with $p_X(x) > 0$, apply @thm:jensen to a variable with the law $p_{Y \mid X}(\cdot \mid x)$. Its mean is $g(x) = \mathbb{E}[Y \mid X = x]$, so $\varphi(g(x)) \le \mathbb{E}[\varphi(Y) \mid X = x]$.
2. Take $\varphi(t) = t^2$ and $\varphi(t) = |t|$, and take expectations with the tower rule.
3. $\mathbb{E}[Y \mid X]$ is the foot of the perpendicular from $Y$ in @fig:ce-projection, so its length $\sqrt{\mathbb{E}[\mathbb{E}[Y \mid X]^2]}$ is at most the length of $Y$.
:::

::: hint exr:ce-borel-kolmogorov
1. A small rectangle of angles has the area $\cos \varphi \, d\lambda \, d\varphi$, and the sphere has the area $4\pi$.
2. Given $|\Phi| < \varepsilon$, the variable $\Lambda$ has the density $\frac{1}{\sin \varepsilon} \int_{-\varepsilon}^{\varepsilon} \frac{\cos \varphi}{4\pi} \, d\varphi = \frac{1}{2\pi}$. It is uniform for each $\varepsilon$.
3. Given $|\Lambda| < \varepsilon$, the variable $\Phi$ has the density $\frac12 \cos \varphi$ for each $\varepsilon$, with more weight near the equator.
4. After the turn, the wedges become two lunes around the new equator, thin at the old poles. They shrink to the same circle as the band, with a different width along it.
5. A latitude device gives the band and the uniform law; a longitude device gives the wedges and the density $\frac12 \cos \varphi$.
:::
