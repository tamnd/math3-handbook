---
title: The exchange method
---

## The best approximation on $n + 1$ points

Let $V$ be a Haar space of dimension $n$ on $K = [a, b]$, and let $f \in C[a, b]$ with $f \notin V$. We know that the best approximation has an alternation $x_0 < \dots < x_n$, but we do not know the points. So we begin with any points, and we improve them.

::: lemma lem:chba-leveled (The leveled error) {lean="none: Mathlib has no exchange method; the lemma comes with the Lean file of the volume"}
Let $x_0 < \dots < x_n$ be points of $[a, b]$, with the weights $c_i$ of @lem:chba-weights and $c_0 > 0$. There are exactly one $p \in V$ and one $h \in \mathbb{R}$ with
$$ f(x_i) - p(x_i) = (-1)^i \, h \qquad (0 \le i \le n) , \qquad \text{and} \quad h = \frac{\sum_i c_i f(x_i)}{\sum_i |c_i|} . $$ {#eq:chba-leveled}
Moreover $|h| \le \operatorname{dist}(f, V)$.
:::

::: proof
These are $n + 1$ linear equations for the $n$ coefficients of $p$ and for $h$. We multiply equation $i$ by $c_i$ and add. Since $(-1)^i c_i = |c_i|$, the sum is $\sum c_i f(x_i) = h \sum |c_i|$. So $h$ is determined, and then $p$ is the interpolation of the values $f(x_i) - (-1)^i h$ at $x_1, \dots, x_n$. The equations have at most one solution for each right side, so they have exactly one. The bound is @prop:chba-lower-bound.
:::

We call $|h|$ the *level* of the points. The function $p$ is the best approximation of $f$ on the finite set $\{x_0, \dots, x_n\}$. If the error $e = f - p$ is nowhere larger than $|h|$, then $p$ is the best approximation on $[a, b]$ by @thm:chba-alternation. Otherwise the point with the largest error is the right one to put in. The **exchange method** repeats this step.

::: algorithm alg:chba-exchange (The exchange method with one point)
Input: $f \in C[a, b]$ with $f \notin V$, points $x_0 < \dots < x_n$ and a tolerance $\tau \ge 0$. Output: $p \in V$ with the bounds $|h| \le \operatorname{dist}(f, V) \le M$.

1. Find $p$ and $h$ from @eq:chba-leveled, and let $e = f - p$.
2. Find a point $t \in [a, b]$ with $|e(t)| = M = \lVert e \rVert$. Stop if $M \le (1 + \tau) |h|$.
3. Put $t$ into the set of points and take one point out:
   - if $x_j < t < x_{j+1}$, take out the one of $x_j$, $x_{j+1}$ where $e$ has the sign of $e(t)$;
   - if $t < x_0$, take out $x_0$ if $e(x_0)$ has the sign of $e(t)$, and $x_n$ if not;
   - if $t > x_n$, take out $x_n$ if $e(x_n)$ has the sign of $e(t)$, and $x_0$ if not.
4. Number the new points in order, and go to step 1.

If $h = 0$, use $(-1)^i$ as the sign of $e$ at $x_i$ in step 3.
:::

After step 3 the error $e$ of the old $p$ has alternate signs at the new points if $h \ne 0$. For $h = 0$ it is 0 at the $n$ old points. Its absolute value is $|h|$ at $n$ of the new points, and it is $M > |h|$ at $t$. @fig:chba-exchange shows two steps.

::: figure fig:chba-exchange {fig=n23-chba-exchange width=1}
Two steps of the exchange method for $e^x$ and polynomials of degree 2, with the start $-1$, $-\frac13$, $\frac13$, $1$. Dots mark the current points, and the dashed lines the current levels. (a) The first error has the level $0.0391$, and its largest absolute value is $0.0525$ at $0.5585$ (square). The point $\frac13$ goes. (b) The second error has the level $0.0443$ and the largest absolute value $0.0466$ at $-0.4355$ (square). The point $-\frac13$ goes.
:::

The next listing is step 3 in Go. The slice `x` has the points, and `positive` is the sign of the error at `t`.

```go file=examples/N23/bestapprox/exchange.go region=exchange
n := len(x) - 1
same := func(i int) bool { // does the error have the same sign at x[i] and at t?
    return (i%2 == 0) == (positive == (level >= 0))
}
j := sort.SearchFloat64s(x, t) // x[j-1] < t <= x[j]
switch {
case j == 0 && !same(0):
    copy(x[1:], x[:n]) // the last point goes
    x[0] = t
case j == n+1 && !same(n):
    copy(x[:n], x[1:]) // the first point goes
    x[n] = t
case j <= n && same(j):
    x[j] = t
default:
    x[j-1] = t
}
```

## Why it converges

The new level is a mean of the numbers $|h|$ and $M$. So it is larger than the old one. To see how much larger, we need a lower bound for the weight of the new point.

::: theorem thm:chba-exchange (Convergence of the exchange method) {lean="none: Mathlib has no exchange method; the proof comes with the Lean file of the volume"}
Let $V$ be a Haar space of dimension $n$ on $[a, b]$, let $f \in C[a, b]$ with $f \notin V$, and let $d = \operatorname{dist}(f, V)$ and $p^* = Pf$. Run @alg:chba-exchange with $\tau = 0$ from any points. Let $p_k$ and $|h_k|$ be the approximation and the level in step $k = 0, 1, 2, \dots$, and let $M_k = \lVert f - p_k \rVert$. Then $|h_k| \le d \le M_k$. Either the method stops with $p_k = p^*$, or the levels increase strictly, and there are numbers $C$ and $q < 1$, which depend on $f$, $V$ and the first points, with
$$ d - |h_k| \le C q^k , \qquad M_k - d \le C q^k , \qquad \lVert p_k - p^* \rVert \le C q^k \qquad (k \ge 0) . $$
:::

::: proof
The bounds $|h_k| \le d \le M_k$ are @lem:chba-leveled and the definition of $d$. If the method stops, then $|h_k| = d = M_k$, and $p_k = p^*$ by @thm:chba-haar. Let it not stop.

*Step 1: the new level is a mean.* Let $c_i$ be the weights of the points of step $k + 1$, and let $\theta_k = |c_j| / \sum |c_i|$ for the index $j$ of the new point $t$. For $e = f - p_k$ we have $\sum c_i f(x_i) = \sum c_i e(x_i)$ at the new points. All terms $c_i e(x_i)$ have the same sign or are 0, because both factors have alternate signs, or $e(x_i) = 0$ if $h_k = 0$. So @eq:chba-leveled gives
$$ |h_{k+1}| = \frac{\sum_i |c_i| \, |e(x_i)|}{\sum_i |c_i|} = (1 - \theta_k) \, |h_k| + \theta_k \, M_k . $$ {#eq:chba-new-level}
Since $M_k > |h_k|$ and $\theta_k > 0$, the levels increase strictly. In particular $|h_k| \ge \eta$ for all $k \ge 1$, with $\eta = |h_1| > 0$.

*Step 2: the points stay apart.* There is a $\delta > 0$ such that points with a level of at least $\eta$ satisfy $x_{i+1} - x_i \ge \delta$ for all $i$. If not, there are such points $x_0^{(m)} < \dots < x_n^{(m)}$ for $m = 1, 2, \dots$ with some difference tending to 0. By the compactness of $[a, b]^{n+1}$ we may assume that $x_i^{(m)} \to y_i$ for each $i$. Among $y_0, \dots, y_n$ there are at most $n$ different points. So there is a $v \in V$ with $v(y_i) = f(y_i)$ for all $i$ (@lem:chba-interpolation). By @eq:chba-weights we may replace $f$ by $f - v$ in the formula for $h$, so the level of the points is at most $\max_i |(f - v)(x_i^{(m)})|$. This tends to $\max_i |(f - v)(y_i)| = 0$, a contradiction to $\eta > 0$.

*Step 3: the weights stay away from 0.* Let $v_1, \dots, v_n$ be a basis of $V$, and let $D_i$ be the determinant of the $n$ rows $(v_1(x_l), \dots, v_n(x_l))$ with $l \ne i$. The numbers $c_i = (-1)^i D_i$ solve @eq:chba-weights: the sum for $v = v_j$ is the expansion of a determinant of order $n + 1$ with two equal columns. By @lem:chba-interpolation $D_i \ne 0$. So $|c_i| / \sum_l |c_l| = |D_i| / \sum_l |D_l|$ is a continuous positive function of the points. The set of all $a \le x_0 \le \dots \le x_n \le b$ with $x_{i+1} - x_i \ge \delta$ is compact. So these functions have a least value $\theta > 0$ on it. By step 2, $\theta_k \ge \theta$ for all $k \ge 0$, since the points of step $k + 1$ have a level of at least $\eta$.

*Step 4: the rate.* Since $M_k \ge d$, @eq:chba-new-level gives $|h_{k+1}| - |h_k| \ge \theta (d - |h_k|)$, that is,
$$ d - |h_{k+1}| \le (1 - \theta) \, (d - |h_k|) . $$
Let $q = 1 - \theta$. Then $d - |h_k| \le d \, q^k$. Again by @eq:chba-new-level,
$$ M_k - d \le M_k - |h_k| = \frac{|h_{k+1}| - |h_k|}{\theta_k} \le \frac{d - |h_k|}{\theta} \le \frac{d}{\theta} \, q^k . $$
Finally $\gamma \lVert p_k - p^* \rVert \le M_k - d$ with the number $\gamma$ of $f$ (@thm:chba-strong). So the three bounds hold with a common $C$. Here $q < 1$, and $q > 0$ because the other weights are positive too.
:::

The proof shows more than convergence. Each step gives the two bounds $|h_k| \le d \le M_k$, so the method says itself how far it is from the best. The same method and proof work for a Haar space on a circle. There a new point always lies between two neighbors, so the two other cases of step 3 do not occur.

::: example ex:chba-exchange-steps (Five steps for $e^x$)
Let $V = \mathcal{P}_2$, with the start $-1$, $-\frac13$, $\frac13$, $1$. In each row $t$ is the point with the largest error.

| $k$ | points | $\lvert h_k \rvert$ | $M_k$ | $t$ |
| --- | --- | --- | --- | --- |
| 0 | $-1$, $-0.333333$, $0.333333$, $1$ | $0.0391449$ | $0.0525322$ | $0.558493$ |
| 1 | $-1$, $-0.333333$, $0.558493$, $1$ | $0.0443125$ | $0.0466167$ | $-0.435475$ |
| 2 | $-1$, $-0.435475$, $0.558493$, $1$ | $0.0450170$ | $0.0450177$ | $0.560058$ |
| 3 | $-1$, $-0.435475$, $0.560058$, $1$ | $0.0450172$ | $0.0450177$ | $-0.436958$ |
| 4 | $-1$, $-0.436958$, $0.560058$, $1$ | $0.0450174$ | $0.0450174$ | |

In step 4 the two bounds differ by less than $10^{-13}$. The method gains much more than a constant factor when both inner points have moved once. For smooth $f$ this is usual. The theorem gives a guarantee for all continuous $f$.
:::

::: pitfall pit:chba-exchange-signs (Take out the right point)
The new point $t$ must replace a point where the error has the *same* sign. If one takes out the nearest point without a look at the signs, the error of the old $p$ need not alternate at the new points. Then @eq:chba-new-level fails, and the level can fall. In step 1 of @ex:chba-exchange-steps the right choice is to take out $-\frac13$. If $-1$ goes instead, the next level is only $0.0112$.
:::

Programs often exchange all points at once: they take one extreme point from each piece on which the error has one sign. If there are more than $n + 1$ pieces, they keep $n + 1$ successive ones, with the largest error among them. This is the step in @alg:sw-remez. @eq:chba-new-level then has a mean of $n + 1$ numbers, all at least $|h_k|$ and one of them $M_k$. So the theorem holds for this form too, with the same proof, if the first level is not 0. For $e^x$ and $\mathcal{P}_2$, with the start $-1$, $-\frac12$, $\frac12$, $1$, the levels are $0.0443369$, $0.0450171$ and $0.0450174$.

::: check chk:chba-exchange
1. The current points are $x_0 < x_1 < x_2$ with the errors $h$, $-h$, $h$ for an $h > 0$. The largest error is at $t < x_0$, and it is negative there. Which point goes?
2. In a step the level is $0.10$ and the largest error is $0.16$. What do you know about the distance $d$?
3. Can the first level be 0? What happens in the next step?
:::
