---
title: Two questions about few data
---

Let $X$ be a random vector in $\mathbb{R}^n$ with $\mathbb{E} \lvert X \rvert^2 < \infty$, and let $\Sigma = \mathbb{E} XX^{\mathsf T}$ be the matrix of its second moments, as in @sec:rvd-isotropic. If $X$ has the mean $0$, this is the covariance matrix. We do not know $\Sigma$, but we have independent copies $X_1, \ldots, X_N$ of $X$. The natural estimate is the mean over the sample,
$$ \Sigma_N = \frac1N \sum_{i=1}^N X_i X_i^{\mathsf T} , \qquad \mathbb{E} \Sigma_N = \Sigma . $$ {#eq:aps-sample}

We measure the error by $\lVert \Sigma_N - \Sigma \rVert$. For each unit vector $x$ the number $\langle \Sigma x, x \rangle$ is the second moment of the projection $\langle X, x \rangle$, and
$$ \lVert \Sigma_N - \Sigma \rVert = \max_{\lvert x \rvert = 1} \Big\lvert \frac1N \sum_{i=1}^N \langle X_i, x \rangle^2 - \mathbb{E} \langle X, x \rangle^2 \Big\rvert . $$ {#eq:aps-error}
So the norm is the largest error over all directions. How large must $N$ be, so that the error is at most $10$ percent of $\lVert \Sigma \rVert$? It also controls the eigenvalues (@cor:man-weyl) and, with a gap, the eigenvectors.

::: example ex:aps-frobenius (Small errors of the entries are not enough)
Let $X$ be a standard Gaussian vector in $\mathbb{R}^n$. An entry of $\Sigma_N - I$ has the mean square $\frac1N$ outside the diagonal and $\frac2N$ on it. Each entry is small for $N = 1{,}000$. But the sum of the $n^2$ squares has the mean $n(n + 1)/N$, and the square of the largest singular value is at least the share $\frac1n$ of this sum. So $\mathbb{E} \lVert \Sigma_N - I \rVert^2 \ge (n + 1)/N$, which does not become small unless $N$ is much larger than $n$.
:::

There is a second reason for at least $n$ samples. The rank of $\Sigma_N$ is at most $N$. If $N < n$, there is a unit vector $x$ with $\Sigma_N x = 0$, and the error is at least $\langle \Sigma x, x \rangle$, which is at least the smallest eigenvalue of $\Sigma$.

Now the second question. Let $A$ be an $m \times n$ matrix with $m < n$. We see $b = Ax$ and want $x$. For example, $x \in \mathbb{R}^{1000}$ has ten nonzero coordinates, and $m = 200$. The solutions of $Az = b$ are the points of $x + \ker A$, and linear algebra cannot choose between them. Suppose that $x$ is $s$-sparse with $s$ much smaller than $n$. We could look for the sparsest solution, but the direct search goes through all supports of size $s$. The convex program
$$ \text{minimize } \lVert z \rVert_1 \quad \text{subject to} \quad Az = b $$ {#eq:aps-program}
is easy to compute. A vector $x$ has **exact recovery** by @eq:aps-program if $x$ is its only solution for $b = Ax$. C6 calls the program basis pursuit and studies conditions on a given matrix $A$. Here $A$ is random, and we count the rows that it needs.

::: example ex:aps-two-measurements (One measurement in the plane)
Let $n = 2$, $m = 1$ and $x = (1, 0)$. For $A = (3, 1)$ the solutions of $Az = 3$ are the points $(1 - \tau, 3\tau)$. Here $\lVert z \rVert_1 = \lvert 1 - \tau \rvert + 3 \lvert \tau \rvert > 1$ for $\tau \ne 0$, so $x$ is recovered. For $A = (1, 3)$ the solutions are $(1 - 3\tau, \tau)$, and $z = (0, \frac13)$ has the smaller norm $\frac13$. The row $(\alpha, \beta)$ recovers $x$ exactly when $\lvert \beta \rvert < \lvert \alpha \rvert$. For a Gaussian row this has the probability $\frac12$.
:::

The two questions have one form. The rows $A_1, \ldots, A_m$ of a random matrix are independent, and we want bounds for $\frac1m \lvert Ax \rvert^2 = \frac1m \sum_i \langle A_i, x \rangle^2$ for all $x$ of a set at once. For the covariance the set is the sphere, and we need both bounds. For recovery the set contains directions along which $\lVert \cdot \rVert_1$ does not increase at $x$, and we need only that $Ah \ne 0$ for these $h$.

::: check chk:aps-opening
1. Let $X = 0$ or $X = 2e_1$, each with the probability $\frac12$. What are $\Sigma$ and the covariance matrix of $X$?
2. Suppose that $X$ takes only $k$ values. How large can the rank of $\Sigma$ be?
3. Why can no $1 \times 2$ matrix $A$ recover both $(1, 0)$ and $(0, 1)$ by @eq:aps-program?
:::
