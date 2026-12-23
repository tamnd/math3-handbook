---
title: The logarithm of the dimension
---

By @thm:mci-khinchin the norm of $S = \sum_i \varepsilon_i A_i$ has a mean of at most $\sigma \sqrt{2 \log(2n)}$. It is also at least $\sigma/\sqrt3$ (@exr:mci-lower). So only the logarithm is open, and it depends on the matrices $A_i$.

::: example ex:mci-gaussian-diagonal (A diagonal matrix)
Let $D = \sum_{i \le n} g_i e_i e_i^{\mathsf T}$ with independent $N(0, 1)$ variables $g_i$. Then $\sigma = 1$ and $\lVert D \rVert = \max_i \lvert g_i \rvert$. By @prop:sgv-gaussian-maximum $\mathbb{E} \lVert D \rVert$ divided by $\sqrt{2 \log n}$ has a lower limit of at least $1$, and by @thm:mci-khinchin the limit is $1$. Here the logarithm is needed, with the constant $\sqrt2$.
:::

::: example ex:mci-gaussian-full (A full matrix)
Let $G$ be a symmetric $n \times n$ matrix with independent $N(0, 1)$ entries on and above the diagonal. Then $G = \sum_{i \le j} g_{ij} A_{ij}$, where $A_{ij}$ has the entry $1$ at the places $(i, j)$ and $(j, i)$. The square $A_{ij}^2$ is $e_i e_i^{\mathsf T} + e_j e_j^{\mathsf T}$ for $i \ne j$, so $\sum A_{ij}^2 = nI$ and $\sigma = \sqrt n$. The bound is $\sqrt{2n \log(2n)}$. But the part of $G$ on and above the diagonal, and the part below it, are matrices with independent entries of mean $0$, some of them $0$. So @thm:rmn-upper with @exr:rmn-mean-norm gives $\mathbb{E} \lVert G \rVert \le C \sqrt n = C \sigma$, with no logarithm.
:::

@fig:mci-diagonal shows both matrices. In the diagonal family each eigenvalue is an independent chance for a large value. In the full family the matrices $A_{ij}$ share no basis of eigenvectors, and a direction that is good for one of them is of no use to most others.

::: figure fig:mci-diagonal {fig=p8-mci-diagonal width=0.85}
The mean of $\lVert S \rVert / \sigma$ against $n$ on a logarithmic axis, from $200$ draws for each point. Dots: the diagonal matrix $D$. Squares: the full matrix $G$. The dashed line is the bound $\sqrt{2 \log(2n)}$.
:::

