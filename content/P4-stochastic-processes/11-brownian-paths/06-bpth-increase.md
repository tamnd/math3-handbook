---
title: Points of increase
---

A path rises on no interval. Could it have a single time at which it passes from lower to higher values?

::: definition def:bpth-point-of-increase (Point of increase)
A time $t > 0$ is a **point of increase** of a function $f \colon [0, \infty) \to \mathbb{R}$ if there is an $\varepsilon \in (0, t]$ with
$$ f(u) \le f(t) \text{ for } u \in [t - \varepsilon, t] \qquad \text{and} \qquad f(t) \le f(v) \text{ for } v \in [t, t + \varepsilon] . $$
:::

A fixed time $t > 0$ is almost surely no point of increase of $B$, since values below $B_t$ occur right after $t$. As in @ex:bpth-exceptional, this does not exclude random points of increase. The last section does not exclude them either.

::: example ex:bpth-one-point (Nowhere monotone with a point of increase)
Take a path of $B$ as in @prop:bpth-nowhere-monotone, and let $f(1 + t) = \lvert B_t \rvert$ for $t \ge 0$ and $f(1 - t) = - \lvert B_t \rvert$ for $0 \le t \le 1$. The function $f$ is continuous, and $1$ is a point of increase. But $f$ is monotone on no interval: each interval contains a smaller one on which $B$ has no zero, and there $\lvert B \rvert$ is $B$ or $-B$. So a proof must use more than the absence of monotone intervals.
:::

::: proposition prop:bpth-no-increase (No points of increase)
Almost surely the path of a Brownian motion has no point of increase.
:::

This is a theorem of Dvoretzky, Erdős and Kakutani [@dvoretzky1961]. The rest of this section gives an outline of a proof by random walks [@morters2010, Section 5.2]. It is not a complete proof. @exr:bpth-dvoretzky1961 fills in the steps for the walk and grants one fact on Brownian motion.

On a grid of $n$ steps look at the values $S_k = B_{k/n}$. Call $k$ a point of increase of $S_0, \ldots, S_n$ if $S_i \le S_k$ for all $i \le k$ and $S_k \le S_j$ for all $j \ge k$. The first idea is to count these points on average. The average does not tend to $0$.

::: lemma lem:bpth-one-on-average (One point of increase on average)
Let $S_0 = 0$ and let $S_k$ be a sum of $k$ independent $N(0, \sigma^2)$ steps, $\sigma > 0$. For each $n$ the expected number of points of increase of $S_0, \ldots, S_n$ is $1$.
:::

::: proof
Let $A_k = \{S_i \le S_k \text{ for } i \le k\}$ and $C_k = \{S_j \ge S_k \text{ for } j \ge k\}$. They depend on disjoint sets of steps, so $k$ is a point of increase with the probability $\mathbb{P}(A_k) \, \mathbb{P}(C_k)$. The steps are symmetric, so $\mathbb{P}(C_k) = \mathbb{P}(S_j \le S_k \text{ for } j \ge k)$. The product is therefore the probability that the maximum of $S_0, \ldots, S_n$ is attained at $k$. Almost surely the maximum is attained at exactly one $k$, since no two values are equal. So the probabilities add up to $1$.
:::

So a count on average proves nothing. The second idea is that points of increase come in groups. Suppose that the walk has one, and let $k$ be the first one. After $k$ the walk is a walk that stays above $S_k$. A later time $l$ is a point of increase too, if the walk stays below $S_l$ from $k$ to $l$, and above $S_l$ after $l$. The conditional probability of this is at least a constant times $1/(l - k)$. So once there is one point of increase in the first half, there are at least $c \log n$ of them on average. As the average over all walks is $1$, the probability of a point of increase in the first half is at most $1/(c \log n)$. The second half is similar by time reversal. So a walk of $n$ steps has a point of increase with a probability of at most $C / \log n$.

The third idea carries this over to $B$. Between two grid times a point of increase of the path need not give one of the grid values. For this reason the proof looks at $B$ at the successive times at which it has moved by a small $r > 0$. These values form a simple random walk, and a point of increase of $B$ gives a point of increase of the walk. As $r \downarrow 0$ the number of steps tends to infinity and the bound $C / \log n$ to $0$.

::: figure fig:bpth-increase {fig=p4-bpth-increase width=1.0 panels=2}
A simulated path from numpy seed $SEEDI$ on $[0, 1]$. (a) On the grid of mesh $2^{-5}$ the marked time $TINC$ is a point of increase of the $33$ values: no earlier one is higher, and no later one is lower. (b) On the grid of mesh $2^{-12}$ it is none. The path is above the dashed level before the marked time and below it afterwards, in the shaded parts. This finer grid has no point of increase at all.
:::

@fig:bpth-increase shows a point of increase on a coarse grid that is lost on a finer one. The bound $C / \log n$ is small only for huge $n$, so such pictures are common in simulations.

::: check chk:bpth-increase
1. Is a strict local minimum of $f$ a point of increase? Is $t = 1$ one for $f(t) = (t - 1)^3$?
2. What is the expected number of points of decrease of the walk $S_0, \ldots, S_n$?
3. Give the walk with $n = 1$, and check @lem:bpth-one-on-average for it.
:::
