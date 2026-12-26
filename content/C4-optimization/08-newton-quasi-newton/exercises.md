---
title: Exercises
---

::: exercise exr:qnwt-one-step {level=1}
Let $f(x) = x^4 - 3x$. Take one Newton step from $x_0 = 1$, and compare $x_1$ with the minimizer $x^* = (3/4)^{1/3}$. Is $f(x_1) < f(x_0)$? What goes wrong from $x_0 = 0$? Follow the first iterates from $x_0 = -1$.
:::

::: exercise exr:qnwt-quadratic-one-step {level=1}
Let $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with $A$ symmetric positive definite. Show that one Newton step from any $x_0$ lands on $x^* = A^{-1} b$. Why does this not contradict the lower bounds of Chapter 7?
:::

::: exercise exr:qnwt-decrement-quadratic {level=1}
For the $f$ of @exr:qnwt-quadratic-one-step, show that the Newton decrement is $\lambda(x) = \lVert Ax - b \rVert_{A^{-1}}$, where $\lVert v \rVert_{A^{-1}}^2 = v^{\mathsf T} A^{-1} v$, and that $\lambda(x)^2/2 = f(x) - f^*$.
:::

::: exercise exr:qnwt-sqrt-diverge {level=2}
Let $f(x) = \sqrt{1 + x^2}$. Show that Newton's method gives $x_{k+1} = -x_k^3$. For which $x_0$ does it converge, diverge, or cycle? What is the order of convergence? What does the damped Newton method of @alg:qnwt-damped-newton with $\alpha = 1/4$ and $\beta = 1/2$ do from $x_0 = 2$?
:::

::: exercise exr:qnwt-bfgs-positive-b {level=2}
Let $B_k$ be symmetric positive definite and $s_k^{\mathsf T} y_k > 0$. Show from @eq:qnwt-bfgs-b, without the inverse form, that $B_{k+1}$ is positive definite. Use the Cauchy-Schwarz inequality for the inner product $u^{\mathsf T} B_k v$. Show also that $s_k^{\mathsf T} y_k > 0$ is necessary for any positive definite $B_{k+1}$ with $B_{k+1} s_k = y_k$.
:::

::: exercise exr:qnwt-secant-one-dim {level=2}
In one variable, show that a quasi-Newton method with unit steps and the secant equation @eq:qnwt-secant is the secant method (@def:nle-secant) applied to $f'$. Under which conditions on $f$ does @thm:nle-secant-order give the order $(1 + \sqrt5)/2$?
:::

::: exercise exr:qnwt-sr1 {level=2}
The symmetric rank one update is $B_{k+1} = B_k + \dfrac{v v^{\mathsf T}}{v^{\mathsf T} s_k}$ with $v = y_k - B_k s_k$ and $v^{\mathsf T} s_k \ne 0$.

1. Show that it satisfies the secant equation @eq:qnwt-secant.
2. Show that it is the only update $B_k + c\, u u^{\mathsf T}$ that does.
3. Find a one-variable example with $b_k > 0$ and $s_k y_k > 0$ that gives $b_{k+1} = y_k/s_k$, and a two-variable example with $B_k = I$ and $s_k^{\mathsf T} y_k > 0$ where $B_{k+1}$ is not positive definite.
:::

::: exercise exr:qnwt-gn-exp {level=2}
For the model $x_1 e^{x_2 t}$ of @sec:qnwt-gauss-newton, write $J(x)$. Show that the Gauss-Newton step from $(1, 0)$ fits the regression line of the $y_i$ against the $t_i$. With the data of `TestExpFit`, find $J^{\mathsf T} J$, $J^{\mathsf T} r$ and $x_1$. From $(1, -1)$, why does the linear model predict the data so poorly?
:::

::: exercise exr:qnwt-affine-decrement {level=2}
Let $g(y) = f(Ay + b)$ with $A$ invertible, as in @prop:qnwt-affine-invariance, and let $x = Ay + b$.

1. Show that the Newton decrement is invariant: $\lambda_g(y) = \lambda_f(x)$.
2. Show that the line search of @alg:qnwt-damped-newton picks the same step $t$ for $g$ at $y$ as for $f$ at $x$, so damped Newton is affine invariant too.
3. Is the stopping test $\lVert \nabla f(x) \rVert \le \varepsilon$ invariant? For which $A$ is $\lVert \nabla g(y) \rVert = \lVert \nabla f(x) \rVert$ for every $f$?
:::

::: exercise exr:qnwt-local-quadratic-proof {level=3}
Prove @thm:qnwt-local-quadratic.
:::

