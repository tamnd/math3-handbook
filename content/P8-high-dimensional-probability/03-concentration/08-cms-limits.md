---
title: Where concentration fails
---

The theorems need three things: a high dimension or a small Lipschitz constant, a law with light tails, and a Lipschitz function. Without one of them the conclusion can be false.

::: example ex:cms-low-dimension (The dimension is low)
On the sphere $S^2$ in $\mathbb{R}^3$ let $f(\xi) = \xi_1$. By the theorem of Archimedes $f(\theta)$ is uniform on $[-1, 1]$. Its standard deviation is $\frac1{\sqrt3} = 0.58$, and no value is preferred. @thm:cms-sphere is true here, but it says nothing. With $n = 3$ and $c = \frac1{9\pi^2}$ the bound $2e^{-cnt^2}$ is above $1$ for all $t < 4.5$, and the whole sphere has the diameter $2$.
:::

::: example ex:cms-heavy (The law has a heavy tail)
Let $X = (X_1, \ldots, X_n)$ have independent coordinates with $\mathbb{P}(X_i > t) = t^{-p}$ for $t \ge 1$, where $p > 2$. The variance is finite. The function $f(x) = \max_i x_i$ is $1$-Lipschitz. For $s > 0$ and $n$ so large that $sn^{1/p} \ge 1$,
$$ \mathbb{P}\big( \max_i X_i \le sn^{1/p} \big) = \Big( 1 - \frac{s^{-p}}n \Big)^n \to e^{-s^{-p}} \qquad (n \to \infty) . $$ {#eq:cms-heavy}
The limit is a continuous and increasing function of $s$. So the maximum is spread over a range of the order $n^{1/p}$, and there is no bound for its fluctuations that does not depend on $n$. For the Gaussian law the fluctuations are bounded (@ex:cms-maximum).
:::

::: example ex:cms-not-lipschitz (The function is not Lipschitz)
The function $f(x) = 1$ for $x_1 > 0$ and $f(x) = 0$ for $x_1 \le 0$ takes each value with the probability $\frac12$ under $\gamma^n$, for every $n$. The function $\sin(kx_1)$ is smooth, but its Lipschitz constant is $k$. For large $k$ its values under $\gamma^n$ are spread over $[-1, 1]$.

The function $f(x) = \lvert x \rvert^2$ is not Lipschitz on $\mathbb{R}^n$, because its gradient $2x$ is not bounded. Its variance under $\gamma^n$ is $2n$, so its fluctuations grow with $n$. They are still small against the mean $n$. Near the sphere $\lvert x \rvert = \sqrt n$, where almost all of the measure is, the gradient has the length $2\sqrt n$, and this explains the order. @exr:cms-average-lipschitz makes this idea precise.
:::

## The norms of a Gaussian vector

For $1 \le p < \infty$ let $\lVert x \rVert_p = (\sum \lvert x_i \rvert^p)^{1/p}$, and let $\lVert x \rVert_\infty = \max_i \lvert x_i \rvert$. All these norms are Lipschitz functions, but their constants and their means depend on $p$. Put $\frac1p = 0$ for $p = \infty$.

::: proposition prop:cms-lp (The norms of a Gaussian vector) {lean="none: it needs the Gaussian concentration inequality"}
Let $1 \le p \le \infty$, and let $L_p = n^{1/p - 1/2}$ for $p \le 2$ and $L_p = 1$ for $p \ge 2$.

1. $L_p$ is the least Lipschitz constant of $\lVert \cdot \rVert_p$ on $\mathbb{R}^n$. So $\mathbb{P}\big( \big\lvert \lVert g \rVert_p - \mathbb{E} \lVert g \rVert_p \big\rvert \ge t \big) \le 2\exp\big( -\frac{2t^2}{\pi^2L_p^2} \big)$ for all $t \ge 0$.
2. For $p < \infty$ and a variable $Z$ with the law $N(0, 1)$, $\sqrt{2/\pi} \, n^{1/p} \le \mathbb{E} \lVert g \rVert_p \le (\mathbb{E} \lvert Z \rvert^p)^{1/p} \, n^{1/p}$.
3. For $p < \infty$ and $\varepsilon \ge 0$, let $q = \min(1, \frac2p)$. Then
$$ \mathbb{P}\Big( \Big\lvert \frac{\lVert g \rVert_p}{\mathbb{E} \lVert g \rVert_p} - 1 \Big\rvert \ge \varepsilon \Big) \le 2 \exp\Big( -\frac{4\varepsilon^2n^q}{\pi^3} \Big) . $$ {#eq:cms-lp}
:::

::: proof
1. By the triangle inequality the least constant is the largest value of $\lVert x \rVert_p$ for $\lvert x \rvert = 1$. For $p \ge 2$ every coordinate has $\lvert x_i \rvert \le 1$, so $\sum \lvert x_i \rvert^p \le \sum x_i^2 = 1$ for $p < \infty$, and $\lVert x \rVert_\infty \le 1$. The vector $e_1$ gives $1$. For $p < 2$ Hölder's inequality (@thm:lsp-holder) with the exponents $\frac2p$ and $\frac2{2-p}$ gives $\sum \lvert x_i \rvert^p \le n^{1 - p/2}$. The vector $n^{-1/2}(1, \ldots, 1)$ gives equality. The tail is @thm:cms-gauss.

2. The function $u \mapsto u^{1/p}$ is concave on $(0, \infty)$, so Jensen's inequality gives $\mathbb{E} \lVert g \rVert_p \le (\mathbb{E} \sum \lvert g_i \rvert^p)^{1/p} = n^{1/p} (\mathbb{E} \lvert Z \rvert^p)^{1/p}$. For the lower bound use the convexity of $u \mapsto u^p$ for the mean of the $n$ numbers $\lvert g_i \rvert$. It gives $\frac1n \sum \lvert g_i \rvert \le (\frac1n \sum \lvert g_i \rvert^p)^{1/p}$, and $\mathbb{E} \lvert g_i \rvert = \sqrt{2/\pi}$.

3. Put $t = \varepsilon \, \mathbb{E} \lVert g \rVert_p \ge \varepsilon \sqrt{2/\pi} \, n^{1/p}$ in part 1. The exponent $\frac{2t^2}{\pi^2L_p^2}$ is at least $\frac{4\varepsilon^2}{\pi^3} n^{2/p} L_p^{-2}$, and $n^{2/p}L_p^{-2}$ is $n$ for $p \le 2$ and $n^{2/p}$ for $p \ge 2$.
:::

For $p \le 2$ the relative fluctuations have the order $n^{-1/2}$, as for the length. For $p > 2$ the proposition allows $n^{-1/p}$, which is larger. For $p = \infty$ the mean of the maximum has only the order $\sqrt{\log n}$, so the relative fluctuations are at most of the order $1/\sqrt{\log n}$. In dimension $1{,}000$ this is not small. @fig:cms-lp compares four norms.

::: figure fig:cms-lp {fig=p8-cms-lp width=0.9}
The norms $\lVert g \rVert_p$ of standard Gaussian vectors in $\mathbb{R}^{1000}$ for $p = 1$, $2$, $4$ and $\infty$, divided by their means: histograms of $20{,}000$ samples. The relative standard deviations are $0.024$, $0.022$, $0.029$ and $0.10$.
:::

For a fixed $p$ with $2 < p < \infty$ the theorem is not sharp. The central limit theorem for $\sum \lvert g_i \rvert^p$ shows that the relative fluctuations have the order $n^{-1/2}$ also there. The Lipschitz constant $1$ comes from the direction $e_1$, and a typical point has a much smaller gradient.

::: check chk:cms-limits
1. Is $\lVert x \rVert_1/\sqrt n$ a $1$-Lipschitz function on $\mathbb{R}^n$?
2. Let $n = 10^6$. Which bound does @eq:cms-lp give for $p = 1$ and $\varepsilon = \frac1{100}$?
3. Let $f$ be bounded and Lipschitz. Is there a bound for the fluctuations of $f(X)$ that does not depend on $n$ in @ex:cms-heavy?
:::
