---
title: The largest of N variables
---

A computer checks 1,000 suppliers, and each has a score that is a standard Gaussian variable. One score of 3 looks like a success. But it is what we should expect for the best of 1,000 scores without any difference between the suppliers. How large is the maximum of $N$ variables on average? In this book the question comes back in every chapter that has a supremum. For finitely many variables the moment generating function answers it, and independence is not needed.

## Maxima and the moment generating function

::: proposition prop:sgv-maximum (The mean of a maximum)
Let $X_1, \ldots, X_N$ be integrable variables, and let $\sigma > 0$ be such that $\mathbb{E}[e^{\lambda X_i}] \le e^{\sigma^2\lambda^2/2}$ for all $\lambda > 0$ and all $i$. Then
$$ \mathbb{E}\Big[\max_{i \le N} X_i\Big] \le \sigma\sqrt{2\log N} . $$
If the hypothesis holds for all $\lambda \in \mathbb{R}$, then also $\mathbb{E}[\max_{i \le N}|X_i|] \le \sigma\sqrt{2\log(2N)}$.
:::

The proof puts the maximum into an exponential function, where it can be replaced by a sum. The sum is a very bad bound for a maximum. After the logarithm the loss is only $\log N$.

::: proof
Let $Z = \max_i X_i$ and $\lambda > 0$. Jensen's inequality and $e^{\lambda Z} \le \sum_i e^{\lambda X_i}$ give
$$ e^{\lambda\,\mathbb{E}[Z]} \le \mathbb{E}[e^{\lambda Z}] \le \sum_{i=1}^N \mathbb{E}[e^{\lambda X_i}] \le N e^{\sigma^2\lambda^2/2} , \qquad \text{so} \qquad \mathbb{E}[Z] \le \frac{\log N}{\lambda} + \frac{\sigma^2\lambda}{2} . $$
For $N \ge 2$ take $\lambda = \sqrt{2\log N}/\sigma$. For $N = 1$ let $\lambda \to 0$. The second claim is the first one for the $2N$ variables $X_1, -X_1, \ldots, X_N, -X_N$.
:::

