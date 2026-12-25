---
title: Exercises
---

::: exercise exr:gdes-one-step {level=1}
Let $f(x, y) = x^2 + 4y^2$. Take one gradient step from $(1, 1)$ with $t = 0.1$, compute $f$ before and after, and check the bound of @prop:gdes-one-step. Then find the exact line search step from $(1, 1)$ and the value of $f$ it reaches.
:::

::: exercise exr:gdes-largest-step {level=1}
On @eq:gdes-valley with $\kappa = 10$, write the iterates of gradient descent with the fixed step $t$ in closed form. For which $t$ do they converge from every start? What happens for $t = 0.2$, and for a start with $y_0 = 0$?
:::

::: exercise exr:gdes-ls-constant {level=1}
Let $f(x) = \frac12 \lVert Ax - b \rVert^2$ with
$$ A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} . $$
Find $L$, $\mu$ and $\kappa$ of $f$ with the golden ratio $\varphi$, and check that $\kappa = \kappa(A)^2$.
:::

::: exercise exr:gdes-quadratic-steps {level=2}
Let $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with $A$ symmetric positive definite, and let $\mu$ and $L$ be the least and the largest eigenvalue of $A$. Show that the fixed step $t$ gives $x_k - x^* = (I - tA)^k (x_0 - x^*)$, so the method converges from every start if and only if $0 < t < 2/L$. For $t > 2/L$, show that it diverges when $x_0 - x^*$ has a component along an eigenvector of $L$.
:::

::: exercise exr:gdes-optimal-step {level=2}
For the quadratic of @exr:gdes-quadratic-steps, the worst factor of a step is $q(t) = \max(\lvert 1 - t\mu \rvert, \lvert 1 - tL \rvert)$, as in @eq:gdes-contraction-factor.

1. Show that $q$ is least at $t = 2/(\mu + L)$, with the value $(\kappa - 1)/(\kappa + 1)$.
2. Show that with this step $f(x_k) - f^* \le \bigl( (\kappa - 1)/(\kappa + 1) \bigr)^{2k} \bigl( f(x_0) - f^* \bigr)$.
3. The step $1/L$ has the worst factor $(1 - 1/\kappa)^2$ for $f$. Show that the ratio of the step counts of the two steps tends to $2$ as $\kappa \to \infty$. Compare with the counts $52$ and $28$ of @sec:gdes-strong.
:::

::: exercise exr:gdes-exact-worst {level=2}
On @eq:gdes-valley, start exact line search at $(\kappa, 1)$. Show that $x_1 = \frac{\kappa - 1}{\kappa + 1} (\kappa, -1)$, and deduce that the bound of @prop:gdes-exact-line-search holds with equality at every step. Show that from $(1, 0)$ or $(0, 1)$ the method ends in one step.
:::

::: exercise exr:gdes-box-two-steps {level=2}
Minimize $f(x, y) = \frac12 (x - 2)^2 + 2 (y + \frac12)^2$ over the box $C = [0, 1]^2$ by projected gradient with $t = 1/L$ from $(0, 1)$. Carry out two steps by hand with @alg:cvxs-project-box-ball, giving $f$ at each point. Show that the third step lands on $x^* = (1, 0)$, and check that $G_t(x^*) = 0$.
:::

::: exercise exr:gdes-mapping-zero {level=2}
Let $f$ be convex and differentiable, $C$ closed, convex and not empty, $t > 0$ and $x \in C$.

1. Show that $G_t(x) = 0$ if and only if $x$ minimizes $f$ over $C$, with @thm:cvxs-projection and @thm:kkt-variational.
2. Show that $\lVert G_t(x) \rVert \le \lVert \nabla f(x) \rVert$.
:::

::: exercise exr:gdes-pl-nonconvex {level=2}
Let $f(x) = x^2 + 3 \sin^2 x$ on $\mathbb{R}$.

1. Show that $f$ is not convex, that it is $8$-smooth, and that $0$ is its only critical point.
2. Show that @eq:cvxf-pl holds for some $\mu > 0$, and estimate the best $\mu$ numerically.
3. Deduce from the proof of @thm:gdes-strong-rate that the step $1/8$ converges linearly from every start [@polyak1963].
:::

::: exercise exr:gdes-convex-rate-proof {level=3}
Prove @thm:gdes-convex-rate for any fixed step $t \in (0, 1/L]$, in the form
$$ f(x_k) - f^* \le \frac{\lVert x_0 - x^* \rVert^2}{2tk} . $$
First bound $f(x_{j+1}) - f^*$ by $\frac{1}{2t} \bigl( \lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2 \bigr)$.
:::

