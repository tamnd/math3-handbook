---
title: Exercises
---

::: exercise exr:ldual-one-constraint {level=1}
Compute the dual function of "minimize $x$ subject to $x^2 \le 1$". Solve the dual problem, and check that $d^* = p^*$.
:::

::: exercise exr:ldual-weak-disc {level=1}
Compute the dual function of "minimize $x + y$ subject to $x^2 + y^2 \le 2$", and find the dual optimal $\lambda^*$. Use the point $(-1, -1)$ to show that there is no gap.
:::

::: exercise exr:ldual-lp-inequality {level=1}
Show that the dual of "minimize $\langle c, x \rangle$ subject to $Ax \le b$" is "maximize $-\langle b, \lambda \rangle$ subject to $A^{\mathsf T} \lambda + c = 0$ and $\lambda \ge 0$". Write this dual as a minimization, and show that its dual is the problem you started with.
:::

::: exercise exr:ldual-least-norm {level=2}
Let the rows of $A$ be linearly independent. Maximize the dual function @eq:ldual-least-norm of "minimize $\lVert x \rVert^2$ subject to $Ax = b$". Show that $\nu^* = -2 (A A^{\mathsf T})^{-1} b$, recover $x^* = A^{\mathsf T} (A A^{\mathsf T})^{-1} b$, and check that $d^* = \lVert x^* \rVert^2$.
:::

::: exercise exr:ldual-partition-ones {level=2}
Let $W = J - I$, where $J$ is the matrix of ones. Show that $\langle x, Wx \rangle = (\sum_i x_i)^2 - n$ for $x \in \{ -1, 1 \}^n$. Find $p^*$, the eigenvalue bound of @prop:ldual-partition-bound and $d^*$ for $n = 3$ and for $n = 4$. For which $n$ is there a gap?
:::

::: exercise exr:ldual-game {level=2}
The payoff matrix of a game has the rows $(3, -1)$ and $(-2, 1)$. Show that it has no saddle point with pure strategies. Find the optimal mixed strategies of both players and the value of the game.
:::

::: exercise exr:ldual-five-points {level=2}
The points $(0, 0)$, $(1, 0)$, $(0, 1)$ have the label $-1$, and $(2, 2)$, $(3, 3)$ have the label $+1$. Guess the support vectors, solve the dual @eq:ldual-svm-dual with the other multipliers set to $0$, and find $w^*$, $\beta^*$ and the width of the strip. Check that all five constraints hold.
:::

::: exercise exr:ldual-die {level=2}
1. Write the Lagrange function of @eq:ldual-max-entropy as a minimization of $-H$, with the multiplier $-\theta$ for the means and $\nu$ for $\sum_k p_k = 1$. Show that its infimum over $p > 0$ is $\langle \theta, m \rangle - e^{-1-\nu} Z(\theta) - \nu$, and that the maximum over $\nu$ is $\langle \theta, m \rangle - \log Z(\theta)$.
2. Show that the die with the mean $3.5$ and the largest entropy is the uniform die.
3. Show that for the mean $4.5$ the answer is $p_k = r^k / \sum_l r^l$, where $r > 1$ solves $\sum_{k=1}^6 (k - 4.5) r^k = 0$. Find $r$ by bisection.
:::

::: exercise exr:ldual-diet-range {level=2}
In the diet problem of @sec:ldual-sensitivity, let the demand for $N_1$ be $4 + \varepsilon$ with $\varepsilon \ge 0$. Show that the least cost is $7 + \varepsilon$ for $\varepsilon \le \frac12$ and $(34 + 7\varepsilon)/5$ for $\frac12 \le \varepsilon \le 8$. Find the dual solution in each range, and the cost for $\varepsilon \ge 8$. Is the cost a convex function of $\varepsilon$?
:::

::: exercise exr:ldual-lasso-scalar {level=2}
Solve "minimize $\frac12 (x - b)^2 + \tau \lvert x \rvert$" for a number $b$ and $\tau > 0$, and solve its dual @eq:ldual-lasso-dual with $A = 1$. Check that $y^* = b - x^*$ and that $x^* = 0$ exactly when $\lvert b \rvert \le \tau$.
:::

