---
title: The inequalities
---

In @eq:mci-master-tail only the matrices $\log \mathbb{E} e^{\lambda X_i}$ are left to bound. Each classical inequality for numbers bounds the function $e^{\lambda x}$ by a simpler one, and part 3 of @lem:mci-order-rules carries this bound over to matrices.

::: theorem thm:mci-bernstein (Matrix Bernstein inequality) {lean="none: rests on Lieb's concavity theorem"}
Let $X_1, \ldots, X_N$ be independent random symmetric $n \times n$ matrices with $\mathbb{E} X_i = 0$ and $\lVert X_i \rVert \le M$ almost surely. Let $S = \sum_i X_i$ and $\sigma^2 = \lVert \sum_i \mathbb{E} X_i^2 \rVert > 0$. Then for every $t \ge 0$
$$ \mathbb{P}\big( \lambda_{\max}(S) \ge t \big) \le n \exp\Big( - \frac{t^2}{2(\sigma^2 + Mt/3)} \Big) , $$ {#eq:mci-bernstein-one}
and
$$ \mathbb{P}\big( \lVert S \rVert \ge t \big) \le 2n \exp\Big( - \frac{t^2}{2(\sigma^2 + Mt/3)} \Big) . $$ {#eq:mci-bernstein}
:::

This is the **matrix Bernstein inequality**. If $\sigma = 0$, then $\mathbb{E} \operatorname{tr} X_i^2 = 0$ for each $i$, and $S = 0$ almost surely. For $n = 1$ the bound @eq:mci-bernstein-one is @thm:sgv-bernstein-bounded.

::: proof
Let $0 < \lambda < 3/M$ and $g = \frac{\lambda^2/2}{1 - \lambda M/3}$. Since $k! \ge 2 \cdot 3^{k-2}$ for $k \ge 2$, a number $x$ with $\lvert x \rvert \le M$ satisfies
$$ e^{\lambda x} \le 1 + \lambda x + \frac{\lambda^2 x^2}{2} \sum_{k \ge 2} \Big( \frac{\lambda M}{3} \Big)^{k-2} = 1 + \lambda x + g x^2 . $$
So $e^{\lambda X_i} \preceq I + \lambda X_i + g X_i^2$. The order is defined by the quadratic forms, so it is kept by means. With $1 + x \le e^x$,
$$ \mathbb{E} e^{\lambda X_i} \preceq I + g \, \mathbb{E} X_i^2 \preceq e^{g \mathbb{E} X_i^2} , \qquad \log \mathbb{E} e^{\lambda X_i} \preceq g \, \mathbb{E} X_i^2 , $$
where the last step is @thm:mci-log-monotone. Let $V = \sum_i \mathbb{E} X_i^2$. We add over $i$ and use @prop:mci-trace-monotone in @thm:mci-master:
$$ \mathbb{E} \operatorname{tr} e^{\lambda S} \le \operatorname{tr} e^{gV} \le n e^{g \sigma^2} . $$ {#eq:mci-bernstein-moment}
Take $\lambda = t/(\sigma^2 + Mt/3)$ for $t > 0$. Then $1 - \lambda M/3 = \sigma^2/(\sigma^2 + Mt/3)$ and $g \sigma^2 = \lambda t/2$, so @prop:mci-laplace gives the bound $n e^{-\lambda t/2}$, which is @eq:mci-bernstein-one. The matrices $-X_i$ satisfy the same hypotheses, and the union bound (@thm:union-bound) gives @eq:mci-bernstein. For $t = 0$ both bounds are at least $1$.
:::

Now $\sigma^2$ is the norm of the sum, not the sum of the norms. In @ex:mci-aw-loss it is $1$ and not $n$.

::: corollary cor:mci-expectation (The mean of the norm) {lean="none: rests on Lieb's concavity theorem"}
Let $X_1, \ldots, X_N$ be as in @thm:mci-bernstein, where $\sigma = 0$ is allowed. Then
$$ \mathbb{E} \lVert S \rVert \le \sigma \sqrt{2 \log(2n)} + \frac M3 \log(2n) . $$ {#eq:mci-expectation}
For $\mathbb{E} \lambda_{\max}(S)$ the same bound holds with $n$ in the place of $2n$.
:::

::: corollary cor:mci-rectangular (Rectangular matrices) {lean="none: rests on Lieb's concavity theorem"}
Let $X_1, \ldots, X_N$ be independent random $m \times n$ matrices with $\mathbb{E} X_i = 0$ and $\lVert X_i \rVert \le M$ almost surely. Let $\sigma^2$ be the larger one of $\lVert \sum_i \mathbb{E} X_i X_i^{\mathsf T} \rVert$ and $\lVert \sum_i \mathbb{E} X_i^{\mathsf T} X_i \rVert$. Then @eq:mci-bernstein, for $\sigma > 0$, and @eq:mci-expectation hold for $S = \sum_i X_i$ with $m + n$ in the place of $2n$.
:::

The proofs are @exr:mci-expectation and @exr:mci-rectangular. The second one puts $X$ and $X^{\mathsf T}$ into a symmetric matrix of the order $m + n$ with zeros in the two diagonal blocks. @fig:mci-bernstein compares the two bounds with a simulation.

::: figure fig:mci-bernstein {fig=p8-mci-bernstein width=0.85}
The sum of $1{,}000$ matrices $\pm(e_j e_k^{\mathsf T} + e_k e_j^{\mathsf T})$ for random signs and random pairs $j \ne k$, with $n = 50$. The solid line is the share of $2{,}000$ draws with $\lVert S \rVert \ge t$, the dashed line is @eq:mci-bernstein, cut at $1$, and the dotted line is at the bound @eq:mci-expectation.
:::

For random signs no term with $M$ is needed.

::: theorem thm:mci-khinchin (Matrix Khinchin inequality) {lean="none: rests on Lieb's concavity theorem"}
Let $A_1, \ldots, A_N$ be symmetric $n \times n$ matrices and $\sigma^2 = \lVert \sum_i A_i^2 \rVert > 0$. Then for every $t \ge 0$
$$ \mathbb{P}\Big( \Big\lVert \sum_i \varepsilon_i A_i \Big\rVert \ge t \Big) \le 2n \, e^{-t^2/(2\sigma^2)} , \qquad \mathbb{E} \Big\lVert \sum_i \varepsilon_i A_i \Big\rVert \le \sigma \sqrt{2 \log(2n)} . $$ {#eq:mci-khinchin}
The same is true for independent $N(0, 1)$ variables in the place of the signs.
:::

This is the **matrix Khinchin inequality** for the operator norm. @exr:mci-khinchin has the proof. For positive semidefinite summands a third function gives a bound on both ends of the spectrum.

::: theorem thm:mci-chernoff (Matrix Chernoff inequality) {lean="none: rests on Lieb's concavity theorem"}
Let $X_1, \ldots, X_N$ be independent random positive semidefinite $n \times n$ matrices with $\lVert X_i \rVert \le M$ almost surely, where $M > 0$. Let $S = \sum_i X_i$, and let $\mu_+$ and $\mu_-$ be the largest and the smallest eigenvalue of $\mathbb{E} S$. Then
$$ \begin{aligned} \mathbb{P}\big( \lambda_{\max}(S) \ge (1 + \delta) \mu_+ \big) &\le n \Big( \frac{e^{\delta}}{(1 + \delta)^{1 + \delta}} \Big)^{\mu_+/M} & &(\delta > 0) , \\ \mathbb{P}\big( \lambda_{\min}(S) \le (1 - \delta) \mu_- \big) &\le n \Big( \frac{e^{-\delta}}{(1 - \delta)^{1 - \delta}} \Big)^{\mu_-/M} & &(0 < \delta < 1) . \end{aligned} $$ {#eq:mci-chernoff}
:::

This is the **matrix Chernoff inequality**.

::: proof
Let $\lambda \ne 0$ and $\varphi = (e^{\lambda M} - 1)/M$. The convex function $e^{\lambda x}$ is below its chord on $[0, M]$, so $e^{\lambda x} \le 1 + \varphi x$ there. As in the last proof, $\log \mathbb{E} e^{\lambda X_i} \preceq \varphi \, \mathbb{E} X_i$ and $\mathbb{E} \operatorname{tr} e^{\lambda S} \le \operatorname{tr} e^{\varphi \mathbb{E} S}$.

For $\lambda = \frac1M \log(1 + \delta)$ we have $\varphi = \delta/M > 0$, and the trace is at most $n e^{\varphi \mu_+}$. By @prop:mci-laplace the first probability is at most $n \exp\big( - \lambda (1 + \delta) \mu_+ + \delta \mu_+/M \big)$. For $\lambda = \frac1M \log(1 - \delta)$ we have $\varphi = -\delta/M < 0$, and the trace is at most $n e^{\varphi \mu_-}$. Use @prop:mci-laplace for $-S$ with the parameter $-\lambda > 0$ and the level $-(1 - \delta) \mu_-$.
:::

::: example ex:mci-coupons (Collecting coupons)
Let $J_1, \ldots, J_N$ be independent and uniform on $\{1, \ldots, n\}$, and $X_i = e_{J_i} e_{J_i}^{\mathsf T}$. Then $S$ is diagonal, and its entry number $j$ counts the draws of the coupon $j$. Here $M = 1$ and $\mathbb{E} S = \frac Nn I$. The collection is complete when $\lambda_{\min}(S) > 0$. As $\delta \to 1$ in @eq:mci-chernoff, the base tends to $e^{-1}$, so
$$ \mathbb{P}\big( \lambda_{\min}(S) = 0 \big) \le n e^{-N/n} . $$
For $N \ge n (\log n + 3)$ this is at most $e^{-3} \approx 0.050$. With $N \le (1 - \eta) n \log n$ draws for a fixed $\eta > 0$ the collection is incomplete with a probability that tends to $1$ (@exr:mci-coupons).
:::

::: check chk:mci-bernstein
1. Let all $X_i$ have the same law. What are $\sigma^2$ and the bound @eq:mci-expectation for $S/N$?
2. Why is the bound @eq:mci-bernstein useless for $t \le \sigma \sqrt{2 \log(2n)}$?
3. What does the first line of @eq:mci-chernoff say if all $X_i$ are $0$?
:::
