---
title: Summary
---

- A function $f$ on an interval $J$ is monotone of order $n$ if $A \preceq B$ in $H_n(J)$ gives $f(A) \preceq f(B)$, and operator monotone if this holds for every $n$. It is operator convex if $f(tA + (1 - t)B) \preceq tf(A) + (1 - t)f(B)$ for all sizes. The functions $-1/t$, $t/(t + s)$ and $t^r$ with $0 \le r \le 1$ are operator monotone on $(0, \infty)$. The functions $t^2$ and $1/t$ are operator convex. The square is not monotone of order $2$ on $[0, \infty)$.
- The derivative of $A \mapsto f(A)$ at $A = U\operatorname{diag}(\lambda_1, \dots, \lambda_n)U^*$ in the direction $H$ is $U\bigl(L \circ (U^*HU)\bigr)U^*$, where $L = [f[\lambda_i, \lambda_j]]$ (Daleckii and Krein). So a function with a continuous derivative is monotone of order $n$ if and only if all its Loewner matrices $L_f(\lambda_1, \dots, \lambda_n)$ are positive semidefinite.
- The function $f$ is operator convex if and only if $f(\sum_i A_i^*X_iA_i) \preceq \sum_i A_i^*f(X_i)A_i$ whenever $\sum_i A_i^*A_i = I$ (the operator Jensen inequality). The midpoint inequality in all sizes is enough, with no hypothesis of continuity.
- An operator monotone function on $(0, \infty)$ is continuous and operator concave. An operator concave function $f \ge 0$ on $(0, \infty)$ is operator monotone. If $f > 0$ is operator monotone, then so is $t/f(t)$.
- The set $\mathcal{K}$ of the operator monotone $f : (0, \infty) \to (0, \infty)$ with $f(1) = 1$ is convex. Each of its members lies between $\min(1, t)$ and $\max(1, t)$, and each sequence in $\mathcal{K}$ has a subsequence that converges at each point to a member of $\mathcal{K}$.
- For $f \in \mathcal{K}$ the quotient $k(t) = (f(t) - 1)/(t - 1)$ splits $f$ as $(1 - k) + tk$, a sum of two operator monotone functions. So the extreme points of $\mathcal{K}$ lie among the functions $g_\lambda(t) = t/(\lambda + (1 - \lambda)t)$ with $0 \le \lambda \le 1$.
- Loewner's theorem: $f : (0, \infty) \to [0, \infty)$ is operator monotone if and only if $f(t) = f(1)\int_0^1 t/(\lambda + (1 - \lambda)t) \, d\alpha(\lambda)$ with a nondecreasing $\alpha$ from $\alpha(0) = 0$ to $\alpha(1) = 1$. The proof uses Krein and Milman in $\ell^2$ and a selection of integrators.
- An operator monotone $f$ on $(-1, 1)$ is $f(0) + f'(0)\int_{-1}^1 t/(1 - \kappa t) \, d\mu(\kappa)$. So it is the sum of the power series $f(0) + f'(0)\sum_n m_nt^{n + 1}$ with the moments $m_n$ of $\mu$, and the matrices $[m_{i + j}]$ are positive semidefinite. The function $t + t^3$ fails this test on each interval $(-a, a)$. The integral extends $f$ to the upper half plane with $\operatorname{Im} f(z) \ge 0$ there.
- The formula $t^r = c_r\int_0^\infty s^{r - 1}\,t/(t + s) \, ds$ for $0 < r < 1$ gives the joint concavity of $A^{1 - r} \otimes B^r$ (Ando) and of $\operatorname{tr} K^*A^{1 - r}KB^r$ (Lieb).
- Each $f \in \mathcal{K}$ gives a mean $A \mathbin{\sigma_f} B = A^{1/2}f(A^{-1/2}BA^{-1/2})A^{1/2}$. It is an average of weighted harmonic means, and it is monotone and jointly concave in $A$ and $B$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H_n(J)$ | the Hermitian $n \times n$ matrices with all eigenvalues in the interval $J$ | @sec:mmon-classes |
| $f[a, b]$ | the divided difference $(f(a) - f(b))/(a - b)$, and $f'(a)$ if $a = b$ | @sec:mmon-derivatives |
| $f[a, b, c]$ | the divided difference of second order | @sec:mmon-derivatives |
| $Df(A)[H]$ | the derivative of $X \mapsto f(X)$ at $A$ in the direction $H$ | @sec:mmon-derivatives |
| $L_f(\lambda_1, \dots, \lambda_n)$ | the Loewner matrix $[f[\lambda_i, \lambda_j]]$ | @sec:mmon-derivatives |
| $\mathcal{K}$ | the operator monotone functions $f : (0, \infty) \to (0, \infty)$ with $f(1) = 1$ | @sec:mmon-compact |
| $g_\lambda$ | the function $t/(\lambda + (1 - \lambda)t)$ in $\mathcal{K}$, for $0 \le \lambda \le 1$ | @sec:mmon-compact |
| $k$ | the quotient $(f(t) - 1)/(t - 1)$ of a function $f \in \mathcal{K}$, with $k(1) = f'(1)$ | @sec:mmon-splitting |
| $u_c$ | the step function on $[0, 1]$ with $\int_0^1 h \, du_c = h(c)$ | @sec:mmon-loewner |
| $m_n$ | the moment $\int_{-1}^1 \kappa^n \, d\mu(\kappa)$ | @sec:mmon-interval |
| $I_r$, $c_r$ | the integral $\int_0^\infty u^{r - 1}/(1 + u) \, du$ and its inverse $c_r = 1/I_r$ | @sec:mmon-uses |
| $\operatorname{vec} X$ | the vector of the columns of $X$, one under the other, as in A2 | @sec:mmon-uses |
| $A \mathbin{\sigma_f} B$ | the mean $A^{1/2}f(A^{-1/2}BA^{-1/2})A^{1/2}$ of a function $f \in \mathcal{K}$ | @sec:mmon-uses |
