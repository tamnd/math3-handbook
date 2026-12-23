---
title: "Nonconvex optimization: what can be guaranteed"
---

Let $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$. Its gradient $(x, y^3 - y)$ vanishes at three points: the origin, where $f$ goes up along $x$ and down along $y$, and the two global minimizers $(0, \pm 1)$, with the value $-\frac14$. Start gradient descent at $(1, 0)$, and it converges to the origin, which is not a minimum. Start it at $(1, 10^{-6})$, and it passes close to the origin, stays there for about a hundred steps, and then leaves for $(0, 1)$. Start it at a random point of $[-1, 1]^2$, and it ends at a minimizer with probability $1$. @fig:ncvx-opening shows the paths.

::: figure fig:ncvx-opening {fig=c4-ncvx-opening width=1}
Gradient descent with the step $\frac18$ on $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$ from twelve random starts in $[-1, 1]^2$, with the seed $12$. The thin curves are level curves of $f$ at $-0.2$, $-0.1$, $0$, $0.25$ and $0.6$. The level $0$ passes through the strict saddle at the origin. Each path ends at the minimizer $(0, 1)$ or $(0, -1)$ on the side of its start, and the paths that start near the line $y = 0$ pass close to the saddle first.
:::

The function is not convex, and nothing in Chapters 6 to 10 applies to it as it stands. Most problems of statistics, signal processing and machine learning are of this kind. This chapter asks what can still be proved. Some guarantees survive in full: gradient descent finds a point with a small gradient at the rate of Chapter 6, and under one inequality, weaker than strong convexity, it converges linearly to a global minimizer. Some survive in a weaker form: from a random start, gradient descent avoids strict saddles, and a perturbed version escapes them in a bounded time. And some fail for good: deciding whether a point is a local minimizer is NP-hard, and a global minimum of a Lipschitz function in $n$ variables needs a count of evaluations exponential in $n$.

@sec:ncvx-stationary and @sec:ncvx-pl give the rates, @sec:ncvx-saddles and @sec:ncvx-escape treat saddles, @sec:ncvx-hard gives the lower bounds and two global methods, and @sec:ncvx-benign the benign problems. The programs are in `examples/C4/nonconvex/`.

## Goals

After this chapter you can:

- find and classify the critical points of a function, and tell a strict saddle from a second-order stationary point;
- bound the steps that gradient descent needs to reach an ε-stationary point, and explain why the bound cannot be improved;
- test the Polyak-Łojasiewicz inequality, and prove the linear rate of gradient descent and the convergence of its iterates under it;
- follow gradient descent near a saddle, find the stable manifold, and estimate the time of escape;
- state what random starts and perturbations guarantee, and why Newton's method needs the modifications of Chapter 8;
- explain why local minimality is hard to decide, run Piyavskii's algorithm and branch and bound by hand, and count the evaluations of a global method;
- prove that the Rayleigh quotient on the sphere has no bad local maxima, and recognize the power method as gradient ascent.

## Prerequisites

You need L-smooth and strongly convex functions with @eq:cvxf-sufficient-decrease and @eq:cvxf-pl from Chapter 2, the second-order conditions of Chapter 3 (@prop:kkt-second-order-unconstrained), and the rates of Chapter 6 (@thm:gdes-nonconvex-rate, @thm:gdes-strong-rate). @sec:ncvx-escape uses Newton's method from Chapter 8, and @sec:ncvx-hard the simplex method of Chapter 5. From A1 you need the Rayleigh quotient (@thm:rayleigh) and the singular value decomposition. The stable manifold theorem of N4 and N10 is quoted, not used in a proof.
