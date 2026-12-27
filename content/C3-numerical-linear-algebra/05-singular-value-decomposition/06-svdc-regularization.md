---
title: Ill-posed problems and regularization
---

Return to the blurred signal of @sec:svdc-opening. The function `Problem` takes the signal $x$ with a box on $(0.2, 0.45)$ and a smooth bump at 0.7. It forms $b = A x + e$ with the blurring matrix @eq:svdc-blur and noise $e$ of norm $10^{-3} \lVert A x \rVert = 3.98 \cdot 10^{-3}$.

## Why the naive solution fails

The matrix is nonsingular, so $A^{-1} b$ exists. In the SVD $A = U \Sigma V^{\mathsf T}$ it reads
$$ A^{-1} b = \sum_{i = 1}^{n} \frac{u_i^{\mathsf T} b}{\sigma_i} v_i = x + \sum_{i = 1}^{n} \frac{u_i^{\mathsf T} e}{\sigma_i} v_i . $$ {#eq:svdc-naive}
The noise has no preferred direction, so its coefficients $u_i^{\mathsf T} e$ all have about the size $\lVert e \rVert / \sqrt{64} = 5.0 \cdot 10^{-4}$. Divided by $\sigma_i$, which falls below $10^{-16}$, they swamp $x$. A plot of $\lvert u_i^{\mathsf T} b \rvert$ against $\sigma_i$ shows what the data can support (@fig:svdc-picard).

::: figure fig:svdc-picard {fig=c3-svdc-picard width=0.9}
The Picard plot of the blurring problem: $\sigma_i$ (black line), $\lvert u_i^{\mathsf T} b \rvert$ (accent dots) and their ratio (circles), on a log scale. The dashed line is the noise level $\lVert e \rVert / 8 = 5.0 \cdot 10^{-4}$. The coefficients follow $\sigma_i$ down to this level and then stay near it, and the ratios grow beyond $10^{12}$.
:::

For small $i$ the coefficients $u_i^{\mathsf T} b$ fall faster than $\sigma_i$, and the ratios fall, smallest at $i = 17$. The values $\sigma_i$ cross the noise level at $i = 29$. From there on, $u_i^{\mathsf T} b$ is mostly noise, with the median $4.0 \cdot 10^{-4}$ over $i > 30$, and the ratios grow like $1/\sigma_i$. Hansen named the property of the exact data that makes the first part work [@hansen1990].

::: definition def:svdc-picard (Discrete Picard condition) {lean="none: an informal definition, since a decay on average above the noise level is not a mathematical condition"}
Let $A = U \Sigma V^{\mathsf T}$, and let $b_{\mathrm{ex}} = A x_{\mathrm{ex}}$ be the exact right side. The data satisfy the **discrete Picard condition** if the coefficients $\lvert u_i^{\mathsf T} b_{\mathrm{ex}} \rvert$ decay faster than the singular values $\sigma_i$, on average, as long as $\sigma_i$ is above the noise level.
:::

Under it, the first terms of @eq:svdc-naive carry the signal and the last terms carry the noise. A good method keeps the first terms and damps the rest.

## Filters

A filtered solution has the form
$$ x_\varphi = \sum_{i = 1}^{n} \varphi_i \, \frac{u_i^{\mathsf T} b}{\sigma_i} \, v_i $$ {#eq:svdc-filtered}
with filter factors $0 \le \varphi_i \le 1$. The truncated SVD of rank $k$ takes $\varphi_i = 1$ for $i \le k$ and $\varphi_i = 0$ beyond, so $x_k$ is the solution $A_k^{+} b$ of the problem with $A_k$ in place of $A$. For the blurred signal the best rank is $k = 23$, with the relative error $\lVert x_k - x \rVert / \lVert x \rVert = 0.157$. The second filter is smooth.

::: definition def:svdc-tikhonov (Tikhonov regularization)
Let $A$ be a real $m \times n$ matrix, $b \in \mathbb R^{m}$ and $\lambda > 0$. In **Tikhonov regularization** the solution $x_\lambda$ minimizes
$$ \lVert A x - b \rVert_2^{2} + \lambda^{2} \lVert x \rVert_2^{2} . $$ {#eq:svdc-tikhonov}
The number $\lambda$ is the regularization parameter.
:::

::: lean def:svdc-tikhonov
:::

Tikhonov proposed the method in 1963 for integral equations [@tikhonov1963]. In statistics the same method is ridge regression [@hoerl1970].

::: proposition prop:svdc-tikhonov-stacked (Tikhonov as least squares)
For $\lambda > 0$, $x_\lambda$ is the unique least squares solution of
$$ \min_x \, \Bigl\lVert \begin{pmatrix} A \\ \lambda I \end{pmatrix} x - \begin{pmatrix} b \\ 0 \end{pmatrix} \Bigr\rVert_2 , $$ {#eq:svdc-stacked}
and it solves $(A^{\mathsf T} A + \lambda^{2} I) x = A^{\mathsf T} b$.
:::

::: proof
The square of the norm in @eq:svdc-stacked is $\lVert A x - b \rVert^{2} + \lVert \lambda x \rVert^{2}$, which is @eq:svdc-tikhonov. The stacked matrix has the independent columns of $\lambda I$, so the least squares solution is unique and solves the normal equations (@thm:normal-equations). Its Gram matrix is $A^{\mathsf T} A + \lambda^{2} I$, and its product with $(b, 0)$ is $A^{\mathsf T} b$.
:::

::: lean prop:svdc-tikhonov-stacked
:::

So Householder QR of the $(m + n) \times n$ stacked matrix computes $x_\lambda$ without forming $A^{\mathsf T} A$ (@exr:svdc-stacked).

::: theorem thm:svdc-filter (Tikhonov is a filter) {lean="none: the statement is written in the coefficients of a full SVD with its singular vectors, and Mathlib has no SVD of a rectangular matrix"}
Let $A = U \Sigma V^{\mathsf T}$ be an SVD with singular values $\sigma_1, \dots, \sigma_n$, $m \ge n$, and $\lambda > 0$. Then $x_\lambda$ is the filtered solution @eq:svdc-filtered with
$$ \varphi_i = \frac{\sigma_i^{2}}{\sigma_i^{2} + \lambda^{2}} , $$ {#eq:svdc-tik-filter}
where the term is 0 when $\sigma_i = 0$. With $c_i = u_i^{\mathsf T} b$ and $b_\perp$ the part of $b$ outside the span of $u_1, \dots, u_n$,
$$ \lVert x_\lambda \rVert_2^{2} = \sum_{\sigma_i > 0} \Bigl( \frac{\varphi_i c_i}{\sigma_i} \Bigr)^{2} , \qquad \lVert A x_\lambda - b \rVert_2^{2} = \sum_{i = 1}^{n} \bigl( (1 - \varphi_i) c_i \bigr)^{2} + \lVert b_\perp \rVert_2^{2} . $$ {#eq:svdc-lnorms}
:::

::: proof
Write $x = V y$. Since $V$ is orthogonal, $\lVert x \rVert = \lVert y \rVert$, and $U^{\mathsf T}(A x - b)$ has the entries $\sigma_i y_i - c_i$ for $i \le n$ and the entries of $-U^{\mathsf T} b_\perp$ beyond. So @eq:svdc-tikhonov equals
$$ \sum_{i = 1}^{n} \bigl( (\sigma_i y_i - c_i)^{2} + \lambda^{2} y_i^{2} \bigr) + \lVert b_\perp \rVert^{2} . $$
Each term depends on one $y_i$, and its derivative $2 \sigma_i (\sigma_i y_i - c_i) + 2 \lambda^{2} y_i$ vanishes at $y_i = \sigma_i c_i / (\sigma_i^{2} + \lambda^{2}) = \varphi_i c_i / \sigma_i$. The term is a strictly convex quadratic, so this is its minimum. Then $\sigma_i y_i - c_i = -(1 - \varphi_i) c_i$, which gives @eq:svdc-lnorms.
:::

@fig:svdc-filter compares the two filters. Tikhonov keeps the components with $\sigma_i \gg \lambda$ and multiplies those with $\sigma_i \ll \lambda$ by about $\sigma_i^{2} / \lambda^{2}$. Then the noise term $\varphi_i (u_i^{\mathsf T} e) / \sigma_i$ is about $\sigma_i (u_i^{\mathsf T} e) / \lambda^{2}$, which is small.

::: figure fig:svdc-filter {fig=c3-svdc-filter width=0.8}
The filter factors as functions of $\sigma$ for $\lambda = 10^{-3}$. The truncated SVD that keeps the values $\sigma_i > \lambda$ has the step (black). Tikhonov regularization has the smooth curve (accent), equal to $\tfrac12$ at $\sigma = \lambda$, above 0.99 for $\sigma \ge 10 \lambda$ and below 0.01 for $\sigma \le \lambda / 10$.
:::

## The L-curve

If $\lambda$ is too small, noise dominates, and at $\lambda = 10^{-6}$ the error $\lVert x_\lambda - x \rVert / \lVert x \rVert$ is above 98. If $\lambda$ is too large, the signal is smoothed away. As $\lambda$ grows, the residual norm grows and the solution norm falls (@exr:svdc-lcurve). Plotted against each other on log scales, the two norms trace the **L-curve**, named for its shape. Hansen proposed the corner, the point of largest curvature, as the parameter [@hansen1992].

::: algorithm alg:svdc-tikhonov (Tikhonov regularization with the L-curve)
1. compute the SVD $A = U \Sigma V^{\mathsf T}$ and $c = U^{\mathsf T} b$
2. for $\lambda$ on a grid $\lambda_1 < \dots < \lambda_N$, evenly spaced in $\log \lambda$:
3. | $\varphi_i \leftarrow \sigma_i^{2} / (\sigma_i^{2} + \lambda^{2})$, and $\rho_j$, $\eta_j \leftarrow$ the two norms of @eq:svdc-lnorms
4. find the derivatives of $p = \log \rho$ and $q = \log \eta$ with respect to $\log \lambda$ by differences
5. $j^{*} \leftarrow$ the index of the largest curvature $(p' q'' - p'' q') / (p'^{2} + q'^{2})^{3/2}$
6. return $\lambda_{j^{*}}$ and $x_{\lambda_{j^{*}}} = \sum_i \varphi_i (c_i / \sigma_i) v_i$
:::

After the SVD, each $\lambda$ costs $O(n)$ flops, so a fine grid is cheap. The functions `LCurve` and `Corner` carry out lines 2 to 5.

In @fig:svdc-lcurve the corner gives the relative error 0.205. The best $\lambda$ on the grid, $5.37 \cdot 10^{-3}$, gives 0.162, and the best truncated SVD gives 0.157. Those two need the exact $x$, which a real problem does not have. The corner is a heuristic, and it fails when the curve has no clear corner.

::: figure fig:svdc-lcurve {fig=c3-svdc-lcurve width=0.85}
The L-curve of the blurring problem for 601 values $\lambda = 10^{-6 + j/100}$: $\lVert x_\lambda \rVert$ against $\lVert A x_\lambda - b \rVert$, on log scales. The corner (accent) is at $\lambda = 9.77 \cdot 10^{-4}$, with residual $3.05 \cdot 10^{-3}$, $\lVert x_\lambda \rVert = 4.46$ and relative error 0.205. The hollow circle marks the $\lambda$ with the smallest error.
:::

::: check chk:svdc-regularization
1. Why do the coefficients $\lvert u_i^{\mathsf T} b \rvert$ in @fig:svdc-picard stop falling near $5 \cdot 10^{-4}$?
2. What is the Tikhonov factor for $\sigma = 3 \lambda$?
3. Which is cheaper for many values of $\lambda$: one SVD, or a QR of @eq:svdc-stacked for each $\lambda$?
:::
