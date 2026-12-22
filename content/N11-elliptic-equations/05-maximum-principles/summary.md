---
title: Summary
---

- At a positive interior maximum $-\Delta u + b \cdot \nabla u + cu \ge 0$ if $c \ge 0$ (@eq:emx-at-maximum). All maximum principles start here. For $c < 0$ they can fail (@ex:emx-sine).
- Weak maximum principle: let $U$ be bounded, $b$ bounded and $Lu \le 0$. Then $\max u = \max_{\partial U} u$ for $c = 0$, and $\max u \le \max_{\partial U} u_+$ for $c \ge 0$ (@thm:emx-weak). It gives comparison, uniqueness (@cor:emx-comparison) and the bound $|u| \le \max_{\partial U} |u| + C \sup |f|$ (@prop:emx-bound).
- Hopf's lemma: at a boundary maximum with an interior ball the outward derivative is positive (@lem:emx-hopf). If the maximum is $0$, the sign of $c$ does not matter.
- Strong maximum principle: in a connected $U$ a maximum $M$ at an interior point forces $u = M$, for $c = 0$, for $c \ge 0$ and $M \ge 0$, or for $M = 0$ (@thm:emx-strong). So a supersolution $u \ge 0$ is positive or $0$ everywhere (@cor:emx-positive).
- For $c$ of any sign a positive supersolution on $\bar U$ gives the principle (@prop:emx-supersolution). It exists in thin domains (@prop:emx-narrow). For $-\Delta + c$ a small volume is enough (@prop:emx-small-volume).
- For divergence form with bounded coefficients and $c \ge 0$ the principle holds in $H^1(U)$ (@thm:emx-weak-solutions). So $Lu = \ell$ has exactly one weak solution in $H_0^1(U)$ for each $\ell \in H^{-1}(U)$, for each bounded drift (@cor:emx-solvability).
- The maximum principle for $\zeta^2 |\nabla u|^2 + \lambda u^2$ bounds the gradient inside a ball (@prop:emx-bernstein).
- A positive solution of $-\Delta u = f(u)$ in a ball with $u = 0$ on the sphere, of class $C^2$ on the closed ball and with $f$ Lipschitz, is radial and decreases (@thm:emx-moving-planes). In an annulus this is false (@fig:emx-annulus).
- Between a subsolution and a supersolution in the right order there is a solution, and an iteration finds the smallest and the largest one (@thm:emx-iteration). For $\mu > 0$ the logistic equation has a positive solution if and only if $\mu > \lambda_1$ (@prop:emx-logistic).
- A matrix with the right signs has a maximum principle (@prop:emx-discrete). Centered differences have them exactly for $|b| h \le 2$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L_0$ | the operator L without its last term cu, as L_0 | @sec:emx-weak |
| $C_n$ | the constant of Poincaré's inequality with the volume, as C_n | @sec:emx-negative |
| $\Sigma_\lambda$ | the cap of a ball or a domain where x_1 is larger than lambda, as Sigma_lambda | @sec:emx-moving-planes |
| $x^\lambda$ | the mirror image of x in the plane x_1 = lambda, as x^lambda | @sec:emx-moving-planes |
| $w_\lambda$ | the function u(x^lambda) - u(x) on the cap, as w_lambda | @sec:emx-moving-planes |
| $\underline u$ | a subsolution, below the solution that we look for | @sec:emx-iteration |
| $\bar u$ | a supersolution, above the solution that we look for | @sec:emx-iteration |
| $L_h$ | the matrix of a difference scheme with the step h, as L_h | @sec:emx-computing |
