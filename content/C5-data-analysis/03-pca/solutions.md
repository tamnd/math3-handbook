---
title: Solutions
---

## Check yourself

::: answer chk:eym-opening
1. The centred columns of these three pixels are 0, so the column $l$ of $S$ is 0 for each of them. Then $S e_l = 0$, and the three unit vectors $e_l$ of these pixels are eigenvectors with the eigenvalue 0.
2. The centred data are multiplied by 2, so $S$ is multiplied by 4. The eigenvalues are multiplied by 4, and the eigenvectors stay the same. So the principal directions and the shares of variance do not change.
3. No. By @thm:best-subspace the first two principal directions hold the most variance of all planes, and in the form @eq:eym-trace-max the largest value of $\operatorname{tr}(W^{\mathsf T} S W)$ is $\lambda_1 + \lambda_2$.
:::

::: answer chk:eym-svd
1. $\lambda_j = \sigma_j^2 / (n - 1)$ gives $36 / 9 = 4$, $9 / 9 = 1$ and 0. The share of the first component is $4 / 5 = 0.8$.
2. The SVD must stay true: $X_c = U \Sigma V^{\mathsf T}$ needs $u_j = X_c v_j / \sigma_j$. If $v_j$ changes its sign and $u_j$ does not, the term $\sigma_j u_j v_j^{\mathsf T}$ changes its sign, and the product is no longer $X_c$.
3. It diagonalizes the Gram matrix $G = X_c X_c^{\mathsf T}$, of order 50, in place of $S$ of order 10000.
:::

::: answer chk:eym-choose
1. The sum of the eigenvalues is the trace. Each diagonal entry of a correlation matrix is the correlation of a variable with itself, which is 1. So the trace is $p$.
2. The mean of the eigenvalues is $4.5729 / 4 = 1.1432$. Only $\lambda_1 = 4.2282$ is above it, so Kaiser's rule keeps one component.
3. The largest eigenvalue of a sample covariance is the largest sample variance over all unit directions. So it is at least the sample variance of each column. Each of these has the true variance as its mean, so the mean of the largest eigenvalue is at least as large, and in practice larger.
:::

::: answer chk:eym-milestone
1. The singular values are 4, 2 and 1, and the best matrix is $\operatorname{diag}(4, 0, 0)$. The errors are 2 in the 2-norm, $\sqrt{2^2 + 1^2} = \sqrt 5$ in the Frobenius norm and $2 + 1 = 3$ in the nuclear norm.
2. No. It is a norm and a swap of the entries does not change it, but a change of sign does: $\Phi(1, -1) = 1$ and $\Phi(1, 1) = 3$.
3. Here $\sigma_1 = \sigma_2 = 1$, so the condition $\sigma_k > \sigma_{k+1}$ fails. For every unit vector $u$ the matrix $u u^{\mathsf T}$ has rank 1, and $I - u u^{\mathsf T}$ has the Frobenius norm 1, the least error. So there are infinitely many best approximations.
:::

::: answer chk:eym-stability
1. A loading is fixed only up to its sign, so $v_j$ and $-v_j$ describe the same component. The angle between the lines does not depend on these signs.
2. Since $0.1 \le g / 2$, the second form gives $\sin \theta_{\max} \le 2 \cdot 0.1 / 1 = 0.2$.
3. The span of the first two eigenvectors of $S$. It is stable by @thm:eym-direction-stability with $k = 2$, since the gap $\lambda_2(\Sigma) - \lambda_3(\Sigma)$ is positive. The single directions $v_1$ and $v_2$ are not stable.
:::

