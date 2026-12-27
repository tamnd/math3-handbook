---
title: Shifts
---

A shifted step @eq:qra-step makes the last row run inverse iteration with the shift $s$ (@sec:qra-subspace). This section chooses $s$. The goal is a rate that tends to zero, as for the Rayleigh quotient iteration of C1.

## The Rayleigh shift

The Rayleigh shift is $s = h_{nn} = e_n^{\mathsf T} H e_n$, the Rayleigh quotient of $e_n$. When $h_{n, n - 1}$ is small, $e_n^{\mathsf T}$ is nearly a left eigenvector, and $h_{nn}$ is nearly its eigenvalue.

::: theorem thm:qra-rayleigh-quadratic (The Rayleigh shift converges quadratically) {lean="none: the bound needs the smallest singular value of a leading block and the exact form of one QR step by Givens rotations, and Mathlib has neither"}
Let $H$ be upper Hessenberg of order $n$, let $s = h_{nn}$ and $\varepsilon = \lvert h_{n, n - 1} \rvert$. Let $H_{11}$ be the leading principal submatrix of order $n - 1$, and let $H_{11} - s I$ have the smallest singular value $\delta > 0$. Then the step @eq:qra-step gives
$$ \lvert h'_{n, n - 1} \rvert \le \frac{\varepsilon^{2} \lVert H(1{:}n{-}1, n) \rVert_2}{\delta^{2}} . $$ {#eq:qra-rayleigh-bound}
If $H$ is symmetric tridiagonal, then $\lvert h'_{n, n - 1} \rvert \le \varepsilon^{3} / \delta^{2}$.
:::

::: proof
Apply $G_1^{\mathsf T}, \dots, G_{n - 2}^{\mathsf T}$ to $H - s I$. They act on rows $1, \dots, n - 1$, so the last row is still $(0, \dots, 0, h_{n, n - 1}, 0)$, since $h_{nn} - s = 0$. Let $x$ and $y$ be the new entries $(n - 1, n - 1)$ and $(n - 1, n)$.

The last rotation has $c = x / r$ and $\sigma = h_{n, n - 1} / r$, where $r = \sqrt{x^{2} + \varepsilon^{2}}$. It sets $r_{nn} = -\sigma y$, up to sign. In $R Q$ the last row is $r_{nn} e_n^{\mathsf T}$ until the last rotation $G_{n - 1}$ acts on columns $n - 1$ and $n$. That rotation makes the entry $(n, n - 1)$ equal to $\pm \sigma r_{nn}$. Adding $s I$ does not change it, so
$$ \lvert h'_{n, n - 1} \rvert = \frac{\varepsilon^{2} \lvert y \rvert}{x^{2} + \varepsilon^{2}} \le \frac{\varepsilon^{2} \lvert y \rvert}{x^{2}} . $$
The first $n - 1$ columns of the rotated matrix restricted to rows $1, \dots, n - 1$ form $\tilde G^{\mathsf T} (H_{11} - s I)$, with $\tilde G$ orthogonal. This matrix is upper triangular with $x$ in its last diagonal place. For an upper triangular $T$, $\lVert T^{-1} \rVert \ge \lvert (T^{-1})_{n - 1, n - 1} \rvert = 1 / \lvert x \rvert$. So $\lvert x \rvert \ge \delta$.

The entry $y$ is a component of $\tilde G^{\mathsf T} H(1{:}n{-}1, n)$. The rotations are orthogonal, so $\lvert y \rvert \le \lVert H(1{:}n{-}1, n) \rVert_2$, and this gives @eq:qra-rayleigh-bound. When $H$ is tridiagonal, column $n$ is zero above row $n - 1$, and the rotation $G_{n - 2}^{\mathsf T}$ mixes its entries $n - 2$ and $n - 1$. So $y = c_{n - 2} h_{n - 1, n}$, and in the symmetric case $\lvert y \rvert \le \lvert h_{n - 1, n} \rvert = \varepsilon$.
:::

Suppose $h_{nn}$ converges to a simple eigenvalue $\lambda$. Then $H$ tends to a block triangular matrix, and the eigenvalues of $H_{11}$ tend to the other eigenvalues. The column norm in @eq:qra-rayleigh-bound is at most $\lVert H \rVert_F$, which the steps keep. In the symmetric case $\delta$ tends to the distance from $\lambda$ to the other eigenvalues, so the convergence is locally cubic. For a nonsymmetric matrix $\delta$ is a singular value, not that distance, and it can be small when $H_{11}$ is far from normal. If $\delta$ stays above a positive bound, the convergence is locally quadratic.

