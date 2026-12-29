---
title: Definition and examples
---

A polynomial $p$ on $\mathbb{R}^n$ is *homogeneous of degree $m$* if it is a sum of monomials of total degree $m$. Then $p(s x) = s^m p(x)$ for all real $s$. All polynomials in this chapter have real coefficients.

::: definition def:hpbl-hyperbolic (Hyperbolic polynomial) {lean="none: Mathlib has homogeneous polynomials and splitting, but no hyperbolic polynomials"}
Let $p \ne 0$ be a homogeneous polynomial of degree $m \ge 0$ on $\mathbb{R}^n$, and let $e \in \mathbb{R}^n$. Then $p$ is a **hyperbolic polynomial** in the direction $e$ if $p(e) > 0$ and, for each $x \in \mathbb{R}^n$, every complex root of $t \mapsto p(x - t e)$ is real. We also say that $p$ is *hyperbolic* in the direction $e$.
:::

The sign condition costs nothing: if $p(e) < 0$, use $-p$. Fix $x$. By homogeneity, $p(x - t e) = (-t)^m p(e - x/t)$ for $t \ne 0$. As $t \to \infty$ the last factor tends to $p(e)$, so $t \mapsto p(x - t e)$ has degree exactly $m$ with leading coefficient $(-1)^m p(e)$. By the [[fundamental-theorem-of-algebra|fundamental theorem of algebra]] it has $m$ complex roots, counted with multiplicity, and here all of them are real.

::: definition def:hpbl-eigenvalues (Eigenvalues) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m$. The *eigenvalues* of $x \in \mathbb{R}^n$ are the roots $\lambda_1(x) \ge \lambda_2(x) \ge \dots \ge \lambda_m(x)$ of $t \mapsto p(x - t e)$, each listed as often as its multiplicity. We write $\lambda(x) = (\lambda_1(x), \dots, \lambda_m(x)) \in \mathbb{R}^m$.
:::

