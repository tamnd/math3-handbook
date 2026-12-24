---
title: The first principal component
---

Principal component analysis looks for the direction in which the data have the largest spread. Let $X$ have the mean $0$. Then this is a unit eigenvector $v$ of $\Sigma$ for the largest eigenvalue. From the sample we compute an eigenvector $v_N$ of $\Sigma_N$. The two are near each other if the error of $\Sigma_N$ is small compared with the gap after the first eigenvalue of $\Sigma$.

::: proposition prop:aps-components (Error of the first component) {lean="none: not in Mathlib"}
Let $n \ge 2$, and let $\lambda_1 \ge \lambda_2 \ge \cdots$ be the eigenvalues of $\Sigma$, with $\gamma = \lambda_1 - \lambda_2 > 0$. Let $v$ be a unit eigenvector of $\Sigma$ for $\lambda_1$. For each unit eigenvector $v_N$ of $\Sigma_N$ for its largest eigenvalue
$$ \min_{\sigma \in \{-1, 1\}} \lvert v - \sigma v_N \rvert \le \frac{2 \sqrt2}{\gamma} \, \lVert \Sigma_N - \Sigma \rVert . $$ {#eq:aps-components}
If $X$ satisfies @eq:aps-relative, the largest left side over all choices of $v_N$ has a mean of at most $C K^2 \frac{\lVert \Sigma \rVert}{\gamma} \big( \sqrt{n/N} + n/N \big)$.
:::

The proof is @exr:aps-components. The matrix $\Sigma_N$ may have a largest eigenvalue with several eigenvectors, and the bound holds for all of them. The factor $\lVert \Sigma \rVert/\gamma$ says that a small gap needs more samples.

::: example ex:aps-groups (Two groups in a cloud)
Let $u \in \mathbb{R}^n$ be a vector and $X = \varepsilon_0 u + g$, with a random sign $\varepsilon_0$ and an independent standard Gaussian vector $g$. The points come from two groups with the centres $u$ and $-u$. We see the points but not the signs. Here
$$ \Sigma = I + u u^{\mathsf T} , \qquad \lambda_1 = 1 + \lvert u \rvert^2 , \quad \lambda_2 = \cdots = \lambda_n = 1 , \quad v = u/\lvert u \rvert . $$
The first component is the direction of the centres, and the gap is $\lvert u \rvert^2$. The $\psi_2$ norm of $\langle X, x \rangle$ is at most $\frac{\lvert \langle u, x \rangle \rvert}{\sqrt{\log 2}} + \sqrt{\frac83} \lvert x \rvert$, so by the inequality of Cauchy and Schwarz $K = 2.1$ satisfies @eq:aps-relative. The projection $\langle X, v \rangle = \varepsilon_0 \lvert u \rvert + \langle g, v \rangle$ separates the groups if $\lvert u \rvert$ is large. So we sort the points by the sign of $\langle X_i, v_N \rangle$. @fig:aps-components shows a case in the plane.

In $\mathbb{R}^{50}$ with $\lvert u \rvert = 2$ one sample of $N = 400$ points gave $\lvert \langle v, v_N \rangle \rvert = 0.978$, and the sign was wrong for $9$ points. With the exact $v$ each point has a wrong sign with the probability $\mathbb{P}(g_1 > 2) = 0.023$, which is $9.1$ points in the mean.
:::

::: figure fig:aps-components {fig=p8-aps-components width=0.6}
A sample of $200$ points in the plane for $u = (2, 1)$. Filled dots have the sign $\varepsilon_0 = 1$, and open dots have $\varepsilon_0 = -1$. Solid line: the first component $v_N$ of the sample. Dashed line: the direction of $u$. Dotted line: the points $x$ with $\langle x, v_N \rangle = 0$, which separates the two sorted groups.
:::

If most of the spread of $X$ is in few directions, the full dimension is too large in @eq:aps-covariance. The effective rank is the right number there.

::: theorem thm:aps-effective-rank (Bound with the effective rank) {lean="none: not in Mathlib"}
Let $X$ satisfy @eq:aps-relative and $\Sigma \ne 0$, and let $r = r(\Sigma)$ be the effective rank. Then
$$ \mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le C K^4 \Big( \sqrt{\frac rN} + \frac rN \Big) \lVert \Sigma \rVert . $$ {#eq:aps-effective-rank}
:::

No dimension is left, not even in a logarithm. The proof needs a finer method than one net for the whole sphere, because the ellipsoid $\Sigma^{1/2} S^{n-1}$ is thin in most directions. We state the result here without a proof, and Chapter 12 proves it in Section 12.7 with the method of generic chaining.

::: example ex:aps-decay (Falling eigenvalues)
Let $\Sigma = \operatorname{diag}(1, \frac14, \frac19, \ldots, \frac1{n^2})$. Then $r(\Sigma) < \frac{\pi^2}{6} < 1.65$ for every $n$. A fixed number of samples gives the same relative accuracy in all dimensions. For $\Sigma = I + uu^{\mathsf T}$ the effective rank is $(n + \lvert u \rvert^2)/(1 + \lvert u \rvert^2)$. It is small only if $\lvert u \rvert^2$ is of the order $n$ or larger.
:::

::: check chk:aps-components
1. Why does @eq:aps-components have a minimum over two signs?
2. What happens in @ex:aps-groups for $u = 0$?
3. Compare @eq:aps-covariance and @eq:aps-effective-rank for a matrix $\Sigma$ of rank $k$.
:::
