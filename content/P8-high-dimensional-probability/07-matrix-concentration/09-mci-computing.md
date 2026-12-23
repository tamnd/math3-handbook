---
title: Computing
---

To compute $f(A)$ by @eq:mci-function we need the eigenvectors. Jacobi's method from 1846 makes $A$ more and more diagonal by rotations in a plane of two coordinates [@jacobi1846].

Let $A$ be symmetric with $a_{pq} \ne 0$. Let $R$ be the rotation with $Re_p = \cos\phi \, e_p - \sin\phi \, e_q$ and $Re_q = \sin\phi \, e_p + \cos\phi \, e_q$, which leaves the other $e_j$ fixed. Then $R^{\mathsf T} A R$ has at the place $(p, q)$ the number $\frac12 (a_{pp} - a_{qq}) \sin 2\phi + a_{pq} \cos 2\phi$. With
$$ \theta = \frac{a_{qq} - a_{pp}}{2 a_{pq}} , \qquad \tau = \tan \phi = \frac{\operatorname{sgn} \theta}{\lvert \theta \rvert + \sqrt{\theta^2 + 1}} \qquad (\operatorname{sgn} 0 = 1) $$ {#eq:mci-rotation}
this number is $0$, because $\tau^2 + 2\theta\tau - 1 = 0$.

::: algorithm alg:mci-function (A function of a symmetric matrix)
1. given a symmetric $n \times n$ matrix $A$, a function $f$ and a number $\eta > 0$
2. set $Q = I$
3. repeat while the sum of the squares outside the diagonal of $A$ is greater than $\eta^2$
4. | choose $p < q$ with the largest $\lvert a_{pq} \rvert$
5. | let $R$ be the rotation with $\tau$ from @eq:mci-rotation
6. | replace $A$ by $R^{\mathsf T} A R$ and $Q$ by $QR$
7. return $Q \operatorname{diag}(f(a_{11}), \ldots, f(a_{nn})) Q^{\mathsf T}$
:::

::: proposition prop:mci-jacobi (The loop ends) {lean="none: not in Mathlib"}
Let $n \ge 2$, and let $h_k$ be the sum of the squares outside the diagonal after $k$ rotations. Then $h_{k+1} \le \big( 1 - \frac{2}{n(n-1)} \big) h_k$. At the end each $a_{ii}$, in the right order, differs from an eigenvalue of the first matrix by at most $\eta$.
:::

::: proof
A rotation keeps the sum of all squares, and in the rows and columns $p$ and $q$ it changes the pairs $(a_{pj}, a_{qj})$ by a rotation, for $j \ne p, q$. So outside the diagonal only the two entries at $(p, q)$ and $(q, p)$ change the sum, and $h_{k+1} = h_k - 2a_{pq}^2$. The largest of the $n(n-1)$ squares is at least their mean, so $a_{pq}^2 \ge h_k/(n(n-1))$. For the second part write the last matrix as $D + E$ with $D$ diagonal. Then $\lVert E \rVert \le \lVert E \rVert_F \le \eta$, and @cor:man-weyl bounds the change of the eigenvalues.
:::

For $\log A$ the numbers $a_{ii}$ at the end must be positive. This is so if $\eta$ is smaller than $\lambda_{\min}(A)$. The program needs far fewer rotations than the proposition allows. For random $5 \times 5$ matrices and $\eta = 10^{-14} \lVert A \rVert_F$ it needs about $33$ of them, and the bound is $612$. The tests check $e^{\log A} = A$ up to $10^{-12}$, both traces of @ex:mci-two-traces, and @thm:mci-golden-thompson and @thm:mci-lieb for random matrices of the order $5$.

With the eigenvalues we can compare the bound with a simulation for several dimensions. We take the sum of @fig:mci-bernstein with $N = 20n$ summands. Then $\sum_i \mathbb{E} X_i^2 = \frac{2N}{n} I$ and $\sigma^2 = 40$ for each $n$.

| $n$ | mean of $\lVert S \rVert$ | bound @eq:mci-expectation |
| --- | --- | --- |
| $5$ | $9.6$ | $14.3$ |
| $10$ | $11.0$ | $16.5$ |
| $20$ | $11.7$ | $18.4$ |
| $40$ | $12.2$ | $20.2$ |

The bound grows like $\sqrt{\log n}$. The simulated mean grows more slowly, and for large $n$ the number $2\sigma = 12.6$ of @eq:mci-free is a guess for it.

::: check chk:mci-computing
1. Do one step of @alg:mci-function for the matrix with the rows $(2, 1)$ and $(1, 2)$.
2. What does the algorithm do with a diagonal matrix?
3. How many rotations does @prop:mci-jacobi allow for $n = 2$?
:::