The hypothesis holds for Gaussian variables with mean 0 and variances of at most $\sigma^2$. By @thm:sgv-equivalence it holds with $\sigma^2 = 2K^2$ for variables with mean 0 and $\lVert X_i \rVert_{\psi_2} \le K$. The union bound controls the tail in the same way: for $t \ge 0$
$$ \mathbb{P}\Big(\max_{i \le N} X_i \ge \sigma\sqrt{2\log N} + t\Big) \le N\exp\Big(-\frac{(\sigma\sqrt{2\log N} + t)^2}{2\sigma^2}\Big) \le e^{-t^2/(2\sigma^2)} . $$ {#eq:sgv-maximum-tail}

If all $X_i$ are equal, the maximum has the mean 0, and the bound is far too large. For independent Gaussian variables it is the truth.

::: proposition prop:sgv-gaussian-maximum (Independent Gaussian variables)
Let $g_1, g_2, \ldots$ be independent standard Gaussian variables. Then
$$ \lim_{N \to \infty} \frac{\mathbb{E}[\max_{i \le N} g_i]}{\sqrt{2\log N}} = 1 . $$
:::

The upper bound is @prop:sgv-maximum. For the lower bound, let $u = (1 - \varepsilon)\sqrt{2\log N}$. The mean number of the $g_i$ above $u$ is $N\,\mathbb{P}(g \ge u)$, which is of the order $N^{1 - (1 - \varepsilon)^2}$ up to smaller factors, and this tends to infinity. By independence the probability that no $g_i$ is above $u$ then tends to 0. @exr:sgv-gaussian-max asks for the details.

The limit is slow. The Go function `GaussianMaximum` integrates the tail of the maximum, and @fig:sgv-maxima draws the result.

| $N$ | $10$ | $100$ | $1000$ | $10^4$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{E}[\max_{i \le N} g_i]$ | $1.54$ | $2.51$ | $3.24$ | $3.85$ | $4.86$ |
| $\sqrt{2\log N}$ | $2.15$ | $3.03$ | $3.72$ | $4.29$ | $5.26$ |

So the best of 1,000 equal suppliers has a score of $3.24$ on average. A score of 3 for the best one is no evidence of quality.

::: figure fig:sgv-maxima {fig=p8-sgv-maxima width=0.8}
The mean of the largest of $N$ independent standard Gaussian variables (dots) and the bound $\sqrt{2\log N}$ (solid), for $N$ from 1 to $10^6$ on a logarithmic scale. The vertical bars contain the middle 90 percent of the law of the maximum. They become shorter as $N$ grows.
:::

## Other tails

For variables with only a $p$-th moment the maximum can be much larger. One definition treats all kinds of tails together.

::: definition def:sgv-orlicz (Orlicz norm)
Let $\psi : [0, \infty) \to [0, \infty)$ be convex and strictly increasing with $\psi(0) = 0$. The **Orlicz norm** of a random variable $X$ is
$$ \lVert X \rVert_\psi = \inf\Big\{ s > 0 : \mathbb{E}\,\psi\Big(\frac{|X|}{s}\Big) \le 1 \Big\} , $$
with the value $\infty$ if there is no such $s$.
:::

For $\psi(x) = x^p$ with $p \ge 1$ this is $\lVert X \rVert_{L^p}$. For $\psi_2(x) = e^{x^2} - 1$ it is the sub-Gaussian norm. For $\psi_1(x) = e^x - 1$ it is the norm of the exponential tails $e^{-t}$, to which @sec:sgv-psi1 is devoted. A function $\psi$ as in the definition is continuous and tends to infinity, so it has an inverse $\psi^{-1}$ on $[0, \infty)$.

::: proposition prop:sgv-orlicz-maximum (Maxima and Orlicz norms)
The variables with $\lVert X \rVert_\psi < \infty$ form a vector space, and $\lVert \cdot \rVert_\psi$ is a norm on it, if variables that are equal almost surely are identified. If $\lVert X_i \rVert_\psi \le K$ for $i = 1, \ldots, N$, then
$$ \mathbb{E}\Big[\max_{i \le N}|X_i|\Big] \le K\,\psi^{-1}(N) . $$
:::

::: proof
The proof of part 1 of @prop:sgv-norm works for each convex increasing function, so we have a norm. Only $X = 0$ has the norm 0: $\psi(\mathbb{E}|X|/s) \le 1$ for all $s > 0$ gives $\mathbb{E}|X| \le s\,\psi^{-1}(1)$ for all $s > 0$. For the maximum let $K > 0$ and $Z = \max_i|X_i|$. As in @eq:sgv-attained, $\mathbb{E}\,\psi(|X_i|/K) \le 1$. Since $\psi$ is increasing, $\psi(Z/K) \le \sum_i \psi(|X_i|/K)$, and Jensen's inequality gives $\psi(\mathbb{E}[Z]/K) \le \mathbb{E}\,\psi(Z/K) \le N$.
:::

So the inverse of $\psi$ gives the growth of the maximum: $KN^{1/p}$ for bounded $p$-th moments, $K\log(N + 1)$ for exponential tails, and $K\sqrt{\log(N + 1)}$ for sub-Gaussian tails. No bound of this form can be better.

::: example ex:sgv-disjoint (The bound is attained)
Divide the probability space into $N$ events $A_1, \ldots, A_N$ of probability $\frac{1}{N}$, and let $X_i = \psi^{-1}(N)\,\mathbf{1}_{A_i}$. Then $\mathbb{E}\,\psi(X_i) = \frac{1}{N} \cdot N = 1$, so $\lVert X_i \rVert_\psi = 1$. Exactly one of the variables is not 0, so the maximum is always $\psi^{-1}(N)$. These variables are not independent. Independent variables come close to the same order: for $N$ independent exponential variables with mean 1, the mean of the maximum is $1 + \frac{1}{2} + \cdots + \frac{1}{N}$. For $N = 1000$ this is $7.49$, and the bound $2\log(N + 1)$ is $13.8$.
:::

::: check chk:sgv-maxima
1. Bound the mean of the largest of 500 Gaussian variables with mean 0 and variance 4. Do you need to know their covariances?
2. Let $X_1, \ldots, X_N$ have $\mathbb{E}[X_i^4] \le 1$. Bound $\mathbb{E}[\max_i|X_i|]$, and compute the bound for $N = 10^4$.
3. The bound of @prop:sgv-maximum has $\log N$ under a root. How does the bound change if $N$ is replaced by $N^2$?
:::
