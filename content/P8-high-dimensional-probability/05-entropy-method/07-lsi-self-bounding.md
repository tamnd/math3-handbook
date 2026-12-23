---
title: Functions that bound themselves
---

For the longest increasing chain @thm:lsi-bounded-differences with $c_i = 1$ gives a window of the order $\sqrt n$. But by @eq:lsi-chain the standard deviation is at most $\sqrt{\mathbb{E}L_n}$, which is much smaller. Here the changes $Z - Z_i$ are $1$ only for a few points. The next inequality for the entropy keeps all changes, and it does not replace them by a maximum.

::: theorem thm:lsi-modified (Modified logarithmic Sobolev inequality) {lean="none: rests on thm:lsi-tensorization"}
Let $Z = f(X)$, and for each $i$ let $Z_i$ be a real measurable function of the coordinates $X_j$ with $j \ne i$. Put $\phi(u) = e^u - 1 - u$. If $\lambda \in \mathbb{R}$ and $\mathbb{E} e^{\lambda Z} < \infty$, then
$$ \operatorname{Ent}(e^{\lambda Z}) \le \sum_{i=1}^n \mathbb{E}\big[ e^{\lambda Z} \phi\big( -\lambda (Z - Z_i) \big) \big] . $$ {#eq:lsi-modified}
:::

The idea is the one of @eq:lsi-leave-out: the variance is the least mean of $(Y - u)^2$, and the entropy is the least mean of a similar expression.

::: proof
Let $Y \ge 0$ have the mean $m > 0$, and let $u > 0$. Then
$$ \mathbb{E}\Big[ Y \log \frac Yu - Y + u \Big] = \operatorname{Ent}(Y) + m \log \frac mu - m + u \ge \operatorname{Ent}(Y) , $$ {#eq:lsi-entropy-least}
because $\log \frac um \le \frac um - 1$. Use this for the mean over $X_i$, with $Y = e^{\lambda Z}$ and $u = e^{\lambda Z_i}$. The variable on the left becomes
$$ e^{\lambda Z} \lambda (Z - Z_i) - e^{\lambda Z} + e^{\lambda Z_i} = e^{\lambda Z} \phi\big( -\lambda(Z - Z_i) \big) . $$
Take means and sum with @thm:lsi-tensorization.
:::

::: definition def:lsi-self-bounding (Self-bounding function)
A measurable function $f \ge 0$ on $S_1 \times \cdots \times S_n$ is a **self-bounding function** if there are measurable functions $f_i$, where $f_i$ does not depend on $x_i$, such that for all $x$
$$ 0 \le f(x) - f_i(x) \le 1 \quad (i = 1, \ldots, n) , \qquad \sum_{i=1}^n \big( f(x) - f_i(x) \big) \le f(x) . $$ {#eq:lsi-self-bounding}
:::

If $x$ and $y$ differ in one coordinate, then $f(x) \le f_i(x) + 1 = f_i(y) + 1 \le f(y) + 1$. So a self-bounding function is bounded. The length $L_n$ is one, by @eq:lsi-chain. Another one is the number of different values among $x_1, \ldots, x_n$. If we leave out $x_i$, this number falls by $1$ if $x_i$ occurs only once, and otherwise it does not change.

::: theorem thm:lsi-self-bounding (Tails of a self-bounding function) {lean="none: rests on thm:lsi-modified"}
Let $f$ be self-bounding, $Z = f(X)$ and $m = \mathbb{E}Z > 0$. Then for all $\lambda \in \mathbb{R}$
$$ \log \mathbb{E} e^{\lambda(Z - m)} \le m \big( e^\lambda - 1 - \lambda \big) . $$ {#eq:lsi-poisson-mgf}
With $h(u) = (1 + u) \log(1 + u) - u$ for $u \ge -1$,
$$ \mathbb{P}(Z \ge m + t) \le e^{-m h(t/m)} \quad (t \ge 0) , \qquad \mathbb{P}(Z \le m - t) \le e^{-m h(-t/m)} \le e^{-t^2/(2m)} \quad (0 \le t \le m) . $$ {#eq:lsi-self-bounding-tails}
:::

The right side of @eq:lsi-poisson-mgf is the logarithm of the same mean for a Poisson variable with the mean $m$. So the tails of $Z$ satisfy the bounds that hold for this Poisson variable.

::: proof
The function $\phi$ is convex with $\phi(0) = 0$, so $\phi(-\lambda u) \le u \, \phi(-\lambda)$ for $0 \le u \le 1$. With $Z_i = f_i(X)$, @thm:lsi-modified and the second part of @eq:lsi-self-bounding give
$$ \operatorname{Ent}(e^{\lambda Z}) \le \phi(-\lambda) \, \mathbb{E}\Big[ e^{\lambda Z} \sum_{i=1}^n (Z - Z_i) \Big] \le \phi(-\lambda) \, \mathbb{E}[Z e^{\lambda Z}] . $$
Let $G(\lambda) = \log \mathbb{E} e^{\lambda Z}$. By @eq:lsi-herbst-identity, division by $\mathbb{E} e^{\lambda Z}$ gives $\lambda G' - G \le \phi(-\lambda) G'$. Since $\lambda - \phi(-\lambda) = 1 - e^{-\lambda}$, this is
$$ (1 - e^{-\lambda}) G'(\lambda) \le G(\lambda) . $$ {#eq:lsi-self-bounding-ode}
For the Poisson law we have $G(\lambda) = m(e^\lambda - 1)$ and equality. So we compare with this function. For $\lambda \ne 0$
$$ \frac{d}{d\lambda} \, \frac{G(\lambda)}{e^\lambda - 1} = \frac{e^\lambda \big( (1 - e^{-\lambda}) G'(\lambda) - G(\lambda) \big)}{(e^\lambda - 1)^2} \le 0 . $$
The quotient tends to $G'(0) = m$ for $\lambda \to 0$. So it is at most $m$ for $\lambda > 0$ and at least $m$ for $\lambda < 0$, where the denominator $e^\lambda - 1$ is negative. In both cases $G(\lambda) \le m(e^\lambda - 1)$, which is @eq:lsi-poisson-mgf.

Now use Chernoff's bound. For the upper tail take $\lambda = \log(1 + \frac tm)$. For the lower tail and $t < m$ take $\lambda = \log(1 - \frac tm)$, and for $t = m$ let $\lambda \to -\infty$. The exponents are $-m h(\pm \frac tm)$. From the power series of the logarithm $h(-u) = \sum_{k \ge 2} \frac{u^k}{k(k-1)} \ge \frac{u^2}2$ for $0 \le u \le 1$.
:::

By @eq:sgv-h-lower the upper tail is at most $\exp\big( -\frac{t^2}{2m + 2t/3} \big)$.

::: example ex:lsi-chain-tails (The longest increasing chain again)
For $n = 10^4$ take $m = 192.3$, the mean of the samples. The bounds in @eq:lsi-self-bounding-tails are $0.025$ at $m - 36.4$ and at $m + 38.9$. The convex distance gave a window from $58.1$ below to $67.5$ above the median (@sec:tcd-limits). The order $n^{1/4}$ is the same, and the true order is $n^{1/6}$ (@thm:tcd-bdj). @fig:lsi-self-bounding shows the case $n = 1{,}000$.
:::

::: figure fig:lsi-self-bounding {fig=p8-lsi-self-bounding width=0.9 panels=1}
Tails of the length $L_n$ for $n = 1{,}000$ points, on a logarithmic scale. Solid: the shares of $20{,}000$ samples with $L_n \le x$ (left of the mean) and with $L_n \ge x$ (right of the mean). Dashed: the bounds of @eq:lsi-self-bounding-tails with the mean $58.2$ of the samples.
:::

The entropy method also treats suprema of sums. The next theorem has the form of Bennett's inequality, with the variance and the mean of the supremum in the place of the variance. We state it without a proof.

::: theorem thm:lsi-bousquet (Bousquet's inequality) {lean="none: not in Mathlib; the statement is quoted"}
Let $X_1, \ldots, X_n$ be independent with the same law, and let $\mathcal{F}$ be a countable set of measurable functions with $\mathbb{E}f(X_1) = 0$ and $f \le 1$. Let $\sigma^2 < \infty$ be at least the variance of $f(X_1)$ for each $f \in \mathcal{F}$. Put $Z = \sup_{f \in \mathcal{F}} \sum_{i=1}^n f(X_i)$ and $v = n\sigma^2 + 2\mathbb{E}Z$, with $v > 0$. Then for $t \ge 0$
$$ \mathbb{P}(Z \ge \mathbb{E}Z + t) \le e^{-v h(t/v)} . $$ {#eq:lsi-bousquet}
:::

This is the main theorem of [@bousquet2002]. The proof in [@boucheron2013, Chapter 12] uses the entropy method. For one function $f$ we have $\mathbb{E}Z = 0$, and the theorem is Bennett's inequality.

::: check chk:lsi-self-bounding
1. Show that a sum of independent variables with values in $[0, 1]$ is self-bounding. Which tail bound do you get?
2. Is the largest of $n$ numbers in $[0, 1]$ a self-bounding function?
:::