::: answer chk:eym-mds
1. The row means and the mean are all $\frac12$, so @eq:eym-double-centre gives $b_{11} = b_{22} = \frac14$ and $b_{12} = -\frac14$. The eigenvalue $\frac12$ has the eigenvector $(1, -1) / \sqrt 2$, and classical scaling gives the points $\frac12$ and $-\frac12$, at distance 1.
2. Since $J \mathbf{1} = 0$, we get $B \mathbf{1} = -\frac12 J D J \mathbf{1} = 0$.
3. By the proof of @thm:eym-torgerson, $B = (JY)(JY)^{\mathsf T}$ with $Y$ of size $100 \times 5$. So $\operatorname{rank} B \le 5$.
:::

::: answer chk:eym-beyond
1. The entries of $h_j$ are the correlations of variable $j$ with the first two scores. With all $p$ components, the scores give $Z = U \Sigma V^{\mathsf T}$ exactly, and the squared correlations of variable $j$ with all scores sum to its variance 1. So the first two of them sum to at most 1.
2. $\hat \sigma^2 = (1 + 1 + 1) / 3 = 1$. For $R = I$ the columns of $\hat W$ have the squared lengths $6 - 1 = 5$ and $3 - 1 = 2$. For other $R$ the columns change, and the sum of the squared lengths stays 7.
3. Principal components minimize the sum of the squared residuals. A residual of size 10 adds 100 to the sum, and a residual of size 1 adds 1. So one far point weighs as much as many near points, and the best plane turns toward it.
:::

## Exercises

::: solution exr:eym-iris-share
The total variance is $4.2282 + 0.2427 + 0.0782 + 0.0238 = 4.5729$. The shares are 92.46, 5.31, 1.71 and 0.52 percent. One component holds 92.46 percent and two hold 97.77 percent, so two components hold 95 percent.
:::

::: solution exr:eym-rank-one
The matrix is symmetric with the eigenvalues 4 and 2 and the eigenvectors $(1, 1) / \sqrt 2$ and $(1, -1) / \sqrt 2$. Both eigenvalues are positive, so $A = U \Sigma U^{\mathsf T}$ is an SVD with $\Sigma = \operatorname{diag}(4, 2)$ and $U = V$ the matrix of these eigenvectors. Then
$$ A_1 = 4 \cdot \frac12 \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix} , \qquad A - A_1 = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} . $$
The matrix $A - A_1$ has the single nonzero singular value $\sigma_2 = 2$. So both errors are 2.
:::

::: solution exr:eym-double-centre
The squared distances give
$$ D = \begin{pmatrix} 0 & 1 & 9 \\ 1 & 0 & 4 \\ 9 & 4 & 0 \end{pmatrix} , \qquad r = \bigl( \tfrac{10}{3}, \tfrac53, \tfrac{13}{3} \bigr) , \qquad m = \tfrac{28}{9} . $$
Then @eq:eym-double-centre gives
$$ B = \frac19 \begin{pmatrix} 16 & 4 & -20 \\ 4 & 1 & -5 \\ -20 & -5 & 25 \end{pmatrix} = y y^{\mathsf T} , \qquad y = \bigl( -\tfrac43, -\tfrac13, \tfrac53 \bigr) . $$
So $B$ has rank 1. Its eigenvalue is $\lVert y \rVert^2 = \frac{42}{9} = \frac{14}{3}$ with the eigenvector $y / \lVert y \rVert$. Classical scaling gives $Y_1 = y$ up to the sign: the points $-\frac43$, $-\frac13$ and $\frac53$. These are the given points shifted by their mean $\frac43$.
:::

::: solution exr:eym-ky-fan-small
With $n - 1 = 149$, the singular values are $\sqrt{149 \cdot 4.2282} = 25.10$, $6.01$, $3.41$ and $1.88$. By @thm:eym-mirsky-approximation and its corollaries the least errors are $\sigma_2 = 6.01$ in the 2-norm and $(\sigma_2^2 + \sigma_3^2 + \sigma_4^2)^{1/2} = 7.17$ in the Frobenius norm. They are $\sigma_2 + \sigma_3 + \sigma_4 = 11.31$ in the nuclear norm and $\sigma_2 + \sigma_3 = 9.43$ in the Ky Fan 2-norm. The matrix $A_1 = \sigma_1 u_1 v_1^{\mathsf T} = X_c v_1 v_1^{\mathsf T}$, the reconstruction of the centred flowers from the first component, attains all four. The test `TestIrisEigenvalues` checks these values.
:::

