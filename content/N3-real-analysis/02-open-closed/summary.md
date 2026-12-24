---
title: Summary
---

- A set $U$ of a metric space is open when each of its points is the centre of a ball inside $U$ (@def:mtop-open-set). Each open ball is open, each union of open sets is open, and each finite intersection of open sets is open (@thm:mtop-open-set-algebra). In the discrete metric each set is open.
- A sequence $x_n$ converges to $x$ when $d(x_n, x) \to 0$ (@def:mtop-limit). Limits are unique, and convergent sequences are bounded. In $\ell^\infty$ convergence of each coordinate does not give convergence, and in $B(X)$ convergence is uniform convergence.
- A set is closed when its complement is open. It is closed exactly when it contains the limits of its convergent sequences (@thm:mtop-closed-sequential), and exactly when it contains its limit points. Whether a set is closed can depend on the metric.
- The interior of $A$ is the largest open set inside $A$, the closure $\overline{A}$ is the smallest closed set around $A$, and the closure is the set of the limits of sequences in $A$ (@thm:mtop-closure-limits). The closure of an open ball can be smaller than the closed ball.
- A set is dense when its closure is the whole space, and a space is separable when it has a countable dense set. The spaces $\mathbb{R}^n$, $\ell^1$ and $C[a, b]$ are separable, and $\ell^\infty$ is not (@thm:mtop-linf-not-separable).
- Two metrics are equivalent when they have the same open sets, which holds exactly when they have the same convergent sequences (@prop:mtop-equivalent-same-open). Comparable metrics are equivalent, and the metrics $d$ and $d/(1 + d)$ are equivalent and need not be comparable.
- A set is open in a subspace $Y$ exactly when it is the trace on $Y$ of an open set of $X$ (@prop:mtop-relatively-open). So $[0, 1)$ is open in $[0, 1]$, and each subset of $\mathbb{Z}$ is open in $\mathbb{Z}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x_n \to x$ | the sequence $x_n$ converges to $x$ in a metric space, $d(x_n, x)$ tends to 0 | @sec:mtop-convergence |
| $\operatorname{int} A$ | the interior of a set $A$ of a metric space, the set of the centres of balls inside $A$ | @sec:mtop-closure |
| $\overline{A}$ | the closure of a set $A$ of a metric space, the set of the points at distance 0 from $A$ | @sec:mtop-closure |
| $\partial A$ | the boundary of a set $A$ of a metric space, the closure of $A$ without its interior | @sec:mtop-closure |
| $B_Y(y, r)$ | the open ball of radius $r$ about a point $y$ of a subspace $Y$, the trace on $Y$ of the ball of $X$ | @sec:mtop-subspaces |
