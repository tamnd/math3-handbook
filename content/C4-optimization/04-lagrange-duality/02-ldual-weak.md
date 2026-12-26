---
title: Weak duality
---

Each value of the dual function is a lower bound for $p^*$. The best bound is the value of a new problem.

::: definition def:ldual-dual-problem (Dual problem)
The **dual problem** of the primal problem is
$$ \text{maximize } q(\lambda, \nu) \quad \text{subject to} \quad \lambda \ge 0 . $$ {#eq:ldual-dual-problem}
A pair $(\lambda, \nu)$ is dual feasible if $\lambda \ge 0$ and $q(\lambda, \nu) > -\infty$. The optimal value of the dual is $d^* = \sup \{ q(\lambda, \nu) : \lambda \ge 0 \}$, and a pair that attains it is dual optimal.
:::

::: lean def:ldual-dual-problem
:::

The dual problem is a convex problem in the sense of Chapter 3: it maximizes a concave function over a convex set, which is the same as to minimize the convex function $-q$. This holds whether the primal problem is convex or not. The dual has $m + p$ variables, one for each constraint, and only the sign constraints $\lambda \ge 0$. The condition $q > -\infty$ often gives more constraints, as in @prop:ldual-lp-dual. There the dual of the linear program becomes "maximize $-\langle b, \nu \rangle$ subject to $A^{\mathsf T} \nu + c \ge 0$", since $\lambda = c + A^{\mathsf T} \nu$ must be $\ge 0$. With $y = -\nu$ this is the linear program
$$ \text{maximize } \langle b, y \rangle \quad \text{subject to} \quad A^{\mathsf T} y \le c , $$ {#eq:ldual-lp-dual}
the dual of Chapter 5.

::: theorem thm:ldual-weak (Weak duality)
$d^* \le p^*$.
:::

::: proof
Let $x$ be feasible and $\lambda \ge 0$. Then $\lambda_i g_i(x) \le 0$ and $h_j(x) = 0$, so
$$ q(\lambda, \nu) \le \mathcal{L}(x, \lambda, \nu) = f(x) + \sum_i \lambda_i g_i(x) + \sum_j \nu_j h_j(x) \le f(x) . $$
Take the infimum over feasible $x$ and the supremum over $\lambda \ge 0$ and $\nu$.
:::

::: lean thm:ldual-weak
:::

The inequality is called **weak duality**. It holds for every problem, convex or not, and it needs no assumption at all. If $p^* = -\infty$, it gives $d^* = -\infty$, so that the dual has no feasible pair. If the dual is unbounded above, the primal is infeasible.

::: definition def:ldual-gap (Duality gap)
The **duality gap** of the problem is $p^* - d^*$, when both are finite. For a feasible $x$ and a dual feasible pair $(\lambda, \nu)$, the number $f(x) - q(\lambda, \nu) \ge 0$ is the gap of the pair.
:::

::: lean def:ldual-gap
:::

The gap of a pair is a number that a program can compute, and it bounds the distance to the optimal value from both sides.

::: corollary cor:ldual-certificate (Dual points as certificates)
Let $x$ be feasible and $(\lambda, \nu)$ dual feasible. Then
$$ q(\lambda, \nu) \le d^* \le p^* \le f(x) , $$
so $x$ is within $f(x) - q(\lambda, \nu)$ of optimal. If the gap of the pair is $0$, then $x$ is primal optimal, $(\lambda, \nu)$ is dual optimal, and $p^* = d^*$.
:::

::: lean cor:ldual-certificate
:::

A program that claims an approximate minimizer can attach a dual feasible pair as a certificate. Anyone can check the claim by computing two numbers. The program of @sec:ldual-function computes such lower bounds $q(\lambda)$ for a quadratic program, and the methods of Chapter 9 stop when the gap of a pair falls below a tolerance.

## A bound for a hard problem

Weak duality is most useful when the primal problem is hard. For the partition problem, @prop:ldual-partition-bound gives the bound $n \lambda_{\min}$ from one eigenvalue. Take $n = 10$ and the matrix with the entries
$$ W_{ij} = (ij \bmod 7) - 3 \quad (i \ne j) , \qquad W_{ii} = 0 , $$
where $ij \bmod 7$ is the remainder of $ij$ on division by $7$. A program that tries all $2^{10} = 1024$ sign vectors finds $p^* = -94$. The smallest eigenvalue of $W$ is about $-10.04$, which gives the bound $-100.4$. The best dual bound is better: a numerical maximization of $q$ over the $\nu$ with $W + \operatorname{diag} \nu$ positive semidefinite gives $d^*$ near $-95.45$. So the gap is about $1.45$, and it is positive. For $n = 40$ the search would take $2^{40} \approx 10^{12}$ steps, but the eigenvalue bound costs one eigenvalue computation, and $d^*$ a convex problem in $40$ variables.

The dual of the partition problem is a semidefinite program, and Chapter 9 computes such duals by interior point methods. M. Goemans and D. Williamson rounded the solution of a closely related semidefinite program to a good partition.

::: check chk:ldual-weak
For "minimize $x^2 + 1$ subject to $(x - 2)(x - 4) \le 0$", the point $x = 2.1$ is feasible. Use $\lambda = 1.8$ to give a bound on how far $f(2.1)$ is from $p^*$, with no knowledge of $p^*$.
:::
