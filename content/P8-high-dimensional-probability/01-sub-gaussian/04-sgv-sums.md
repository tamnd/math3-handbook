---
title: Sums
---

The norm of a sum of $n$ equal variables with norm 1 is $n$. Independent variables with mean 0 cancel each other, and the norm of their sum is only of the order $\sqrt{n}$.

## The norm of a sum

::: proposition prop:sgv-sum (Independent sums) {lean="none: Mathlib has no Orlicz norm"}
Let $X_1, \ldots, X_n$ be independent sub-Gaussian variables with mean 0. Then
$$ \Big\lVert \sum_{i=1}^n X_i \Big\rVert_{\psi_2}^2 \le \frac{16}{3} \sum_{i=1}^n \lVert X_i \rVert_{\psi_2}^2 . $$
:::

::: proof
Let $K_i = \lVert X_i \rVert_{\psi_2}$, $V = \sum_i K_i^2$ and $S = \sum_i X_i$. We may leave out the variables with $K_i = 0$. The moment generating function of $S$ is the product of the $n$ functions $\mathbb{E}[e^{\lambda X_i}]$ (@thm:mgf-sum-independent). By @thm:sgv-equivalence, (3) gives (4), so
$$ \mathbb{E}[e^{\lambda S}] = \prod_{i=1}^n \mathbb{E}[e^{\lambda X_i}] \le \prod_{i=1}^n e^{K_i^2\lambda^2} = e^{V\lambda^2} \qquad \text{for all } \lambda \in \mathbb{R} . $$ {#eq:sgv-sum-mgf}
This is statement (4) for $S$ with the constant $\sqrt{V}$. The same theorem gives (3) for $S$ with $\frac{4}{\sqrt{3}}\sqrt{V}$.
:::

So squares of norms add up, as variances do. The factor $\frac{16}{3}$ appears once, and not again for each new term.

## The tail of a sum

::: theorem thm:sgv-hoeffding (Hoeffding's inequality for sub-Gaussian sums)
Let $X_1, \ldots, X_n$ be independent with mean 0 and $\lVert X_i \rVert_{\psi_2} \le K_i$, where $\sum_i K_i^2 > 0$. Then for each $t \ge 0$
$$ \mathbb{P}\Big(\sum_{i=1}^n X_i \ge t\Big) \le \exp\Big(-\frac{t^2}{4\sum_i K_i^2}\Big) , \qquad \mathbb{P}\Big(\Big|\sum_{i=1}^n X_i\Big| \ge t\Big) \le 2\exp\Big(-\frac{t^2}{4\sum_i K_i^2}\Big) . $$
If all $K_i \le K$, then for each vector $a \in \mathbb{R}^n$ with $a \ne 0$
$$ \mathbb{P}\Big(\Big|\sum_{i=1}^n a_iX_i\Big| \ge t\Big) \le 2\exp\Big(-\frac{t^2}{4K^2|a|^2}\Big) . $$ {#eq:sgv-hoeffding-weights}
:::

::: proof
Let $V = \sum_i K_i^2$. By Chernoff's bound and @eq:sgv-sum-mgf, $\mathbb{P}(S \ge t) \le e^{V\lambda^2 - \lambda t}$ for each $\lambda \ge 0$. The exponent is smallest at $\lambda = t/(2V)$, where it equals $-t^2/(4V)$. The variables $-X_i$ satisfy the same hypotheses, and the two tails add up to the second bound. For the third bound, $a_iX_i$ has mean 0 and a norm of at most $|a_i|K$, and $\sum_i a_i^2K^2 = K^2|a|^2$.
:::

How good is the constant? For the coins of @sec:sgv-opening, $2H - 1000$ is a sum of 1,000 random signs with $K^2 = 1/\log 2$. The bound for $\mathbb{P}(2H - 1000 \ge 200)$ is $e^{-10\log 2} = 2^{-10} \approx 9.8 \cdot 10^{-4}$. The exponent is smaller than the exponent 20 of P1 by the factor $\frac{2}{\log 2} \approx 2.9$.

For a random sign $\mathbb{E}[e^{\lambda\varepsilon_1}] = \cosh\lambda \le e^{\lambda^2/2}$, because $(2k)! \ge 2^k\,k!$ in the exponential series. So (4) holds with $K^2 = \frac{1}{2}$, and the proof gives the best exponent:
$$ \mathbb{P}\Big(\Big|\sum_i a_i\varepsilon_i\Big| \ge t\Big) \le 2e^{-t^2/(2|a|^2)} , \qquad \Big\lVert \sum_i a_i\varepsilon_i \Big\rVert_{\psi_2} \le \sqrt{\tfrac{8}{3}}\,|a| . $$ {#eq:sgv-signs}
The number $\sqrt{8/3}$ cannot be smaller here. For $a = (1, \ldots, 1)/\sqrt{n}$ the sums converge in law to a standard Gaussian variable $g$. Let $s$ be a bound for all their norms. For each $m$ the function $x \mapsto \min(e^{x^2/s^2}, m)$ is bounded and continuous, and its mean is at most 2 for each sum, so also for $g$. Let $m \to \infty$. Then $\mathbb{E}\exp(g^2/s^2) \le 2$, so $s \ge \sqrt{8/3}$.

## The moments of a sum

For a Gaussian variable with mean 0 all norms $\lVert \cdot \rVert_{L^p}$ are comparable. This is also so for the sums $\sum_i a_iX_i$ of independent variables with mean 0, variance 1 and sub-Gaussian norms of at most $K$, uniformly in the number of terms and in the coefficients.

::: theorem thm:sgv-khinchin (Khinchin's inequality for sub-Gaussian sums) {lean="none: not in Mathlib"}
Let $X_1, \ldots, X_n$ be independent with $\mathbb{E}[X_i] = 0$, $\mathbb{E}[X_i^2] = 1$ and $\lVert X_i \rVert_{\psi_2} \le K$. Let $a \in \mathbb{R}^n$ and $S = \sum_i a_iX_i$. Then
$$ |a| \le \lVert S \rVert_{L^p} \le 2K\sqrt{p}\,|a| \quad (p \ge 2) , \qquad (4K)^{2 - 4/p}\,|a| \le \lVert S \rVert_{L^p} \le |a| \quad (0 < p < 2) . $$
:::

We call this **Khinchin's inequality for sub-Gaussian sums**. For $p \ge 2$ the lower bound is free, and the upper bound comes from the tail of @thm:sgv-hoeffding. For $p < 2$ the upper bound is free. For the lower bound we must exclude that $S$ is close to 0 most of the time. The reason is that the fourth moment of $S$ is not much larger than the square of the second one.

::: proof
Since the $X_i$ are independent with mean 0 and variance 1, $\mathbb{E}[S^2] = \sum_i a_i^2 = |a|^2$. The norm $\lVert S \rVert_{L^p}$ increases with $p$ by Jensen's inequality. This gives the lower bound for $p \ge 2$ and the upper bound for $p < 2$.

Let $p \ge 2$ and $a \ne 0$. By @eq:sgv-hoeffding-weights, statement (1) of @thm:sgv-equivalence holds for $S$ with the constant $2K|a|$. For $p \ge 2$ the step from (1) to (2) has the constant 1. So $\lVert S \rVert_{L^p} \le 2K\sqrt{p}\,|a|$.

Let $0 < p < 2$ and $a \ne 0$. Choose $\theta \in (0, 1)$ with $\frac{1}{2} = \frac{\theta}{p} + \frac{1 - \theta}{4}$, that is, $\theta = \frac{p}{4 - p}$. Hölder's inequality (@thm:lsp-holder) for $S^2 = |S|^{2\theta}\,|S|^{2(1 - \theta)}$ with the exponents $\frac{p}{2\theta}$ and $\frac{4}{2(1 - \theta)}$, whose reciprocals add up to 1, gives
$$ |a| = \lVert S \rVert_{L^2} \le \lVert S \rVert_{L^p}^\theta\,\lVert S \rVert_{L^4}^{1 - \theta} \le \lVert S \rVert_{L^p}^\theta\,(4K|a|)^{1 - \theta} . $$
In the last step we used the first part with $p = 4$. Solve for $\lVert S \rVert_{L^p}$. Since $\frac{1 - \theta}{\theta} = \frac{4}{p} - 2$, this gives $\lVert S \rVert_{L^p} \ge (4K)^{-(4/p - 2)}\,|a|$.
:::

The lower constant depends on $K$ and $p$, but not on $n$ or $a$. The dependence on $K$ cannot be avoided (@exr:sgv-khinchin-l1). For random signs and $p = 1$ the best constant is $1/\sqrt{2}$, and @exr:sgv-best-constant proves it.

@fig:sgv-sums shows the growth of the moments. For many signs the $L^p$ norm follows that of a Gaussian variable, which is close to $\sqrt{p/e}$.

::: figure fig:sgv-sums {fig=p8-sgv-sums width=0.8}
The norm $\lVert S_n \rVert_{L^p}/\sqrt{n}$ for a sum $S_n$ of $n$ random signs against $\sqrt{p}$, for $n = 10$ (lower dots) and $n = 100$ (upper dots). The solid curve is $\lVert g \rVert_{L^p}$ for a standard Gaussian variable $g$. The dashed line is $\sqrt{p}$, the order in the theorem.
:::

::: check chk:sgv-sums
1. Let $g_1, \ldots, g_n$ be independent standard Gaussian variables. Compare $\lVert \sum_i g_i \rVert_{\psi_2}$ with the bound of @prop:sgv-sum. By which factor is the bound too large?
2. Give two dependent variables with mean 0 for which the inequality is false with 1 in the place of $\frac{16}{3}$.
:::
