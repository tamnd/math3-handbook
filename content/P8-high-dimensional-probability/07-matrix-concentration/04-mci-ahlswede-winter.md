---
title: One summand at a time
---

The Golden-Thompson inequality gives a first bound for the exponential moment of a sum. We need one more fact. For positive semidefinite $P$ and $Q$
$$ 0 \le \operatorname{tr}(PQ) \le \lVert Q \rVert \operatorname{tr} P , $$ {#eq:mci-trace-norm}
by part 4 of @lem:mci-order-rules, since $0 \preceq Q \preceq \lVert Q \rVert I$.

::: theorem thm:mci-ahlswede-winter (Ahlswede and Winter) {lean="none: rests on the Golden-Thompson inequality"}
Let $X_1, \ldots, X_N$ be independent random symmetric $n \times n$ matrices such that the entries of each $e^{X_i}$ are integrable. Then
$$ \mathbb{E} \operatorname{tr} \exp\Big( \sum_{i=1}^N X_i \Big) \le n \prod_{i=1}^N \lVert \mathbb{E} e^{X_i} \rVert . $$ {#eq:mci-ahlswede-winter}
:::

::: proof
Let $S_k = X_1 + \cdots + X_k$ and $S_0 = 0$. By @thm:mci-golden-thompson, $\operatorname{tr} e^{S_k} \le \operatorname{tr}(e^{S_{k-1}} e^{X_k})$, and the right side is at least $0$. The matrices $S_{k-1}$ and $X_k$ are independent. So by Tonelli's theorem (@thm:fub-tonelli) we may take the mean over $X_k$ first, for a fixed value of $S_{k-1}$. The trace is linear in $e^{X_k}$, and @eq:mci-trace-norm gives
$$ \mathbb{E} \operatorname{tr} e^{S_k} \le \mathbb{E} \operatorname{tr}\big( e^{S_{k-1}} \, \mathbb{E} e^{X_k} \big) \le \lVert \mathbb{E} e^{X_k} \rVert \, \mathbb{E} \operatorname{tr} e^{S_{k-1}} . $$
Use this for $k = N, \ldots, 1$. At the end $\operatorname{tr} e^{S_0} = \operatorname{tr} I = n$.
:::

This is the factor $n$ that we expected. For the random signs $X_i = \lambda \varepsilon_i A_i$ the mean $\mathbb{E} e^{X_i} = \cosh(\lambda A_i)$ has a norm of at most $e^{\lambda^2 \lVert A_i \rVert^2/2}$, because $\cosh x \le e^{x^2/2}$ for each number $x$. If not all $A_i$ are $0$, then @prop:mci-laplace with $\lambda = t / \sum_i \lVert A_i \rVert^2$ gives
$$ \mathbb{P}\Big( \Big\lVert \sum_i \varepsilon_i A_i \Big\rVert \ge t \Big) \le 2n \exp\Big( - \frac{t^2}{2 \sum_i \lVert A_i \rVert^2} \Big) \qquad (t > 0) . $$ {#eq:mci-aw-signs}

This is Hoeffding's inequality with the numbers $\lVert A_i \rVert$, up to the factor $n$. But the parameter $\sum_i \lVert A_i \rVert^2$ is often too large.

::: example ex:mci-aw-loss (A loss of a factor $n$)
Let $N = n$ and $A_i = e_i e_i^{\mathsf T}$. Then $\sum_i \lVert A_i \rVert^2 = n$, and @eq:mci-aw-signs says something only for $t$ of the order $\sqrt{n \log n}$. The truth is $\lVert \sum_i \varepsilon_i A_i \rVert = 1$. The matrix $\sum_i A_i^2 = I$ has the norm $1$.
:::

The loss is in the last step of the proof. In step $k$ the norm of $\mathbb{E} e^{X_k}$ takes the worst direction for $X_k$. In the example each summand has its own direction, and the proof adds up the worst cases as if they came together. For summands with the same law there is no loss of this kind, because all of them have the same worst direction.

To keep the directions we must keep the matrices together until the end. The number $\prod_i \lVert \mathbb{E} e^{X_i} \rVert$ is $\exp\big( \sum_i \lambda_{\max}(\log \mathbb{E} e^{X_i}) \big)$. We want the largest eigenvalue of the sum in place of the sum of the largest eigenvalues:
$$ \mathbb{E} \operatorname{tr} \exp\Big( \sum_i X_i \Big) \le \operatorname{tr} \exp\Big( \sum_i \log \mathbb{E} e^{X_i} \Big) . $$ {#eq:mci-wish}
For $N = 1$ this is an equality. For $N = 2$ the Golden-Thompson inequality gives $\operatorname{tr}\big( \mathbb{E} e^{X_1} \, \mathbb{E} e^{X_2} \big)$ as a bound. By the same inequality this number is at least the right side of @eq:mci-wish, and not at most. So @eq:mci-golden-thompson points in the wrong direction here, and @eq:mci-wish needs a new idea.

::: check chk:mci-ahlswede-winter
1. Compute both sides of @eq:mci-ahlswede-winter for $N = 1$ and $X_1 = 0$.
2. Let $X_1, \ldots, X_N$ be independent and diagonal. Which bound for $\mathbb{E} \operatorname{tr} \exp(\sum_i X_i)$ do you get without any inequality for matrices?
3. Why must the entries of $e^{X_i}$ be integrable for the right side of @eq:mci-ahlswede-winter?
:::
