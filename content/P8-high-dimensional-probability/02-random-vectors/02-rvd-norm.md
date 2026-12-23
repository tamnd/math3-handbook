---
title: The length of a vector
---

Let $X = (X_1, \ldots, X_n)$ have independent coordinates with $\mathbb{E}[X_i^2] = 1$. As before, $\mathbb{E} \lvert X \rvert^2 = n$. The variance of $\lvert X \rvert^2$ is at most $n \max_i \mathbb{E}[X_i^4]$, so Chebyshev's inequality already gives a shell of bounded thickness, with weak tails. Sub-Gaussian coordinates give a sub-Gaussian distance from the sphere of radius $\sqrt n$.

::: theorem thm:rvd-norm (The length of a random vector) {lean="none: the sub-Gaussian norm is not in Mathlib"}
Let $X_1, \ldots, X_n$ be independent random variables with $\mathbb{E}[X_i^2] = 1$ and $\lVert X_i \rVert_{\psi_2} \le K$ for each $i$. Then
$$ \big\lVert \lvert X \rvert - \sqrt n \big\rVert_{\psi_2} \le C K^2 . $$ {#eq:rvd-norm}
For every $t \ge 0$,
$$ \mathbb{P}\big( \big\lvert \lvert X \rvert - \sqrt n \big\rvert \ge t \big) \le 2 \exp\Big( - \frac{t^2}{25 K^4} \Big) . $$ {#eq:rvd-norm-tail}
:::

The coordinates need not have the same law or the mean $0$. The square $\lvert X \rvert^2$ is a sum of independent variables with only exponential tails, so Bernstein's inequality gives a bound with two regimes. Near the mean the exponent is quadratic in the deviation of $\lvert X \rvert^2$, and far from it the exponent is linear. The root repairs this: far from the mean, a deviation $t$ of the length needs a deviation of the order $t^2$ of the square. So the exponent is quadratic in $t$ in both regimes.

::: proof
First, $K \ge 1$. By @eq:sgv-attained and $e^x \ge 1 + x$, $2 \ge \mathbb{E} \exp(X_1^2/K^2) \ge 1 + 1/K^2$.

*The terms.* Let $Y_i = X_i^2 - 1$. These variables are independent with the mean $0$. By @lem:sgv-product $\lVert X_i^2 \rVert_{\psi_1} = \lVert X_i \rVert_{\psi_2}^2 \le K^2$, and the constant $1$ has the norm $1/\log 2 < 1.5$, because $e^{1/s} \le 2$ for $s \ge 1/\log 2$. The triangle inequality for the norm (@prop:sgv-psi1) and $K \ge 1$ give
$$ \lVert Y_i \rVert_{\psi_1} \le K^2 + 1.5 \le L , \qquad L = \tfrac52 K^2 . $$

*Bernstein's inequality.* Let $u \ge 0$. The bound of @thm:sgv-bernstein for $\sum Y_i$ at $nu$ has $S \le n L^2$ and $M \le L$. We use it for the $Y_i$ and for the $-Y_i$, and get
$$ \mathbb{P}\Big( \Big\lvert \frac{\lvert X \rvert^2}{n} - 1 \Big\rvert \ge u \Big) \le 2 \exp\Big( - n \min\Big( \frac{u^2}{4 L^2} , \frac{u}{2L} \Big) \Big) . $$ {#eq:rvd-square-tail}

*From the square to the length.* For $z \ge 0$ and $\delta \ge 0$, $\lvert z - 1 \rvert \ge \delta$ implies $\lvert z^2 - 1 \rvert \ge \max(\delta, \delta^2)$. In fact $\lvert z^2 - 1 \rvert = \lvert z - 1 \rvert (z + 1)$, and $z + 1$ is at least $1$ and at least $\lvert z - 1 \rvert$. Take $z = \lvert X \rvert / \sqrt n$ and $u = \max(\delta, \delta^2)$. Then $u^2 \ge \delta^2$ and $u \ge \delta^2$, and $4L^2 \ge 2L$ because $L \ge 1$. So the minimum in @eq:rvd-square-tail is at least $\delta^2 / (4L^2)$, and
$$ \mathbb{P}\big( \big\lvert \lvert X \rvert - \sqrt n \big\rvert \ge \delta \sqrt n \big) \le 2 \exp\Big( - \frac{n \delta^2}{4 L^2} \Big) = 2 \exp\Big( - \frac{n \delta^2}{25 K^4} \Big) . $$
With $\delta = t / \sqrt n$ this is @eq:rvd-norm-tail. The step from tails to the norm in @thm:sgv-equivalence, from (1) to (3), costs the factor $\sqrt3$. So @eq:rvd-norm holds with $C = 5 \sqrt3 < 9$.
:::

The bound has no $n$. For $K = \sqrt{8/3}$, the Gaussian case, the theorem gives the right order but not the right number: the standard deviation is below $1$, and the constant $C K^2$ is $23$. Chapter 5 proves $\mathbb{P}(\lvert g \rvert \ge \mathbb{E} \lvert g \rvert + t) \le e^{-t^2/2}$, with the best exponent. @fig:rvd-shell shows the densities for growing $n$. They move to the right and keep their width.

::: figure fig:rvd-shell {fig=p8-rvd-shell width=0.9}
The density of $\lvert g \rvert$ for a standard Gaussian vector in dimension $n = 1$, $3$, $10$, $30$ and $100$. From $n = 3$ on the curves have almost the same shape, near a normal density with the variance $\frac12$. The dots on the axis are the points $\sqrt n$.
:::

The theorem controls the mean and the variance too. If $Z = \lvert X \rvert - \sqrt n$ has the norm $k = \lVert Z \rVert_{\psi_2}$, then $\mathbb{E}[Z^2] \le k^2$, because $1 + \mathbb{E}[Z^2]/k^2 \le \mathbb{E} \exp(Z^2/k^2) \le 2$. So
$$ \sqrt n - C K^2 \le \mathbb{E} \lvert X \rvert \le \sqrt n , \qquad \operatorname{Var} \lvert X \rvert \le C K^4 . $$ {#eq:rvd-norm-mean}
The upper bound of the mean is Jensen's inequality, $\mathbb{E} \lvert X \rvert \le (\mathbb{E} \lvert X \rvert^2)^{1/2}$.

::: example ex:rvd-sparse (Why the bound must depend on K)
Let $X_i = 0$ with the probability $1 - p$ and $X_i = \pm p^{-1/2}$ with the probability $\frac p2$ each. Then $\mathbb{E}[X_i^2] = 1$, and $\lvert X \rvert^2 = N/p$ with the number $N$ of coordinates that are not $0$. For $p = \frac1n$ the law of $N$ is close to the Poisson law with the mean $1$. So $\lvert X \rvert = \sqrt{nN}$ is $0$ with a probability near $\frac1e$, and it is not close to $\sqrt n$. Here $K$ grows with $n$: the condition $1 - p + p \, e^{1/(p K^2)} \le 2$ gives $K^2 = n / \log(n + 1)$, and the right side of @eq:rvd-norm is larger than $\sqrt n$.
:::

::: check chk:rvd-norm
1. Let $X$ be uniform on $\{-1, 1\}^n$. What is $\lvert X \rvert - \sqrt n$, and what does the theorem say about it?
2. Which step of the proof fails if the coordinates are not independent?
3. The coordinates have $\mathbb{E}[X_i^2] = \sigma^2$ in place of $1$. What is the bound?
:::
