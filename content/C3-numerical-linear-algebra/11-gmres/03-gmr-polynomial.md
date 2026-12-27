---
title: GMRES as polynomial approximation
---

Each vector of $\mathcal{K}_k(A, r_0)$ is $q(A) r_0$ for a polynomial $q$ of degree less than $k$. So each residual of $x_0 + \mathcal{K}_k$ is $r_0 - A q(A) r_0 = p(A) r_0$ with $p(z) = 1 - z q(z)$.

::: definition def:gmr-residual-polynomial (Residual polynomial)
Let $\mathcal{P}_k^0$ be the set of the real polynomials $p$ of degree at most $k$ with $p(0) = 1$. The **residual polynomial** of step $k$ of GMRES is the $p_k \in \mathcal{P}_k^0$ with $r_k = p_k(A) r_0$.
:::

::: lean def:gmr-residual-polynomial
:::

So GMRES solves a problem of approximation,
$$ \lVert r_k \rVert = \min_{p \in \mathcal{P}_k^0} \lVert p(A) r_0 \rVert . $$ {#eq:gmr-minpoly}
Conjugate gradients solves the same problem in the $A$-norm of the error (@prop:itm-cg-polynomial).

::: proposition prop:gmr-finite (Monotone and finite)
The residual norms of GMRES do not increase. If $d$ is the degree of the minimal polynomial of $r_0$ with respect to $A$, then $r_d = 0$.
:::

::: proof
$\mathcal{P}_{k - 1}^0 \subseteq \mathcal{P}_k^0$, so the minimum in @eq:gmr-minpoly does not increase with $k$. Let $\mu$ be the monic polynomial of degree $d$ with $\mu(A) r_0 = 0$. If $\mu(0) = 0$, then $\mu(z) = z \nu(z)$, and $A \nu(A) r_0 = 0$ gives $\nu(A) r_0 = 0$ with $\deg \nu < d$, which contradicts the choice of $d$. So $p = \mu / \mu(0)$ lies in $\mathcal{P}_d^0$ and $p(A) r_0 = 0$.
:::

::: lean prop:gmr-finite
:::

## Bounds by the eigenvalues

::: theorem thm:gmr-diagonalizable (The eigenvalue bound) {lean="none: the bound needs the 2-norm of p(A) = X p(Lambda) X^(-1) through the norms of X and its inverse, and Mathlib has the matrix 2-norm only as a scoped instance without this bound"}
Let $A = X \Lambda X^{-1}$ with $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, and let $\kappa(X) = \lVert X \rVert \lVert X^{-1} \rVert$. Then
$$ \frac{\lVert r_k \rVert}{\lVert r_0 \rVert} \le \kappa(X) \min_{p \in \mathcal{P}_k^0} \max_{i} \lvert p(\lambda_i) \rvert . $$ {#eq:gmr-eigbound}
:::

::: proof
For every $p \in \mathcal{P}_k^0$, $p(A) = X p(\Lambda) X^{-1}$ and $\lVert p(\Lambda) \rVert = \max_i \lvert p(\lambda_i) \rvert$. So $\lVert r_k \rVert \le \lVert p(A) r_0 \rVert \le \kappa(X) \max_i \lvert p(\lambda_i) \rvert \, \lVert r_0 \rVert$. Take the minimum over $p$.
:::

For a normal matrix $X$ can be unitary, so $\kappa(X) = 1$, and the bound depends only on the eigenvalues. For a nonnormal matrix $\kappa(X)$ can be huge, as for the matrix $A_2$ of @sec:gmr-opening, and then the bound says little.

For a normal matrix $\lVert p(A) r_0 \rVert$ is small only if $p$ is small at each eigenvalue where $r_0$ has a sizable component, while $p(0) = 1$. @fig:gmr-polynomial shows $\lvert p_k \rvert$ for a diagonal $A$ with 40 eigenvalues spread over $[1, 4]$. On the spectrum $\lvert p_k \rvert$ stays below 0.32, 0.048 and $5.1 \cdot 10^{-4}$ for $k = 2, 4, 8$. The roots of $p_k$ lie in $[1, 4]$.

::: figure fig:gmr-polynomial {fig=c3-gmr-polynomial width=0.85}
The GMRES residual polynomials $p_2$, $p_4$ and $p_8$ for $A = \operatorname{diag}(\lambda_1, \dots, \lambda_{40})$ with the $\lambda_i$ equally spaced in $[1, 4]$ (the dots) and $b$ with equal entries. The dips go to 0 at the roots.
:::

A simple choice of $p$ gives a rate.

::: proposition prop:gmr-disc (Eigenvalues in a disc) {lean="none: it follows from the eigenvalue bound, thm:gmr-diagonalizable, which is also not stated; the bound on the polynomial (1 - z/c)^k in the disc is the Lean exercise of the chapter"}
If every eigenvalue of the diagonalizable $A$ lies in the disc $\lvert z - c \rvert \le \rho$ with $\rho < \lvert c \rvert$, then $\lVert r_k \rVert / \lVert r_0 \rVert \le \kappa(X) (\rho / \lvert c \rvert)^k$.
:::

The proof takes $p(z) = (1 - z / c)^k$ in @eq:gmr-eigbound (@exr:gmr-disc). This $p$ has all its roots at the centre $c$. If $c$ is not real, $\operatorname{Re} p \in \mathcal{P}_k^0$ and $\lVert (\operatorname{Re} p)(A) r_0 \rVert \le \lVert p(A) r_0 \rVert$, so the bound still holds. A disc that contains 0 gives no bound, since every $p \in \mathcal{P}_k^0$ has $\lvert p(0) \rvert = 1$. @fig:gmr-discs shows that the rate can be sharp: for normal matrices with eigenvalues spread around the circles $\lvert z - 1 \rvert = 0.5$ and $0.9$, the residuals stay a little below $0.5^k$ and $0.9^k$.

::: figure fig:gmr-discs {fig=c3-gmr-discs width=0.9}
(a) The eigenvalues of two normal matrices of order 200, on the circles of radius 0.5 and 0.9 about 1. (b) The GMRES residuals and the rates $0.5^k$ and $0.9^k$ (dashed) of @prop:gmr-disc, where $\kappa(X) = 1$. They reach $10^{-6}$ at steps 20 and 124.
:::

## The field of values

The [[field-of-values|field of values]] of $A$ is $W(A) = \{ x^{*} A x : x \in \mathbb{C}^n, \lVert x \rVert = 1 \}$. It is a convex set (@thm:ept-toeplitz-hausdorff) that contains the eigenvalues. Its real part is governed by the symmetric part $M = (A + A^{\mathsf T}) / 2$: for real $x$, $x^{\mathsf T} A x = x^{\mathsf T} M x$.

::: theorem thm:gmr-elman (Elman's bound) {lean="none: the proof bounds one step of the minimal residual method through the symmetric part of A in the 2-norm, and Mathlib has the matrix 2-norm only as a scoped instance without this bound"}
If $M = (A + A^{\mathsf T}) / 2$ is positive definite with smallest eigenvalue $\mu$, then
$$ \lVert r_k \rVert \le \Bigl( 1 - \frac{\mu^2}{\lVert A \rVert^2} \Bigr)^{k / 2} \lVert r_0 \rVert . $$ {#eq:gmr-elman}
:::

::: proof
It is enough to show $\lVert r_k \rVert^2 \le (1 - \mu^2 / \lVert A \rVert^2) \lVert r_{k - 1} \rVert^2$, since GMRES at step $k$ can take $x_{k - 1} + \alpha r_{k - 1}$. That vector lies in $x_0 + \mathcal{K}_k$, so
$$ \lVert r_k \rVert^2 \le \lVert r - \alpha A r \rVert^2 = \lVert r \rVert^2 - 2 \alpha \, r^{\mathsf T} A r + \alpha^2 \lVert A r \rVert^2 , \qquad r = r_{k - 1} . $$
Here $r^{\mathsf T} A r = r^{\mathsf T} M r \ge \mu \lVert r \rVert^2$ and $\lVert A r \rVert \le \lVert A \rVert \lVert r \rVert$. With $\alpha = \mu / \lVert A \rVert^2$ the right side is at most $(1 - 2 \mu^2 / \lVert A \rVert^2 + \mu^2 / \lVert A \rVert^2) \lVert r \rVert^2$.
:::

Elman proved this bound in his thesis [@elman1982]. The proof uses one step at a time, so the bound also holds for restarted GMRES (@exr:gmr-elman-restart). The number $\mu$ is the distance from 0 to the left side of $W(A)$ when $W(A)$ lies in the right half plane.

@fig:gmr-elman shows a typical case. Here $\mu = 0.313$ and $\lVert A \rVert = 1.715$, so Elman's rate is $0.983$ per step. The measured residual is $7.2 \cdot 10^{-4}$ at step 10 and $2.6 \cdot 10^{-7}$ at step 20, a rate near $0.5$. The disc bound with $\kappa(X) = 204$ has the right rate. Elman's bound is safe but far from sharp.

::: figure fig:gmr-elman {fig=c3-gmr-elman width=0.9}
The matrix $A = I + 0.5 G$ of order 100, where $G$ has random entries of variance $1/100$. (a) The field of values, the 100 eigenvalues in the disc $\lvert z - 1 \rvert \le 0.52$, and the line $\operatorname{Re} z = \mu$. (b) The GMRES residuals against Elman's bound and the bound $\kappa(X) \, 0.52^k$ of @prop:gmr-disc.
:::

## Pseudospectra

For $\varepsilon > 0$ the [[pseudospectrum|$\varepsilon$-pseudospectrum]] is $\Lambda_\varepsilon(A) = \{ z \in \mathbb{C} : \lVert (z I - A)^{-1} \rVert > 1 / \varepsilon \}$, with $\lVert (z I - A)^{-1} \rVert = \infty$ at the eigenvalues. It is the set of the eigenvalues of all $A + E$ with $\lVert E \rVert < \varepsilon$ [@trefethen2005].

::: theorem thm:gmr-pseudospectral (The pseudospectral bound) {lean="none: the proof writes p(A) as a Cauchy integral of the resolvent over the curves, and Mathlib has no such integral over curves of a given length for matrices"}
Let $\Gamma$ be a finite union of closed curves of total length $L$ that encloses $\Lambda_\varepsilon(A)$ and on which $\lVert (z I - A)^{-1} \rVert \le 1 / \varepsilon$. Then
$$ \frac{\lVert r_k \rVert}{\lVert r_0 \rVert} \le \frac{L}{2 \pi \varepsilon} \min_{p \in \mathcal{P}_k^0} \max_{z \in \Gamma} \lvert p(z) \rvert . $$ {#eq:gmr-pseudo}
:::

::: proof
$\Gamma$ encloses every eigenvalue, so for each polynomial $p$ the Cauchy integral formula for matrices gives
$$ p(A) = \frac{1}{2 \pi i} \oint_\Gamma p(z) (z I - A)^{-1} \, dz . $$
The norm of an integral is at most the integral of the norm, so $\lVert p(A) \rVert \le \frac{L}{2 \pi} \max_{\Gamma} \lvert p \rvert \cdot \frac{1}{\varepsilon}$. Use this in $\lVert r_k \rVert \le \lVert p(A) \rVert \lVert r_0 \rVert$ and take the minimum over $p$.
:::

A small $\varepsilon$ makes the constant large, and a large $\varepsilon$ makes the set large. The two terms must be balanced [@trefethenbau1997].

@fig:gmr-pseudospectra shows a matrix of convection-diffusion type. Its eigenvalues $2 + 1.6 \cos(j \pi / 41)$ are real and lie in $[0.4, 3.6]$. The Chebyshev polynomial of that interval gives the rate $0.5$ (@thm:itm-cg-chebyshev), but $\kappa(X) > 10^{11}$. The residual stays above $0.45$ for 30 steps. The pseudospectra explain this: $\Lambda_\varepsilon$ for $\varepsilon = 10^{-2}$ is an oval that reaches from $0.1$ to $3.9$, close to 0, and lies in the disc $\lvert z - 2 \rvert \le 1.93$. With this circle as $\Gamma$ and $p(z) = (1 - z / 2)^k$, the bound decays like $0.965^k$, close to what GMRES does.

::: figure fig:gmr-pseudospectra {fig=c3-gmr-pseudospectra width=0.9}
The matrix $\operatorname{tridiag}(-1.6, 2, -0.4)$ of order 40. (a) Its eigenvalues in $[0.4, 3.6]$ and the boundaries of $\Lambda_\varepsilon$ for $\varepsilon = 10^{-2}, 10^{-4}, 10^{-6}, 10^{-8}$. (b) The GMRES residuals against $0.5^k$, the rate that the eigenvalues suggest.
:::

::: check chk:gmr-polynomial
1. Why is every residual of $x_0 + \mathcal{K}_k(A, r_0)$ of the form $p(A) r_0$ with $p(0) = 1$?
2. Why does a disc of eigenvalues around 0 give no bound?
3. In @thm:gmr-pseudospectral, what goes wrong as $\varepsilon \to 0$?
:::
