---
title: Numerical rank and low-rank approximation
---

The opening section found three reasonable ranks for one matrix. The SVD turns this into a definition with a tolerance.

::: definition def:svdc-numerical-rank (Numerical rank)
Let $A$ be a real $m \times n$ matrix with singular values $\sigma_1 \ge \sigma_2 \ge \dots$, and let $\tau \ge 0$. The **numerical rank** of $A$ for the tolerance $\tau$ is the number $\operatorname{rank}_\tau(A)$ of singular values with $\sigma_i > \tau$.
:::

::: lean def:svdc-numerical-rank
:::

For $\tau = 0$ this is the rank. By the theorem of Eckart and Young (@thm:eckart-young), the nearest matrix of rank at most $k$ in the 2-norm is at distance $\sigma_{k + 1}$. So $\operatorname{rank}_\tau(A)$ is the smallest rank of a matrix $B$ with $\lVert A - B \rVert_2 \le \tau$. @exr:svdc-distance proves the case $k = n - 1$.

The tolerance should match the uncertainty in $A$. If the entries come from a computation in double precision, $\tau = \max(m, n)\, \varepsilon_{\mathrm{mach}} \sigma_1$ is the usual choice. If they are measured to a few digits, $\tau$ is the size of the measurement error.

A numerical rank is useful only if it is stable, and @thm:svdc-perturbation says when it is. Suppose $\lVert E \rVert_2 \le \eta$ and
$$ \sigma_k(A) > \tau + \eta , \qquad \sigma_{k + 1}(A) < \tau - \eta . $$ {#eq:svdc-rank-gap}
Then $\sigma_k(A + E) > \tau$ and $\sigma_{k + 1}(A + E) < \tau$, so $\operatorname{rank}_\tau(A + E) = k$ for every such $E$. The rank is well defined when the singular values have a gap around $\tau$ that is wider than the uncertainty. In @fig:svdc-opening there is no such gap: every tolerance between $10^{-14}$ and $10^{-2}$ cuts the sequence somewhere. Then the numerical rank depends on $\tau$.

## The truncated SVD

Write the SVD as a sum of $n$ matrices of rank one, and keep the first $k$:
$$ A_k = \sum_{i = 1}^{k} \sigma_i u_i v_i^{\mathsf T} = U_k \Sigma_k V_k^{\mathsf T} . $$ {#eq:svdc-ak}
This is the **truncated SVD** of rank $k$. It is the standard **low-rank approximation** of $A$. It needs $k(m + n + 1)$ numbers in place of $mn$, and it multiplies a vector in $O(k(m + n))$ flops.

::: proposition prop:svdc-truncated-error (Error of the truncated SVD) {lean="none: the optimality part is the Eckart-Young theorem, which needs the minimax characterization of the singular values, and Mathlib has no SVD of a rectangular matrix"}
For $0 \le k < \min(m, n)$,
$$ \lVert A - A_k \rVert_2 = \sigma_{k + 1} , \qquad \lVert A - A_k \rVert_F = \Bigl( \sum_{j > k} \sigma_j^{2} \Bigr)^{1/2} , $$ {#eq:svdc-ak-error}
and no matrix of rank at most $k$ is closer to $A$ in either norm.
:::

::: proof
The difference $A - A_k = \sum_{j > k} \sigma_j u_j v_j^{\mathsf T}$ has orthonormal $u_j$ and $v_j$, so this sum is an SVD of it, with the singular values $\sigma_{k + 1} \ge \sigma_{k + 2} \ge \dots$. By @thm:norm-sigma its 2-norm is the largest, $\sigma_{k + 1}$, and its Frobenius norm is the root of the sum of squares. That no matrix of rank at most $k$ does better is @thm:eckart-young.
:::

@fig:svdc-image shows the truncated SVD of a picture with a disc, a diagonal bar and a square. The picture has rank 25, and its singular values fall fast at first: $\sigma_2 / \sigma_1 = 0.39$, $\sigma_6 / \sigma_1 = 0.14$ and $\sigma_{21} / \sigma_1 = 0.027$. Rank 5 shows the disc and the square, but the diagonal bar, which is far from a product of a column profile and a row profile, is smeared, with ripples around it. Rank 20 is close to the picture.

::: figure fig:svdc-image {fig=c3-svdc-image width=0.95}
A $48 \times 48$ picture drawn by the program, a disc, a diagonal bar and a square on a shaded background, and its truncated SVD of ranks 1, 5 and 20. The relative errors $\lVert A - A_k \rVert_F / \lVert A \rVert_F$ are 0.50, 0.23 and 0.039, each equal to the root of the tail sum in @eq:svdc-ak-error divided by $\lVert A \rVert_F$.
:::

## The randomized SVD

For a large matrix the full SVD costs $O(mn^{2})$ flops, too many when only the first $k$ terms are wanted. A2 (@sec:nla-randomized) found the column space of $A$ from a few random samples $A \omega$. Then the SVD of a small matrix finishes the job. This is the **randomized SVD** [@halko2011].

::: algorithm alg:svdc-randomized (Randomized SVD)
1. draw an $n \times \ell$ matrix $\Omega$ with independent standard normal entries, $\ell = k + p$
2. $Q \leftarrow$ an orthonormal basis of the columns of $A \Omega$
3. repeat $q$ times: $Q \leftarrow$ an orthonormal basis of $A \, (\text{an orthonormal basis of } A^{\mathsf T} Q)$
4. $C \leftarrow Q^{\mathsf T} A$, an $\ell \times n$ matrix
5. compute the SVD $C = \tilde U \Sigma V^{\mathsf T}$ by @alg:svdc-bidiagonalize and @alg:svdc-golub-reinsch
6. return the first $k$ columns of $Q \tilde U$ and of $V$, and $\sigma_1, \dots, \sigma_k$
:::

The products with $A$ cost $O(mn\ell)$ flops for each pass. Line 3 runs $q$ power steps, which replace $A$ by $(A A^{\mathsf T})^{q} A$ with the singular values $\sigma_j^{2q + 1}$. The orthonormal bases taken in between keep the small directions from being lost to rounding. The result is the truncated SVD of $Q Q^{\mathsf T} A$, so its error in the 2-norm is at most $\lVert A - Q Q^{\mathsf T} A \rVert_2 + \sigma_{k + 1}(Q Q^{\mathsf T} A) \le \lVert A - Q Q^{\mathsf T} A \rVert_2 + \sigma_{k + 1}$, and the first term is the one that the random choice controls.

::: proposition prop:svdc-randomized (Halko, Martinsson and Tropp) {lean="none: the mean over a Gaussian random matrix needs the moments of Gaussian matrices and of their pseudoinverses, which Mathlib does not have"}
Let $k \ge 2$ and $p \ge 2$ with $k + p \le \min(m, n)$, and let $Q$ come from lines 1 and 2 of @alg:svdc-randomized. Then the mean over $\Omega$ satisfies
$$ \mathbb{E} \, \lVert A - Q Q^{\mathsf T} A \rVert_F \le \Bigl( 1 + \frac{k}{p - 1} \Bigr)^{1/2} \Bigl( \sum_{j > k} \sigma_j^{2} \Bigr)^{1/2} . $$ {#eq:svdc-hmt}
:::

This is Theorem 10.5 of [@halko2011]. Its spectral norm version is @eq:nla-halko of A2. The best rank $k$ error in the Frobenius norm is the second factor, so with $p = k + 1$ the mean error is at most $\sqrt 2$ times the best. The test `TestRandomized` takes the matrix of A2, of size $200 \times 150$ with $\sigma_j = 0.85^{j - 1}$, and $k = 10$, $p = 5$. The rank 10 result has the spectral error $1.18 \sigma_{11}$ without power steps and $1.001 \sigma_{11}$ with one.

::: check chk:svdc-rank
1. What is $\operatorname{rank}_\tau(A)$ for $\sigma(A) = (5, 2, 10^{-3}, 10^{-9})$ and $\tau = 10^{-6}$? Does it change if $A$ is perturbed by $E$ with $\lVert E \rVert_2 = 10^{-7}$?
2. How many numbers does the truncated SVD of rank 10 of a $1000 \times 800$ matrix need?
3. For the matrix of @fig:svdc-image, what is $\lVert A - A_5 \rVert_2$ in terms of the singular values?
:::
