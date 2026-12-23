---
title: Points far from the origin
---

Why is $\lvert g \rvert$ almost constant for large $n$? The square of the length is a sum of independent terms,
$$ \lvert g \rvert^2 = g_1^2 + \cdots + g_n^2 , \qquad \mathbb{E} \lvert g \rvert^2 = n , \qquad \operatorname{Var} \lvert g \rvert^2 = n \operatorname{Var}(g_1^2) = n (3 - 1) = 2n . $$ {#eq:rvd-square-moments}
Such a sum differs from its mean by a term of the order $\sqrt n$, like the number of heads in Section 1.1. The root changes this scale. Near $n$, a change of $\lvert g \rvert^2$ by $s$ changes $\lvert g \rvert$ by about $s / (2 \sqrt n)$. So a change of the order $\sqrt n$ in the square becomes a change of the order $1$ in the length. The mean of the length grows like $\sqrt n$, but its fluctuations do not grow.

::: example ex:rvd-gaussian-length (The mean and the variance of the length)
By @prop:cvar-sphere-area and polar coordinates (@thm:cvar-polar), $\lvert g \rvert$ has a density $f_n$, with
$$ f_n(r) = \frac{\sigma(S^{n-1})}{(2\pi)^{n/2}} \, r^{n-1} e^{-r^2/2} = \frac{r^{n-1} e^{-r^2/2}}{2^{n/2 - 1} \, \Gamma(n/2)} \qquad (r > 0) . $$ {#eq:rvd-length-density}
The integral of $r f_n(r)$ is the same type of integral with $n + 1$ in place of $n$. So
$$ \mathbb{E} \lvert g \rvert = \sqrt2 \; \frac{\Gamma\big(\frac{n+1}{2}\big)}{\Gamma\big(\frac n2\big)} , \qquad \operatorname{Var} \lvert g \rvert = n - \big( \mathbb{E} \lvert g \rvert \big)^2 . $$ {#eq:rvd-mean-length}

| $n$ | $\sqrt n$ | $\mathbb{E} \lvert g \rvert$ | $\operatorname{Var} \lvert g \rvert$ | standard deviation |
| --- | --- | --- | --- | --- |
| $3$ | $1.732$ | $1.596$ | $0.4535$ | $0.673$ |
| $100$ | $10$ | $9.975$ | $0.4987$ | $0.706$ |
| $1{,}000$ | $31.623$ | $31.615$ | $0.4999$ | $0.707$ |

The variance tends to $\frac12$ (@exr:rvd-variance-half). It is below $1$ in every dimension.
:::

The density of the law of $g$ is largest at the origin, but the shell of the radii between $r$ and $r + dr$ has a volume that grows like $r^{n-1}$. The product of the two factors in @eq:rvd-length-density has its maximum at $r = \sqrt{n - 1}$. Volume wins against density, because for large $n$ almost all the volume of a ball is near its boundary.

::: example ex:rvd-ball-shell (The volume of a ball is near its boundary)
Let $B$ be the unit ball of $\mathbb{R}^n$. The points of $B$ at a distance less than $\frac1n$ from the sphere are the points outside the ball of radius $1 - \frac1n$. That ball has the volume $(1 - \frac1n)^n \, m(B)$. So the shell has the share
$$ 1 - \Big( 1 - \frac1n \Big)^n \longrightarrow 1 - \frac1e = 0.632 $$
of the volume. For $n = 1{,}000$ a layer with the thickness $0.001$ has $63.2$ percent of the ball.
:::

For the angle between two independent Gaussian vectors $g$ and $h$, fix $h$. The product $\langle g, h \rangle$ is a sum of independent normal variables with the variance $\lvert h \rvert^2$, so it is of the order $\lvert h \rvert$. The cosine is this product divided by $\lvert g \rvert \lvert h \rvert$. It is of the order $1 / \lvert g \rvert$, about $1/\sqrt n$. For $n = 1{,}000$ this is $0.032$, and the angle is $90$ degrees up to a standard deviation of $1.8$ degrees. @sec:rvd-almost-orthogonal shows how many such directions exist.

These computations use the normal density. The next section keeps the result and replaces the normal law by any law of independent sub-Gaussian coordinates.

::: check chk:rvd-opening
1. For which thickness $t$ does the shell $1 - t < \lvert x \rvert \le 1$ have half of the volume of the unit ball in dimension $1{,}000$?
2. What is the most probable value of $\lvert g \rvert$ for $n = 2$? What is the most probable region of $g$ itself, for a fixed small area?
:::
