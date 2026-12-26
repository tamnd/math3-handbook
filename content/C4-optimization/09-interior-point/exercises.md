---
title: Exercises
---

::: exercise exr:ipm-penalty-numbers {level=1}
Minimize $x^2$ subject to $x = 1$ by the quadratic penalty @eq:ipm-penalty. Find the minimizer $x_\rho$ of $P_\rho$ and its values for $\rho = 1$ and $\rho = 100$. Show that $\rho \, h(x_\rho) \to \nu^*$. How large must $\rho$ be for $\lvert x_\rho - 1 \rvert < 10^{-6}$?
:::

::: exercise exr:ipm-central-path-interval {level=1}
For "minimize $x$ on $[0, 1]$", check the formula for $x^*(t)$ in @sec:ipm-barrier. At $t = 2$, compute $x^*(2)$ and the multipliers $\lambda^*(2)$ of @thm:ipm-central-path-gap, and check that $q(\lambda^*(2)) = x^*(2) - 1$.
:::

::: exercise exr:ipm-triangle-barrier {level=1}
Let $T$ be the triangle $x \ge 0$, $y \ge 0$, $x + y \le 1$. Find the analytic centre of $T$ and the Hessian of its barrier there. Find the axes of the ellipse of @sec:ipm-self-concordance at the centre.
:::

::: exercise exr:ipm-penalty-multiplier-limit {level=2}
Minimize $x_1 + x_2$ subject to $x_1^2 + x_2^2 = 2$. Find the solution and $\nu^*$. Show that every stationary point of $P_\rho$ has the form $(u, u)$ with $4 \rho u (u^2 - 1) = -1$. For the root $u$ near $-1$, show that $\rho \, h = -1/(2u)$, and that it tends to $\nu^*$ as $\rho \to \infty$.
:::

::: exercise exr:ipm-multipliers-error {level=2}
Let $f(x) = \frac12 x^{\mathsf T} Q x$ with $Q$ positive definite, and $h(x) = \langle a, x \rangle - 1$ with $a \ne 0$. Put $\beta = a^{\mathsf T} Q^{-1} a$. Show that $\nu^* = -1/\beta$, and that the method of multipliers gives $\nu_{k+1} - \nu^* = (\nu_k - \nu^*)/(1 + \rho \beta)$. Compare with the example of @sec:ipm-augmented.
:::

::: exercise exr:ipm-log-self-concordant {level=2}
Show that $-\log x$ satisfies @eq:ipm-self-concordant with equality. Show that $e^x$ is not self-concordant on $\mathbb{R}$, and that $x \log x - \log x$ is self-concordant on $(0, \infty)$.
:::

::: exercise exr:ipm-logdet-self-concordant {level=2}
Let $X$ be positive definite and $V$ symmetric, and let $\mu_1, \dots, \mu_n$ be the eigenvalues of $X^{-1/2} V X^{-1/2}$. Show that $-\log \det (X + sV) = -\log \det X - \sum_i \log (1 + s \mu_i)$. Conclude that $-\log \det$ is convex and self-concordant on the positive definite matrices.
:::

::: exercise exr:ipm-lp-path-gap {level=2}
For "minimize $\langle c, x \rangle$ subject to $Ax \le b$" with the slacks $s_i = b_i - a_i^{\mathsf T} x$, show that at $x^*(t)$ the vector $\lambda_i = 1/(t s_i)$ satisfies $c + A^{\mathsf T} \lambda = 0$ and $\lambda > 0$. Show that it is feasible for the dual "maximize $-\langle b, \lambda \rangle$ subject to $A^{\mathsf T} \lambda + c = 0$, $\lambda \ge 0$", and that the gap is $\sum_i \lambda_i s_i = m/t$.
:::

::: exercise exr:ipm-lambda-max-dual {level=2}
Let $A \in \mathbb{S}^n$. Write "minimize $t$ subject to $tI - A \succeq 0$" in the form @eq:ipm-sdp-dual, and show that its dual @eq:ipm-sdp is "maximize $\operatorname{tr}(AX)$ subject to $\operatorname{tr} X = 1$, $X \succeq 0$". Show that both values are the largest eigenvalue of $A$, with $X = v v^{\mathsf T}$ for a unit eigenvector $v$.
:::

::: exercise exr:ipm-penalty-convergence-proof {level=3}
Prove @thm:ipm-penalty-convergence. Write $a_k = f(x_k)$ and $b_k = \frac12 \lVert h(x_k) \rVert^2$, compare $x_k$ and $x_{k+1}$ in both $P_{\rho_k}$ and $P_{\rho_{k+1}}$, and add the two inequalities.
:::

