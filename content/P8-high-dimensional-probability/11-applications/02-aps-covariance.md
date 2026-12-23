---
title: Covariance of a sub-Gaussian vector
---

We compare the tail of each projection of $X$ with its own size. Suppose that for a number $K \ge 1$
$$ \big\lVert \langle X, x \rangle \big\rVert_{\psi_2} \le K \, \big( \mathbb{E} \langle X, x \rangle^2 \big)^{1/2} \qquad \text{for all } x \in \mathbb{R}^n . $$ {#eq:aps-relative}
This does not change if we replace $X$ by $BX$ with a matrix $B$. A Gaussian vector with the mean $0$ has $K = \sqrt{8/3}$ for every $\Sigma$. If $X$ is isotropic, @eq:aps-relative says $\lVert X \rVert_{\psi_2} \le K$. By @prop:sgv-norm no number $K < 1$ is possible for $X \ne 0$.

::: theorem thm:aps-covariance (Covariance of a sub-Gaussian vector) {lean="none: not in Mathlib"}
Let $X$ satisfy @eq:aps-relative, and let $\Sigma_N$ be the matrix @eq:aps-sample. For each $t \ge 0$, with a probability of at least $1 - 2e^{-t^2}$,
$$ \lVert \Sigma_N - \Sigma \rVert \le 8 K^2 \max\big( \sqrt a, a \big) \, \lVert \Sigma \rVert , \qquad a = \frac{n \log 9 + t^2}{N} . $$ {#eq:aps-covariance-tail}
There is a constant $C$ with
$$ \mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le C K^2 \Big( \sqrt{\frac nN} + \frac nN \Big) \lVert \Sigma \rVert . $$ {#eq:aps-covariance}
:::

::: proof
If $\Sigma = 0$, then $X = 0$ almost surely, and there is nothing to prove. Let $\Sigma \ne 0$, and let $E$ be its range, of the dimension $k \le n$.

*Step 1: an isotropic vector.* For $x$ in a basis of $E^\perp$ we have $\mathbb{E} \langle X, x \rangle^2 = \langle \Sigma x, x \rangle = 0$. So $X \in E$ almost surely. On $E$ the matrix $\Sigma$ has only positive eigenvalues (@thm:spectral-real). Let $Z = \Sigma^{-1/2} X$ and $Z_i = \Sigma^{-1/2} X_i$ in $E$, and $S_N = \frac1N \sum_i Z_i Z_i^{\mathsf T}$. Then $\mathbb{E} \langle Z, x \rangle^2 = 1$ and $\lVert \langle Z, x \rangle \rVert_{\psi_2} \le K$ for unit vectors $x \in E$. Since $\Sigma_N - \Sigma = \Sigma^{1/2} (S_N - I) \Sigma^{1/2}$ on $E$,
$$ \lVert \Sigma_N - \Sigma \rVert \le \lVert \Sigma \rVert \, \lVert S_N - I \rVert . $$ {#eq:aps-reduction}

*Step 2: one direction.* Fix a unit vector $x \in E$. The variables $\langle Z_i, x \rangle^2$ have $\psi_1$ norms of at most $K^2$ (@lem:sgv-product) and the mean $1$. The centred variables have $\psi_1$ norms of at most $2K^2$ (@sec:sgv-psi1). By @eq:sgv-bernstein-weights with the weights $\frac1N$
$$ \mathbb{P}\big( \lvert \langle (S_N - I) x, x \rangle \rvert \ge u \big) \le 2 \exp\Big( - N \min\Big( \frac{u^2}{16 K^4} , \frac{u}{4 K^2} \Big) \Big) . $$
For $u = 4K^2 \max(\sqrt a, a)$ both numbers in the minimum are at least $a$, so the bound is at most $2e^{-Na}$.

*Step 3: all directions.* Let $\mathcal{N}$ be a $\frac14$-net of the unit sphere of $E$ with at most $9^k \le 9^n$ points (@prop:rmn-volume). By @eq:rmn-net-symmetric $\lVert S_N - I \rVert \le 2 \max_{x \in \mathcal{N}} \lvert \langle (S_N - I) x, x \rangle \rvert$. The union bound gives
$$ \mathbb{P}\big( \lVert S_N - I \rVert \ge 2u \big) \le 9^n \cdot 2 e^{-Na} = 2 e^{-t^2} , $$
and with @eq:aps-reduction this is @eq:aps-covariance-tail.

*Step 4: the mean.* By $\max(\sqrt a, a) \le \sqrt a + a$, the variable $Y = \lVert S_N - I \rVert / (8K^2)$ satisfies $\mathbb{P}(Y > f(t)) \le 2e^{-t^2}$ for
$$ f(t) = \sqrt{\frac{n \log 9}{N}} + \frac{t}{\sqrt N} + \frac{n \log 9 + t^2}{N} . $$
So $\mathbb{E} Y \le f(0) + \int_0^\infty 2e^{-t^2} f'(t) \, dt = f(0) + \sqrt{\frac{\pi}{N}} + \frac2N$. The right side is at most $3.26 \sqrt{n/N} + 4.2 \, n/N$, and $C = 34$ is enough.
:::

For a fixed accuracy $\eta \le 1$, a sample of the order $K^4 n / \eta^2$ is enough. A Gaussian vector needs this order in $n$ and $\eta$.

::: proposition prop:aps-covariance-lower (The order is right) {lean="none: not in Mathlib"}
Let $X$ be a standard Gaussian vector in $\mathbb{R}^n$. There is a universal constant $c > 0$ such that for all $n \ge 1$ and $N \ge 1$
$$ \mathbb{E} \lVert \Sigma_N - I \rVert \ge c \, \Big( \sqrt{\frac nN} + \frac nN \Big) . $$ {#eq:aps-covariance-lower}
:::

The proof is @exr:aps-lower. For other matrices $\Sigma$ the number $n$ can be much too large, see @sec:aps-components.

::: example ex:aps-gaussian (A Gaussian vector in $\mathbb{R}^{100}$)
Let $n = 100$. For $N = 1{,}000$ the bound @eq:aps-covariance with $C = 34$ is $37.7$, which says nothing. For Gaussian vectors @thm:gcp-gaussian-matrix is much sharper. The matrix with the rows $X_i$ has all its singular values between $\sqrt N - \sqrt n - \tau$ and $\sqrt N + \sqrt n + \tau$ with a probability of at least $1 - 2e^{-\tau^2/2}$. So with $\delta = \sqrt{n/N} + \tau/\sqrt N \le 1$
$$ \lVert \Sigma_N - I \rVert \le 2\delta + \delta^2 $$ {#eq:aps-gaussian}
with this probability. For $\tau = 0$ the right side would be $0.73$ for $N = 1{,}000$ and $0.21$ for $N = 10{,}000$. One sample of each size gave the errors $0.68$ and $0.20$.
:::

In @fig:aps-covariance the mean error for three dimensions is between $0.65$ and $1$ times $2\sqrt{n/N} + n/N$. On the two logarithmic scales the lines have nearly the slope $-\frac12$ for large $N$: a hundred times more samples for one more digit.

::: figure fig:aps-covariance {fig=p8-aps-covariance width=0.75}
The error $\lVert \Sigma_N - I \rVert$ for standard Gaussian vectors in the dimensions $n = 10$, $40$ and $160$, from bottom to top, against $N$. Both scales are logarithmic. The dots are means of $10$ samples. The lines are $2\sqrt{n/N} + n/N$.
:::

::: check chk:aps-covariance
1. Which number of the theorem depends on the choice of a $\frac14$-net?
2. Let $X$ be uniform on $\{-1, 1\}^n$. Which $K$ can you use?
3. Suppose that we know only $\lVert X \rVert_{\psi_2} \le K$, and not @eq:aps-relative. Which bound for $\mathbb{E} \lVert \Sigma_N - \Sigma \rVert$ do Steps 2 to 4 give?
:::