A theorem from 2023 measures this effect. Let $S = \sum_i g_i A_i$ with independent $N(0, 1)$ variables, and let $v^2$ be the largest value of $\sum_i (\operatorname{tr} A_i R)^2$ over the matrices $R$ with $\lVert R \rVert_F = 1$. Bandeira, Boedihardjo and van Handel proved that
$$ \mathbb{E} \lVert S \rVert \le 2\sigma + C v^{1/2} \sigma^{1/2} (\log n)^{3/4} $$ {#eq:mci-free}
[@bandeira2023]. For $D$ we have $v = \sigma = 1$, and the second term is large. For $G$ we have $v = \sqrt2$ and $\sigma = \sqrt n$, and the second term is of smaller order than $2 \sqrt n$. The proof compares $S$ with an operator on a space of infinite dimension, and we do not give it.

The dimension is also the wrong number when the variance sits in few directions. For a positive semidefinite $V \ne 0$ the number
$$ r(V) = \frac{\operatorname{tr} V}{\lVert V \rVert} $$ {#eq:mci-effective-rank}
is the **effective rank** of $V$. It is between $1$ and the rank of $V$. For the eigenvalues $1, \frac14, \frac19, \ldots, \frac1{n^2}$ it is below $\pi^2/6 < 1.65$ for each $n$.

::: theorem thm:mci-intrinsic (Bernstein with the effective rank) {lean="none: rests on Lieb's concavity theorem"}
Let $X_1, \ldots, X_N$ and $S$ be as in @thm:mci-bernstein, where $\sum_i \mathbb{E} X_i^2 = 0$ is allowed. Let $V \ne 0$ be a matrix with $\sum_i \mathbb{E} X_i^2 \preceq V$, and now put $\sigma^2 = \lVert V \rVert$. Then for every $t \ge \sigma + \frac M3$
$$ \mathbb{P}\big( \lVert S \rVert \ge t \big) \le 8 \, r(V) \exp\Big( - \frac{t^2}{2(\sigma^2 + Mt/3)} \Big) . $$ {#eq:mci-intrinsic}
:::

The factor $n$ came from the trace of $e^{gV}$, where each small eigenvalue of $V$ adds nearly $1$. The proof takes these ones away before it applies Markov's inequality.

::: proof
If $M = 0$, then $S = 0$ and there is nothing to prove. The proof of @eq:mci-bernstein-moment holds for this $V$ too, by @prop:mci-trace-monotone. Let $\lambda = t/(\sigma^2 + Mt/3)$ and $g$ as in the proof of @thm:mci-bernstein, so $g \sigma^2 = \lambda t/2$. Let $\psi(x) = e^{\lambda x} - \lambda x - 1$. This function is at least $0$, and it is increasing for $x \ge 0$. If $\lambda_{\max}(S) \ge t$, then $\psi(t) \le \psi(\lambda_{\max}(S)) \le \operatorname{tr} \psi(S)$. Since $\mathbb{E} S = 0$, @eq:mci-bernstein-moment gives
$$ \mathbb{P}\big( \lambda_{\max}(S) \ge t \big) \le \frac{\mathbb{E} \operatorname{tr} \psi(S)}{\psi(t)} = \frac{\mathbb{E} \operatorname{tr} e^{\lambda S} - n}{\psi(t)} \le \frac{\operatorname{tr}(e^{gV} - I)}{\psi(t)} . $$
The function $e^{gx} - 1$ is convex and $0$ at $x = 0$. So on $[0, \sigma^2]$ it is at most $\frac{x}{\sigma^2} (e^{g\sigma^2} - 1)$. The sum over the eigenvalues of $V$ is at most $r(V) e^{g \sigma^2}$.

Put $a = \lambda t > 0$. The first terms of the series give $e^a - a - 1 \ge \frac{a^2}{2} + \frac{a^3}{6} + \frac{a^4}{24} + \frac{a^5}{120}$. This minus $\frac13 a^2 (1 + a)$ is $\frac{a^2}{120} (20 - 20a + 5a^2 + a^3) > 0$, because $20 - 20a + 5a^2 = 5(a - 2)^2 \ge 0$. So $\frac{e^a}{\psi(t)} = 1 + \frac{1 + a}{e^a - a - 1} \le 1 + \frac{3}{a^2}$. From $t \ge \sigma + \frac M3$ we get $t(t - \frac M3) \ge \sigma^2$, that is, $a = t^2/(\sigma^2 + Mt/3) \ge 1$. So the probability is at most $4 r(V) e^{-a + g\sigma^2} = 4 r(V) e^{-a/2}$. The matrices $-X_i$ give the other half.
:::

Chapter 11 uses the effective rank for the covariance matrix of a law with few large directions.

::: check chk:mci-logarithm
1. Compute $r(V)$ for $V = I$, for a projection of the rank $k$, and for $V = \operatorname{diag}(1, \frac12, \frac14, \frac18)$.
2. In the full matrix $G$ replace all entries outside the diagonal by $0$. How do $\sigma$ and the order of $\mathbb{E} \lVert G \rVert$ change?
3. Compare @eq:mci-intrinsic for $V = \sum_i \mathbb{E} X_i^2$ and for $V = \sigma^2 I$ with @eq:mci-bernstein.
:::