@fig:qra-convergence-rate shows both rates. The nonsymmetric matrix gives $7.1 \cdot 10^{-3}$, $8.9 \cdot 10^{-6}$, $1.6 \cdot 10^{-11}$ and $4.3 \cdot 10^{-23}$. The symmetric one gives $9.7 \cdot 10^{-2}$, $8.7 \cdot 10^{-4}$, $2.2 \cdot 10^{-9}$ and $6.3 \cdot 10^{-26}$. In double precision the entry is below the deflation level after three or four steps.

::: figure fig:qra-convergence-rate {fig=c3-qra-convergence-rate width=0.9}
The size of $h_{65}$ after each step with the Rayleigh shift. Black: the Hessenberg form of $V \operatorname{diag}(1, \dots, 6) V^{-1}$, not symmetric; the exponent about doubles at each step. Accent: a symmetric tridiagonal matrix; the exponent about triples.
:::

## When the Rayleigh shift fails

The theorem is local. It needs $\varepsilon$ small and $\delta$ not small, and far from convergence the shift may do nothing.

::: proposition prop:qra-rayleigh-fails (The Rayleigh shift can stall)
Let $H$ have rows $(0, 1)$ and $(1, 0)$. With the Rayleigh shift $s = h_{22} = 0$, the QR step gives $H' = H$, up to signs ($H' = D H D$ with $D = \operatorname{diag}(\pm 1)$).
:::

::: proof
The matrix $H - s I = H$ is orthogonal, so its QR factorization with positive diagonal is $H = H \cdot I$. Then $H' = R Q + 0 \cdot I = I H = H$. Another choice of signs changes $Q$ to $Q D$ and $R$ to $D R$, which gives $D H D$. A rotation has determinant 1 and $\det H = -1$, so the rotation $G_1$ of @eq:qra-step that makes $r_{11} = 1$ makes $r_{22} = -1$. It gives $-H = D H D$ with $D = \operatorname{diag}(1, -1)$.
:::

::: lean prop:qra-rayleigh-fails
:::

C1 met the same matrix in @ex:evc-qr-stall. The eigenvalues are $1$ and $-1$, and the shift 0 lies halfway between them. Inverse iteration with this shift has the rate 1. The Laplacian of @fig:qra-opening stalls for the same reason: its spectrum is symmetric about the shift 2.

## The Wilkinson shift

The [[wilkinson-shift|Wilkinson shift]] is the eigenvalue of the trailing $2 \times 2$ block of $H$ that is closer to $h_{nn}$ (@def:evc-wilkinson-shift). For the matrix of @prop:qra-rayleigh-fails the block is the whole matrix. Its eigenvalues $\pm 1$ are equally close to 0, and either choice makes $H - s I$ singular. One step then splits the matrix, as @sec:qra-step showed for an exact shift.

When $h_{n, n - 1}$ is small, the Wilkinson shift differs from $h_{nn}$ by $O(\varepsilon)$, and by $O(\varepsilon^{2})$ in the symmetric case. The local rates of @thm:qra-rayleigh-quadratic then hold for it too (@exr:qra-rayleigh-quadratic-proof). Its strength is global.

::: theorem thm:qra-wilkinson-global (Global convergence of the Wilkinson shift) {lean="none: the convergence is about the whole run of the shifted QR algorithm on every unreduced tridiagonal matrix, and Mathlib has no QR algorithm"}
Let $T$ be a real symmetric unreduced tridiagonal matrix. The QR algorithm with the Wilkinson shift makes $t_{n, n - 1}$ tend to zero for every such $T$. The convergence is at least quadratic, and cubic in the generic case.
:::

Wilkinson proved this in 1968 [@wilkinson1968]. Parlett gives the proof, which follows a quantity built from the last two off-diagonal entries that decreases at each step [@parlett1998, Chapter 8]. No such theorem is known for nonsymmetric matrices. There the practical algorithm adds the exceptional shifts of @sec:qra-francis.

::: check chk:qra-shifts
1. Let $\varepsilon = 10^{-3}$, $\delta = 1$ and $\lVert H(1{:}n{-}1, n) \rVert_2 = 1$. What does @eq:qra-rayleigh-bound give after one step, and after two if $\delta$ and the column norm stay 1?
2. Find the Wilkinson shift for the matrix with rows $(2, 1)$ and $(1, 0)$.
3. The exponents of the symmetric line in @fig:qra-convergence-rate are about $-1, -3, -9, -25$. Which ratio would exact cubic convergence give?
:::
