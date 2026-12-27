---
title: Regression by local polynomials
---

A kernel estimate is a local mean. For a regression function a local polynomial is better, above all at the ends of the interval.

The observations are
$$ Y_i = g(x_i) + e_i , \qquad x_i = \frac in , \qquad i = 1, \ldots, n . $$ {#eq:mnlb-regression}
The errors $e_i$ are independent with the mean $0$ and a variance of at most $\sigma^2$. The function $g$ on $[0, 1]$ is unknown.

Let $K$ be a kernel with $0 \le K \le k_1$ that is $0$ outside $[-1, 1]$, and let $K(u) \ge k_0 > 0$ for $\lvert u \rvert \le \frac12$. Fix a degree $l$, a point $x \in [0, 1]$ and a bandwidth $h$. Let $u_i = (x_i - x)/h$. We fit a polynomial $p$ of a degree at most $l$ by weighted least squares:
$$ \text{make} \quad \sum_{i=1}^n \big( Y_i - p(u_i) \big)^2 K(u_i) \quad \text{as small as possible.} $$ {#eq:mnlb-local-fit}
The **local polynomial estimator** is $\hat g(x) = p(0)$. For each point $x$ there is a new fit. For $l = 0$ it is a weighted mean of the observations near $x$, and for $l = 1$ it is a local line.

Let $U(u) = (1, u, \ldots, u^l)^{\mathsf T}$, and let
$$ B_x = \frac{1}{nh} \sum_{i=1}^n U(u_i) U(u_i)^{\mathsf T} K(u_i) . $$
The normal equations of least squares say that the vector $c$ of the coefficients of $p$ satisfies $B_x c = \frac{1}{nh} \sum_i U(u_i) K(u_i) Y_i$. So for an invertible $B_x$ the estimator is linear in the observations:
$$ \hat g(x) = \sum_{i=1}^n w_i Y_i , \qquad w_i = \frac{1}{nh} \, U(0)^{\mathsf T} B_x^{-1} U(u_i) K(u_i) . $$ {#eq:mnlb-weights}

::: lemma lem:mnlb-weights (The weights of a local polynomial) {lean="none: Mathlib has no weighted least squares fits"}
There are positive numbers $\lambda_0$, $c_0$ and $C$ that depend only on $l$ and $K$. For all $x \in [0, 1]$, $0 < h \le 1$ and $n$ with $nh \ge c_0$ the following holds:

1. The least eigenvalue of $B_x$ is at least $\lambda_0$.
2. $\sum_i w_i q(x_i) = q(x)$ for each polynomial $q$ of a degree at most $l$.
3. $w_i = 0$ for $\lvert x_i - x \rvert > h$. Further $\lvert w_i \rvert \le \frac{C}{nh}$ and $\sum_i \lvert w_i \rvert \le C$.
:::

::: proof
*Part 1.* Let $J = [0, \frac12]$ if $x \le \frac12$, and $J = [-\frac12, 0]$ otherwise. Since $h \le 1$, the points $x + hu$ with $u \in J$ lie in $[0, 1]$. So also near an end the design has points on one side of $x$. For a unit vector $v$ let $p_v(u) = v^{\mathsf T} U(u)$. This is a polynomial and not $0$. The number $\int_J p_v^2$ is continuous in $v$ and positive. So it has a minimum $\lambda_* > 0$ over all unit vectors $v$ and both intervals $J$.

Now we compare the integral with a sum. The numbers $u_i$ have the step $\delta = \frac{1}{nh}$. The intervals $[u_i - \delta, u_i]$ with $u_i \in J$ cover $J$, up to a piece at its right end that is shorter than $\delta$. For $\lvert u \rvert \le 1$ we have $\lvert U(u) \rvert^2 \le l + 1$ and $\lvert U'(u) \rvert^2 \le (l + 1)^3$. So $p_v^2 \le l + 1$, and the derivative of $p_v^2$ is at most $2 (l + 1)^2$ in absolute value. There are at most $\frac{1}{2\delta} + 1$ intervals. For $\delta \le 1$ this gives
$$ \begin{aligned} \int_J p_v^2 &\le \sum_{u_i \in J} \big( \delta p_v(u_i)^2 + 2 (l + 1)^2 \delta^2 \big) + (l + 1) \delta \\ &\le \delta \sum_{u_i \in J} p_v(u_i)^2 + 4 (l + 1)^2 \delta . \end{aligned} $$
Since $K \ge k_0$ on $J$, we get $v^{\mathsf T} B_x v = \delta \sum_i p_v(u_i)^2 K(u_i) \ge k_0 \big( \lambda_* - \frac{4(l + 1)^2}{nh} \big)$. With $c_0 = \max \big( 1, 8 (l + 1)^2/\lambda_* \big)$ this is at least $\lambda_0 = \frac12 k_0 \lambda_*$.

*Part 2.* Write $q(x + hu) = U(u)^{\mathsf T} c$, so $q(x) = U(0)^{\mathsf T} c$. Then
$$ \sum_i w_i q(x_i) = U(0)^{\mathsf T} B_x^{-1} \Big( \frac{1}{nh} \sum_i U(u_i) K(u_i) U(u_i)^{\mathsf T} \Big) c = U(0)^{\mathsf T} c . $$

*Part 3.* If $\lvert u_i \rvert > 1$, then $K(u_i) = 0$. In the other case $\lvert w_i \rvert \le \frac{1}{nh} \cdot \frac{1}{\lambda_0} \sqrt{l + 1} \, k_1$, because $\lvert U(0) \rvert = 1$ and the matrix $B_x^{-1}$ has a norm of at most $\frac{1}{\lambda_0}$. At most $2nh + 1 \le 3nh$ design points have $\lvert u_i \rvert \le 1$. So $C = 3 k_1 \sqrt{l + 1}/\lambda_0$ is enough for both bounds.
:::

::: theorem thm:mnlb-local-polynomial (Upper bound for regression) {lean="none: Mathlib has no weighted least squares fits"}
Let $g \in \Sigma(\beta, L)$ on $[0, 1]$, and let the degree $l$ be the largest integer that is strictly smaller than $\beta$. With the numbers of @lem:mnlb-weights, for all $x \in [0, 1]$, $h \le 1$ and $nh \ge c_0$
$$ E \big( \hat g(x) - g(x) \big)^2 \le C^2 \Big( \frac{L^2}{(l!)^2} h^{2\beta} + \frac{\sigma^2}{nh} \Big) . $$ {#eq:mnlb-local-bound}
For $h = n^{-1/(2\beta + 1)}$ the right side has the order $n^{-2\beta/(2\beta + 1)}$, uniformly in $g$ and $x$. The condition is $n^{2\beta/(2\beta + 1)} \ge c_0$.
:::

::: proof
Let $q$ be Taylor's polynomial of $g$ at $x$ with the degree $l$, so $q(x) = g(x)$. By part 2 the bias is $\sum_i w_i \big( g(x_i) - q(x_i) \big)$. Only terms with $\lvert x_i - x \rvert \le h$ count. By @eq:mnlb-taylor the bias is at most $\frac{L}{l!} h^\beta \sum_i \lvert w_i \rvert \le \frac{CL}{l!} h^\beta$ in absolute value. The variance is at most $\sigma^2 \sum_i w_i^2 \le \sigma^2 \max_i \lvert w_i \rvert \sum_i \lvert w_i \rvert \le \frac{\sigma^2 C^2}{nh}$.
:::

The proof has no special case for $x = 0$ or $x = 1$. But a local mean, the case $l = 0$, has a problem there (@fig:mnlb-endpoint).

::: example ex:mnlb-endpoint (The left end)
Let $g(x) = (1 + x)^2$, so $g(0) = 1$. Give equal weights to the points in $[0, h]$, and let $n$ be so large that sums are integrals. The mean of the observations at $x = 0$ has the expected value $\frac1h \int_0^h (1 + t)^2 \, dt = 1 + h + \frac{h^2}{3}$. So its bias has the order $h$, although $g$ is smooth. The local line has the weight function $\frac1h (4 - 6u)$ with $u = \frac th$, because $\int_0^1 (4 - 6u) \, du = 1$ and $\int_0^1 (4 - 6u) u \, du = 0$. Its expected value is
$$ \int_0^1 (4 - 6u)(1 + hu)^2 \, du = 1 - \frac{h^2}{6} . $$
For $h = 0.2$ the two biases are $0.2133$ and $-0.0067$. The line has a price: $\int_0^1 (4 - 6u)^2 \, du = 4$, so its variance at the end is four times the variance of the mean. For $h \to 0$ a bias of the order $h^2$ is worth this price.
:::

::: figure fig:mnlb-endpoint {fig=p7-mnlb-endpoint width=0.9 panels=2}
Two estimates of $g(x) = (1 + x)^2$ (dashed) without errors in the observations, for $h = 0.2$ and the kernel $\frac34 (1 - u^2)$. (a) The local mean (solid) is wrong at both ends. (b) The local line (solid) has only a small bias, also at the ends.
:::

## The bandwidth from the data

The best $h$ depends on $g$. The method of [[cross-validation]] predicts each observation from the others and takes the bandwidth with the least sum of squares
$$ \sum_{i=1}^n \big( Y_i - \hat g_{-i}(x_i) \big)^2 . $$ {#eq:mnlb-leave-one}
Here $\hat g_{-i}$ is the estimate without the observation $i$. We do not need $n$ new fits, because
$$ Y_i - \hat g_{-i}(x_i) = \frac{Y_i - \hat g(x_i)}{1 - w_i(x_i)} , $$ {#eq:mnlb-shortcut}
where $w_i(x_i)$ is the weight of $Y_i$ in $\hat g(x_i)$, if both fits are unique. To see this, add the observation $\hat g_{-i}(x_i)$ at $x_i$ to the others. The fit without $i$ has no error there, so it stays the best fit. This means $\hat g(x_i) - w_i(x_i) Y_i + w_i(x_i) \hat g_{-i}(x_i) = \hat g_{-i}(x_i)$, and @eq:mnlb-shortcut follows. For $n = 100$, $h = 0.2$ and the local line of @fig:mnlb-endpoint the weight $w_i(x_i)$ is $0.038$ at $x_i = \frac12$, and $0.224$ at $x_i = 1$.

::: check chk:mnlb-regression
1. Which weights does @eq:mnlb-weights give for $l = 0$?
2. For which functions $g$ has the local line no bias at all?
3. What goes wrong in part 1 of the lemma if $h$ is so small that only one design point is near $x$?
:::