::: exercise exr:ldual-svm-compute {level=2 compute=true}
Run `SVM` on the $18$ points of @fig:ldual-svm with $C = +\infty$. Check that $w^* = (120, 50)/91$ and $\beta^* = -449/91$, and that the three support vectors satisfy their constraints with equality. Then remove a point that is not a support vector, and check that the answer does not change.
:::

::: exercise exr:ldual-partition-compute {level=2 compute=true}
For $n = 12$ and $W_{ij} = (ij \bmod 7) - 3$ for $i \ne j$, $W_{ii} = 0$, find $p^* = -142$ by trying all $2^{12}$ points. Compute the eigenvalue bound, about $-155.07$. Then show that $d^* = \max_\mu \big( n \lambda_{\min}(W + \operatorname{diag} \mu) - \sum_i \mu_i \big)$, and climb this concave function by supergradient steps, with the supergradient $n (v_i^2)_i - \mathbf 1$ for a unit eigenvector $v$ of $\lambda_{\min}$. Compare the result with $-143.17$.
:::

::: exercise exr:ldual-lean-weak {level=2 lean=true}
Weak duality for one constraint, in Lean. The term `⨅ y, F y` is the infimum of the values of `F`, and `ciInf_le` says that it is at most each value when the values are bounded below. Prove the statement.

```lean
import Mathlib

theorem weak_duality (f g : ℝ → ℝ) (lam x : ℝ) (hlam : 0 ≤ lam) (hx : g x ≤ 0)
    (hb : BddBelow (Set.range fun y => f y + lam * g y)) :
    ⨅ y, (f y + lam * g y) ≤ f x := by
  sorry
```
:::

::: lean exr:ldual-lean-weak
:::

::: exercise exr:ldual-saddle-proof {level=3}
Prove the converse in @thm:ldual-saddle. Let $x^*$ be primal optimal and $(\lambda^*, \nu^*)$ dual optimal with $p^* = d^*$. Show first that $\lambda^*_i g_i(x^*) = 0$ for all $i$, and then the two inequalities of @eq:ldual-saddle.
:::

::: exercise exr:ldual-sensitivity-proof {level=3}
Prove the statement on derivatives in @thm:ldual-sensitivity. Show that the function $p^*(u, v) - p^* + \langle \lambda^*, u \rangle + \langle \nu^*, v \rangle$ has a minimum at $(0, 0)$, and use the rule of Fermat. No convexity is needed.
:::

::: exercise exr:ldual-subgradient-dual {level=3}
Let $p^*$ be finite. Show that $(\lambda, \nu)$ is dual optimal with $q(\lambda, \nu) = p^*$ if and only if $-(\lambda, \nu)$ is a subgradient of the optimal value function at $(0, 0)$, that is, $p^*(u, v) \ge p^* - \langle \lambda, u \rangle - \langle \nu, v \rangle$ for all $(u, v)$. For the converse, show $\lambda \ge 0$ first, and then use $u = g(x)$, $v = h(x)$ for $x \in D$.
:::

::: exercise exr:ldual-von-neumann {level=4 source=vonneumann1928a}
J. von Neumann proved @thm:ldual-von-neumann in 1928. Here is a proof by separation, after J. Ville.

1. Let $A$ be an $m \times n$ matrix. Show that either some $x \in \Delta_n$ has $Ax \le 0$, or some $y \in \Delta_m$ has $\langle y, A e_j \rangle > 0$ for all $j$. Separate the origin from the closed convex set $\{ Ax + u : x \in \Delta_n , \ u \ge 0 \}$.
2. Let $v$ be the right side of @thm:ldual-von-neumann and $t < v$. Apply part 1 to $A - tJ$, where $J$ is the matrix of ones, and conclude that the left side is at least $t$.
:::

::: exercise exr:ldual-cortes-vapnik {level=4 source=cortes1995}
C. Cortes and V. Vapnik used polynomial kernels such as $K(a, b) = (1 + \langle a, b \rangle)^2$. Take the four points $(\pm 1, \pm 1)$ with the labels $y = a_1 a_2$, the XOR pattern, which no line separates.

1. Show that the matrix of the numbers $K(a_k, a_l)$ has $9$ on the diagonal and $1$ elsewhere.
2. Solve the kernel dual, and show that $\lambda_k = \frac18$ for all $k$.
3. Show that the classifier is $\sum_k \lambda_k y_k K(a_k, a) + \beta = a_1 a_2$, with $\beta = 0$.
:::
