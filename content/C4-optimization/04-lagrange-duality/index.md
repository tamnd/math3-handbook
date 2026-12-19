---
title: Lagrange duality
---

Chapter 3 ended with the problem
$$ \text{minimize } x^2 + 1 \quad \text{subject to} \quad (x - 2)(x - 4) \le 0 , $$ {#eq:ldual-running}
whose feasible set is the interval $[2, 4]$. The minimum is $p^* = 5$ at $x^* = 2$. Here is a second way to find the number $5$, with no search over the feasible set. Fix a price $\lambda \ge 0$ for the constraint, and minimize $x^2 + 1 + \lambda (x - 2)(x - 4)$ over all real $x$. For each feasible $x$ the added term is at most $0$, so the minimum is a lower bound for $p^*$. For $\lambda = 1$ the function is $2x^2 - 6x + 9$, with the minimum $\frac92$ at $x = \frac32$. So $p^* \ge 4.5$, although the point $\frac32$ is not feasible.

Each price gives a bound, and the best bound comes from the best price. The minimum over $x$ is
$$ q(\lambda) = \frac{1 + 9\lambda - \lambda^2}{1 + \lambda} , $$
and its largest value over $\lambda \ge 0$ is $q(2) = 5$. The best lower bound is equal to $p^*$, and the best price is the multiplier $\lambda^* = 2$ of Chapter 3. @fig:ldual-opening shows the bound as a line below the set of the pairs $(g(x), f(x))$.

::: figure fig:ldual-opening {fig=c4-ldual-opening width=0.75}
The curve of the pairs $(u, t) = ((x - 2)(x - 4), \ x^2 + 1)$ for $-0.5 \le x \le 4$. The feasible points have $u \le 0$, and the lowest of them is $(0, 5)$. The line $t + u = 4.5$ of slope $-1$ touches the curve at $x = \frac32$ and meets the axis $u = 0$ at the height $q(1) = 4.5$. The dashed line of slope $-2$ touches the curve at $(0, 5)$.
:::

This is Lagrange duality. Every minimization problem has a partner, the dual problem, which maximizes the lower bound $q$ over the prices. The dual problem maximizes a concave function, so it is a convex problem in the sense of Chapter 3, even when the first problem is not convex. Its value is never larger than $p^*$, and for convex problems with a Slater point the two values agree. The dual variables are the multipliers of Chapter 3, and they measure how the optimal value changes when the constraints move.

@sec:ldual-function defines the dual function and computes it for four problems. @sec:ldual-weak states weak duality and reads dual points as certificates. @sec:ldual-saddle writes both problems with one function and relates duality to saddle points and games. @sec:ldual-strong proves strong duality under Slater's condition, the second half of the milestone of this book. @sec:ldual-sensitivity reads the multipliers as prices. @sec:ldual-fenchel gives the duality of W. Fenchel for a sum of two convex functions. @sec:ldual-applications solves the support vector machine and the problem of maximum entropy through their duals. @sec:ldual-link-p2 relates maximum entropy to the maximum likelihood of P2.

The programs are in `examples/C4/dual/`. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- write the dual function and the dual problem of a problem with constraints, and compute them for linear and quadratic programs;
- get a lower bound for a hard problem from one dual feasible point, and use the gap as a certificate;
- write a problem as a minimax of the Lagrange function, and test a pair of points for a saddle point;
- prove strong duality for convex problems under Slater's condition, and give examples where the gap is positive;
- read the multipliers as the rates at which the optimal value changes, and as prices;
- write the Fenchel dual of a sum $f(x) + g(Ax)$ with conjugates;
- solve the support vector machine and the problem of maximum entropy through their duals.

## Prerequisites

You need Chapter 3: the problem @eq:kkt-problem, the Lagrange function $\mathcal{L}$, the KKT conditions and Slater's condition, with the proof of @thm:kkt-convex-slater. You also need the convex conjugate and the Fenchel-Young inequality of Chapter 2, the separation of convex sets of Chapter 1, and Rayleigh's theorem of A1, Chapter 12.
