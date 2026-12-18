---
title: Summary
---

- A convex function may take the value $+\infty$, and a constraint $x \in C$ becomes the indicator function $\iota_C$. A function is convex exactly when its epigraph is convex, and its sublevel sets are then convex (@def:cvxf-extended, @def:cvxf-indicator, @def:cvxf-epigraph, @def:cvxf-sublevel-set, @prop:cvxf-epigraph-convex). Norms, $\lVert Ax - b \rVert^2$, maxima of affine functions, log-sum-exp and $-\log \det X$ are convex (@def:cvxf-log-sum-exp, @prop:cvxf-log-sum-exp).
- Nonnegative sums, affine substitution, suprema, partial minimization, the perspective and suitable compositions keep convexity (@prop:cvxf-operations, @prop:cvxf-supremum, @prop:cvxf-partial-min, @prop:cvxf-perspective, @prop:cvxf-composition).
- A differentiable $f$ is convex exactly when its tangent planes lie below its graph, or when its gradient is monotone, and a $C^2$ function exactly when its Hessian is positive semidefinite. Each local minimum of a convex function is global (@thm:cvxf-first-order, @prop:cvxf-monotone-gradient, @prop:cvxf-hessian-test, @prop:cvxf-minimizers).
- A $\mu$-strongly convex, $L$-smooth function lies between two quadratics at each point, and for a $C^2$ function this means $\mu I \preceq \nabla^2 f \preceq L I$. The ratio $\kappa = L / \mu$ sets the shape of the level sets (@def:cvxf-strongly-convex, @def:cvxf-l-smooth, @thm:cvxf-descent-lemma, @prop:cvxf-strong-quadratic-bound, @prop:cvxf-hessian-bounds, @prop:cvxf-cocoercive).
- A convex function is continuous on the interior of its domain. It has subgradients at each interior point of its domain, and $x$ is a minimizer exactly when $0 \in \partial f(x)$ (@thm:cvxf-continuity, @def:cvxf-subgradient, @thm:cvxf-subgradient-exists, @prop:cvxf-subgradient-gradient, @prop:cvxf-optimality-subgradient, @prop:cvxf-subdifferential-rules).
- The conjugate $f^*$ is convex and closed, the Fenchel-Young inequality $f(x) + f^*(y) \ge \langle y, x \rangle$ holds, and $f^{**} = f$ for a closed proper convex $f$ (@def:cvxf-conjugate, @prop:cvxf-fenchel-young-equality, @thm:cvxf-biconjugate).
- A quasiconvex function has convex sublevel sets, and a log-concave function has a concave logarithm (@def:cvxf-quasiconvex, @prop:cvxf-quasiconvex-max, @def:cvxf-log-concave).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{dom} f$ | the domain of a convex function $f$, the points where $f < +\infty$ | @sec:cvxf-definition |
| $\iota_C$ | the indicator function of a set $C$, $0$ on $C$ and $+\infty$ off it | @sec:cvxf-definition |
| $\operatorname{epi} f$ | the epigraph of a function $f$, the set of the points $(x, s)$ with $f(x) \le s$ | @sec:cvxf-definition |
| $\operatorname{lse}$ | the log-sum-exp function, $\operatorname{lse}(x) = \log (e^{x_1} + \dots + e^{x_n})$ | @sec:cvxf-definition |
| $A \preceq B$ | $B - A$ is positive semidefinite | @sec:cvxf-strong-smooth |
| $\partial f(x)$ | the subdifferential of a convex function $f$ at a point $x$, the set of its subgradients | @sec:cvxf-subgradients |
| $N_C(x)$ | the normal cone of a convex set $C$ at a point $x$ | @sec:cvxf-subgradients |
| $f^*$ | the convex conjugate of a function $f$, $f^*(y) = \sup_x (\langle y, x \rangle - f(x))$ | @sec:cvxf-conjugate |
| $f^{**}$ | the biconjugate of a function $f$, the conjugate of $f^*$ | @sec:cvxf-conjugate |
