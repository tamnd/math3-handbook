---
title: Summary
---

- A kernel $k \in L^2(J \times I)$ has the expansion $k(x, y) = \sum_n s_n \, \tilde e_n(x) \, \overline{e_n(y)}$ in $L^2$, and $\lVert k \rVert^2 = \sum_n s_n^2$. The numbers $s_n$ are the singular values of the operator with the kernel $k$, and no other expansion of this form has other numbers (@prop:hske-kernel-expansion). A quadrature rule turns them into singular values of a matrix (@alg:hske-singular).
- For a continuous real $q$ the eigenvalues of $-u'' + qu = \lambda u$, $u(0) = u(1) = 0$, satisfy $n^2\pi^2 + \min q \le \lambda_n \le n^2\pi^2 + \max q$ (@prop:hske-potential).
- The first $N$ terms of the expansion are a best approximation by a kernel of rank at most $N$. The error is $\big( \sum_{n > N} s_n^2 \big)^{1/2}$ (@thm:hske-schmidt).
- In the operator norm the distance of $T$ to the operators of rank at most $N$ is $s_{N+1}(T)$. This gives $s_{m+n+1}(A + B) \le s_{m+1}(A) + s_{n+1}(B)$ and $s_{m+n+1}(AB) \le s_{m+1}(A) \, s_{n+1}(B)$ (@lem:hske-approximation-numbers).
- If the derivative of order $r$ of $k$ in $x$ is in $L^2$, then $n^{r + 1/2} s_n \to 0$ (@thm:hske-smooth).
- If $x \mapsto k(x, y)$ is holomorphic and bounded in the ellipse $E_\rho$, then $s_n \le C \rho^{-n}$ (@thm:hske-analytic).
- $|\mu_1 \cdots \mu_n| \le s_1 \cdots s_n$ for the eigenvalues $\mu_j$ and the singular values $s_j$ of a compact operator (@thm:hske-weyl). So $\sum_j |\mu_j|^p \le \sum_j s_j^p$ for each $p > 0$ (@cor:hske-weyl-sums).
- $K f = g$ has a solution if and only if $g \perp N(K^*)$ and $\sum_n |\langle \tilde e_n, g \rangle|^2 / s_n^2 < \infty$ (@thm:hske-picard). An error of size $\delta$ in the direction $\tilde e_n$ becomes an error of size $\delta / s_n$. A small residual does not show that $f$ is close to the solution (@pit:hske-residual).
- $f_\alpha = (\alpha I + K^* K)^{-1} K^* g$ is the minimum point of $\lVert K f - g \rVert^2 + \alpha \lVert f \rVert^2$. For data with an error of at most $\delta$ it tends to the solution of least norm if $\alpha \to 0$ and $\delta^2 / \alpha \to 0$ (@thm:hske-tikhonov).
- If $f^\dagger = K^* w$, then $\alpha = \delta$ gives an error of at most $C \delta^{1/2}$. If $f^\dagger = K^* K w$, then $\alpha = \delta^{2/3}$ gives at most $C \delta^{2/3}$ (@prop:hske-rates).
- A continuous kernel $k > 0$ has an eigenvalue $\rho > 0$ with a positive eigenfunction. It is simple in the algebraic sense, and all other eigenvalues have a smaller modulus (@thm:hske-jentzsch). The iteration $f_n = K^n f$ finds it, with bounds from both sides (@prop:hske-iteration).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s_n$, $s_n(K)$ | the singular values of the operator $K$, with $s_1 \ge s_2 \ge \cdots$ | @sec:hske-expansion |
| $e_n$, $\tilde e_n$ | the singular functions, with $K e_n = s_n \tilde e_n$ | @sec:hske-expansion |
| $k_N$ | the sum of the first $N$ terms of the expansion of $k$ | @sec:hske-schmidt |
| $a_n(T)$ | the approximation number, the distance of $T$ to the operators of rank less than $n$ | @sec:hske-schmidt |
| $E_\rho$ | the inside of the ellipse with the foci $\pm 1$ and the sum $\rho$ of its half axes | @sec:hske-analytic |
| $\mu_j$ | the nonzero eigenvalues, each repeated by its algebraic multiplicity, with $\lvert \mu_1 \rvert \ge \lvert \mu_2 \rvert \ge \cdots$ | @sec:hske-weyl |
| $N(K)$ | the null space of $K$ | @sec:hske-picard |
| $f^\dagger$ | the solution of $K f = g$ with the least norm | @sec:hske-picard |
| $g^\delta$ | data with an error of at most $\delta$ | @sec:hske-tikhonov |
| $\Phi_\alpha$ | the functional $\lVert K f - g \rVert^2 + \alpha \lVert f \rVert^2$ | @sec:hske-tikhonov |
| $f_\alpha$, $f_\alpha^\delta$ | the minimum point of this functional for the data $g$ and for the data $g^\delta$ | @sec:hske-tikhonov |
| $K^{\mathsf T}$ | the operator with the transposed kernel $k(y, x)$ | @sec:hske-jentzsch |
| $\rho$ | the largest eigenvalue of an operator $K$ with a positive kernel | @sec:hske-jentzsch |
| $u$, $v$ | the positive eigenfunctions of $K$ and of $K^{\mathsf T}$ | @sec:hske-jentzsch |
