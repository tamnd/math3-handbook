---
title: Min-max and comparison
---

## Courant's formula

The number $\frac{D(u, u)}{\lVert u \rVert^2}$ is the [[rayleigh-quotient|Rayleigh quotient]] of $u \in V(U)$, $u \ne 0$. Its minimum is $\lambda_1$ (@sec:psv-general). The other eigenvalues have a similar formula that does not mention any eigenfunction. Let $U$ be bounded, open and not empty.

::: theorem thm:psv-minmax (Courant's min-max formula) {lean="none: needs the Dirichlet eigenfunctions of a bounded open set, which Mathlib does not have"}
For each $k \ge 1$
$$ \lambda_k = \min_{\dim E = k} \ \max_{u \in E, \, u \ne 0} \frac{D(u, u)}{\lVert u \rVert^2} , $$ {#eq:psv-minmax}
where $E$ runs over the subspaces of $V(U)$ of dimension $k$. The minimum is attained for the span of $\varphi_1, \dots, \varphi_k$.
:::

::: proof
Let $T$ be the restriction to the Hilbert space $V(U)$ of the operator $G$ in @eq:psv-green-operator, so $D(Tu, v) = \langle u, v \rangle$. It is self-adjoint for $D$. It is compact: a bounded sequence in $V(U)$ has a subsequence that converges in $L^2(U)$ by Step 2 of the proof of @thm:psv-eigenfunctions, and $G$ is bounded from $L^2(U)$ to $V(U)$. Its eigenvectors are the functions $\lambda_k^{-1/2} \varphi_k$ with the eigenvalues $\frac{1}{\lambda_k}$, and they are complete in $V(U)$ by Step 4 there. So the $k$-th positive eigenvalue of $T$ is $\frac{1}{\lambda_k}$, with repetition. The Rayleigh quotient of $T$ on $V(U)$ is
$$ R_T(u) = \frac{D(Tu, u)}{D(u, u)} = \frac{\lVert u \rVert^2}{D(u, u)} . $$
By @thm:cst-min-max, $\frac{1}{\lambda_k}$ is the maximum over all $E$ of dimension $k$ of $\min_E R_T$, and it is attained for the span of the first $k$ eigenvectors. Take reciprocals of these positive numbers. Then the maximum and the minimum change places.
:::

Let $N(\lambda)$, or $N_U(\lambda)$, be the number of the $\lambda_k$ that are at most $\lambda$, with repetition. The theorem says that $N(\lambda)$ is the largest dimension of a subspace of $V(U)$ on which $D(u, u) \le \lambda \lVert u \rVert^2$.

## Larger sets have lower tones

::: corollary cor:psv-monotone (Domain monotonicity) {lean="none: needs the min-max formula for the Dirichlet eigenvalues, which Mathlib does not have"}
Let $U$ and $U'$ be bounded, open and not empty.

1. If $U \subseteq U'$, then $\lambda_k(U') \le \lambda_k(U)$ for all $k$.
2. If $U_1, \dots, U_p$ are disjoint open subsets of $U$, then $N_U(\lambda) \ge N_{U_1}(\lambda) + \dots + N_{U_p}(\lambda)$ for all $\lambda$.
:::

This is **domain monotonicity**. The reason is that a function in $V(U)$, extended by $0$, is a function in $V(U')$ with the same integrals. So a larger set has more trial spaces. @exr:psv-monotone asks for the details. It also shows that the statement is false for insulated boundaries.

@fig:psv-monotone shows the order for a square between two discs. The first eigenvalues are $4 j_{0,1}^2 = 23.13$ for the small disc, $2\pi^2 = 19.74$ for the square, and $2 j_{0,1}^2 = 11.57$ for the large disc.

::: figure fig:psv-monotone {fig=n9-psv-monotone width=0.9}
(a) The unit square between its inscribed disc of radius $\frac12$ and its circumscribed disc of radius $\frac{1}{\sqrt2}$. (b) The first four eigenvalues of the three sets, from top to bottom for the inscribed disc, the square and the circumscribed disc. In each place $k$ the largest set has the lowest value.
:::

## Upper bounds from trial functions

Any $u \in V(U)$ gives $\lambda_1 \le \frac{D(u, u)}{\lVert u \rVert^2}$. A good guess gives a good bound.

::: example ex:psv-trial (The drum without Bessel functions)
On the unit disc let $u = 1 - r^2$. It is in $V(B)$ by @prop:psv-classical. Then $|\nabla u|^2 = 4r^2$, so
$$ D(u, u) = 2\pi \int_0^1 4 r^3 \, dr = 2\pi , \qquad \lVert u \rVert^2 = 2\pi \int_0^1 (1 - r^2)^2 \, r \, dr = \frac\pi3 . $$
So $\lambda_1 \le 6$. The true value is $j_{0,1}^2 = 5.7832$, less than $4$ percent lower. The error in the function is larger than the error in the eigenvalue. For $u = \varphi_1 + \delta \varphi_k$ with small $\delta$ the quotient is $\lambda_1 + \frac{\delta^2}{1 + \delta^2} (\lambda_k - \lambda_1)$, so the error is of the order $\delta^2$.
:::

::: check chk:psv-minmax
1. The L-shaped region of @fig:psv-general lies between a square of side $2$ and a rectangle $(0, 2) \times (0, 1)$. Which bounds for $\lambda_1$ follow?
2. Why is @eq:psv-minmax false if "min" and "max" change places?
3. Can a trial function give a lower bound for $\lambda_1$?
:::
