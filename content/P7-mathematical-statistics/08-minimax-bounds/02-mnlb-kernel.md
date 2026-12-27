---
title: Kernel density estimates
---

The bandwidth trades bias for variance. How small their sum can be depends on the smoothness of the density.

## A class of smooth functions

::: definition def:mnlb-holder (Hölder class)
Let $\beta > 0$ and $L > 0$, and let $l$ be the largest integer that is strictly smaller than $\beta$. The **Hölder class** $\Sigma(\beta, L)$ on an interval $I$ is the set of all functions $g$ on $I$ whose derivative $g^{(l)}$ of the order $l$ exists and satisfies
$$ \lvert g^{(l)}(x) - g^{(l)}(y) \rvert \le L \lvert x - y \rvert^{\beta - l} , \qquad x, y \in I . $$ {#eq:mnlb-holder}
Let $\mathcal{P}(\beta, L)$ be the set of all probability densities on $\mathbb{R}$ that lie in $\Sigma(\beta, L)$.
:::

For $\beta = 1$ we have $l = 0$, and the class has the functions with the Lipschitz constant $L$. For $\beta = 2$ we have $l = 1$, and the derivative $g'$ has the Lipschitz constant $L$. Each function with $\lvert g'' \rvert \le L$ belongs to it. Here $g^{(0)} = g$.

The class controls the error of Taylor's formula. For $x, x + u \in I$
$$ \Big\lvert g(x + u) - \sum_{j=0}^{l} \frac{g^{(j)}(x)}{j!} u^j \Big\rvert \le \frac{L}{l!} \lvert u \rvert^\beta . $$ {#eq:mnlb-taylor}
For $l = 0$ this is the definition. For $l \ge 1$ the last term of Taylor's formula with the terms up to the order $l - 1$ is $g^{(l)}(\xi) u^l / l!$ with a point $\xi$ between $x$ and $x + u$, and $\lvert g^{(l)}(\xi) - g^{(l)}(x) \rvert \le L \lvert u \rvert^{\beta - l}$.

## Kernels that remove more of the bias

From now on a kernel is an integrable function $K$ on $\mathbb{R}$ with $\int K = 1$. It may take negative values. We write
$$ \hat f_h(x) = \frac{1}{nh} \sum_{i=1}^n K \Big( \frac{X_i - x}{h} \Big) . $$ {#eq:mnlb-kernel-estimate}
For a symmetric kernel this is the formula of P2.

The kernel $K$ is a **kernel of order $m$** if $\int \lvert u \rvert^m \lvert K(u) \rvert \, du < \infty$ and
$$ \int u^j K(u) \, du = 0 , \qquad j = 1, \ldots, m - 1 . $$ {#eq:mnlb-order}
Books differ here by one: some call this the order $m - 1$. A symmetric density with a finite variance has the order $2$.

::: proposition prop:mnlb-kernels (Kernels of each order) {lean="none: Mathlib has no kernels with vanishing moments"}
For each $m \ge 1$ there is a bounded kernel of order $m$ that vanishes outside $[-1, 1]$. For $m \ge 3$ each kernel of order $m$ is negative on a set of positive length.
:::

::: proof
Let $\varphi_0, \ldots, \varphi_{m-1}$ be polynomials with the degrees $0, \ldots, m - 1$ that are orthonormal in $L^2[-1, 1]$. The Gram-Schmidt process gives them. Put
$$ K(u) = \sum_{k=0}^{m-1} \varphi_k(0) \, \varphi_k(u) \quad \text{for } \lvert u \rvert \le 1 , \qquad K(u) = 0 \quad \text{otherwise.} $$ {#eq:mnlb-legendre}
A polynomial $q$ with a degree below $m$ is the sum of its projections, $q = \sum_k \big( \int_{-1}^1 q \varphi_k \big) \varphi_k$. So $\int q K = \sum_k \varphi_k(0) \int_{-1}^1 q \varphi_k = q(0)$. For $q = 1$ this is $\int K = 1$, and for $q = u^j$ with $1 \le j < m$ it is @eq:mnlb-order.

Let $m \ge 3$. Then $\int u^2 K(u) \, du = 0$. If $K \ge 0$ almost everywhere, then $K = 0$ almost everywhere, and $\int K = 1$ fails.
:::

::: example ex:mnlb-order-four (A kernel of order 4)
For $m = 3$ the polynomials $\varphi_0^2 = \frac12$ and $\varphi_2(u) = \sqrt{\frac52} \cdot \frac{3 u^2 - 1}{2}$ give, with $\varphi_1(0) = 0$,
$$ K(u) = \frac12 - \frac58 (3 u^2 - 1) = \frac{9 - 15 u^2}{8} , \qquad \lvert u \rvert \le 1 . $$
By symmetry the third moment is $0$ as well, so the order is $4$. The kernel is negative for $\lvert u \rvert > \sqrt{0.6} = 0.775$. The kernel $\frac{15}{32} (1 - u^2)(3 - 7 u^2)$ also has the order $4$, and it has no jumps (@fig:mnlb-kernels). For $1000$ normal observations and its best bandwidth $1.53$, its mean integrated squared error is $0.00066$. The kernel $\frac34 (1 - u^2)$ of the order $2$ has $0.00098$ at its best bandwidth $0.60$.
:::

::: figure fig:mnlb-kernels {fig=p7-mnlb-kernels width=0.95 panels=2}
Two kernels and their estimates. (a) The kernel $\frac34 (1 - u^2)$ of the order $2$ (dashed) and the kernel $\frac{15}{32}(1 - u^2)(3 - 7u^2)$ of the order $4$ (solid), which is negative near the ends of its interval. (b) The mean $E \hat f_h$ of both estimates for the bandwidth $h = 1$, and the normal density (dotted). The mean of the kernel of the order $4$ (solid) is nearer to the density than the other one (dashed).
:::

An estimate with such a kernel can be negative at some points. Then we take its positive part. Since $f \ge 0$, the positive part is at least as near to $f(x)$.

::: lemma lem:mnlb-bounded (Densities of the class are bounded) {lean="none: Mathlib has no kernel estimates of densities"}
There is a number $F$ that depends only on $\beta$ and $L$, with $f(x) \le F$ for all $f \in \mathcal{P}(\beta, L)$ and all $x$.
:::

::: proof
Let $K$ be the kernel of @prop:mnlb-kernels with the order $l + 1$. By @eq:mnlb-order and @eq:mnlb-taylor $\big\lvert \int K(u) \big( f(x + u) - f(x) \big) \, du \big\rvert \le \frac{L}{l!} \int \lvert u \rvert^\beta \lvert K \rvert$. And $\int K(u) f(x + u) \, du \le \sup \lvert K \rvert$, since $f$ is a density. So $f(x) \le \sup \lvert K \rvert + \frac{L}{l!} \int \lvert u \rvert^\beta \lvert K \rvert$.
:::

## The rate of a kernel estimate

::: theorem thm:mnlb-kernel-upper (Upper bound at a point) {lean="none: Mathlib has no kernel estimates of densities"}
Let $K$ be a kernel of an order $m \ge \beta$ with $\int K^2 < \infty$, and let $X_1, \ldots, X_n$ be independent with the density $f \in \mathcal{P}(\beta, L)$. Then for each $h > 0$ and each $x$
$$ E \big( \hat f_h(x) - f(x) \big)^2 \le A^2 h^{2\beta} + \frac{B}{nh} , $$ {#eq:mnlb-bias-variance}
with $A = \frac{L}{l!} \int \lvert u \rvert^\beta \lvert K \rvert$ and $B = F \int K^2$. For $h = n^{-1/(2\beta + 1)}$ we get
$$ \sup_{f \in \mathcal{P}(\beta, L)} \, \sup_{x \in \mathbb{R}} \, E \big( \hat f_h(x) - f(x) \big)^2 \le (A^2 + B) \, n^{-2\beta/(2\beta + 1)} . $$ {#eq:mnlb-upper-rate}
The numbers $A$ and $B$ depend only on $\beta$, $L$ and $K$.
:::

::: proof
The error is the sum of the squared bias and the variance.

*Bias.* The substitution $z = x + h u$ gives $E \hat f_h(x) = \frac1h \int K \big( \frac{z - x}{h} \big) f(z) \, dz = \int K(u) f(x + hu) \, du$. Since $l \le m - 1$, the moments $1, \ldots, l$ of $K$ are $0$. So we may subtract Taylor's polynomial, whose integral against $K$ is $f(x)$. By @eq:mnlb-taylor
$$ \lvert E \hat f_h(x) - f(x) \rvert \le \int \lvert K(u) \rvert \, \frac{L}{l!} \lvert h u \rvert^\beta \, du = A h^\beta . $$
The integral is finite because $\lvert u \rvert^\beta \le 1 + \lvert u \rvert^m$.

*Variance.* The estimate is a mean of $n$ independent terms with one law. So
$$ \operatorname{Var} \hat f_h(x) \le \frac{1}{n h^2} E K \Big( \frac{X_1 - x}{h} \Big)^2 = \frac{1}{nh} \int K(u)^2 f(x + hu) \, du \le \frac{F \int K^2}{nh} . $$
With $h = n^{-1/(2\beta + 1)}$ both $h^{2\beta}$ and $\frac{1}{nh}$ are equal to $n^{-2\beta/(2\beta + 1)}$.
:::

For $\beta = 1$ the rate is $n^{-2/3}$, for $\beta = 2$ it is $n^{-4/5}$, and for large $\beta$ it comes near $n^{-1}$. If we integrate @eq:mnlb-upper-rate over a bounded interval, we get the same rate for the integrated error. @fig:mnlb-bandwidths shows the effect of $h$.

::: figure fig:mnlb-bandwidths {fig=p7-mnlb-bandwidths width=0.95 panels=3}
Three estimates from one sample with $n = 200$ and the normal kernel (solid), with the true density (dashed), a mixture of two normal densities. (a) The bandwidth $0.08$ is too small. (b) The bandwidth $0.35$ gives a small error. (c) The bandwidth $1.2$ hides the two peaks.
:::

## The constant for one density

The theorem holds for all densities of a class. For a single density we can say more in the limit.

::: proposition prop:mnlb-mise (The integrated error of one density) {lean="none: Mathlib has no kernel estimates of densities"}
Let $K$ be a kernel of order $2$ with $\int K^2 < \infty$ and $\kappa = \int u^2 K(u) \, du \neq 0$. Let $f$ be a density with $\int f^2 < \infty$ whose derivative $f'$ is absolutely continuous with $0 < \int (f'')^2 < \infty$. If $h \to 0$ and $nh \to \infty$, then
$$ E \int (\hat f_h - f)^2 \, dx = \frac{\int K^2}{nh} + \frac{h^4}{4} \kappa^2 \int (f'')^2 \, dx + o \Big( \frac{1}{nh} + h^4 \Big) . $$ {#eq:mnlb-mise}
:::

::: proof
As above, the integral of the variance is $\frac{1}{nh} \int K^2 - \frac1n \int (E \hat f_h)^2$. The function $E \hat f_h = \int K(u) f(\cdot + hu) \, du$ is a mean of shifts of $f$, so its norm in $L^2$ is at most $\int \lvert K \rvert \cdot \big( \int f^2 \big)^{1/2}$. The second term is therefore $O(\frac1n) = o(\frac{1}{nh})$.

Taylor's formula with the integral remainder, and $\int u K = 0$, give for the bias
$$ E \hat f_h(x) - f(x) = h^2 \int \!\! \int_0^1 K(u) u^2 (1 - t) f''(x + t h u) \, dt \, du . $$
Shifts are continuous in $L^2$, so $f''(\cdot + thu) \to f''$ in $L^2$ for each $u$ and $t$. The norms are bounded, and $K(u) u^2$ is integrable. By dominated convergence the double integral tends to $\frac{\kappa}{2} f''$ in $L^2$. This gives the second term.
:::

The sum of the two main terms $\frac{R}{nh} + \frac{h^4 S}{4}$, with $R = \int K^2$ and $S = \kappa^2 \int (f'')^2$, is least at
$$ h = \Big( \frac{R}{S n} \Big)^{1/5} , \qquad \text{with the value } \; \tfrac54 R^{4/5} S^{1/5} \, n^{-4/5} . $$ {#eq:mnlb-best-bandwidth}
For the normal kernel and the law $N(\mu, \sigma^2)$ we have $R = \frac{1}{2 \sqrt\pi}$ and $S = \frac{3}{8 \sqrt\pi \, \sigma^5}$. So $h = \big( \frac43 \big)^{1/5} \sigma n^{-1/5}$, and $\big( \frac43 \big)^{1/5} = 1.0592$ is the factor $1.06$ of the rule in P2.

::: example ex:mnlb-exact-errors (How soon is the limit reached?)
For $\sigma = 1$ the constant in @eq:mnlb-best-bandwidth is $0.3329$. The exact errors of the first table, times $n^{4/5}$, are $0.2154$, $0.2586$ and $0.2865$ for $n = 100$, $1000$ and $10000$, and $0.3215$ for $n = 10^7$. So the limit comes slowly. But already for $n = 100$ the bandwidth $1.06 \, n^{-1/5}$ gives the error $0.00545$, and the best one is $0.00541$.
:::

::: check chk:mnlb-kernel
1. Is $\lvert x \rvert$ in a class $\Sigma(\beta, 1)$ on $\mathbb{R}$ for $\beta = 1$? For $\beta = 2$?
2. Which rate does @thm:mnlb-kernel-upper give for $\beta = \frac12$, and which order $m$ of the kernel is enough?
3. Compute $\int K^2$ for the kernel $\frac{9 - 15u^2}{8}$ without a new integral, by the rule $\int q K = q(0)$.
:::
