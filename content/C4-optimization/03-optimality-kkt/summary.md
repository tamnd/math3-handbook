---
title: Summary
---

- A problem minimizes an objective function over the feasible set cut out by $g_i(x) \le 0$ and $h_j(x) = 0$. A minimizer exists on a compact feasible set or for a coercive objective. In a convex program each local minimizer is global (@def:kkt-problem, @prop:kkt-existence, @def:kkt-convex-problem, @prop:kkt-local-global).
- Without constraints, a minimizer has $\nabla f = 0$ and a positive semidefinite Hessian, and $\nabla f = 0$ with a positive definite Hessian gives a strict local minimizer (@prop:kkt-second-order-unconstrained).
- At a local minimizer on a set, no tangent direction goes downhill. On a convex set this reads $-\nabla f(x^*) \in N_C(x^*)$, or $x^* = P_C(x^* - t \nabla f(x^*))$, and for convex $f$ it is sufficient (@def:kkt-tangent-cone, @def:kkt-normal-cone, @prop:kkt-normal-cone-examples, @thm:kkt-variational, @prop:kkt-fixed-point).
- Under LICQ, or more generally MFCQ, a local minimizer is a KKT point: stationarity of the Lagrange function, feasibility, $\lambda \ge 0$ and complementary slackness. Without a qualification only the Fritz John conditions hold, and at a cusp the multipliers may not exist (@def:kkt-active, @prop:kkt-tangent-linearized, @def:kkt-licq, @def:kkt-mfcq, @thm:kkt-licq, @def:kkt-point, @thm:kkt-fritz-john, @prop:kkt-mfcq).
- The Hessian of the Lagrange function on the critical cone decides the type of a KKT point (@def:kkt-critical-cone, @thm:kkt-second-order).
- For a convex program every KKT point is a minimizer. Under Slater's condition every minimizer is a KKT point, and the multipliers serve all minimizers (@thm:kkt-sufficient, @def:kkt-slater, @thm:kkt-convex-slater, @prop:kkt-multipliers-independent).
- The conditions solve the portfolio problem of Markowitz and give water-filling. Small quadratic problems can be solved by trying all active sets (@prop:kkt-markowitz, @prop:kkt-water-filling, @alg:kkt-active-set-qp, @alg:kkt-check, @alg:kkt-water-filling).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p^*$ | the optimal value of a problem, the infimum of the objective function over the feasible set | @sec:kkt-problems |
| $T_C(x)$ | the tangent cone of a set $C$ at a point $x$ | @sec:kkt-convex-set |
| $N_C(x)$ | the normal cone of a convex set $C$ at a point $x$ | @sec:kkt-convex-set |
| $\mathcal{A}(x)$ | the active set of a feasible point $x$, the indices $i$ with $g_i(x) = 0$ | @sec:kkt-theorem |
| $\mathcal{L}(x, \lambda, \nu)$ | the Lagrange function of a problem with constraints, $\mathcal{L}(x, \lambda, \nu) = f(x) + \sum_i \lambda_i g_i(x) + \sum_j \nu_j h_j(x)$ | @sec:kkt-theorem |
| $\mathcal{C}(x^*, \lambda^*)$ | the critical cone $\mathcal{C}(x, \lambda)$ of a KKT point $x$ with the multipliers $\lambda$ | @sec:kkt-second-order |
