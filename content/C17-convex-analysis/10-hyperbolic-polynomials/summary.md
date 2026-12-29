---
title: Summary
---

- A homogeneous polynomial $p$ of degree $m$ on $\mathbb{R}^n$ is hyperbolic in the direction $e$ if $p(e) > 0$ and $t \mapsto p(x - t e)$ has only real roots for each $x$ (@def:hpbl-hyperbolic). These roots are the eigenvalues $\lambda_1(x) \ge \dots \ge \lambda_m(x)$, and $p(x - t e) = p(e) \prod_j (\lambda_j(x) - t)$.
- Products of linear forms that are positive at $e$, the Lorentz form in the direction $(0, 1)$ and $\det$ on $\mathbb{S}^d$ in the direction $I$ are hyperbolic. So is $\det(\sum_j x_j A_j)$ for $A_j \in \mathbb{S}^d$, in a direction $e$ with $\sum_j e_j A_j \succ 0$ (@lem:hpbl-determinantal).
- Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Then $D_e p$ is hyperbolic in the direction $e$, and for $m \ge 2$ its eigenvalues interlace with those of $p$ (@prop:hpbl-derivative). So every $e_k$ is hyperbolic in the direction $\mathbf{1}$.
- Gårding's theorem (@thm:hpbl-garding). Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Then $\Lambda_{++}(p, e)$ is the component of $\{ p \ne 0 \}$ that contains $e$. For each $a \in \Lambda_{++}$, $p$ is hyperbolic in the direction $a$ with the same cones. $\Lambda_+$ and $\Lambda_{++}$ are convex cones, $\Lambda_+$ is the closure of $\Lambda_{++}$, $\lambda_m$ is concave and $\lambda_1$ is convex.
- Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Then $p^{1/m}$ is concave on $\Lambda_+$ (@thm:hpbl-root-concave), and each sum $\sigma_k$ of the $k$ largest eigenvalues is convex (@prop:hpbl-sum-largest). If $f : \mathbb{R}^m \to (-\infty, +\infty]$ is convex and symmetric, then $f \circ \lambda$ is convex (@thm:hpbl-spectral-functions).
- Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Its derivative cones $\Lambda_+(p^{(k)}, e)$ grow with $k$, and $\Lambda_+(p^{(m-1)}, e)$ is a closed half-space (@prop:hpbl-nested). Every face of $\Lambda_+(p, e)$ is exposed (@thm:hpbl-exposed).
- Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Then $-\log p$ is a self-concordant barrier on $\Lambda_{++}$ with $\varphi(t x) = \varphi(x) - m \log t$. It tends to $+\infty$ at the boundary, and its Hessian is positive definite exactly when $\Lambda_+$ contains no line (@thm:hpbl-barrier).
- A hyperbolic program minimizes $\langle c, x \rangle$ subject to $A x = b$ and $x \in \Lambda_+(p, e)$ (@def:hpbl-program). Linear, second-order cone and semidefinite programs are hyperbolic programs.
- Helton and Vinnikov (@thm:hpbl-helton-vinnikov). A polynomial $p$ on $\mathbb{R}^3$ is hyperbolic of degree $d$ in the direction $(1, 0, 0)$ with $p(1, 0, 0) = 1$ if and only if $p = \det(x I + y B + z C)$ for some $B, C \in \mathbb{S}^d$.
- For $n \ge 2$, $e_{n-1}(x) = \det(\operatorname{diag}(x_1, \dots, x_{n-1}) + x_n J)$, so its cone is spectrahedral (@prop:hpbl-elementary-determinant). Neither $x_3^4 - x_1^4 - x_2^4$ nor its negative is hyperbolic in any direction (@ex:hpbl-quartic).
- Brändén found a real zero polynomial $f$ in 8 variables with $f(0) = 1$, built from the Vámos cube, such that no power $f^N$ is $\det(I + \sum_i x_i A_i)$ with hermitian $A_i$ (@thm:hpbl-branden). The generalized Lax conjecture says that every hyperbolicity cone is spectrahedral. In the sources of this chapter it is open.

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\lambda_j(x)$ | $j$-th largest eigenvalue of $x$ for $p$ and $e$ | @sec:hpbl-definition |
| $\lambda(x)$ | the vector $(\lambda_1(x), \dots, \lambda_m(x))$ | @sec:hpbl-definition |
| $E_j$, $e_k$ | elementary symmetric polynomials | @sec:hpbl-definition |
| $\Lambda_+(p, e)$ | hyperbolicity cone, $\lambda_m \ge 0$ | @sec:hpbl-garding |
| $\Lambda_{++}(p, e)$ | its interior, $\lambda_m > 0$ | @sec:hpbl-garding |
| $\sigma_k(x)$ | sum of the $k$ largest eigenvalues | @sec:hpbl-concave |
| $u \prec v$ | $u$ is majorized by $v$ | @sec:hpbl-concave |
| $p^{(k)}$ | the derivative $D_e^k p$ | @sec:hpbl-relaxations |
| $\operatorname{mult}_p(x)$ | number of zero eigenvalues of $x$ | @sec:hpbl-relaxations |
| $\varphi$ | the barrier $-\log p$ on $\Lambda_{++}$ | @sec:hpbl-barrier |
