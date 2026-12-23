---
title: Computing a width
---

For most sets there is no formula for $w(T)$. But if $T$ is a finite set, then one sample of $g$ gives one value of $\sup_{t \in T} \langle g, t \rangle$ with a single pass over the points. The mean of many such values is near $w(T)$, and concentration gives the size of the error.

::: algorithm alg:gcp-width (The width of a finite set or of a polytope)
1. given points $t_1, \ldots, t_V \in \mathbb{R}^n$, a number $K$ of samples and $0 < \delta < 1$
2. set $c$ to the centre of the smallest box with sides parallel to the axes that holds all $t_i$
3. set $r = \max_i \lvert t_i - c \rvert$ and $s = 0$
4. repeat $K$ times
5. | draw a standard Gaussian vector $g$ in $\mathbb{R}^n$
6. | add $\max_i \langle g, t_i - c \rangle$ to $s$
7. return the estimate $s/K$ and the error bar $r \sqrt{2 \log(2/\delta)/K}$
:::

The points can be the vertices of a polytope, since its width is that of the set of vertices (@prop:gcp-width). The program does not store the $V$ values, and the cost is about $K V n$ multiplications.

::: proposition prop:gcp-error-bar (The error bar) {lean="none: rests on thm:lsi-herbst"}
With a probability of at least $1 - \delta$ the result of @alg:gcp-width satisfies $\lvert s/K - w(T) \rvert \le r \sqrt{2 \log(2/\delta)/K}$.
:::

::: proof
For $r = 0$ all points agree, and both sides are $0$. Let $r > 0$. The function $q(x) = \max_i \langle x, t_i - c \rangle$ is $r$-Lipschitz, and $\mathbb{E} q(g) = w(T)$ by rule 2 of @prop:gcp-width. The estimate is $\frac1K \sum_{k=1}^K q(x_k)$ as a function of $(x_1, \ldots, x_K) \in \mathbb{R}^{nK}$. A change of the $x_k$ by $z_k$ changes it by at most $\frac rK \sum_k \lvert z_k \rvert \le \frac r{\sqrt K} \big( \sum_k \lvert z_k \rvert^2 \big)^{1/2}$. So it is $\frac r{\sqrt K}$-Lipschitz. By @thm:lsi-herbst an error larger than $\eta$ has at most the probability $2 e^{-K \eta^2/(2 r^2)}$, and this is $\delta$ for the error bar.
:::

The error bar does not contain the number of points or the dimension. The table shows one run with $K = 10{,}000$ and $\delta = 0.01$ for each of four sets with a known width. The lower bound is @eq:gcp-separated for all points, with the smallest distance as $\varepsilon$. The upper bound is $r \sqrt{2 \log V}$ from @prop:gcp-width-table.

| Set | $V$ | Lower bound | $w(T)$ | Estimate | Error bar | Upper bound |
|---|---|---|---|---|---|---|
| Orthonormal basis of $\mathbb{R}^{10}$ | $10$ | $1.539$ | $1.539$ | $1.561$ | $0.051$ | $3.393$ |
| Vertices of the $\ell^1$ ball in $\mathbb{R}^{100}$ | $200$ | $2.746$ | $2.747$ | $2.745$ | $0.033$ | $3.255$ |
| Vertices of $[-1, 1]^{10}$ | $1{,}024$ | $4.594$ | $7.979$ | $7.980$ | $0.103$ | $11.774$ |
| Points of the circle with equal angles | $100$ | $0.111$ | $1.253$ | $1.262$ | $0.033$ | $3.035$ |

The first two lower bounds are good, since there all or nearly all distances of two points agree. The points on the circle have small and large distances. The smallest distance alone sees little of the set, and a lower bound from fewer points with a larger distance is better. For three of them with distances of at least $1.72$ it is $1.030$.

::: check chk:gcp-computing
1. How many samples does the error bar $0.01$ need for $r = 1$ and $\delta = 0.01$?
2. A program computes $\max_i \langle g, t_i \rangle$ without the centre $c$. Is the mean still $w(T)$? What happens to the error bar for points that are far from $0$?
:::