::: exercise exr:qnwt-damped-proof {level=3}
Prove @thm:qnwt-damped.
:::

::: exercise exr:qnwt-wolfe-exists-proof {level=3}
Prove @thm:qnwt-wolfe-exists.
:::

::: exercise exr:qnwt-two-loop-proof {level=3}
Prove @prop:qnwt-two-loop.
:::

::: exercise exr:qnwt-four-papers {level=4 source=broyden1970}
In 1970 C. Broyden, R. Fletcher, D. Goldfarb and D. Shanno each published the update @eq:qnwt-bfgs-h [@broyden1970; @fletcher1970; @goldfarb1970; @shanno1970].

1. Goldfarb derived it by a variational argument. State the least change problem whose solution is $H_{k+1}$, and check that @eq:qnwt-bfgs-h satisfies $H_{k+1} y_k = s_k$.
2. Broyden and Fletcher studied families of rank two updates. Show that $\phi B^{\mathrm{DFP}} + (1 - \phi) B^{\mathrm{BFGS}}$ satisfies the secant equation for each $\phi$, where
$$ B^{\mathrm{DFP}} = (I - \sigma_k y_k s_k^{\mathsf T}) B_k (I - \sigma_k s_k y_k^{\mathsf T}) + \sigma_k y_k y_k^{\mathsf T} , \qquad \sigma_k = \frac{1}{y_k^{\mathsf T} s_k} , $$
is the update of Davidon, Fletcher and Powell. Which value of $\phi$ gives each of the two updates?
3. Shanno chose the update by the condition of the matrices. Why is a well conditioned $H_k$ desirable?
:::

::: exercise exr:qnwt-levenberg {level=4 source=levenberg1944}
K. Levenberg [@levenberg1944] damped the Gauss-Newton step, and D. Marquardt [@marquardt1963] gave a rule to change the damping.

1. Show that $\lVert J d(\lambda) + r \rVert$ increases with $\lambda$ for the step @eq:qnwt-lm.
2. Show that the angle between $d(\lambda)$ and $-\nabla f$ decreases from the angle of the Gauss-Newton step to $0$ as $\lambda$ grows.
3. Marquardt replaced $I$ by $D = \operatorname{diag}(J^{\mathsf T} J)$. Show that the step with $D$ does not change when the variables are scaled, $x = S z$ with $S$ diagonal and invertible.
:::

::: exercise exr:qnwt-rosenbrock-counts {level=2 compute=true}
On Rosenbrock's function @eq:kkt-rosenbrock from $(-1.2, 1)$, count the steps needed to reach $\lVert \nabla f \rVert < 10^{-8}$ by:

1. gradient descent with backtracking (@alg:gdes-backtracking) with $t_0 = 1$, $\beta = 1/2$ and $c = 10^{-4}$;
2. BFGS (@alg:qnwt-bfgs) with the Wolfe constants $c_1 = 10^{-4}$ and $c_2 = 0.9$;
3. damped Newton (@alg:qnwt-damped-newton) with $\alpha = 10^{-4}$ and $\beta = 1/2$;
4. the trust region method (@alg:qnwt-trust-region) with $\Delta_0 = 1$, $\Delta_{\max} = 10$ and $\eta = 0.1$.

Count also the values of $f$ for BFGS and damped Newton. Which method is fastest in time on your machine, and why can the answer differ from the order of the step counts?
:::

::: exercise exr:qnwt-lbfgs-memory {level=2 compute=true}
Run L-BFGS (@alg:qnwt-lbfgs) with the memory $m = 3$, $10$ and $30$ on the logistic regression of @sec:qnwt-lbfgs, from $w = 0$ to $\lVert \nabla f \rVert < 10^{-6}$. The problem has $N = 2000$ samples, $10\,000$ features with $20$ nonzero entries per sample, and $\lambda = 10^{-3}$. Record the steps, the values of $f$ and the time. Compare with gradient descent with backtracking, and explain why a larger memory saves steps but not always time.
:::

::: exercise exr:qnwt-lean-newton-linear {level=2 lean=true}
For $f(x) = ax - b$ with $a \ne 0$, one Newton step for the equation $f(x) = 0$ lands on the root $b/a$ from every $x$. Prove it in Lean with `field_simp` and `ring`.
```lean
import Mathlib
theorem qnwt_newton_linear (a b x : ℝ) (ha : a ≠ 0) :
    x - (a * x - b) / a = b / a := by
  sorry
```
:::

::: lean exr:qnwt-lean-newton-linear
:::
