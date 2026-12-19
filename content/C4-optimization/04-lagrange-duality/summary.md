---
title: Summary
---

- The dual function $q(\lambda, \nu)$ is the infimum of the Lagrange function over $x$. It is concave for every problem, and it is a formula for linear and quadratic programs and through the conjugate of $f$ (@def:ldual-dual-function, @prop:ldual-concave, @prop:ldual-lp-dual, @prop:ldual-conjugate-form, @alg:ldual-dual-value).
- Weak duality: $q(\lambda, \nu) \le p^*$ for $\lambda \ge 0$, so $d^* \le p^*$. A feasible $x$ and a dual point with a small gap prove that $x$ is nearly optimal. For partitioning, an eigenvalue gives a bound (@def:ldual-dual-problem, @thm:ldual-weak, @def:ldual-gap, @cor:ldual-certificate, @prop:ldual-partition-bound).
- The primal problem is $\inf_x \sup_{\lambda \ge 0, \nu} \mathcal{L}$, and the dual problem exchanges the two operations. A saddle point of $\mathcal{L}$ is the same as a pair of optimal points with no gap. For matrix games the two sides agree (@prop:ldual-sup-lagrange, @prop:ldual-minimax-inequality, @def:ldual-saddle-point, @thm:ldual-saddle, @thm:ldual-von-neumann).
- For a convex problem with a Slater point and a finite $p^*$, $d^* = p^*$ and the dual problem has an optimal point. With no gap, KKT points and optimal pairs are the same. Without convexity or without Slater's condition the gap can be positive (@thm:ldual-strong-duality, @prop:ldual-kkt-gap, @prop:ldual-positive-gap).
- The optimal value function $p^*(u, v)$ is convex for a convex problem, and $-(\lambda^*, \nu^*)$ is a subgradient of it: the multipliers are the prices of the constraints (@def:ldual-value-function, @prop:ldual-value-convex, @thm:ldual-sensitivity).
- Fenchel duality pairs $\inf_x f(x) + g(Ax)$ with $\sup_y -f^*(A^{\mathsf T} y) - g^*(-y)$, and gives the duals of norm approximation, the lasso and ridge regression (@thm:ldual-fenchel).
- The support vector machine is solved through its dual, which depends on the support vectors only and on inner products only. The distribution of maximum entropy with given means is a Gibbs distribution, found by Newton's method on a dual with one variable for each mean (@def:ldual-svm, @prop:ldual-svm-dual, @prop:ldual-support-vectors, @alg:ldual-svm-coordinate, @prop:ldual-max-entropy, @alg:ldual-max-entropy).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q(\lambda, \nu)$ | the dual function, the infimum over $x$ of the Lagrange function $\mathcal{L}(x, \lambda, \nu)$ | @sec:ldual-function |
| $d^*$ | the optimal value of the dual problem, the supremum of $q$ over $\lambda \ge 0$ | @sec:ldual-weak |
| $p^*(u, v)$ | the optimal value function, the value of the problem with the constraints $g_i(x) \le u_i$ and $h_j(x) = v_j$ | @sec:ldual-sensitivity |
| $H(p)$ | the entropy of a distribution $p$, $H(p) = -\sum_k p_k \log p_k$ | @sec:ldual-applications |
| $Z(\theta)$ | the normalizing sum $\sum_k e^{\langle \theta, f_k \rangle}$ of the Gibbs distributions $p_\theta$ | @sec:ldual-applications |
