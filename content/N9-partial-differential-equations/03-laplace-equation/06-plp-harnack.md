---
title: Harnack's inequality
---

## One step

A harmonic function with values $u \ge 0$ cannot be large at one point and small at a point nearby. The reason is that a ball around the second point contains a ball around the first one.

::: lemma lem:plp-harnack-step (One step) {lean="none: needs the mean value property for harmonic functions on balls of R^n, which Mathlib has only in the plane"}
Let $u \ge 0$ be harmonic on $U$. Let $|x - y| \le r$ and $\bar B(x, 2r) \subseteq U$. Then $u(y) \le 2^n u(x)$.
:::

::: proof
We have $B(y, r) \subseteq B(x, 2r)$, and $\bar B(y, r) \subseteq \bar B(x, 2r) \subseteq U$. Since $u \ge 0$,
$$ u(y) = \frac{1}{\omega_n r^n} \int_{B(y, r)} u \, d\xi \le \frac{1}{\omega_n r^n} \int_{B(x, 2r)} u \, d\xi = 2^n \, \frac{1}{\omega_n (2r)^n} \int_{B(x, 2r)} u \, d\xi = 2^n u(x) . $$
:::

## Compact sets

::: theorem thm:plp-harnack (Harnack's inequality) {lean="none: Mathlib has no Harnack inequality"}
Let $U$ be open and connected, and let $K \subset U$ be compact and not empty. There is a constant $C$, which depends only on $n$, $U$ and $K$, with
$$ \max_K u \le C \min_K u $$ {#eq:plp-harnack}
for each harmonic function $u$ on $U$ with $u \ge 0$.
:::

::: proof
The plan has three steps. Enclose $K$ in a compact connected set $L \subset U$. Join two points of $L$ by a chain of balls of one fixed radius, with a bounded number of steps. Then use @lem:plp-harnack-step in each step.

*Step 1.* Cover $K$ by finitely many open balls whose closures lie in $U$. By @thm:mcon-open-path-connected the center of the first ball can be joined to each other center by a polygonal path in $U$. Let $L$ be the union of the closed balls and of these paths. Then $L$ is compact, $K \subseteq L \subset U$, and any two points of $L$ can be joined by a path in $L$. So $L$ is connected.

*Step 2.* Choose $r > 0$ with $\bar B(x, 2r) \subseteq U$ for all $x \in L$. This is possible because the compact set $L$ has a positive distance from the complement of $U$. (If $U = \mathbb{R}^n$, take $r = 1$.) Cover $L$ by finitely many balls $B_j = B(x_j, \frac{r}{2})$ with $x_j \in L$, $1 \le j \le N$.

Call $j$ and $k$ neighbors if $B_j \cap B_k \ne \emptyset$. Then each index can be reached from each other one through neighbors. Otherwise the indices split into two nonempty classes without neighbors between them. The unions of the balls of the two classes would be disjoint open sets. Each of them meets $L$, and together they cover $L$. This is impossible, since $L$ is connected.

*Step 3.* Let $x, y \in L$, with $x \in B_j$ and $y \in B_k$. Take a shortest chain of neighbors from $j$ to $k$. It has at most $N$ indices. The points $x$, then the centers of the balls of the chain, then $y$ form a chain of points of $L$ with at most $N + 1$ steps. Each step has a length less than $r$: the first and the last less than $\frac{r}{2}$, and the others less than $\frac{r}{2} + \frac{r}{2}$. @lem:plp-harnack-step applies to each step, so
$$ u(x) \le 2^{n(N+1)} u(y) . $$
The number $N$ depends on $U$ and $K$ through the choice of $L$, $r$ and the cover, but not on $u$. Take for $x$ a maximum point and for $y$ a minimum point of $u$ on $K$. This proves @eq:plp-harnack with $C = 2^{n(N+1)}$.
:::

So if $u \ge 0$ is $0$ at one point of a connected set, it is $0$ on the whole set. This is again the strong maximum principle, now with numbers. Each hypothesis is needed. On two disjoint balls take $u = 1$ on one and $0$ on the other. For a function that changes sign, such as $x_1$, the minimum can be $0$ when the maximum is not. And $C$ can grow without bound when $K$ comes close to the boundary.

## The size of the constant

::: example ex:plp-harnack-ball (Bounds in a ball)
Let $u \ge 0$ be harmonic on $B(0, R)$, and let $|x| = \rho < R$. For each $s < R - \rho$ we have $B(x, s) \subseteq B(0, s + \rho)$. As in @lem:plp-harnack-step this gives $u(x) \le \big( \frac{s + \rho}{s} \big)^n u(0)$. Let $s \to R - \rho$:
$$ u(x) \le \Big( \frac{R}{R - \rho} \Big)^n u(0) . $$ {#eq:plp-harnack-simple}
For $n = 3$ and $\rho = \frac{R}{2}$ the factor is $8$. The best factor is $6$, and the best lower bound is $\frac29 u(0)$.

Chapter 4 proves the best bounds with the Poisson kernel of the ball. For $n = 3$ they are
$$ \frac{R(R - \rho)}{(R + \rho)^2} \, u(0) \le u(x) \le \frac{R(R + \rho)}{(R - \rho)^2} \, u(0) . $$ {#eq:plp-harnack-r3}
We do not use them here. They cannot be improved: for $|e| = 1$ the function $\frac{R(R^2 - |x|^2)}{|x - Re|^3}$ is positive and harmonic on the ball, and it is $1$ at $0$. It attains the two bounds at $x = -\rho e$ and $x = \rho e$. @fig:plp-harnack compares the bounds.
:::

::: figure fig:plp-harnack {fig=n9-plp-harnack width=0.75}
The best bounds @eq:plp-harnack-r3 for a positive harmonic function on a ball of radius $R$ in $\mathbb{R}^3$ with $u(0) = 1$, against $\rho/R$. At $\rho = \frac{R}{2}$ they are $\frac29$ and $6$. The dashed curve is the simple bound @eq:plp-harnack-simple. The upper bounds tend to $\infty$ at the boundary, and the lower bound tends to $0$.
:::

In the plane the bounds are $\frac{R - \rho}{R + \rho}$ and $\frac{R + \rho}{R - \rho}$ (@thm:harm-harnack).

## Monotone sequences

::: corollary cor:plp-harnack-principle (Harnack's principle) {lean="none: Mathlib has no Harnack inequality and no Harnack principle"}
Let $U$ be open and connected, and let $u_1 \le u_2 \le \dots$ be harmonic functions on $U$. If the numbers $u_k(x_0)$ are bounded for one point $x_0 \in U$, then $u_k$ converges uniformly on each compact subset of $U$ to a harmonic function. Otherwise $u_k \to \infty$ uniformly on each compact subset of $U$.
:::

::: proof
Let $K \subset U$ be compact. We may add $x_0$ to $K$. Let $C$ be the constant of @thm:plp-harnack for $K$. For $m > k$ the function $u_m - u_k$ is harmonic and at least $0$, so
$$ \max_K (u_m - u_k) \le C \big( u_m(x_0) - u_k(x_0) \big) , \qquad \min_K (u_m - u_k) \ge \frac1C \big( u_m(x_0) - u_k(x_0) \big) . $$
If $(u_k(x_0))$ is bounded, it converges, because it is monotone. The first inequality then shows that $(u_k)$ is uniformly Cauchy on $K$. So it converges uniformly on $K$ (@prop:nsp-uniformly-cauchy), and the limit is harmonic by @prop:plp-limits. If $(u_k(x_0))$ is not bounded, it tends to $\infty$. The second inequality with $k = 1$ shows that $\min_K u_m \to \infty$, since $u_1$ is bounded on $K$.
:::

One point decides for the whole set. Chapter 4 uses this principle to build a solution of the Dirichlet problem as a limit of increasing functions.

::: check chk:plp-harnack
1. A positive harmonic function on $B(0, 1) \subset \mathbb{R}^3$ has $u(0) = 2$. Between which numbers does $u(x)$ lie for $|x| = \frac13$?
2. Let $u_k = k x_1$ on $\mathbb{R}^n$. The sequence is bounded at $0$, and it does not converge. Which hypothesis of Harnack's principle fails?
3. For an interval $U \subset \mathbb{R}$ the harmonic functions are the affine ones. Find the best $C$ in @eq:plp-harnack for $U = (-1, 1)$ and $K = [-\frac12, \frac12]$.
:::
