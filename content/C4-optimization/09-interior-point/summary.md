---
title: Summary
---

- The quadratic penalty $f + \frac\rho2 \lVert h \rVert^2$ turns a problem with equality constraints into problems without constraints. Its minimizers converge to a solution as $\rho \to \infty$, and $\rho h$ estimates the multipliers, but the condition number of the Hessian grows like $\rho$. The $\ell_1$ penalty is exact for a finite $\rho$, at the price of a kink (@def:ipm-quadratic-penalty, @thm:ipm-penalty-convergence, @prop:ipm-penalty-multiplier, @prop:ipm-penalty-conditioning, @prop:ipm-exact-penalty).
- The augmented Lagrangian adds the multiplier term $\langle \nu, h \rangle$. The method of multipliers updates $\nu$ by $\rho h$, a step of ascent on a dual function, and it converges with a moderate $\rho$ (@def:ipm-augmented-lagrangian, @alg:ipm-multipliers, @prop:ipm-multipliers-dual-ascent).
- The logarithmic barrier $\varphi = -\sum_i \log(-g_i)$ is convex. The minimizers $x^*(t)$ of $t f + \varphi$ form the central path, and each point of it gives a dual point with the gap $m/t$. The barrier method centers, raises $t$ by the factor $\kappa$, and centers again (@def:ipm-log-barrier, @def:ipm-central-path, @thm:ipm-central-path-gap, @alg:ipm-barrier, @cor:ipm-barrier-count).
- A self-concordant function has $\lvert \phi''' \rvert \le 2 \phi''^{3/2}$ on every line. Damped Newton on such a function needs at most $(f(x_0) - p^*)/\gamma + \log_2 \log_2 (1/\varepsilon)$ steps, with no constant of the function in the bound (@def:ipm-self-concordant, @prop:ipm-self-concordant-calculus, @thm:ipm-self-concordant-newton).
- For a linear program the central path is given by $Ax = b$, $A^{\mathsf T} y + s = c$, $x_j s_j = \mu$. The short-step method keeps the iterates in $\mathcal{N}_2(0.4)$, multiplies $\mu$ by $1 - 0.4/\sqrt n$, and needs $2.5 \sqrt n \log(\mu_0/\varepsilon)$ steps (@prop:ipm-relaxed-kkt, @def:ipm-neighbourhood, @prop:ipm-newton-stays-near, @thm:ipm-short-step).
- Mehrotra's method starts from points that are not feasible, chooses $\sigma = (\mu_a/\mu)^3$ from an affine step, corrects the second-order term, and solves the random problems of this chapter in $8$ to $17$ steps (@alg:ipm-primal-dual).
- Semidefinite and second-order cone programs replace the orthant by a self-dual cone. Weak duality holds, and strong duality holds under strict feasibility. The barriers $-\log(t^2 - \lVert x \rVert^2)$ and $-\log \det X$ give the gap $\vartheta/t$ on the central path (@def:ipm-sdp, @thm:ipm-sdp-duality, @prop:ipm-socp-barrier).
- Each step solves a Newton system, in practice by the normal equations $A D A^{\mathsf T} \Delta y = r$ and a sparse Cholesky factorization with a fixed pattern.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P_\rho$ | the quadratic penalty function $f + \frac\rho2 \lVert h \rVert^2$ with the penalty parameter $\rho$ | @sec:ipm-penalty |
| $L_\rho(x, \nu)$ | the augmented Lagrangian $f + \langle \nu, h \rangle + \frac\rho2 \lVert h \rVert^2$ | @sec:ipm-augmented |
| $\varphi$ | the logarithmic barrier $-\sum_i \log(-g_i)$ | @sec:ipm-barrier |
| $x^*(t)$ | the point of the central path, the minimizer of $t f + \varphi$ | @sec:ipm-barrier |
| $\lambda^*(t)$ | the dual point $\lambda_i^*(t) = -1/(t g_i(x^*(t)))$ of the central path | @sec:ipm-barrier |
| $\kappa$ | the factor by which the penalty or the barrier parameter grows | @sec:ipm-barrier |
| $\phi$ | the restriction $\phi(s) = f(x + s v)$ of $f$ to a line | @sec:ipm-self-concordance |
| $\mu$ | the duality measure $\langle x, s \rangle / n$ | @sec:ipm-path-following |
| $\theta$ | the width of the neighbourhood $\mathcal{N}_2(\theta)$ | @sec:ipm-path-following |
| $\mathcal{N}_2(\theta)$ | the neighbourhood $\lVert XSe - \mu e \rVert \le \theta \mu$ of the central path | @sec:ipm-path-following |
| $\sigma$ | the centering parameter, with the target $\sigma \mu$ | @sec:ipm-path-following |
| $r_p, r_d, r_c$ | the residuals $b - Ax$, $c - A^{\mathsf T} y - s$ and $\sigma \mu e - XSe$ | @sec:ipm-path-following |
| $D$ | the diagonal matrix $XS^{-1}$ of the normal equations | Link section |
| $\vartheta$ | the parameter of a barrier with $\varphi(sx) = \varphi(x) - \vartheta \log s$ | @sec:ipm-conic |
