---
title: "Link: Brownian motion"
---

This section reads the solution of the Dirichlet problem as a mean over random paths.

## The exit point {#sec:pgn-p4-link link=P4}

P3 builds Brownian motion on the line, and P4 studies it in $\mathbb{R}^n$. A particle starts at a point $x$ of a bounded open set $U$ and moves at random, without a preferred direction. Its path is continuous, and with probability $1$ it leaves $U$ at some time. Let $X$ be the point of $\partial U$ where it first leaves $U$. For a continuous function $g$ on $\partial U$ put
$$ u(x) = \mathbb{E}\big[ g(X) \big] \qquad \text{for the start } x . $$ {#eq:pgn-exit}

This function is harmonic. Let $\bar B(x, r) \subset U$. On its way out the particle first crosses the sphere $\partial B(x, r)$. By symmetry the crossing point is spread evenly over the sphere. From there the motion starts afresh. So $u(x)$ is the mean of the values $u(y)$ over the sphere, which is the mean value property. The proof needs the strong Markov property, and [@morters2010, Chapter 3] gives it. Kakutani found this connection in 1944 [@kakutani1944].

At a regular boundary point $x_0$ the function takes the value $g(x_0)$: a particle that starts near $x_0$ leaves $U$ near $x_0$ with a probability close to $1$. At the center of the punctured ball this fails, because in $\mathbb{R}^n$ with $n \ge 2$ the path meets a given point other than its start with probability $0$. So the value $g(0)$ has no influence. The tip of Lebesgue's spine is similar: the path near the tip misses the thin spine with a probability that is not small.

For a ball, @thm:pgn-dirichlet-ball now says that the Poisson kernel $K(x, y)$ is the density of the exit point $X$ with respect to $dS$. For the opening this means: a particle that starts on the axis at height $\frac12$ leaves the unit ball through the upper half of the sphere with probability $0.8292$. The Green's function also has a meaning. For the motion with the generator $\Delta$, the number $\int_A G(x, y) \, dy$ is the mean time that the particle spends in $A \subset U$ before it leaves $U$.

::: check chk:pgn-p4-link
1. A particle starts at $x$ in the shell $1 < |x| < 2$ of $\mathbb{R}^3$. With which probability does it reach the inner sphere first?
2. Let $u(x)$ be the mean time until a particle with the generator $\Delta$ leaves the unit ball of $\mathbb{R}^3$. Which equation does $u$ solve, and what is $u(0)$?
:::
