---
title: Exercises
---

::: exercise exr:prox-abs-values {level=1}
Compute $\operatorname{prox}_{\lambda f}$ for $f(x) = \lvert x \rvert$ and $\lambda = 1$ at $v = 3$, $0.5$ and $-2$. Test each answer by @eq:prox-characterization.
:::

::: exercise exr:prox-max-subgradient {level=1}
Let $f(x) = \max(x, 2x - 1)$ on $\mathbb{R}$. Find $\partial f(1)$ from @def:cvxf-subgradient, and also $\partial f(0)$ and $\partial f(2)$. Does $f$ have a minimizer?
:::

::: exercise exr:prox-ista-identity {level=1}
Let $A = I$, $b = (3, 0.5, -2)$ and $\lambda = 1$ in @eq:prox-lasso. Show that one step of @eq:prox-ista from any $x_0$ gives $S_\lambda(b)$, and that this point solves the lasso. What is the solution of the lasso $\frac12 (x - 3)^2 + \lvert x \rvert$ in one variable?
:::

::: exercise exr:prox-ball-box {level=2}
Use @prop:prox-indicator-projection to compute $\operatorname{prox}_{\lambda \iota_C}$ for the box $C = \{ x : l \le x \le u \}$ and for the ball $C = \{ x : \lVert x \rVert \le r \}$. Check the formula for the ball by @eq:prox-characterization. Why does the answer not depend on $\lambda$?
:::

::: exercise exr:prox-quadratic-forms {level=2}
Compute the proximal operator of $\lambda f$ for:

1. $f(x) = \frac{\mu}{2} \lVert x \rVert^2$ with $\mu > 0$;
2. $f(x) = \frac12 \lVert Ax - b \rVert^2$, from @eq:prox-quadratic. Why does one Cholesky factorization serve all $v$?
3. $f(x) = \lvert x \rvert + \frac{\mu}{2} x^2$ on $\mathbb{R}$, the penalty of the elastic net. Show that $\operatorname{prox}_{\lambda f}(v) = S_\lambda(v)/(1 + \lambda \mu)$.
:::

::: exercise exr:prox-envelope-interval {level=2}
Derive @eq:prox-huber directly: minimize $\lvert x \rvert + (x - v)^2/(2\lambda)$ over $x > 0$, over $x < 0$ and at $x = 0$, and compare. Then let $C = [-1, 1]$. Show that $M_{\lambda \iota_C}(v) = \frac{1}{2\lambda} \operatorname{dist}(v, C)^2$ and compute its derivative. For $\lambda = 1$, show that $M_{\lvert \cdot \rvert}(v) + M_{\iota_C}(v) = \frac12 v^2$ by @eq:prox-huber. Which conjugate pair does this identity use?
:::

::: exercise exr:prox-lasso-orthonormal {level=2}
Let the columns $a_j$ of $A$ be orthonormal. Show that the lasso @eq:prox-lasso has the solution $S_\lambda(A^{\mathsf T} b)$. Deduce @prop:prox-lasso-zero for this $A$, and show that the entries enter the solution in the order of the numbers $\lvert a_j^{\mathsf T} b \rvert$ as $\lambda$ decreases. For a general $A$, prove @prop:prox-lasso-zero from the condition of optimality $A^{\mathsf T}(b - Ax) \in \lambda \partial \lVert x \rVert_1$. In @fig:prox-lasso-path the columns are not orthonormal. Which entry enters first there, and why?
:::

::: exercise exr:prox-interval-firm {level=2}
Show that the projection $x \mapsto \max(a, \min(b, x))$ onto an interval $[a, b]$ is nondecreasing and has slopes at most $1$. Deduce that it is firmly nonexpansive. Is the map $I - P$ firmly nonexpansive too?
:::

::: exercise exr:prox-l1-decomposition {level=2}
Show that the conjugate of $f(x) = \lVert x \rVert_1$ is the indicator of the box $\{ y : \lVert y \rVert_\infty \le 1 \}$. Check @eq:prox-moreau-decomposition for this $f$ entry by entry, and deduce that $v - S_\lambda(v)$ is the projection of $v$ onto the box $\{ y : \lVert y \rVert_\infty \le \lambda \}$.
:::

