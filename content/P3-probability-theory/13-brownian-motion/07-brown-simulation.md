---
title: Simulating Brownian paths
---

We estimate $\mathbb{P}(\max_{t \le 1} B_t \ge 1)$, which is $2(1 - \Phi(1)) = 0.3173$ by @prop:brown-maximum. The Go function `LevyHit` builds $100\,000$ paths by Lévy's construction at a level $L$ from seed $10$, and counts the paths whose grid values reach $1$. Let $n = 2^L$ be the number of grid steps.

| level $L$ | $n$ | estimate | error | error $\times \sqrt{n}$ |
| --- | --- | --- | --- | --- |
| $4$ | $16$ | $0.2563$ | $0.0610$ | $0.244$ |
| $6$ | $64$ | $0.2843$ | $0.0330$ | $0.264$ |
| $8$ | $256$ | $0.3018$ | $0.0155$ | $0.248$ |
| $10$ | $1024$ | $0.3093$ | $0.0080$ | $0.256$ |

Every estimate is too low. The maximum over the grid is at most the maximum over $[0, 1]$, so a path can reach $1$ between two grid times and be missed. The error falls like $0.25 / \sqrt{n}$ in this table, so four times as many steps halve it. The constant $0.25$ is an empirical fit, and for large $n$ the constant tends to about $0.28$ (@exr:brown-grid-max). With $100\,000$ paths the random error has the standard deviation $\sqrt{0.3 \cdot 0.7 / 100\,000} \approx 0.0015$, so the bias dominates until $n$ is in the tens of thousands. The bias has the order $n^{-1/2}$, the size of one grid increment. @exr:brown-grid-max studies it for grid paths.

## Three exact methods

Each of the following methods produces the exact joint law of $B$ at the grid times. Errors come only from what happens between the grid times.

1. Cumulative sums. Draw independent $N(0, h)$ increments and add them up: $B_{kh} = B_{(k-1)h} + \sqrt{h} \, Z_k$. By @prop:brown-increments the values have the right law. The Go function `GridPath` does this with $n$ draws.
2. Lévy's construction (@alg:brown-levy). It draws the end value first and then the midpoints, level by level. It also needs $n$ draws for $n = 2^L$ steps, and it can stop at any level and continue later.
3. Bridge refinement. Given a path on a grid, add a point inside one grid interval, with the conditional law below. This refines the path only where it matters, for instance near the level $1$ above.

The third method rests on the law of $B_s$ given the values at two times around $s$.

Let $u < s < v$, put $\lambda = (s - u)/(v - u)$, and let
$$ Y = B_s - B_u - \lambda (B_v - B_u) . $$
Then $Y$ is uncorrelated with each $B_r$ for $r \le u$ and with each increment $B_r - B_v$ for $r \ge v$, since they involve disjoint intervals of time. It is also uncorrelated with $B_v - B_u$:
$$ \operatorname{Cov}(Y, B_v - B_u) = (s - u) - \lambda (v - u) = 0 . $$
Its variance is $(s - u) - 2\lambda (s - u) + \lambda^2 (v - u) = (s - u)(1 - \lambda)$. By @prop:lind-uncorrelated-independent, $Y$ is independent of all $B_r$ with $r \notin (u, v)$, and
$$ B_s = B_u + \frac{s - u}{v - u} (B_v - B_u) + Y , \qquad Y \sim N\Big(0, \frac{(s - u)(v - s)}{v - u}\Big) . $$ {#eq:brown-bridge}
So given the path outside $(u, v)$, the value $B_s$ is normal with the mean on the straight line between the two values and the variance $(s - u)(v - s)/(v - u)$. The midpoint rule of Lévy is the case $s = (u + v)/2$, with the variance $(v - u)/4$.

The Go function `Refine` takes a grid path with $4$ steps on $[0, 1]$ and adds the $4$ midpoints by @eq:brown-bridge. Over $200\,000$ paths from seed $4$, the sample covariance of $B_{1/8}$ and $B_{3/8}$ is $0.1257$, the sample variance of $B_{5/8}$ is $0.6270$, and the covariance of $B_{3/8}$ and $B_1$ is $0.3753$. The exact values are $\frac18$, $\frac58$ and $\frac38$.

The process $B_s - sB_1$ on $[0, 1]$ is the Brownian bridge: by @eq:brown-bridge with $u = 0$ and $v = 1$, it is independent of $B_1$, and it has the variance $s(1 - s)$. Given the two end values of a grid interval, the chance that the path crosses a level in between also has a closed form [@morters2010, Chapter 2]. With it, the bias of the table can be removed path by path.

::: check chk:brown-simulation
1. Given $B_0 = 0$ and $B_1 = 1$, find the law of $B_{1/4}$.
2. In the table, about how many steps would bring the bias of `LevyHit` below $0.001$?
3. Why is the event that the grid values reach $1$ part of the event $\{\max_{t \le 1} B_t \ge 1\}$? Why does the grid estimate of $\mathbb{P}(B_1 \ge 1)$ have no bias?
:::