::: exercise exr:gdes-strong-rate-proof {level=3}
Let $f$ be $\mu$-strongly convex and $L$-smooth. You may use the inequality
$$ \langle \nabla f(x) - \nabla f(y), x - y \rangle \ge \frac{\mu L}{\mu + L} \lVert x - y \rVert^2 + \frac{1}{\mu + L} \lVert \nabla f(x) - \nabla f(y) \rVert^2 . $$
Prove that the step $2/(\mu + L)$ gives $\lVert x_k - x^* \rVert \le \bigl( (\kappa - 1)/(\kappa + 1) \bigr)^k \lVert x_0 - x^* \rVert$, without second derivatives.
:::

::: exercise exr:gdes-backtracking-proof {level=3}
Let $f$ be convex and $L$-smooth, run @alg:gdes-backtracking with $c = \frac12$, and let $t_{\min} = \min(t_0, \beta/L)$. Prove that
$$ f(x_k) - f^* \le \frac{\lVert x_0 - x^* \rVert^2}{2 t_{\min} k} . $$
Explain why the telescoping sum still works with varying steps.
:::

::: exercise exr:gdes-projected-rate-proof {level=3}
Let $f$ be $\mu$-strongly convex and $L$-smooth, and $C$ closed, convex and not empty. Let $x \in C$, $t = 1/L$, $x^+ = P_C(x - t \nabla f(x))$ and $G = (x - x^+)/t$.

1. Show that for all $z \in C$
$$ f(x^+) \le f(z) + \langle G, x - z \rangle - \frac{t}{2} \lVert G \rVert^2 - \frac{\mu}{2} \lVert x - z \rVert^2 . $$
2. Deduce the rate $\lVert x_{k+1} - x^* \rVert^2 \le (1 - \mu/L) \lVert x_k - x^* \rVert^2$ of @thm:gdes-projected-rate.
:::

::: exercise exr:gdes-cauchy {level=4 source=cauchy1847}
A. Cauchy proposed gradient descent in 1847 to solve equations $F_1(x) = \dots = F_m(x) = 0$. He moved along $-\nabla u$ with $u = F_1^2 + \dots + F_m^2$. For the step $\theta$ he set the linear part $u(x) - \theta \lVert \nabla u(x) \rVert^2$ to zero, or minimized $u$ along the line.

1. Find this $\theta$. Can it fail at a point with $u > 0$? Give an example.
2. For $x^2 - 2 = 0$, show that the step is half the Newton step, and that it converges to $\sqrt2$ from every $x_0 > 0$, linearly with the factor $\frac12$.
3. For $Mx = c$ with $M$ invertible, find $L$, $\mu$ and $\kappa$ of $u$. What does @thm:gdes-strong-rate say about exact line search on it?
:::

::: exercise exr:gdes-armijo-rule {level=4 source=armijo1966}
L. Armijo chose steps by halving in 1966. Let $f$ be bounded below and $L$-smooth. At $x_k$ the rule tries $t_0, t_0/2, t_0/4, \dots$ and accepts the first $t$ with $f(x_k - t g_k) \le f(x_k) - \frac12 t \lVert g_k \rVert^2$, where $g_k = \nabla f(x_k)$.

1. Show that the rule accepts some $t_k \ge \min(t_0, 1/(2L))$.
2. Show that $\sum_k \lVert g_k \rVert^2 < \infty$, so every limit point of $(x_k)$ is a critical point.
3. If $f$ is convex with a unique minimizer $x^*$ and a bounded set $\{ f \le f(x_0) \}$, show that $x_k \to x^*$.
:::

::: exercise exr:gdes-step-counts {level=2 compute=true}
On @eq:gdes-valley from $(1, 1)$, count the steps needed to bring $f$ below $10^{-6}$ for $\kappa = 10$, $100$ and $1000$, with the steps $1/L$ and $2/(\mu + L)$. Compare the counts with the bound $\kappa \log \bigl( (f(x_0) - f^*)/\varepsilon \bigr)$ of @cor:gdes-iteration-count, and explain the gap.
:::

::: exercise exr:gdes-hilbert {level=2 compute=true}
Let $H$ be the Hilbert matrix of order $10$, $\bar x = (1, \dots, 1)$, and $b = H \bar x + e$ with $e_i = 0.01 \, (-1)^{i + 1} \lVert H \bar x \rVert / \sqrt{10}$ for $i = 1, \dots, 10$. Run gradient descent on $\frac12 \lVert Hx - b \rVert^2$ with $t = 1/L$ from $0$, and plot $\lVert x_k - \bar x \rVert$ against $\log_{10} k$ for $k \le 10^6$, with @eq:gdes-filter. Find the least error, and compare it with the error of $H^{-1} b$.
:::

::: exercise exr:gdes-lean-step {level=2 lean=true}
A step $g/L$ against the slope $g$ lowers the quadratic upper bound of @prop:gdes-one-step by $g^2/(2L)$. Prove it in Lean with `field_simp` and `ring`.

```lean
import Mathlib

theorem descent_step (f g L : ℝ) (hL : 0 < L) :
    f - g * (g / L) + L / 2 * (g / L) ^ 2 = f - g ^ 2 / (2 * L) := by
  sorry
```
:::

::: lean exr:gdes-lean-step
:::
