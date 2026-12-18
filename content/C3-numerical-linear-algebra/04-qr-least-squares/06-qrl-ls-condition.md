---
title: The conditioning of least squares
---

Let $A$ be $m \times n$ with full column rank, and let $x$ minimize $\lVert b - A x \rVert_2$. A1 showed that $x$ solves the [[normal-equations|normal equations]] $A^{\mathsf T} A x = A^{\mathsf T} b$ (@thm:normal-equations) and the triangular system $R x = Q^{\mathsf T} b$ (@thm:least-squares-qr). It also bounded the change of $x$ when only $b$ changes (@prop:lsq-sensitivity). This section adds changes of $A$, proves that least squares by Householder QR is backward stable, and compares three ways to compute $x$.

## The angle between b and the range

Let $r = b - A x$ be the residual. It is orthogonal to the range of $A$, so $b = A x + r$ is an orthogonal sum, and we define the angle $\theta \in [0, \pi/2]$ between $b$ and the range by
$$ \cos \theta = \frac{\lVert A x \rVert_2}{\lVert b \rVert_2} , \qquad \sin \theta = \frac{\lVert r \rVert_2}{\lVert b \rVert_2} . $$ {#eq:qrl-theta}
A small $\theta$ means a good fit. @fig:qrl-ls-geometry shows the picture.

::: figure fig:qrl-ls-geometry {fig=c3-qrl-ls-geometry width=0.85}
The least squares problem in $\mathbb{R}^3$ with $n = 2$. The plane is the range of $A$. The vector $b$ (black) splits into its projection $A x$ on the plane (accent) and the residual $r = b - A x$ (grey), which is orthogonal to the plane. The angle $\theta$ between $b$ and the plane measures how well the data fit.
:::

## Changes of A and b

::: theorem thm:qrl-ls-perturbation (Sensitivity of least squares)
Let $A \in \mathbb{R}^{m \times n}$ have full column rank, let $x$ be the least squares solution for $b$ with residual $r$ and angle $\theta < \pi/2$, and let $\kappa = \kappa_2(A)$. For a matrix $E$ and a vector $f$ with $\lVert E \rVert_2 \le \varepsilon \lVert A \rVert_2$ and $\lVert f \rVert_2 \le \varepsilon \lVert b \rVert_2$, let $x + \delta x$ be the least squares solution for $A + E$ and $b + f$. Then
$$ \delta x = A^{+} (f - E x) + (A^{\mathsf T} A)^{-1} E^{\mathsf T} r + O(\varepsilon^{2}) , $$ {#eq:qrl-ls-first-order}
where $A^{+} = (A^{\mathsf T} A)^{-1} A^{\mathsf T}$, and
$$ \frac{\lVert \delta x \rVert_2}{\lVert x \rVert_2} \le \varepsilon \Bigl( \frac{2 \kappa}{\cos \theta} + \kappa^{2} \tan \theta \Bigr) + O(\varepsilon^{2}) . $$ {#eq:qrl-ls-perturbation}
:::

::: proof
For small $t$ the matrix $A + t E$ has full column rank, so the solution $x(t)$ for $A + t E$ and $b + t f$ is unique. It solves the normal equations $(A + t E)^{\mathsf T} (A + t E) x(t) = (A + t E)^{\mathsf T} (b + t f)$, whose coefficients are polynomials in $t$, so $x(t)$ is a smooth function of $t$ near 0. Differentiating at $t = 0$ gives
$$ A^{\mathsf T} A \, x'(0) + (E^{\mathsf T} A + A^{\mathsf T} E) x = A^{\mathsf T} f + E^{\mathsf T} b . $$
Since $b - A x = r$, this is $A^{\mathsf T} A \, x'(0) = A^{\mathsf T} (f - E x) + E^{\mathsf T} r$, and $\delta x = x(1) - x(0) = x'(0) + O(\varepsilon^{2})$ gives @eq:qrl-ls-first-order.

For the bound, $\lVert A^{+} \rVert_2 = 1/\sigma_n$ and $\lVert (A^{\mathsf T} A)^{-1} \rVert_2 = 1/\sigma_n^{2}$, with $\sigma_n$ the least singular value of $A$. So
$$ \lVert x'(0) \rVert_2 \le \frac{\varepsilon \lVert b \rVert_2 + \varepsilon \lVert A \rVert_2 \lVert x \rVert_2}{\sigma_n} + \frac{\varepsilon \lVert A \rVert_2 \lVert r \rVert_2}{\sigma_n^{2}} . $$
Divide by $\lVert x \rVert_2$ and use $\kappa = \lVert A \rVert_2 / \sigma_n$. By @eq:qrl-theta, $\lVert b \rVert_2 \cos \theta = \lVert A x \rVert_2 \le \lVert A \rVert_2 \lVert x \rVert_2$ and $\lVert r \rVert_2 = \lVert b \rVert_2 \sin \theta$. So the three terms are at most $\varepsilon \kappa / \cos \theta$, $\varepsilon \kappa$ and $\varepsilon \kappa^{2} \tan \theta$. Since $\kappa \le \kappa / \cos \theta$, the sum is at most the right side of @eq:qrl-ls-perturbation.
:::

The term $\kappa^{2} \tan \theta$ is new. It comes from $E^{\mathsf T} r$: a change of $A$ turns the range, and the residual, which is orthogonal to the old range, gains a component in the new one. When the fit is good, $\tan \theta$ is small and the bound is about $\kappa \varepsilon$. When the residual is large, the square of the condition number appears for every method, because it is in the problem.

The first-order bound has a counterpart that holds for every $\varepsilon$ with $\kappa \varepsilon < 1$. It is due to Wedin [@wedin1973], in the form of [@higham2002], Chapter 20:
$$ \frac{\lVert \delta x \rVert_2}{\lVert x \rVert_2} \le \frac{\kappa \varepsilon}{1 - \kappa \varepsilon} \Bigl( 2 + (\kappa + 1) \frac{\lVert r \rVert_2}{\lVert A \rVert_2 \lVert x \rVert_2} \Bigr) , \qquad \frac{\lVert \delta r \rVert_2}{\lVert b \rVert_2} \le (1 + 2 \kappa) \varepsilon , $$ {#eq:qrl-wedin}
where $\delta r$ is the change of the residual. The bound on $\delta x$ has the same two terms, $\kappa$ and $\kappa^{2}$ times the size of the residual. The residual itself is better conditioned than $x$: its bound has no $\kappa^{2}$ term.

## Least squares by Householder QR

::: algorithm alg:qrl-lsq (Least squares by Householder QR)
1. factor $A$ by @alg:qrl-householder-qr, keeping the vectors $v_k$ and the numbers $\beta_k$
2. $c \leftarrow b$; for $k = 1, \dots, n$: apply $I - \beta_k v_k v_k^{\mathsf T}$ to $c$
3. solve $R x = c_{1 : n}$ by back substitution
4. the norm of the residual is $\lVert c_{n + 1 : m} \rVert_2$
:::

The matrix $Q$ is never formed. Step 2 costs about $4 m n - 2 n^{2}$ flops, and the whole computation costs $2 m n^{2} - \tfrac23 n^{3}$ flops to leading order. The normal equations cost $m n^{2}$ flops for $A^{\mathsf T} A$ and $\tfrac13 n^{3}$ for Cholesky, about half as much when $m \gg n$.

::: theorem thm:qrl-ls-backward-stable (Least squares by Householder QR is backward stable)
Let $A \in \mathbb{R}^{m \times n}$ have full column rank, and let $\hat{x}$ be computed by @alg:qrl-lsq under @eq:bks-model. Then $\hat{x}$ is the exact least squares solution of
$$ \min_{y} \lVert (b + \Delta b) - (A + \Delta A) y \rVert_2 , \qquad \lVert \Delta a_j \rVert_2 \le \tilde{\gamma}_{mn} \lVert a_j \rVert_2 , \quad \lVert \Delta b \rVert_2 \le \tilde{\gamma}_{mn} \lVert b \rVert_2 . $$ {#eq:qrl-ls-backward}
:::

::: proof
Step 2 applies the same computed reflections to $b$ as step 1 applies to the columns of $A$. So $b$ is one more column for the proof of @thm:qrl-householder-stable, with the same orthogonal $Q$:
$$ A + \Delta A_1 = Q \begin{bmatrix} \hat{R} \\ 0 \end{bmatrix} , \qquad b + \Delta b = Q \hat{c} , $$
with $\lVert \Delta a_j^{(1)} \rVert_2 \le \tilde{\gamma}_{mn} \lVert a_j \rVert_2$ and $\lVert \Delta b \rVert_2 \le \tilde{\gamma}_{mn} \lVert b \rVert_2$. By @thm:dls-triangular-backward the computed $\hat{x}$ of step 3 satisfies $(\hat{R} + \Delta R) \hat{x} = \hat{c}_{1 : n}$ with $\lvert \Delta R \rvert \le \gamma_n \lvert \hat{R} \rvert$. Let
$$ \Delta A = \Delta A_1 + Q \begin{bmatrix} \Delta R \\ 0 \end{bmatrix} , \qquad \text{so} \qquad A + \Delta A = Q \begin{bmatrix} \hat{R} + \Delta R \\ 0 \end{bmatrix} . $$
For every $y$,
$$ \lVert (b + \Delta b) - (A + \Delta A) y \rVert_2^{2} = \lVert \hat{c}_{1 : n} - (\hat{R} + \Delta R) y \rVert_2^{2} + \lVert \hat{c}_{n + 1 : m} \rVert_2^{2} , $$
because $Q$ is orthogonal. The first term is 0 for $y = \hat{x}$, so $\hat{x}$ is the minimizer. Finally, column $j$ of $Q [\Delta R; 0]$ has norm at most $\gamma_n \lVert \hat{r}_j \rVert_2$, and $\lVert \hat{r}_j \rVert_2 = \lVert a_j + \Delta a_j^{(1)} \rVert_2 \le (1 + \tilde{\gamma}_{mn}) \lVert a_j \rVert_2$. Adding this to $\lVert \Delta a_j^{(1)} \rVert_2$ gives a bound of the form $\tilde{\gamma}_{mn} \lVert a_j \rVert_2$.
:::

With @eq:qrl-wedin, the theorem bounds the error of $\hat{x}$ by a multiple of $u (\kappa + \kappa^{2} \tan \theta)$. The normal equations do worse when the residual is small. Forming $A^{\mathsf T} A$ in floating point makes an error of relative size $u$ in a matrix of condition $\kappa^{2}$ (@prop:dls-normal-equations-condition), so their error is of order $u \kappa^{2}$ whatever $\theta$ is.

## The experiment

The test `TestLeastSquares` builds problems with $m = 40$, $n = 10$, $\lVert A \rVert_2 = 1$, $\kappa_2(A) = \kappa$, a solution $x$ of norm 1, and a residual $r$ of norm $\rho$, orthogonal to the range of $A$. It sets $b = A x + r$, so the exact solution is known. The vector $r$ is built from the part of a random orthogonal matrix that is orthogonal to the range, independent of the Householder vectors of $A$. @fig:qrl-ls-sensitivity shows the relative errors for $\rho = 10^{-10}$ and $\rho = 1$. Some of the numbers:

| $\kappa$ | $10^{2}$ | $10^{4}$ | $10^{6}$ | $10^{8}$ |
| --- | --- | --- | --- | --- |
| QR, $\rho = 10^{-10}$ | $2.3 \cdot 10^{-15}$ | $4.2 \cdot 10^{-14}$ | $4.0 \cdot 10^{-12}$ | $8.4 \cdot 10^{-10}$ |
| normal equations, $\rho = 10^{-10}$ | $1.8 \cdot 10^{-13}$ | $2.5 \cdot 10^{-10}$ | $1.3 \cdot 10^{-5}$ | $2.0 \cdot 10^{-1}$ |
| QR, $\rho = 1$ | $2.9 \cdot 10^{-14}$ | $9.7 \cdot 10^{-10}$ | $2.1 \cdot 10^{-6}$ | $7.7 \cdot 10^{-3}$ |
| normal equations, $\rho = 1$ | $3.9 \cdot 10^{-13}$ | $1.8 \cdot 10^{-9}$ | $1.1 \cdot 10^{-5}$ | $1.5 \cdot 10^{-1}$ |

With the small residual, QR follows $u \kappa$ and the normal equations follow $u \kappa^{2}$. At $\kappa = 10^{9}$, $u \kappa^{2} \approx 10^{2}$, the computed $A^{\mathsf T} A$ is not positive definite, and Cholesky stops. With the large residual both methods follow $u \kappa^{2}$, and QR is better by a factor between 1.3 and 20. The test checks that the QR error stays below $100 u (\kappa + \kappa^{2} \rho)$.

::: figure fig:qrl-ls-sensitivity {fig=c3-qrl-ls-sensitivity width=0.95}
Relative error of the least squares solution against $\kappa_2(A)$, both on a scale of powers of ten, for $m = 40$ and $n = 10$. (a) Residual of norm $10^{-10}$. (b) Residual of norm 1. Black dots: Householder QR. Accent dots: the normal equations with Cholesky. The grey lines are $u \kappa$ and $u \kappa^{2}$. In (a) QR follows the lower line and the normal equations the upper one. In (b) both rise with the upper line and stay near or below it. Missing accent dots mark matrices where Cholesky failed.
:::

## The augmented system

The residual and the solution together satisfy $r + A x = b$ and $A^{\mathsf T} r = 0$. This is a square linear system.

::: definition def:qrl-augmented-system (The augmented system)
Let $A \in \mathbb{R}^{m \times n}$ and $\alpha > 0$. The **augmented system** of the least squares problem for $A$ and $b$ is
$$ K_\alpha \begin{bmatrix} r / \alpha \\ x \end{bmatrix} = \begin{bmatrix} b \\ 0 \end{bmatrix} , \qquad K_\alpha = \begin{bmatrix} \alpha I_m & A \\ A^{\mathsf T} & 0 \end{bmatrix} . $$ {#eq:qrl-augmented}
:::

The first block row is $r + A x = b$, and the second is $A^{\mathsf T} r / \alpha = 0$. So $(r/\alpha, x)$ solves @eq:qrl-augmented exactly when $x$ is a least squares solution with residual $r$ (@thm:normal-equations).

::: proposition prop:qrl-augmented (The spectrum of the augmented matrix)
Let $A \in \mathbb{R}^{m \times n}$ with $m \ge n$ have the singular values $\sigma_1 \ge \dots \ge \sigma_n$, and let $\alpha > 0$. The symmetric matrix $K_\alpha$ has the eigenvalue $\alpha$ with multiplicity at least $m - n$, and the $2n$ eigenvalues
$$ \lambda_i^{\pm} = \frac{\alpha}{2} \pm \sqrt{\frac{\alpha^{2}}{4} + \sigma_i^{2}} \qquad (i = 1, \dots, n) . $$ {#eq:qrl-augmented-eigenvalues}
So $K_\alpha$ is nonsingular exactly when $A$ has full column rank, and then it has $m$ positive and $n$ negative eigenvalues.
:::

::: proof
Let $A = U \Sigma V^{\mathsf T}$ be a full SVD, with columns $u_i$ of $U$ and $v_i$ of $V$. For $i > n$, $A^{\mathsf T} u_i = 0$, so $K_\alpha (u_i, 0) = (\alpha u_i, 0)$: these are $m - n$ independent eigenvectors for $\alpha$. For $i \le n$ try $(s u_i, t v_i)$. Since $A v_i = \sigma_i u_i$ and $A^{\mathsf T} u_i = \sigma_i v_i$,
$$ K_\alpha \begin{bmatrix} s u_i \\ t v_i \end{bmatrix} = \begin{bmatrix} (\alpha s + \sigma_i t) u_i \\ \sigma_i s v_i \end{bmatrix} . $$
This is $\lambda (s u_i, t v_i)$ when $\alpha s + \sigma_i t = \lambda s$ and $\sigma_i s = \lambda t$, that is, when $(s, t)$ is an eigenvector of $\begin{bmatrix} \alpha & \sigma_i \\ \sigma_i & 0 \end{bmatrix}$. Its eigenvalues are the roots of $\lambda^{2} - \alpha \lambda - \sigma_i^{2} = 0$, which are @eq:qrl-augmented-eigenvalues. The $m - n + 2n = m + n$ eigenvectors found are orthogonal, so they are all of them. The root $\lambda_i^{-}$ is 0 exactly when $\sigma_i = 0$, and otherwise $\lambda_i^{-} < 0 < \alpha < \lambda_i^{+}$.
:::

The choice of $\alpha$ matters. For $\alpha = 1$ and $\lVert A \rVert_2 = 1$ the eigenvalue of largest size is $\lambda_1^{+} \approx 1.618$ and the smallest is $\lvert \lambda_n^{-} \rvert \approx \sigma_n^{2}$, so $\kappa_2(K_1) \approx 1.618 \kappa^{2}$: as bad as the normal equations. For $\alpha = \sigma_n / \sqrt{2}$, $\lambda_n^{-} = -\alpha$, and $\kappa_2(K_\alpha) \approx \sigma_1 / \alpha = \sqrt{2} \kappa$ [@bjorck1996, Chapter 2]. The test `TestAugmentedEigenvalues` takes $m = 8$, $n = 3$ and $\kappa = 100$, and finds $\kappa_2(K_1) = 1.618 \cdot 10^{4}$ and $\kappa_2(K_\alpha) = 141.9$ against $\sqrt{2} \kappa = 141.4$. In `TestLeastSquares`, LU with partial pivoting on $K_\alpha$ with this $\alpha$ comes within a factor of 10 of QR, while $\alpha = 1$ is about as accurate as the normal equations.

The augmented system is larger than the normal equations, but it does not form $A^{\mathsf T} A$. When $A$ is large and sparse, $A^{\mathsf T} A$ can be much denser than $A$, while $K_\alpha$ has the nonzeros of $A$ twice and a diagonal. A sparse $L D L^{\mathsf T}$ factorization with the pivoting of Chapter 3 then solves it. The value $\sigma_n$ is not known in advance, but an estimate of its order is enough.

::: check chk:qrl-ls-condition
1. For $b \in \operatorname{range}(A)$, what are $\theta$ and the bound @eq:qrl-ls-perturbation?
2. Why does the proof of @thm:qrl-ls-backward-stable need the same $Q$ for the columns of $A$ and for $b$?
3. With $\alpha = 1$ and $\sigma_n = 10^{-3}$, what is the eigenvalue $\lambda_n^{-}$ to two digits?
:::
