---
title: Optimization problems
---

The problems of this book have one function to minimize and a list of constraints. Maximizing $f$ is the same as minimizing $-f$, so only minima need a theory. This section fixes the words, and gives the two facts that come before any condition: when a minimizer exists, and when a local minimizer is global.

## The standard form

::: definition def:kkt-problem (Optimization problem)
Let $f, g_1, \dots, g_m, h_1, \dots, h_p$ be functions from $\mathbb{R}^n$ to $\mathbb{R}$. The problem
$$ \text{minimize } f(x) \quad \text{subject to} \quad g_i(x) \le 0 \ (i = 1, \dots, m) , \quad h_j(x) = 0 \ (j = 1, \dots, p) $$ {#eq:kkt-problem}
has the **objective function** $f$, the inequality constraints $g_i(x) \le 0$ and the equality constraints $h_j(x) = 0$. The **feasible set** $S$ is the set of the points that satisfy all constraints, and its elements are the **feasible points**. The **optimal value** is
$$ p^* = \inf \{ f(x) : x \in S \} , $$
with $p^* = +\infty$ when $S$ is empty and $p^* = -\infty$ when $f$ is not bounded below on $S$. A point $x^* \in S$ is a *global minimizer* if $f(x^*) \le f(x)$ for all $x \in S$, and a *local minimizer* if there is an $r > 0$ with $f(x^*) \le f(x)$ for all $x \in S$ with $\lVert x - x^* \rVert < r$. It is *strict* if the inequality is strict for $x \ne x^*$.
:::

::: lean def:kkt-problem
:::

A constraint $u(x) \ge v(x)$ is written $v(x) - u(x) \le 0$, and a box $l \le x \le u$ is $2n$ constraints. In the opening problem $n = 2$, $m = 2$ and $p = 0$, with $g_1(x, y) = x^2 + y^2 - 5$ and $g_2(x, y) = y - 1$. The minimizer is $(2, 1)$ and $p^* = -4$. A minimizer is often called a solution. The value $p^*$ exists in every case, but a minimizer need not. For $f(x) = e^x$ on $\mathbb{R}$, $p^* = 0$ and no point attains it.

::: proposition prop:kkt-existence (Existence of a minimizer)
Let $f$, $g_i$ and $h_j$ be continuous and the feasible set $S$ nonempty. Then $S$ is closed, and $f$ has a global minimizer on $S$ in each of these two cases.

1. $S$ is bounded.
2. $f$ is coercive: $f(x) \to \infty$ as $\lVert x \rVert \to \infty$.
:::

::: proof
Each set $\{ g_i \le 0 \}$ and $\{ h_j = 0 \}$ is closed as the preimage of a closed set under a continuous function, so their intersection $S$ is closed. In case 1, $S$ is compact, and @thm:extreme-value-rn gives a minimizer. In case 2, take $x_0 \in S$. There is an $R$ with $f(x) > f(x_0)$ for $\lVert x \rVert > R$. The set $K = \{ x \in S : \lVert x \rVert \le R \}$ is compact and contains $x_0$, so $f$ has a minimizer $x^*$ on $K$. For $x \in S \setminus K$, $f(x) > f(x_0) \ge f(x^*)$. So $x^*$ minimizes $f$ on all of $S$.
:::

::: lean prop:kkt-existence
:::

Case 2 is @prop:ext-coercive-min of N2 with constraints. In the opening problem $S$ is bounded, so case 1 applies.

## Convex problems

::: definition def:kkt-convex-problem (Convex optimization problem)
The problem @eq:kkt-problem is a **convex optimization problem**, or a **convex program**, if $f$ and $g_1, \dots, g_m$ are convex and $h_1, \dots, h_p$ are affine.
:::

::: lean def:kkt-convex-problem
:::

The feasible set of a convex program is convex. Each set $\{ g_i \le 0 \}$ is a sublevel set of a convex function, each set $\{ h_j = 0 \}$ is a hyperplane or all of $\mathbb{R}^n$ or empty, and an intersection of convex sets is convex. The equality constraints must be affine: $\{ x^2 + y^2 - 1 = 0 \}$ is a circle, which is not convex, although $x^2 + y^2 - 1$ is a convex function. The opening problem is convex, since $f$ is linear and both $g_i$ are convex.

::: proposition prop:kkt-local-global (Local minimizers of convex problems are global)
For a convex optimization problem, each local minimizer is a global minimizer, and the set of the minimizers is convex. If $f$ is strictly convex, there is at most one minimizer.
:::

::: proof
Let $x^*$ be a local minimizer with radius $r$, and suppose that $f(y) < f(x^*)$ for some $y \in S$. For small $t > 0$ the point $x_t = (1 - t) x^* + t y$ lies in $S$, since $S$ is convex, and $\lVert x_t - x^* \rVert < r$. By convexity $f(x_t) \le (1 - t) f(x^*) + t f(y) < f(x^*)$, a contradiction. The minimizers form the set $\{ x \in S : f(x) \le p^* \}$, the intersection of $S$ with a sublevel set of $f$, so it is convex. If $x \ne y$ are two minimizers and $f$ is strictly convex, then $f(\frac12 (x + y)) < p^*$ at a feasible point, which is impossible.
:::

::: lean prop:kkt-local-global
:::

This is @prop:cvxf-minimizers of Chapter 2 with $f + \iota_S$ in place of $f$. Without convexity it fails: $f(x) = x^4 - 2x^2 + \frac{x}{2}$ has two local minimizers on $\mathbb{R}$, near $x = -1.06$ and $x = 0.93$, and only the first is global.

## The portfolio problem

An investor splits a budget among $n$ assets. The weight $w_i$ is the part of the budget in asset $i$, so $w_1 + \dots + w_n = 1$. The return of asset $i$ is a random number with mean $\mu_i$, and the returns have the [[sample-covariance|covariance matrix]] $\Sigma$, estimated from data as in A1, Chapter 14. The portfolio $w$ has the mean return $\mu^{\mathsf T} w$ and the variance $w^{\mathsf T} \Sigma w$. H. Markowitz proposed to choose $w$ to make the variance, the risk, as small as possible for a given mean return $r$ [@markowitz1952]:
$$ \text{minimize } w^{\mathsf T} \Sigma w \quad \text{subject to} \quad \mu^{\mathsf T} w = r , \quad w_1 + \dots + w_n = 1 , \quad w \ge 0 . $$ {#eq:kkt-markowitz}
The constraints $w \ge 0$ forbid short positions, and some versions drop them. A covariance matrix is positive semidefinite, so the objective is convex, and @eq:kkt-markowitz is a convex program. The feasible set is a polytope, so a minimizer exists when it is nonempty, by @prop:kkt-existence. @sec:kkt-worked solves the problem for three assets.

::: check chk:kkt-problems
Write the problem "maximize $xy$ subject to $x + y \le 4$, $x \ge 0$ and $y \ge 0$" in the form @eq:kkt-problem. Does a minimizer exist? Is the problem a convex program? Is "maximize $\log x + \log y$ subject to $x + y \le 4$" one, after the change to a minimum?
:::