::: solution exr:eym-gauge-monotone
We show by induction on $\nu$ that $x$ is a convex combination of the vectors $D y$. For $\nu = 1$, let $t = x_1 / y_1$ if $y_1 > 0$ and $t = 1$ if $y_1 = 0$. Then $x_1 = \frac{1 + t}{2} y_1 + \frac{1 - t}{2} (-y_1)$.

For the step, write $x = (x', x_\nu)$ and $y = (y', y_\nu)$ with $x', y' \in \mathbb{R}^{\nu - 1}$. By induction $x' = \sum_{D'} c_{D'} D' y'$ with $c_{D'} \ge 0$ and $\sum c_{D'} = 1$. By the case $\nu = 1$, $x_\nu = a y_\nu + (1 - a)(-y_\nu)$ with $0 \le a \le 1$. Then
$$ x = \sum_{D'} c_{D'} \Bigl( a \begin{pmatrix} D' y' \\ y_\nu \end{pmatrix} + (1 - a) \begin{pmatrix} D' y' \\ -y_\nu \end{pmatrix} \Bigr) , $$
a convex combination of vectors $D y$ with the weights $c_{D'} a$ and $c_{D'} (1 - a)$.

A norm is convex, and $\Phi(D y) = \Phi(y)$ for every $D$. So $\Phi(x) \le \sum_D c_D \Phi(D y) = \Phi(y)$.
:::

::: solution exr:eym-ui-gauge
1. Here $\nu = 2$ and $\operatorname{diag}(x)$ is the $2 \times 3$ matrix with the rows $(x_1, 0, 0)$ and $(0, x_2, 0)$. Take
$$ \tilde P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \tilde P' = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
The factor $\tilde P$ swaps the rows and $\tilde P'^{\mathsf T}$ swaps the first two columns. So $\tilde P \operatorname{diag}(x) \tilde P'^{\mathsf T}$ has the rows $(x_2, 0, 0)$ and $(0, x_1, 0)$, which is $\operatorname{diag}(Px)$.
2. The singular values of $\operatorname{diag}(1, 0)$ and of $\operatorname{diag}(0, 1)$ are $(1, 0)$, so $N$ is $\Phi(1, 0) = 1$ for both. The singular values of their sum $I$ are $(1, 1)$, and $N(I) = 3$. Since $3 > 1 + 1$, the triangle inequality fails.
:::

::: solution exr:eym-gram-trick
From the thin SVD, $G = U \Sigma V^{\mathsf T} V \Sigma U^{\mathsf T} = U \Sigma^2 U^{\mathsf T}$, since $V^{\mathsf T} V = I_r$. So $G u_j = \sigma_j^2 u_j$ for $j \le r$, and $G$ is 0 on the orthogonal complement of the columns of $U$. Next, $X_c^{\mathsf T} u_j = V \Sigma U^{\mathsf T} u_j = \sigma_j v_j$, which gives the first formula of @eq:eym-gram-trick. Finally, $X_c v_j = U \Sigma V^{\mathsf T} v_j = \sigma_j u_j$.

Forming $G$ costs about $n^2 p = 2 \cdot 10^8$ operations, and its eigenvalues cost of order $n^3 = 10^6$. Forming $S$ costs about $n p^2 = 4 \cdot 10^{10}$, and its eigenvalues cost of order $p^3 = 8 \cdot 10^{12}$. So the route through $G$ is faster by a factor of about $4 \cdot 10^4$.
:::

::: solution exr:eym-two-norm-unique
$A - B = \operatorname{diag}(2 - b, 1)$ has the 2-norm $\max(\lvert 2 - b \rvert, 1)$. This equals $\sigma_2 = 1$, the least error by @thm:eym-mirsky-approximation, exactly when $1 \le b \le 3$. The Frobenius error $\sqrt{(2 - b)^2 + 1}$ is least only for $b = 2$, that is for $B = A_1$. @thm:eym-frobenius-unique claims uniqueness in the Frobenius norm only, and there $\sigma_1 = 2 > \sigma_2 = 1$ gives the single best $B = A_1$. In the 2-norm the best approximation need not be unique.
:::

::: solution exr:eym-standardize
Each column of $Z$ has the variance 1, so each diagonal entry of $R$ is 1, and the eigenvalues of $R$ sum to $\operatorname{tr} R = p$. Their mean is 1, and Kaiser's rule keeps the components above the mean. For the penguins, $2.754 + 0.773 + 0.365 + 0.108 = 4.000 = p$.

On the covariance matrix the threshold is the mean $\operatorname{tr}(S) / p$. With the mass in g the eigenvalues are about $6.43 \cdot 10^5$, 51.54, 16.04 and 2.34, with the mean 160840.63. Kaiser's rule keeps one component. It holds 99.99 percent of the variance, and its loading is almost the mass axis. With the mass in kg the eigenvalues are 213.44, 16.12, 2.37 and 0.15, with the mean 58.02. Kaiser's rule again keeps one component, with 91.97 percent of the variance, but now the flipper length has the largest loading.

So the count is the same, but the component measures a different variable. A change of units multiplies a variance by a constant and can decide which variable dominates. This is why variables in different units are standardized first. The test `TestPenguinUnits` checks these counts, shares and loadings.
:::

::: solution exr:eym-schatten-direct
By @eq:eym-weyl-shift, $\sigma_i(A - B) \ge \sigma_{i+k}(A) \ge 0$, with $\sigma_{i+k}(A) = 0$ for $i + k > \nu$. Since $t \mapsto t^p$ increases on $[0, \infty)$,
$$ \lVert A - B \rVert_{S_p}^p = \sum_{i=1}^{\nu} \sigma_i(A - B)^p \ge \sum_{i=1}^{\nu - k} \sigma_{i+k}(A)^p = \sum_{j > k} \sigma_j^p . $$
For the 2-norm, $\lVert A - B \rVert_2 = \sigma_1(A - B) \ge \sigma_{k+1}(A)$, the case $i = 1$. In both cases $A_k$ attains the bound. These arguments replace @prop:eym-gauge-monotone, since the monotone step is done term by term. They also replace @prop:eym-ui-gauge, since C3 already writes these norms as functions of the singular values.
:::

::: solution exr:eym-frobenius-unique
1. Here $\sigma_1 = \sigma_2 = 1$ and $\sigma_3 = 0$, so the least error of rank 1 is 1. For a unit vector $w$ in the span of $e_1$ and $e_2$ we have $A w = w$, so $B = w w^{\mathsf T}$ has rank 1. Then $A - B$ is the orthogonal projector onto the line in this plane perpendicular to $w$, with the Frobenius norm 1. So each such $B$ is a best approximation, and they are all different.
2. Let $P$ be the orthogonal projector onto the column space of $B$, so $PB = B$. As in @eq:eym-pythagoras, $\lVert A - B \rVert_F^2 = \lVert (I - P) A \rVert_F^2 + \lVert PA - B \rVert_F^2$. The matrix $PA$ has its columns in the column space of $B$, so its rank is at most $k$, and $\lVert A - PA \rVert_F \le \lVert A - B \rVert_F$. If $B$ is a best approximation, equality holds, so $\lVert PA - B \rVert_F = 0$ and $B = PA$.
:::

::: solution exr:eym-torgerson
1. We have $B \mathbf{1} = 0$. The eigenvectors $q_1, \dots, q_r$ belong to nonzero eigenvalues, so they are orthogonal to $\mathbf{1}$, an eigenvector for the eigenvalue 0. So $\mathbf{1}^{\mathsf T} Q_r = 0$ and $\mathbf{1}^{\mathsf T} Y = \mathbf{1}^{\mathsf T} Q_r \Lambda_r^{1/2} = 0$.
2. The distances are positive between different points. Any three of the four points form two pairs of neighbours and one opposite pair, with the sides 1, 1 and 2. Since $2 \le 1 + 1$, the triangle inequality holds, so this is a metric. With the points in the order of the cycle,
$$ D = \begin{pmatrix} 0 & 1 & 4 & 1 \\ 1 & 0 & 1 & 4 \\ 4 & 1 & 0 & 1 \\ 1 & 4 & 1 & 0 \end{pmatrix} . $$
All row means and the mean are $\frac32$, so $b_{ij} = -\frac12 (d_{ij} - \frac32)$. So $B$ is the circulant matrix with the first row $(\frac34, \frac14, -\frac54, \frac14)$. Its eigenvectors are $(1, \omega, \omega^2, \omega^3)$ for $\omega = 1, \mathrm{i}, -1, -\mathrm{i}$. The eigenvalues are $\frac34 + \frac14 \omega - \frac54 \omega^2 + \frac14 \omega^3$, that is 0, 2, $-1$ and 2. The eigenvalue $-1$ is negative, so by @thm:eym-torgerson no points of any $\mathbb{R}^k$ have these distances.
:::

::: solution exr:eym-direction-stability
Let $\varepsilon = \lVert S - \Sigma \rVert_2$. By @cor:man-weyl, $\lvert \lambda_k(S) - \lambda_k(\Sigma) \rvert \le \varepsilon$, so $\lambda_k(S) \ge \lambda_k(\Sigma) - \varepsilon$. Then $\delta = \lambda_k(S) - \lambda_{k+1}(\Sigma) \ge g - \varepsilon \ge g / 2$ when $\varepsilon \le g / 2$. The first claim gives $\lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 \le \varepsilon / \delta \le 2 \varepsilon / g$.

For $\Sigma = \operatorname{diag}(1, 0)$ the gap is $g = 1$, and the first direction is $e_1$. Let $S = \operatorname{diag}(\frac12, \frac12 + \varepsilon)$. Then $S - \Sigma = \operatorname{diag}(-\frac12, \frac12 + \varepsilon)$ has the 2-norm $\frac12 + \varepsilon$. The largest eigenvalue of $S$ is $\frac12 + \varepsilon$ with the eigenvector $e_2$, so $\sin \theta = 1$. So for every $\varepsilon > 0$ the first direction turns by a right angle, and no bound below 1 holds once $\lVert S - \Sigma \rVert_2 > g / 2$.
:::

::: solution exr:eym-mirsky-gauge
The function $\Phi^D$ is the dual norm of $\Phi$ (@def:cond-dual-norm), so it is a norm. Let $Q$ be a permutation matrix or a diagonal matrix with entries $\pm 1$. Then $Q$ is orthogonal, and $\Phi(Q^{\mathsf T} x) = \Phi(x)$, so
$$ \Phi^D(Q y) = \max_{\Phi(x) \le 1} (Q^{\mathsf T} x)^{\mathsf T} y = \max_{\Phi(x') \le 1} x'^{\mathsf T} y = \Phi^D(y) . $$
So $\Phi^D$ is a symmetric gauge function. The formula $\Phi(x) = \max \{ x^{\mathsf T} y : \Phi^D(y) \le 1 \}$ says that the dual of $\Phi^D$ is $\Phi$, which is @prop:cond-dual-dual. By the definition of $\Phi^D$, $x^{\mathsf T} y \le \Phi(x) \Phi^D(y)$ for all $x$ and $y$.

Let $\Phi^D(\sigma(B)) \le 1$. By @eq:cond-trace-inequality,
$$ \operatorname{tr}(B^{\mathsf T} A) \le \sum_i \sigma_i(A) \sigma_i(B) \le \Phi(\sigma(A)) \, \Phi^D(\sigma(B)) \le \Phi(\sigma(A)) . $$
For equality, choose $y$ with $\Phi^D(y) \le 1$ and $\sigma(A)^{\mathsf T} y = \Phi(\sigma(A))$, which exists by @prop:cond-dual-dual. Let $A = U \operatorname{diag}(\sigma(A)) V^{\mathsf T}$ be a full SVD, and $B = U \operatorname{diag}(y) V^{\mathsf T}$. The singular values of $B$ are the $\lvert y_i \rvert$ in decreasing order, so $\Phi^D(\sigma(B)) = \Phi^D(y) \le 1$ by the symmetry of $\Phi^D$. And $\operatorname{tr}(B^{\mathsf T} A) = \sum_i y_i \sigma_i(A) = \Phi(\sigma(A))$. This proves the formula.

Now $\operatorname{tr}(B^{\mathsf T} (A + A')) = \operatorname{tr}(B^{\mathsf T} A) + \operatorname{tr}(B^{\mathsf T} A')$. Take the maximum over $B$ on the left, and bound each term on the right by its own maximum. This gives $\Phi(\sigma(A + A')) \le \Phi(\sigma(A)) + \Phi(\sigma(A'))$.
:::

::: solution exr:eym-ppca
Let $C = W W^{\mathsf T} + \sigma^2 I$. The derivative of $\log \det C$ is $\operatorname{tr}(C^{-1} \, dC)$, and that of $\operatorname{tr}(C^{-1} S_n)$ is $-\operatorname{tr}(C^{-1} \, dC \, C^{-1} S_n)$. With $dC = dW \, W^{\mathsf T} + W \, dW^{\mathsf T}$ this gives
$$ d \ell = -n \operatorname{tr} \bigl( W^{\mathsf T} (C^{-1} - C^{-1} S_n C^{-1}) \, dW \bigr) . $$
At a stationary point $C^{-1} W = C^{-1} S_n C^{-1} W$. Multiply by $C$ to get $W = S_n C^{-1} W$.

Let $W = U L R^{\mathsf T}$ with $U$ of size $p \times q$ with orthonormal columns, $L = \operatorname{diag}(l_1, \dots, l_q)$ and $R$ orthogonal. Then $C U = U (L^2 + \sigma^2 I)$, so $C^{-1} U = U (L^2 + \sigma^2 I)^{-1}$. The equation becomes $S_n U (L^2 + \sigma^2 I)^{-1} L R^{\mathsf T} = U L R^{\mathsf T}$. Multiply by $R$ and compare column $j$. For $l_j > 0$ this gives $S_n u_j = (l_j^2 + \sigma^2) u_j$. So $u_j$ is an eigenvector of $S_n$ with an eigenvalue $\lambda$ and $l_j^2 = \lambda - \sigma^2$.

To find the maximum, let $c_1 \ge \dots \ge c_p$ be the eigenvalues of $C$. They are $\sigma^2 + l_i^2$ for $i \le q$, in some order, and $\sigma^2$ for $i > q$. Apply @eq:cond-trace-inequality to $S_n$ and the positive semidefinite matrix $c_p^{-1} I - C^{-1}$, with the eigenvalues $c_p^{-1} - c_i^{-1}$ in decreasing order. This gives $\operatorname{tr}(C^{-1} S_n) \ge \sum_i \lambda_i / c_i$, with equality when $C$ has the eigenvectors $v_i$ in the same order. So
$$ -\frac{2 \ell}{n} - p \log 2 \pi \ge \sum_{i \le q} \Bigl( \log c_i + \frac{\lambda_i}{c_i} \Bigr) + \sum_{i > q} \Bigl( \log \sigma^2 + \frac{\lambda_i}{\sigma^2} \Bigr) . $$
The function $c \mapsto \log c + \lambda / c$ has its least value at $c = \lambda$. With $c_i \ge \sigma^2$, the best choice is $c_i = \max(\lambda_i, \sigma^2)$ for $i \le q$.

Call the right side with this choice $h(\sigma^2)$. For $s = \sigma^2 \le \lambda_q$, $h(s) = \sum_{i \le q} (\log \lambda_i + 1) + (p - q) \log s + \sum_{i > q} \lambda_i / s$. Its derivative is zero only at $s = \hat \sigma^2 = \frac{1}{p - q} \sum_{i > q} \lambda_i$, and $\hat \sigma^2 \le \lambda_{q+1} < \lambda_q$. For $s > \lambda_q$, each term of $h$ that depends on $s$ is $\log s + \lambda_i / s$ with $\lambda_i < s$, and its derivative $(s - \lambda_i) / s^2$ is positive. So $h$ is least at $\hat \sigma^2$, with $c_i = \lambda_i$ for $i \le q$.

So the maximum takes the $q$ largest eigenvalues, with $l_i^2 = \lambda_i - \hat \sigma^2$, and the columns of $U$ span the same space as $v_1, \dots, v_q$. This gives $\hat W = V_q (\Lambda_q - \hat \sigma^2 I)^{1/2} R$ for an orthogonal $R$. The condition $\lambda_q > \lambda_{q+1}$ makes this subspace unique.
:::

::: solution exr:eym-digits-tails
1. The counts are 13, 21 and 29 components, with 80.29 percent of the variance at $k = 13$.
2. For each $k$ the three norms of $X_c - A_k$ agree with $\sigma_{k+1}$, $(\sum_{j > k} \sigma_j^2)^{1/2}$ and $\sum_{j > k} \sigma_j$ to within $10^{-9}$ relative to $\lVert X_c \rVert_F$. The test `TestEckartYoungTails` checks this for seven values of $k$.
3. With $\sigma_1 = 567.01$, $\lVert X_c \rVert_F = 1469.37$ and $\lVert X_c \rVert_* = 8175.50$, the relative errors at $k = 13$ are $195.70 / 567.01 = 0.3451$ in the 2-norm, $652.35 / 1469.37 = 0.4440$ in the Frobenius norm and $3696.86 / 8175.50 = 0.4522$ in the nuclear norm. The error in the Ky Fan 2-norm is $\sigma_{14} + \sigma_{15} = 373.68$, by @cor:eym-ky-fan.
:::

::: solution exr:eym-cities-chord
1. $B$ has 10 positive eigenvalues, 9 negative ones and the eigenvalue 0 for $\mathbf{1}$. So the great-circle distances are not the distances of points of any $\mathbb{R}^k$.
2. The chord distance is the length of the straight segment between two points of the sphere in $\mathbb{R}^3$. So by @thm:eym-torgerson $B$ is positive semidefinite with rank at most 3, and the computation finds three positive eigenvalues and 17 that are 0 to rounding. The points $Y_3$ give back the chord distances to $10^{-9}$ km.
3. The two largest eigenvalues hold 75.07 percent of the sum of the positive ones, and the three largest hold 95.42 percent.
:::

::: solution exr:eym-lean-trace
```lean
import Mathlib.Analysis.Matrix.Spectrum

theorem eym_trace_eq_sum_eigenvalues {n : Type*} [Fintype n] [DecidableEq n]
    (S : Matrix n n ℝ) (hS : S.IsHermitian) :
    S.trace = ∑ i, hS.eigenvalues i := by
  simpa using hS.trace_eq_sum_eigenvalues
```
The lemma `Matrix.IsHermitian.trace_eq_sum_eigenvalues` states $\operatorname{tr} S = \sum_i \lambda_i$ with each real $\lambda_i$ cast to the scalars. Over $\mathbb{R}$ the cast is the identity map, and `simpa` removes it.
:::
