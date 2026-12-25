---
title: Exercises
---

::: exercise exr:kkt-disc-linear {level=1}
Find all KKT points of "minimize $x + y$ subject to $x^2 + y^2 \le 1$". Which one is the minimizer? Why is $(1, 1)/\sqrt2$ not a KKT point?
:::

::: exercise exr:kkt-half-disc-active {level=1}
Let $S$ be the half-disc $x^2 + y^2 \le 1$, $y \ge 0$. Find the active constraints at $(1, 0)$, $(0, 1)$ and $(0, 0)$, and check LICQ at each point.
:::

::: exercise exr:kkt-saddle-line {level=1}
Is $(0, 0)$ a minimizer of $x^2 - y^2$ subject to $y = 0$? Compare the Hessian of $f$ with the test of @thm:kkt-second-order.
:::

::: exercise exr:kkt-triangle {level=2}
Find the point of the triangle $x \ge 0$, $y \ge 0$, $x + y \le 1$ nearest to $(2, 1)$ by the KKT conditions. Which constraint is active with a zero multiplier?
:::

::: exercise exr:kkt-water-three {level=2}
For the floors $1, 2, 4$ and the total power $3$, check that $\nu = 3$ and $p = (2, 1, 0)$ satisfy the KKT conditions, with all multipliers. How large must the total power be before the third channel gets power?
:::

::: exercise exr:kkt-price {level=2}
In the opening problem, replace the cut by $y \le 1 + \varepsilon$. Find the new corner and the new minimum exactly, and check that its derivative at $\varepsilon = 0$ is $-\frac32 = -\lambda_2$.
:::

::: exercise exr:kkt-no-multiplier {level=2}
Minimize $x + y$ subject to $(x - 1)^2 + y^2 \le 1$ and $(x + 1)^2 + y^2 \le 1$. Show that this convex program has the minimizer $(0, 0)$, that Slater's condition fails, and that no multipliers exist.
:::

::: exercise exr:kkt-mfcq-not-licq {level=2}
Take the constraints $-x \le 0$, $-y \le 0$ and $-x - y \le 0$ and the point $(0, 0)$. Show that LICQ fails and MFCQ holds. For $f(x, y) = x + 2y$, find all multipliers at $(0, 0)$.
:::

::: exercise exr:kkt-entropy {level=2}
Let $a_1, \dots, a_n$ be numbers, not all equal, and let $\min a_i < m < \max a_i$. Minimize $\sum_i p_i \log p_i$ subject to $\sum_i p_i = 1$ and $\sum_i a_i p_i = m$, on the open set $p > 0$. Show that the minimizer is the Gibbs distribution $p_i = e^{-\beta a_i} / Z(\beta)$ with $Z(\beta) = \sum_k e^{-\beta a_k}$, for exactly one $\beta$.
:::

::: exercise exr:kkt-portfolio-compute {level=2 compute=true}
For the three assets of @sec:kkt-worked with $w \ge 0$ and $r = 0.13$, write the KKT system for each of the 8 guesses of the active set of the signs. Solve each system, and keep the one that is feasible and has nonnegative multipliers. Compare with `Portfolio`.
:::

::: exercise exr:kkt-frontier-compute {level=2 compute=true}
Use `Portfolio` to trace both frontiers of @fig:kkt-markowitz for 50 returns in $[0.06, 0.14]$. Find where the two frontiers part, and compare with $0.0661$ and $0.1223$.
:::

::: exercise exr:kkt-lean-fermat {level=2 lean=true}
Mathlib writes `IsLocalMin f a` for a local minimum of `f` at `a`, and `deriv f a` for the derivative, which is $0$ when `f` is not differentiable at `a`. Prove Fermat's rule in one variable with `IsLocalMin.deriv_eq_zero`.

```lean
import Mathlib

theorem deriv_zero_of_isLocalMin (f : ℝ → ℝ) (a : ℝ) (h : IsLocalMin f a) :
    deriv f a = 0 := by
  sorry
```
:::

::: lean exr:kkt-lean-fermat
:::

::: exercise exr:kkt-variational-proof {level=3}
Prove part 1 of @thm:kkt-variational. Take $d \in T_S(x^*)$ with $x_k = x^* + t_k d_k \in S$, and expand $f(x_k) - f(x^*) \ge 0$ to the first order.
:::

::: exercise exr:kkt-licq-proof {level=3}
Prove the second claim of @prop:kkt-tangent-linearized. Let $d \in \mathcal{F}(x)$. Choose $u$ with $\langle \nabla g_i(x), u \rangle = -1$ for $i \in \mathcal{A}(x)$ and $\langle \nabla h_j(x), u \rangle = 0$. Use @lem:lag-tangent-curves for the equations $h_j = 0$ with the velocity $d + \varepsilon u$ for $\varepsilon > 0$. Then let $\varepsilon \to 0$, since $T_S(x)$ is closed.
:::

::: exercise exr:kkt-second-order-proof {level=3}
Prove part 1 of @thm:kkt-second-order. For $d \in \mathcal{C}(x^*, \lambda^*)$, build by @lem:lag-tangent-curves a curve $\gamma$ with $\gamma(0) = x^*$ and $\gamma'(0) = d$ on which all $h_j$ and the active $g_i$ with $\langle \nabla g_i(x^*), d \rangle = 0$ stay zero. Show that $\gamma(t) \in S$ for small $t \ge 0$ and $f(\gamma(t)) = \mathcal{L}(\gamma(t), \lambda^*, \nu^*)$. Then expand $\mathcal{L}$ to the second order at $x^*$.
:::

::: exercise exr:kkt-slater-equality {level=3}
Extend @thm:kkt-convex-slater to the constraints $g_i(x) \le 0$ and $Ax = b$, where $p^*$ is finite, the rows of $A$ are linearly independent, and some $x$ with $Ax = b$ has all $g_i(x) < 0$. Separate the set of the triples $(u, v, t)$ with $g(x) \le u$, $Ax - b = v$ and $f(x) \le t$ for some $x$ from the points $(0, 0, t)$ with $t < p^*$.
:::

::: exercise exr:kkt-karush {level=4 source=karush1939}
W. Karush, in his thesis of 1939, assumed that each $d \in \mathcal{F}(x^*)$ is the velocity at $t = 0$ of a curve that stays in $S$ for small $t \ge 0$.

1. Show that his assumption gives $\mathcal{F}(x^*) = T_S(x^*)$, so the proof of @thm:kkt-licq goes through.
2. Show that the cusp $0 \le y \le x^3$ breaks his assumption at the origin.
:::

::: exercise exr:kkt-kuhn-tucker {level=4 source=kuhn1951}
H. Kuhn and A. Tucker treated "maximize $g(x)$ subject to $F_k(x) \ge 0$ for all $k$ and $x \ge 0$", with $\varphi(x, u) = g(x) + \sum_k u_k F_k(x)$. Derive their conditions from @eq:kkt-conditions by eliminating the multipliers of $x \ge 0$:
$$ \nabla_x \varphi \le 0 , \quad \langle x, \nabla_x \varphi \rangle = 0 , \quad x \ge 0 , \qquad \nabla_u \varphi \ge 0 , \quad \langle u, \nabla_u \varphi \rangle = 0 , \quad u \ge 0 . $$
:::
