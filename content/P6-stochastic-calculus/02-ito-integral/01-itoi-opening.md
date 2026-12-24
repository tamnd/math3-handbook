---
title: "Three sums for one integral"
---

Take a partition $0 = t_0 < \dots < t_n = t$ of $[0, t]$, write $\Delta_k = B(t_{k+1}) - B(t_k)$, and let $m_k = (t_k + t_{k+1})/2$ be the time midpoint of the $k$-th interval. Three natural sums for $\int_0^t B \, dB$ read $B$ at the left end, at the midpoint and at the right end:
$$ L_n = \sum_{k=0}^{n-1} B(t_k) \Delta_k , \qquad M_n = \sum_{k=0}^{n-1} B(m_k) \Delta_k , \qquad R_n = \sum_{k=0}^{n-1} B(t_{k+1}) \Delta_k . $$
For a continuous function $g$ of finite variation, all three sums tend to the Stieltjes integral $\int_0^t g \, dg = g(t)^2/2 - g(0)^2/2$ (@def:bv-rs-integral): two such sums differ by at most the largest change of $g$ on an interval of the partition times the variation of $g$, which tends to $0$. For a Brownian path they have three different limits.

From $B(t_{k+1})^2 - B(t_k)^2 = 2 B(t_k) \Delta_k + \Delta_k^2$ and $R_n = L_n + \sum_k \Delta_k^2$,
$$ L_n = \frac{B_t^2 - \sum_k \Delta_k^2}{2} , \qquad R_n = \frac{B_t^2 + \sum_k \Delta_k^2}{2} . $$ {#eq:itoi-left-identity}
By @thm:brown-quadratic-variation, $\sum_k \Delta_k^2 \to t$ in $L^2$ as the mesh tends to $0$. So $L_n \to (B_t^2 - t)/2$ and $R_n \to (B_t^2 + t)/2$ in $L^2$. Their difference is the quadratic variation, which is $0$ for a function of finite variation and $t$ here; this is another form of @prop:bpth-infinite-variation.

For the midpoint sum, split each interval at $m_k$:
$$ B(m_k) \Delta_k = B(t_k)(B(m_k) - B(t_k)) + B(m_k)(B(t_{k+1}) - B(m_k)) + (B(m_k) - B(t_k))^2 . $$
The first two terms form the left sum over the partition refined by the midpoints, which tends to $(B_t^2 - t)/2$. The squares have the mean $\sum_k (t_{k+1} - t_k)/2 = t/2$ and the variance $\sum_k (t_{k+1} - t_k)^2/2$, which tends to $0$. So $M_n \to B_t^2/2$ in $L^2$:
$$ L_n \to \frac{B_t^2 - t}{2} , \qquad M_n \to \frac{B_t^2}{2} , \qquad R_n \to \frac{B_t^2 + t}{2} . $$ {#eq:itoi-three-limits}

Which limit should be the integral? The left one is a martingale (@prop:brown-martingales) with mean $0$. The reason is visible in the sum: $B(t_k)$ is known at the time $t_k$, and the increment $\Delta_k$ that follows is independent of $\mathcal{F}_{t_k}$ with mean $0$. So each term of $L_n$ has the conditional mean $0$ given $\mathcal{F}_{t_k}$, and $L_n$ is a martingale transform. In a game, $B(t_k)$ is a stake placed before the next increment is seen; the right sum places it after. The limit $B_t^2/2$ of the midpoint sums has mean $t/2$ and is not a martingale, but it obeys the rules of ordinary calculus. Itô's integral takes the left end, and Section 2.7 takes the midpoint again, as Stratonovich's integral.

The same choice appears in trading. Let $B$ model the price of a share, and let a trader hold $\xi_k$ shares over the interval $(t_k, t_{k+1}]$. The gain over that interval is $\xi_k \Delta_k$, and the total gain is $\sum_k \xi_k \Delta_k$. The trader chooses $\xi_k$ with the information at the time $t_k$, so $\xi_k$ is $\mathcal{F}_{t_k}$-measurable. A rule that used $B(t_{k+1})$ would trade on the future. So the gains are left sums, and as the trades become more frequent their limits are Itô integrals. With $\xi_k = B(t_k)$, the trader holds more shares when the price is high, and @eq:itoi-left-identity splits the gain $L_n$ into two parts: half the square of the final price, less half the sum of the squared increments. The second part does not go away as the trades become more frequent. It tends to $t/2$, and it is the cost of a rule that buys after each rise and sells after each fall. A trader who could see the price at the right end would gain $R_n$, and the advantage $R_n - L_n$ tends to $t$. Chapter 11 uses this model of a gain, with the price of a stock in the place of $B$.

::: example ex:itoi-three-sums (The three sums on one path)
The program `examples/P6/itointegral` samples one path on $2000$ equal steps of $[0, 1]$ and computes the three sums for $n = 10$, $100$ and $1000$ equal intervals. On this path $B_1 = -0.0520$, and the limits @eq:itoi-three-limits are $-0.4986$, $0.0014$ and $0.5014$.

| $n$ | $L_n$ | $M_n$ | $R_n$ |
| --- | --- | --- | --- |
| $10$ | $-0.2737$ | $-0.0719$ | $0.2764$ |
| $100$ | $-0.3900$ | $-0.0779$ | $0.3927$ |
| $1000$ | $-0.4802$ | $0.0216$ | $0.4829$ |

The gap $R_n - L_n = \sum_k \Delta_k^2$ approaches $1$, while $M_n$ approaches $B_1^2/2$ (@fig:itoi-three-sums). Over many paths, the sums have the means $0$, $1/2$ and $1$ for every $n$, and @exr:itoi-three-sums-mc finds their spreads.
:::

::: figure fig:itoi-three-sums {fig=p6-itoi-three-sums width=0.95}
(a) The path of @ex:itoi-three-sums on $[0, 1]$, with $B_1 = -0.0520$. (b) The left, middle and right sums against the number $n$ of intervals, for the divisors $n$ of $1000$ from $10$ on, with the three limits of @eq:itoi-three-limits as horizontal lines.
:::

The loop that computes the three sums reads the path at the left end, the midpoint and the right end of each interval:

```go file=examples/P6/itointegral/itointegral.go region=sums
for k := 0; k < n; k++ {
    lo, hi := b[k*m], b[(k+1)*m]
    d := hi - lo          // the increment B(t_{k+1}) - B(t_k)
    left += lo * d        // read at the left end t_k
    mid += b[k*m+m/2] * d // read at the time midpoint
    right += hi * d       // read at the right end t_{k+1}
}
```

::: check chk:itoi-opening
1. Find $\mathbb{E} R_n$ for a partition of $[0, t]$.
2. On a path with $B(0) = 0$, $B(1/2) = 1$ and $B(1) = 2$, compute the three sums for $n = 1$ on $[0, 1]$.
:::