The factor theorem and the leading coefficient give, for all complex $t$,
$$ p(x - t e) = p(e) \prod_{j=1}^m \big( \lambda_j(x) - t \big) , \qquad p(x) = p(e) \prod_{j=1}^m \lambda_j(x) . $$ {#eq:hpbl-factor}
The second identity is the case $t = 0$. So $p(x) \ne 0$ exactly when no eigenvalue of $x$ is $0$.

::: lemma lem:hpbl-scaling (Scaling and shifting) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$, and let $x \in \mathbb{R}^n$ and $s, t \in \mathbb{R}$. For $i = 1, \dots, m$,
$$ \lambda_i(s x + t e) = \begin{cases} s \lambda_i(x) + t & \text{if } s \ge 0 , \\ s \lambda_{m+1-i}(x) + t & \text{if } s < 0 . \end{cases} $$
:::

::: proof
For $s = 0$ we get $p(t e - u e) = (t - u)^m p(e)$, so all eigenvalues of $t e$ equal $t$. Let $s \ne 0$. By homogeneity and @eq:hpbl-factor,
$$ p(s x + t e - u e) = s^m p\Big( x - \frac{u - t}{s} e \Big) = p(e) \prod_{j=1}^m \big( s \lambda_j(x) + t - u \big) . $$
So the eigenvalues of $s x + t e$ are the numbers $s \lambda_j(x) + t$. For $s > 0$ this keeps their order, and for $s < 0$ it reverses the order.
:::

In particular $\lambda(e) = (1, \dots, 1)$, $\lambda(s x) = s \lambda(x)$ for $s \ge 0$, and $\lambda_1(-x) = -\lambda_m(x)$.

## Three families

**Products of linear forms.** Let $\ell_1, \dots, \ell_m$ be linear forms with $\ell_j(e) > 0$, and $p = \ell_1 \cdots \ell_m$. Then $p(x - t e) = \prod_j (\ell_j(x) - t \ell_j(e))$, so $p$ is hyperbolic in the direction $e$, and its eigenvalues are the numbers $\ell_j(x) / \ell_j(e)$ in decreasing order. For $p = x_1 x_2 \cdots x_n$ and $e = \mathbf{1} = (1, \dots, 1)$ the eigenvalues of $x$ are its coordinates, sorted.

**The Lorentz form.** Let $p(x, t) = t^2 - \lVert x \rVert^2$ on $\mathbb{R}^{k+1}$, with $x \in \mathbb{R}^k$, and $e = (0, 1)$. Then $p((x, t) - u e) = (t - u)^2 - \lVert x \rVert^2$, with the real roots $u = t \pm \lVert x \rVert$. So $\lambda_1 = t + \lVert x \rVert$ and $\lambda_2 = t - \lVert x \rVert$. For the point $(3, 4, 1) \in \mathbb{R}^3$ the eigenvalues are $6$ and $-4$, and indeed $p = 1 - 25 = 6 \cdot (-4)$.

**The determinant.** On the space $\mathbb{S}^d$ of symmetric $d \times d$ matrices let $p = \det$ and $e = I$. Then $\det(X - t I) = \prod_j (\lambda_j(X) - t)$, where the $\lambda_j(X)$ are the eigenvalues of $X$. They are real by the spectral theorem (@thm:spectral-real), so $\det$ is hyperbolic in the direction $I$, and the two meanings of eigenvalue agree.

The polynomial of @sec:hpbl-opening fits in the last family. The homogeneous polynomial $P(x, y, z) = \det(z I + x A + y B)$ satisfies $P(x, y, 1) = p(x, y)$. With $e = (0, 0, 1)$,
$$ P((x, y, z) - t e) = \det\big( (z - t) I + x A + y B \big) = \prod_{j=1}^4 \big( z + \mu_j - t \big) , $$
where $\mu_1 \ge \dots \ge \mu_4$ are the eigenvalues of $x A + y B$. So $P$ is hyperbolic in the direction $e$, with $\lambda_j(x, y, z) = z + \mu_j$. @fig:hpbl-roots follows the four eigenvalues along a line.

::: figure fig:hpbl-roots {fig=c17-hpbl-roots width=0.9}
The eigenvalues $\lambda_1 \ge \dots \ge \lambda_4$ of the points $(s, \frac12, 1)$ for $P = \det(z I + x A + y B)$ and $e = (0, 0, 1)$, as functions of $s$. Each zero of an eigenvalue is a point where the line $y = \frac12$ meets the curve of @fig:hpbl-ovals. All four are positive exactly inside the inner oval (shaded).
:::

**A form that fails.** Let $q = x_1^2 + x_2^2 - x_3^2$ and $e = (1, 0, 0)$, so $q(e) = 1$. At $x = (0, 1, 0)$ we get $q(x - t e) = t^2 + 1$, with the roots $\pm i$. So $q$ is not hyperbolic in the direction $e$. But $-q$ is the Lorentz form, and it is hyperbolic in the direction $(0, 0, 1)$. The direction matters.

## Derivatives in the direction e

For a polynomial $p$ let $D_e p(x) = \frac{d}{ds} p(x + s e) \big|_{s = 0} = \langle \nabla p(x), e \rangle$. If $p$ is homogeneous of degree $m \ge 1$, then $D_e p$ is homogeneous of degree $m - 1$, and Euler's identity (@prop:euler-homogeneous) gives $D_e p(e) = m \, p(e)$.

::: proposition prop:hpbl-derivative (The derivative is hyperbolic) {lean="none: Mathlib has Rolle's theorem but no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Then $D_e p$ is hyperbolic in the direction $e$, of degree $m - 1$. If $m \ge 2$, its eigenvalues $\lambda'_1 \ge \dots \ge \lambda'_{m-1}$ interlace with those of $p$:
$$ \lambda_1(x) \ge \lambda'_1(x) \ge \lambda_2(x) \ge \lambda'_2(x) \ge \dots \ge \lambda'_{m-1}(x) \ge \lambda_m(x) . $$
:::

::: proof
We have $D_e p(e) = m \, p(e) > 0$. For $m = 1$, $D_e p$ is the constant $p(e)$, which is hyperbolic of degree $0$ with no eigenvalues. Let $m \ge 2$, fix $x$, and let $f(t) = p(x - t e)$. The chain rule gives $D_e p(x - t e) = -f'(t)$, so we must show that $f'$ has only real roots, placed as claimed.

Let $\tau_1 > \dots > \tau_k$ be the distinct roots of $f$, with multiplicities $r_1, \dots, r_k$, so $r_1 + \dots + r_k = m$. Write $f(t) = (t - \tau_i)^{r_i} g(t)$ with $g(\tau_i) \ne 0$. Then $f'(t) = (t - \tau_i)^{r_i - 1} \big( r_i g(t) + (t - \tau_i) g'(t) \big)$, and the last factor is $r_i g(\tau_i) \ne 0$ at $\tau_i$. So $\tau_i$ is a root of $f'$ of multiplicity exactly $r_i - 1$. By Rolle's theorem (@thm:rolle) $f'$ has a root $\sigma_i$ in each open interval $(\tau_{i+1}, \tau_i)$. These roots of $f'$ number $\sum_i (r_i - 1) + (k - 1) = m - 1$, the degree of $f'$. So they are all the roots of $f'$, and all are real. In decreasing order they are $\tau_1$ ($r_1 - 1$ times), $\sigma_1$, $\tau_2$ ($r_2 - 1$ times), $\sigma_2$, and so on. Compare with the list of the $\lambda_j$, which is $\tau_1$ ($r_1$ times), $\tau_2$ ($r_2$ times), and so on: each $\lambda'_j$ lies in $[\lambda_{j+1}, \lambda_j]$.
:::

Apply the proposition $k$ times: $D_e^k p$ is hyperbolic in the direction $e$ for $0 \le k \le m$, and $D_e^m p$ is the constant $m! \, p(e)$. Expand @eq:hpbl-factor with $t = -s$:
$$ p(x + s e) = p(e) \sum_{j=0}^m s^{m-j} E_j(\lambda(x)) , \qquad D_e^k p(x) = k! \, p(e) \, E_{m-k}(\lambda(x)) , $$ {#eq:hpbl-derivatives}
where $E_j(u) = \sum_{i_1 < \dots < i_j} u_{i_1} \cdots u_{i_j}$ is the elementary symmetric function of degree $j$ on $\mathbb{R}^m$, and $E_0 = 1$. The second formula is the $k$-th derivative of the first at $s = 0$. On $\mathbb{R}^n$ we write $e_k$ for the polynomial $E_k$ in the variables $x_1, \dots, x_n$.

::: corollary cor:hpbl-elementary (Elementary symmetric polynomials) {lean="none: Mathlib has the elementary symmetric polynomials but no hyperbolic polynomials"}
For $1 \le k \le n$, the polynomial $e_k$ is hyperbolic in the direction $\mathbf{1} = (1, \dots, 1)$, of degree $k$.
:::

::: proof
The product $e_n = x_1 \cdots x_n$ is hyperbolic in the direction $\mathbf{1}$, as a product of linear forms. We have $\partial_i e_j = \sum \{ x_{i_1} \cdots x_{i_{j-1}} : i \notin \{ i_1, \dots, i_{j-1} \} \}$. Sum over $i$: each set of $j - 1$ indices appears once for each of the $n - j + 1$ indices outside it. So $D_{\mathbf{1}} e_j = (n - j + 1) \, e_{j-1}$, and $D_{\mathbf{1}}^{n-k} e_n = (n - k)! \, e_k$. Apply @prop:hpbl-derivative $n - k$ times. The positive factor does not matter.
:::

For $n = 3$ and $x = (1, 0, 0)$ the eigenvalues are easy to list. For $e_3$ they are $1, 0, 0$. For $e_2$ we have $e_2(x - t \mathbf{1}) = 3 t^2 - 2 e_1(x) t + e_2(x) = 3 t^2 - 2 t$, with the roots $\frac23$ and $0$. For $e_1$ we have $e_1(x - t \mathbf{1}) = 1 - 3 t$, with the root $\frac13$. The interlacing $1 \ge \frac23 \ge 0 \ge 0 \ge 0$ and $\frac23 \ge \frac13 \ge 0$ is visible.

::: check chk:hpbl-definition
(a) Find the eigenvalues of $(1, 2, 3)$ for $e_2$ in the direction $\mathbf{1}$. (b) For the Lorentz form, find $\lambda(-x)$ for $x = (3, 4, 1)$, and compare with @lem:hpbl-scaling. (c) Is $p = x_1 x_2$ hyperbolic in the direction $(1, -1)$?
:::