::: exercise exr:ipm-central-path-gap-proof {level=3}
Prove @thm:ipm-central-path-gap for the problem @eq:ipm-problem with the added constraint $Ax = b$, where $x^*(t)$ minimizes $t f + \varphi$ on $\{ Ax = b \}$. Show that there is a $\nu$ such that $(\lambda^*(t), \nu)$ has the dual value $f(x^*(t)) - m/t$.
:::

::: exercise exr:ipm-newton-stays-near-proof {level=3}
Prove @prop:ipm-newton-stays-near. Prove first that $\lVert UVe \rVert \le 2^{-3/2} \lVert u + v \rVert^2$ for vectors with $\langle u, v \rangle \ge 0$: split the indices by the sign of $u_j v_j$, and use $u_j v_j \le \frac14 (u_j + v_j)^2$.
:::

::: exercise exr:ipm-short-step-proof {level=3}
Prove @thm:ipm-short-step. To show that $x_+ > 0$ and $s_+ > 0$, write the products $x_j(\alpha) s_j(\alpha)$ for the step $\alpha \Delta$ with $\alpha \in [0, 1]$ as a quadratic in $\alpha$, and show that they stay positive.
:::

::: exercise exr:ipm-frisch {level=4 source=frisch1955}
In 1955 R. Frisch proposed to solve linear programs by the logarithmic potential, the objective plus a multiple of $\sum_i \log (b_i - a_i^{\mathsf T} x)$ [@frisch1955].

1. For "maximize $\langle c, x \rangle$ subject to $Ax \le b$", show that the maximizer of $\langle c, x \rangle + \mu \sum_i \log (b_i - a_i^{\mathsf T} x)$ is the point $x^*(1/\mu)$ of the central path of "minimize $-\langle c, x \rangle$".
2. Frisch moved along the gradient of the potential. For "minimize $x$ on $[0, 1]$", show that the second derivative of $t x + \varphi(x)$ at $x^*(t)$ is about $t^2$ for large $t$. Which step length does a gradient step need there, and why does Newton's method need no such choice?
3. Why did the method not replace the simplex method in 1955, and which part of this chapter removed the obstacle?
:::

::: exercise exr:ipm-fiacco-mccormick {level=4 source=fiacco1968}
A. Fiacco and G. McCormick studied sequences of problems without constraints in their book of 1968 [@fiacco1968], with the inverse barrier $B(x) = -\sum_i 1/g_i(x)$ as well as the logarithm.

1. Show that $B$ is convex on $\{ g_i < 0 \}$ when each $g_i$ is convex.
2. For "minimize $x$ on $[0, 1]$", let $x_r$ minimize $x + r B(x)$. Show that $x_r \approx \sqrt r$ as $r \to 0$, while the minimizer of $x + r \varphi(x)$ is about $r$.
3. Show that $r / g_i(x_r)^2$ estimates the multipliers, and explain why the logarithm gives the better bound on the gap.
:::

::: exercise exr:ipm-diet-compute {level=2 compute=true}
Run @alg:ipm-primal-dual on the diet problem of Chapter 5 in standard form from $x = s = e$, $y = 0$. Print at each step $\mu$, $\lVert r_p \rVert$, $\lVert r_d \rVert$, $\sigma$, $\alpha_p$ and $\alpha_d$. Repeat from $x = s = 10 e$, and with the factor $0.9$ in place of $0.99$ in step 7. How do the counts change? Then run the short-step method from the central point with $\mu = 1$, and compare.
:::

::: exercise exr:ipm-barrier-counts-compute {level=2 compute=true}
Take a random linear program "minimize $\langle c, x \rangle$ subject to $Ax \le b$" with $m = 100$ inequalities in $n = 50$ variables and a known strictly feasible point. Run the barrier method @alg:ipm-barrier from $t_0 = 1$ to the gap $10^{-6}$ with $\kappa = 2$, $10$, $50$ and $100$. Count the centerings and the Newton steps, and plot the gap $m/t$ against the total number of Newton steps. Which $\kappa$ is best, and how does this compare with the bound of @thm:ipm-self-concordant-newton?
:::

::: exercise exr:ipm-lean-neg-log {level=2 lean=true}
The barrier of $(0, \infty)$ is strictly convex. Prove it in Lean from the strict concavity of the logarithm, `strictConcaveOn_log_Ioi`.
```lean
import Mathlib
theorem ipm_neg_log_strictConvex :
    StrictConvexOn ℝ (Set.Ioi 0) (fun x : ℝ => -Real.log x) := by
  sorry
```
:::

::: lean exr:ipm-lean-neg-log
:::
