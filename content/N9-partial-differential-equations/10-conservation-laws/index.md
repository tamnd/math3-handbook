---
title: Conservation laws, shocks and entropy solutions
---

Cars drive toward a traffic light on a road with one lane. The light turns red. The first car stops, the next one stops behind it, and a queue grows. No car ever moves backward, but the end of the queue does: it runs toward the cars that arrive. When the light turns green, a second signal runs backward through the queue, and the cars start one after the other. @fig:pcs-opening shows the paths of the cars.

::: figure fig:pcs-opening {fig=n9-pcs-opening width=0.85}
Paths of cars in the model of @sec:pcs-opening, with the place $x$ across and the time $t$ upward. The light at $x = 0$ is red for $0 < t < 3$ (thick segment). The cars arrive with the density $\frac14$ of its largest value, and with the speed $\frac34$. In the queue they stand. The end of the queue moves backward with the speed $\frac14$ (thick line on the left), up to the point $(-1, 4)$ where the last car of the queue starts. After it the thick line is the curve $x = \frac12 (t - 3) - \frac32 \sqrt{t - 3}$.
:::

At the end of the queue the density of the cars jumps. The equation of the traffic, $u_t + f(u)_x = 0$, contains derivatives, and at a jump there are none. In Chapter 2 we saw that jumps cannot be avoided: smooth data can lead to them in a finite time. So the equation needs a wider notion of solution, and this chapter finds the right one.

The first attempt is to test the equation with smooth functions. It gives the speed of a jump, but it allows too many solutions for the same data. A small viscosity, which every real fluid has, selects one of them. The selection can be written as a family of inequalities. They lead to the central theorem of the chapter: two solutions never move apart in the mean. For convex $f$ the solution is given by a formula with a minimum, the one of Chapter 9.

## Goals

After this chapter you can:

- write the balance of cars, water or gas on a line as a conservation law;
- find the speed of a jump, and test whether a function with jumps is a solution;
- decide which jumps are allowed, for convex, concave and general $f$;
- state in which sense the solution takes its data, and prove that it is unique and depends continuously on them;
- solve the Riemann problem, and follow shocks that meet each other or a fan;
- compute the solution for convex $f$ from a minimum, and describe it for long times;
- explain by an exact formula how a small viscosity leads to a shock;
- program a scheme that moves shocks with the right speed.

## Prerequisites

From Chapter 2 you need the time of breaking (@thm:pfo-breaking) and the upwind scheme (@sec:pfo-upwind). From Chapter 5 you need the solution of the Cauchy problem for the heat equation (@thm:pht-cauchy), and from Chapter 9 the Hopf-Lax formula (@thm:phj-hopf-lax) with the function $L$ (@prop:phj-duality) and Rademacher's theorem (@prop:phj-rademacher).

The proofs of @sec:pcs-contraction and @sec:pcs-lax-oleinik use the Lebesgue integral of N6: Fubini's theorem (@thm:fub-fubini), dominated convergence (@thm:mct-dominated), Lebesgue points (@thm:ldiff-lebesgue-differentiation), the continuity of translation in $L^1$ (@prop:lsp-translation) and [[mollifier|mollifiers]] (@prop:lsp-mollify).

All functions are real, and there is one space variable $x$. A *test function* on an open set $D$ of the $(x, t)$ plane is a function of class $C^1$ whose support is compact and lies in $D$. We write $\iint$ for the integral over all $x$ and all $t > 0$. For a bounded function with $|u| \le B$ and a flux $f \in C^1(\mathbb{R})$ the number
$$ M = \max_{|w| \le B} |f'(w)| $$ {#eq:pcs-speed-bound}
is a Lipschitz constant of $f$ on $[-B, B]$. It will be the largest speed.
