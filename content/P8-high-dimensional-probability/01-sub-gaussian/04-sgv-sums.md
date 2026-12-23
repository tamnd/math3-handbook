---
title: Sums
---

The norm of a sum of $n$ variables is at most the sum of the norms. For $n$ variables with norm 1 this gives $n$, and equality holds when all of them are equal. Independent variables with mean 0 cancel each other, and the norm of the sum is only of the order $\sqrt{n}$.

## The norm of a sum

::: proposition prop:sgv-sum (Independent sums)
Let $X_1, \ldots, X_n$ be independent sub-Gaussian variables with mean 0. Then
$$ \Big\lVert \sum_{i=1}^n X_i \Big\rVert_{\psi_2}^2 \le \frac{16}{3} \sum_{i=1}^n \lVert X_i \rVert_{\psi_2}^2 . $$
:::

::: proof
Let $K_i = \lVert X_i \rVert_{\psi_2}$, $V = \sum_i K_i^2$ and $S = \sum_i X_i$. We may leave out the variables with $K_i = 0$. The moment generating function of $S$ is the product of the $n$ functions $\mathbb{E}[e^{\lambda X_i}]$ (@thm:mgf-sum-independent). By @thm:sgv-equivalence, (3) gives (4), so
$$ \mathbb{E}[e^{\lambda S}] = \prod_{i=1}^n \mathbb{E}[e^{\lambda X_i}] \le \prod_{i=1}^n e^{K_i^2\lambda^2} = e^{V\lambda^2} \qquad \text{for all } \lambda \in \mathbb{R} . $$ {#eq:sgv-sum-mgf}
This is statement (4) for $S$ with the constant $\sqrt{V}$. The same theorem gives (3) for $S$ with $\frac{4}{\sqrt{3}}\sqrt{V}$.
:::

So squares of norms add up, as variances do, but with a factor $\frac{16}{3}$ in front. The factor appears once, and not again for each new term. The two properties that give this are the product rule for independent variables and the form $e^{V\lambda^2}$, whose exponents add.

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

How good is the constant? For the coins of @sec:sgv-opening, $2H - 1000$ is a sum of 1,000 random signs with $K^2 = 1/\log 2$. The bound for $\mathbb{P}(2H - 1000 \ge 200)$ is $e^{-10\log 2} = 2^{-10} \approx 9.8 \cdot 10^{-4}$. The exponent $6.9$ is smaller than the exponent 20 of P1 by the factor $\frac{2}{\log 2} \approx 2.9$. The norm gives the right form of a bound, with all its parameters, for a large class of variables. When the constant in the exponent matters, compute the moment generating function of the given variable and minimize again.

For a random sign $\mathbb{E}[e^{\lambda\varepsilon}] = \cosh\lambda \le e^{\lambda^2/2}$, because $(2k)! \ge 2^k\,k!$ in the exponential series. So (4) holds with $K^2 = \frac{1}{2}$, and the proof gives the best exponent:
$$ \mathbb{P}\Big(\Big|\sum_i a_i\varepsilon_i\Big| \ge t\Big) \le 2e^{-t^2/(2|a|^2)} , \qquad \Big\lVert \sum_i a_i\varepsilon_i \Big\rVert_{\psi_2} \le \sqrt{\tfrac{8}{3}}\,|a| . $$ {#eq:sgv-signs}
The number $\sqrt{8/3}$ cannot be smaller here. For $a = (1, \ldots, 1)/\sqrt{n}$ the sum converges in law to a standard Gaussian variable, whose norm is $\sqrt{8/3}$.

## The moments of a sum

For a Gaussian variable all norms $\lVert \cdot \rVert_{L^p}$ are comparable. The next theorem says that this is so for every sum of independent sub-Gaussian variables, uniformly in the number of terms and in the coefficients.

::: theorem thm:sgv-khinchin (Khinchin's inequality for sub-Gaussian sums)
Let $X_1, \ldots, X_n$ be independent with $\mathbb{E}[X_i] = 0$, $\mathbb{E}[X_i^2] = 1$ and $\lVert X_i \rVert_{\psi_2} \le K$. Let $a \in \mathbb{R}^n$ and $S = \sum_i a_iX_i$. Then
$$ |a| \le \lVert S \rVert_{L^p} \le 2K\sqrt{p}\,|a| \quad (p \ge 2) , \qquad (4K)^{2 - 4/p}\,|a| \le \lVert S \rVert_{L^p} \le |a| \quad (0 < p < 2) . $$
:::

We call this **Khinchin's inequality for sub-Gaussian sums**. For $p \ge 2$ the lower bound is free, and the upper bound comes from the tail of @thm:sgv-hoeffding. For $p < 2$ the upper bound is free. The lower bound needs a reason why $S$ is not close to 0 most of the time. The reason is that the fourth moment of $S$ is not much larger than the square of the second one, so $S^2$ cannot live on a small event.

::: proof
Since the $X_i$ are independent with mean 0 and variance 1, $\mathbb{E}[S^2] = \sum_i a_i^2 = |a|^2$. The norm $\lVert S \rVert_{L^p}$ increases with $p$ by Jensen's inequality. This gives the lower bound for $p \ge 2$ and the upper bound for $p < 2$.

Let $p \ge 2$ and $a \ne 0$. By @eq:sgv-hoeffding-weights, statement (1) of @thm:sgv-equivalence holds for $S$ with the constant $2K|a|$. For $p \ge 2$ the step from (1) to (2) has the constant 1. So $\lVert S \rVert_{L^p} \le 2K\sqrt{p}\,|a|$.

Let $0 < p < 2$ and $a \ne 0$. Choose $\theta \in (0, 1)$ with $\frac{1}{2} = \frac{\theta}{p} + \frac{1 - \theta}{4}$, that is, $\theta = \frac{p}{4 - p}$. Hölder's inequality (@thm:lsp-holder) for $S^2 = |S|^{2\theta}\,|S|^{2(1 - \theta)}$ with the exponents $\frac{p}{2\theta}$ and $\frac{4}{2(1 - \theta)}$, whose reciprocals add up to 1, gives
$$ |a| = \lVert S \rVert_{L^2} \le \lVert S \rVert_{L^p}^\theta\,\lVert S \rVert_{L^4}^{1 - \theta} \le \lVert S \rVert_{L^p}^\theta\,(4K|a|)^{1 - \theta} . $$
In the last step we used the first part with $p = 4$. Solve for $\lVert S \rVert_{L^p}$. Since $\frac{1 - \theta}{\theta} = \frac{4}{p} - 2$, this gives $\lVert S \rVert_{L^p} \ge (4K)^{-(4/p - 2)}\,|a|$.
:::

By part 3 of @prop:sgv-norm we have $K \ge 1$, so the lower constant is less than 1, as it must be. It depends on $K$ and on $p$, and it does not depend on $n$ or $a$. The dependence on $K$ cannot be avoided (@exr:sgv-khinchin-l1). For random signs and $p = 1$ the best lower constant is $1/\sqrt{2}$, and @exr:sgv-best-constant proves it.

@fig:sgv-sums shows the growth of the moments. For a sum of many signs the $L^p$ norm follows that of a Gaussian variable, which is close to $\sqrt{p/e}$ for large $p$. A sum of $n$ signs is at most $n$, so for a fixed $n$ the growth stops at last.

::: figure fig:sgv-sums {fig=p8-sgv-sums width=0.8}
The norm $\lVert S_n \rVert_{L^p}/\sqrt{n}$ for a sum $S_n$ of $n$ random signs against $\sqrt{p}$, for $n = 10$ (lower dots) and $n = 100$ (upper dots). The solid curve is $\lVert g \rVert_{L^p}$ for a standard Gaussian variable $g$. The dashed line is $\sqrt{p}$, the order in the theorem.
:::

::: example ex:sgv-random-walk (A walk with unequal steps)
A walk makes the steps $\pm\frac{1}{k}$ for $k = 1, \ldots, n$, with independent signs. Then $|a|^2 = \sum_k \frac{1}{k^2} < \frac{\pi^2}{6}$ for every $n$. By @eq:sgv-signs the position $S$ after $n$ steps satisfies $\mathbb{P}(|S| \ge t) \le 2e^{-3t^2/\pi^2}$ for all $n$ at once. The largest possible position is $\sum_k \frac{1}{k}$, which tends to infinity. For $t = 5$ the bound is $1.0 \cdot 10^{-3}$. Hoeffding's inequality needs only $|a|$, the length of the vector of the steps, and not their number.
:::

::: check chk:sgv-sums
1. Let $g_1, \ldots, g_n$ be independent standard Gaussian variables. Compare $\lVert \sum_i g_i \rVert_{\psi_2}$ with the bound of @prop:sgv-sum. By which factor is the bound too large?
2. Where does the proof of @prop:sgv-sum use independence? Give two dependent variables with mean 0 for which the inequality is false with 1 in the place of $\frac{16}{3}$.
3. In @thm:sgv-khinchin let $p = 1$ and let the $X_i$ be random signs, with $K = 1/\sqrt{\log 2}$. Which lower bound for $\mathbb{E}|S|$ does the theorem give?
:::