::: exercise exr:prox-subgradient-rate-proof {level=3}
Prove @thm:prox-subgradient-rate.
:::

::: exercise exr:prox-firmly-nonexpansive-proof {level=3}
Prove @thm:prox-firmly-nonexpansive.
:::

::: exercise exr:prox-moreau-smooth-proof {level=3}
Prove @thm:prox-moreau-smooth.
:::

::: exercise exr:prox-gradient-rate-proof {level=3}
Prove @thm:prox-gradient-rate.
:::

::: exercise exr:prox-moreau-paper {level=4 source=moreau1965}
J.-J. Moreau introduced the proximal operator and the envelope in a Hilbert space [@moreau1965].

1. Let $K$ be a closed convex cone and $K^\circ = \{ y : \langle y, x \rangle \le 0 \text{ for all } x \in K \}$ its polar cone. Show that the conjugate of $\iota_K$ is $\iota_{K^\circ}$. Deduce from @eq:prox-moreau-decomposition that $v = P_K(v) + P_{K^\circ}(v)$, and show that the two parts are orthogonal.
2. Show that $M_f(v) + M_{f^*}(v) = \frac12 \lVert v \rVert^2$ for every $v$.
3. Apply part 1 to the cone of vectors with nonnegative entries.
:::

::: exercise exr:prox-point-paper {level=4 source=rockafellar1976}
R. T. Rockafellar studied the proximal point method $x_{k+1} = \operatorname{prox}_{\lambda_k f}(x_k)$ with steps $\lambda_k > 0$ and with errors [@rockafellar1976].

1. Use @eq:prox-basic with the smooth part $0$ to show that $f(x_k) - f^* \le \lVert x_0 - x^* \rVert^2 / (2 \sum_{j<k} \lambda_j)$.
2. Let each step be computed with an error: $\lVert x_{k+1} - \operatorname{prox}_{\lambda_k f}(x_k) \rVert \le \varepsilon_k$ with $\sum_k \varepsilon_k < \infty$. Show that the iterates stay bounded.
3. Rockafellar applied the method to the dual of a constrained problem. Which method of Chapter 9 does it give there?
:::

::: exercise exr:prox-lasso-counts {level=2 compute=true}
Build the lasso of @sec:prox-fista: $A$ of size $50 \times 200$, $10$ entries of $x^\circ$ equal to $\pm 1$, and $\lambda = 0.1 \lambda_{\max}$. Count the steps that ISTA with $1/L$, ISTA with backtracking from $L_0 = 1$ and $\eta = 2$, FISTA, and FISTA with restart need to reach $F(x_k) - F^* \le 10^{-6}$ from $x_0 = 0$. Repeat with $\lambda = 0.05 \lambda_{\max}$ and $0.2 \lambda_{\max}$ for ISTA, FISTA and FISTA with restart. How do the counts change, and why?
:::

::: exercise exr:prox-consensus-rho {level=2 compute=true}
Run ADMM on the consensus problem of @fig:prox-admm, $10$ blocks of $5$ equations in $3$ unknowns, for $\rho = 0.1$, $1$ and $10$. Count the steps until both residuals are at most $10^{-6}$, and compare the limit $z$ with the least squares solution of the stacked system. Which residual is the larger one for $\rho = 0.1$, and which for $\rho = 10$?
:::

::: exercise exr:prox-lean-projicc {level=2 lean=true}
The projection onto $[a, b]$ is nonexpansive. Prove it in Lean with `Set.coe_projIcc`, `abs_le` and cases on `le_total`.
```lean
import Mathlib
theorem prox_projIcc_nonexpansive (a b : ℝ) (h : a ≤ b) (x y : ℝ) :
    |(Set.projIcc a b h x : ℝ) - Set.projIcc a b h y| ≤ |x - y| := by
  sorry
```
:::

::: lean exr:prox-lean-projicc
:::
