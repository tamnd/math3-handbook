---
title: Normal and nonnormal matrices
---

A matrix is [[normal-operator|normal]] when $A^{*} A = A A^{*}$, or equivalently when it has an orthonormal basis of eigenvectors. This section measures how far a matrix is from normal.

## The Bauer-Fike theorem

A2 proved the Bauer-Fike theorem (@prop:man-bauer-fike). If $A = V \Lambda V^{-1}$, every eigenvalue $\mu$ of $A + E$ satisfies
$$ \min_i \lvert \mu - \lambda_i \rvert \le \kappa(V) \lVert E \rVert . $$ {#eq:ept-bauer-fike}
For a normal matrix $V$ can be unitary, and every eigenvalue of $A + E$ lies within $\lVert E \rVert$ of an eigenvalue of $A$. No bound can be better, since $E = \varepsilon I$ moves every eigenvalue by $\varepsilon$.

In @fig:ept-bauer-fike, with unit columns in $V$, the eigenvalues of $A + E$ stay within $0.165$ of 1, 2 and 3, well inside the discs.

::: figure fig:ept-bauer-fike {fig=c3-ept-bauer-fike width=0.9}
The matrix $A$ with rows $(1, 1, 0)$, $(0, 2, 1)$ and $(0, 0, 3)$, with $\kappa(V) = 3.78$, and its eigenvalues (black). Grey dots are the eigenvalues of $A + E$ for 200 random complex $E$ with $\lVert E \rVert = 0.1$, inside the Bauer-Fike discs of radius $0.378$ (dashed). The accent circles are the Gershgorin discs of $V^{-1} (A + E_0) V$ for one $E_0$, with radii $0.066$, $0.164$ and $0.205$, each holding one eigenvalue of $A + E_0$.
:::

Gershgorin's theorem (@thm:man-gershgorin) applied to $V^{-1} (A + E) V = \Lambda + V^{-1} E V$ gives discs centred near the $\lambda_i$. When they are disjoint, each holds exactly one eigenvalue, so the eigenvalues can be matched one to one (@exr:ept-gershgorin).

## The departure from normality

By Schur's theorem (@thm:spec-schur) every $A$ has a factorization $A = Q (D + N) Q^{*}$ with $Q$ unitary, $D$ diagonal and $N$ strictly upper triangular. $A$ is normal exactly when $N = 0$.

::: definition def:ept-departure (Departure from normality)
The **departure from normality** of $A$ is $\operatorname{dep}(A) = \lVert N \rVert_F$, where $A = Q (D + N) Q^{*}$ is a Schur form.
:::

::: lean def:ept-departure
:::

The Frobenius norm is unitarily invariant, and $D$ and $N$ have their nonzero entries in different places, so $\lVert A \rVert_F^{2} = \lVert D \rVert_F^{2} + \lVert N \rVert_F^{2}$. Hence
$$ \operatorname{dep}(A)^{2} = \lVert A \rVert_F^{2} - \sum_{i = 1}^{n} \lvert \lambda_i \rvert^{2} , $$ {#eq:ept-dep}
which does not depend on the Schur form. For the rows $(1, c)$ and $(0, 2)$ it gives $\lvert c \rvert$, and for $J_n$ it gives $\sqrt{n - 1}$.

::: theorem thm:ept-henrici (Henrici) {lean="none: the bound compares the eigenvalues of A + E with those of A through a Schur form and the inverse of a triangular matrix with a nilpotent part, and Mathlib has no such perturbation bound"}
Let $A = Q (D + N) Q^{*}$ be a Schur form, let $\nu \ge \lVert N \rVert$, for example $\nu = \operatorname{dep}(A)$, and put
$$ \theta = \lVert E \rVert \sum_{k = 0}^{n - 1} \nu^{k} . $$
Every eigenvalue $\mu$ of $A + E$ satisfies $\min_i \lvert \mu - \lambda_i \rvert \le \max(\theta, \theta^{1/n})$. If $A$ is normal, $\min_i \lvert \mu - \lambda_i \rvert \le \lVert E \rVert$.
:::

::: proof
Let $\delta = \min_i \lvert \mu - \lambda_i \rvert > 0$. Since $\mu I - A - E = (\mu I - A) \bigl( I - (\mu I - A)^{-1} E \bigr)$ is singular, $1 \le \lVert (\mu I - A)^{-1} \rVert \lVert E \rVert$.

Write $D_\mu = \mu I - D$, with $\lVert D_\mu^{-1} \rVert = 1 / \delta$. Then $\mu I - A = Q D_\mu (I - D_\mu^{-1} N) Q^{*}$, and $D_\mu^{-1} N$ is nilpotent, so the Neumann series stops:
$$ (\mu I - A)^{-1} = Q \Bigl( \sum_{k = 0}^{n - 1} (D_\mu^{-1} N)^{k} \Bigr) D_\mu^{-1} Q^{*} . $$ {#eq:ept-henrici-series}
Taking norms gives $\lVert (\mu I - A)^{-1} \rVert \le \sum_{k = 0}^{n - 1} \nu^{k} / \delta^{k + 1}$, and therefore
$$ 1 \le \lVert E \rVert \sum_{k = 0}^{n - 1} \frac{\nu^{k}}{\delta^{k + 1}} . $$
If $\delta \ge 1$, each $\delta^{k + 1} \ge \delta$, so $1 \le \theta / \delta$ and $\delta \le \theta$. If $\delta < 1$, each $\delta^{k + 1} \ge \delta^{n}$, so $\delta^{n} \le \theta$. If $A$ is normal, $N = 0$ and the sum in @eq:ept-henrici-series has the single term $D_\mu^{-1}$. Then $1 \le \lVert E \rVert / \delta$.
:::

So eigenvalues move by at most $\lVert E \rVert$ for a normal matrix, but like $\lVert E \rVert^{1/n}$ for a large departure from normality. For $J_{16}$ the choice $\nu = \operatorname{dep}(J_{16}) = \sqrt{15}$ gives $\theta = 8.9 \cdot 10^{-8}$ for the perturbation of @fig:ept-opening, and the bound $\theta^{1/16} = 0.36$. The choice $\nu = \lVert N \rVert = 1$ gives $\theta = 1.6 \cdot 10^{-15}$ and the bound $0.119$ of @sec:ept-opening, close to the true $0.1$.

The matrix with rows $(0, \eta)$ and $(0, 0)$ is defective, so the Bauer-Fike theorem says nothing. Its departure from normality is $\eta$, and the proof gives $\delta \le \lVert E \rVert + (\eta \lVert E \rVert)^{1/2}$ (@exr:ept-henrici-2x2). So when $\eta$ is at most of the order of $\lVert E \rVert$, a nearly normal matrix is nearly as stable as a normal one.

::: check chk:ept-normality
1. Compute $\operatorname{dep}(A)$ for the matrix with rows $(1, 1, 0)$, $(0, 2, 1)$ and $(0, 0, 3)$ of @fig:ept-bauer-fike.
2. Why does $\operatorname{dep}(A) = 0$ imply that $A$ is normal?
3. For $n = 2$, $\nu = 1$ and $\lVert E \rVert = 10^{-8}$, what does @thm:ept-henrici give?
:::
