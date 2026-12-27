---
title: Hermitian matrices
---

For [[self-adjoint-operator|Hermitian]] matrices the bounds are sharp. Order the eigenvalues as in A2, $\lambda_1(A) \ge \lambda_2(A) \ge \dots \ge \lambda_n(A)$.

## Weyl's theorem

Weyl's theorem (@cor:man-weyl), a corollary of the Courant-Fischer theorem (@thm:man-courant-fischer), says that for Hermitian $A$ and $E$,
$$ \lvert \lambda_k(A + E) - \lambda_k(A) \rvert \le \lVert E \rVert \quad \text{for every } k . $$ {#eq:ept-weyl}
This is the Bauer-Fike bound with $\kappa(V) = 1$, and it adds that the matching is the sorted order (@fig:ept-weyl).

::: figure fig:ept-weyl {fig=c3-ept-weyl width=0.9}
The eigenvalues 1, 2.2, 3, 4.5, 6 and 7 of a symmetric $A$ (top), and those of $A + E$ for a random symmetric $E$ with $\lVert E \rVert = 0.3$ (bottom), in the Weyl intervals $\lambda_k(A) \pm 0.3$ (grey bars). The largest move is $0.21$. The root of the sum of the squared moves is $0.27$, below $\lVert E \rVert_F = 0.49$.
:::

## The Hoffman-Wielandt theorem

The moves cannot all be as large as $\lVert E \rVert$ unless $E$ is large in the Frobenius norm.

::: theorem thm:ept-hoffman-wielandt (Hoffman and Wielandt) {lean="none: the proof pairs the eigenvalues in decreasing order through doubly stochastic matrices, and Mathlib has no such bound for the eigenvalues of Hermitian matrices"}
Let $A$ and $A + E$ be Hermitian. Then
$$ \sum_{k = 1}^{n} \bigl( \lambda_k(A + E) - \lambda_k(A) \bigr)^{2} \le \lVert E \rVert_F^{2} . $$ {#eq:ept-hw}
:::

A real matrix is doubly stochastic when its entries are nonnegative and every row and column sums to 1. The proof uses Birkhoff's theorem: every doubly stochastic matrix is a convex combination of [[permutation-matrix|permutation matrices]] [@birkhoff1946].

::: proof
Write $\lambda_i = \lambda_i(A)$ and $\mu_j = \lambda_j(A + E)$, and diagonalize $A = U \Lambda U^{*}$ and $A + E = V M V^{*}$ with $U$, $V$ unitary. Let $W = U^{*} V$, which is unitary. Since the Frobenius norm is unitarily invariant,
$$ \lVert E \rVert_F^{2} = \lVert U^{*} (V M V^{*} - U \Lambda U^{*}) V \rVert_F^{2} = \lVert W M - \Lambda W \rVert_F^{2} = \sum_{i, j} \lvert w_{ij} \rvert^{2} (\mu_j - \lambda_i)^{2} . $$
The matrix $S = (\lvert w_{ij} \rvert^{2})$ is doubly stochastic, and the right side is a linear function $f(S)$. By Birkhoff's theorem $f(S) \ge \min f(P)$ over the permutation matrices $P$. The one with ones at $(i, \pi(i))$ gives $f = \sum_i (\mu_{\pi(i)} - \lambda_i)^{2}$. Hence
$$ \lVert E \rVert_F^{2} \ge \min_\pi \sum_i (\mu_{\pi(i)} - \lambda_i)^{2} = \sum_i \mu_i^{2} + \sum_i \lambda_i^{2} - 2 \max_\pi \sum_i \lambda_i \mu_{\pi(i)} . $$
It remains to see that the identity maximizes $\sum_i \lambda_i \mu_{\pi(i)}$. If $i < j$ but $\pi(i) > \pi(j)$, swapping the two values changes the sum by $(\lambda_i - \lambda_j)(\mu_{\pi(j)} - \mu_{\pi(i)}) \ge 0$. Repeated swaps reach the identity without decreasing the sum.
:::

The same proof, with $\lvert \mu_j - \lambda_i \rvert^{2}$ and the best permutation, gives the original theorem for normal $A$ and $A + E$ [@hoffman1953]. For nonnormal matrices it fails (@exr:ept-nonnormal).

It also gives the Frobenius case of Mirsky's theorem (@thm:svdc-mirsky). The matrix $J(A)$ of @prop:svdc-jordan-wielandt has the eigenvalues $\pm \sigma_i(A)$ and zeros, and $\lVert J(E) \rVert_F^{2} = 2 \lVert E \rVert_F^{2}$.

## Residual bounds

In practice we know an approximate eigenpair $(\theta, x)$, with $\lVert x \rVert = 1$, and its residual $r = A x - \theta x$. The best $\theta$ for a given $x$ is the [[rayleigh-quotient|Rayleigh quotient]] $\theta = x^{*} A x$, which makes $r$ orthogonal to $x$.

::: proposition prop:ept-residual (Residual bound) {lean="none: the proof expands x in a unitary eigenbasis of a normal matrix and uses the 2-norm of the resolvent, and Mathlib has no such residual bound"}
Let $A$ be normal, $\lVert x \rVert = 1$, $\theta \in \mathbb{C}$ and $r = A x - \theta x$. Then $A$ has an eigenvalue $\lambda$ with $\lvert \lambda - \theta \rvert \le \lVert r \rVert$.
:::

::: proof
$E = -r x^{*}$ has norm $\lVert r \rVert$ and $(A + E) x = \theta x$. Apply the Bauer-Fike theorem with $\kappa(V) = 1$.
:::

For a nonnormal matrix the nearby matrix still exists, but its eigenvalue may be far from those of $A$ (@exr:ept-nonnormal). For a Hermitian matrix the bound improves to $\lVert r \rVert^{2}$ over a gap.

::: proposition prop:ept-kato-temple (Kato and Temple) {lean="none: the bound needs the expansion of x in an eigenbasis of A together with the only eigenvalue in an interval, and Mathlib has no such residual bound for Hermitian matrices"}
Let $A$ be Hermitian, $\lVert x \rVert = 1$, $\theta = x^{*} A x$ and $r = A x - \theta x$. Let $\alpha < \theta < \beta$, and let $\lambda$ be the only eigenvalue of $A$ in the interval $(\alpha, \beta)$. Then
$$ \theta - \frac{\lVert r \rVert^{2}}{\beta - \theta} \le \lambda \le \theta + \frac{\lVert r \rVert^{2}}{\theta - \alpha} . $$ {#eq:ept-kato-temple}
:::

::: proof
Every eigenvalue $\lambda_i$ of $A$ is $\lambda$, at most $\alpha$, or at least $\beta$, so $(\lambda_i - \lambda)(\lambda_i - \beta) \ge 0$. So $x^{*} (A - \lambda I)(A - \beta I) x \ge 0$. This is the inner product of $(A - \lambda I) x = r + (\theta - \lambda) x$ with $(A - \beta I) x = r + (\theta - \beta) x$. As $r^{*} x = 0$, it equals $\lVert r \rVert^{2} + (\theta - \lambda)(\theta - \beta)$. So $(\theta - \lambda)(\beta - \theta) \le \lVert r \rVert^{2}$, which is the left inequality. The right one follows in the same way from $(A - \lambda I)(A - \alpha I)$.
:::

The bound is sharp: for $A = \operatorname{diag}(1, 3)$ and $x = (\cos \varphi, \sin \varphi)$ the left side of @eq:ept-kato-temple with $\beta = 3$ is exactly 1 (@exr:ept-kato-temple-2x2). For $\varphi = 0.1$ the error $\theta - 1 = 0.0199$ is small next to $\lVert r \rVert = 0.199$, and the Kato-Temple bound sees this. Chapter 10 uses the residual bound for its Ritz values (@prop:arn-residual).

::: check chk:ept-hermitian
1. Let $A = \operatorname{diag}(1, 2)$ and $E$ have all four entries $0.1$. Check @eq:ept-weyl and @eq:ept-hw.
2. Why is the matrix $(\lvert w_{ij} \rvert^{2})$ doubly stochastic when $W$ is unitary?
3. A unit $x$ has $\theta = 2$ and $\lVert r \rVert = 0.01$, and $A$ has no other eigenvalue in $(1, 3)$. What does @prop:ept-kato-temple give?
:::
