---
title: Nowhere monotone
---

P3 proves that almost every path has a derivative at no time (@thm:brown-nowhere-differentiable). A monotone function has a derivative at almost every time (@thm:ldiff-monotone), so almost no path is monotone on an interval. The zeros near time $0$ give a short direct proof, and they also locate the maxima.

::: proposition prop:bpth-nowhere-monotone (No interval of monotonicity) {lean="none: the proof needs a countable union over intervals with rational ends and the signs of the increments, a long argument that is not in Lean yet"}
Almost surely the path is monotone on no interval of positive length.
:::

::: proof
Let $r \ge 0$ be rational. By @cor:bpth-zeros-near-zero for the Brownian motion $(B_{r+t} - B_r)_{t \ge 0}$, almost surely each interval $(r, r + \varepsilon)$ contains times $u$ with $B_u > B_r$ and times $v$ with $B_v < B_r$. Almost surely this holds for all rational $r \ge 0$. An interval of positive length contains a rational $r$ in its interior. To the right of $r$ the path takes values on both sides of $B_r$, so it is not monotone.
:::

The rational times are countable, so one null event serves them all, and each interval meets one of them. The same idea works for local maxima. A time $t > 0$ is a local maximum of the path if $B_u \le B_t$ for all $u$ in an interval around $t$, and it is strict if $B_u < B_t$ for all $u \ne t$ in an interval around $t$.

::: proposition prop:bpth-local-maxima (Local maxima) {lean="none: the proof needs the laws of the maxima on disjoint intervals, which are not in Lean yet"}
Almost surely each local maximum of the path is strict, and the times of the local maxima are countable and dense in $[0, \infty)$. The same holds for the local minima.
:::

::: proof
For rational $0 \le a < b$ let $M_{a,b}$ be the maximum of $B$ on $[a, b]$.

*Dense.* Almost surely the path has values above $B_a$ at times right after $a$, as in the last proof. For the right end look at $R_u = B_b - B_{b-u}$, $0 \le u \le b$. For $u, v \le b$ its covariance is $b - (b - v) - (b - u) + \min(b - u, b - v) = \min(u, v)$, so it has the joint laws of a Brownian motion on $[0, b]$. The proof of @cor:bpth-zeros-near-zero uses only the values at rational times near $0$, so almost surely $R$ takes negative values at times arbitrarily close to $0$. This means that $B$ has values above $B_b$ right before $b$. So $M_{a,b}$ is attained inside $(a, b)$, and there the path has a local maximum. This holds almost surely for all rational $a < b$ at once.

*Strict.* Let $a < b < c < d$ be rational, $a \ge 0$. Then
$$ M_{c,d} - M_{a,b} = (M_{c,d} - B_c) + (B_c - B_b) + (B_b - M_{a,b}) . $$
The three terms are functions of the increments over $[c, d]$, $[b, c]$ and $[a, b]$, so they are independent. The middle one has a normal law with a positive variance. A sum of independent variables has no atoms if one of them has none, so $\mathbb{P}(M_{a,b} = M_{c,d}) = 0$. Almost surely $M_{a,b} \ne M_{c,d}$ for all such rational times.

Take a path with this property, and suppose that $t$ is a local maximum that is not strict. Then there are $\eta \in (0, t)$ and $u \ne t$ with $\lvert u - t \rvert < \eta$, $B_u = B_t$, and $B_v \le B_t$ for $\lvert v - t \rvert < \eta$. Choose rational $a < b < c < d$ in $(t - \eta, t + \eta)$ such that $[a, b]$ contains the smaller one of $u, t$ and $[c, d]$ the larger one. Then $M_{a,b} = B_t = M_{c,d}$, a contradiction.

*Countable.* For a strict local maximum $t$ choose rational $a < t < b$ such that $B_u < B_t$ for all $u \ne t$ in $[a, b]$. The pair $(a, b)$ determines $t$, and there are countably many pairs. The process $-B$ gives the claims for the minima.
:::

On a grid, an inner time is a local maximum if the step before it is positive and the step after it negative. This has the probability $\frac14$, so a grid of $n$ steps has $(n - 1)/4$ local maxima on average. @fig:bpth-local-maxima shows two grids.

::: figure fig:bpth-local-maxima {fig=p4-bpth-local-maxima width=1.0 panels=2}
The local maxima of a simulated path on two grids, from numpy seed $4$. A dot marks a grid time whose value is larger than those of its two neighbours. (a) The grid of mesh $2^{-5}$ has $8$ of them. (b) The grid of mesh $2^{-9}$ has $134$, about a quarter of its $511$ inner times.
:::

::: example ex:bpth-exceptional (Times where the iterated logarithm fails)
Fix a time $s > 0$. By @cor:bpth-local-lil the upper limit of $(B_{s+h} - B_s) / \sqrt{2 h \log \log(1/h)}$ is $1$ almost surely. So $s$ is almost surely no local maximum. But almost every path has local maxima, and at each of them the quotient is at most $0$ for small $h$. So there are random times at which the law fails, and they lie dense. The null event of the corollary depends on $s$, and the union of these null events over all $s > 0$ contains almost every path.
:::

This example shows what the rational times can do and what they cannot. A property of intervals passes from countably many intervals to all of them. A property that holds almost surely at each single time need not hold at all times.

::: check chk:bpth-nowhere
1. Is the maximum of $B$ on $[0, 1]$ attained at one time only, almost surely?
2. Why is the sum of independent variables without atoms if one of them has the law $N(0, \sigma^2)$ with $\sigma > 0$?
3. At how many times in $[0, 1]$ is the minimum of $B$ attained, almost surely? Answer the same question for $\lvert B \rvert$.
:::
