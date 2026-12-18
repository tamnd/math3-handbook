---
title: Period doubling
---

At $\mu = 3$ the fixed point $p_\mu$ loses its stability, and the cobweb of @fig:logi-cobwebs settles on a cycle of period $2$ instead. This section follows the cycle from its birth until it loses its stability in turn, and then the whole sequence of such events, which ends at $\mu_\infty = 3.5699$.

## The birth of the 2-cycle

@ex:orb-logistic-two-cycle found the $2$-cycle of $f_\mu$ and its multiplier. We collect what it gives.

::: proposition prop:logi-two-cycle (The 2-cycle)
For $\mu > 3$ the logistic map $f_\mu$ has exactly one cycle of prime period $2$,
$$ q_{1,2} = \frac{(\mu + 1) \mp \sqrt{(\mu + 1)(\mu - 3)}}{2\mu} , $$
with $0 < q_1 < p_\mu < q_2 < 1$. Its multiplier is $4 + 2\mu - \mu^2 = 5 - (\mu - 1)^2$. The cycle attracts for $3 < \mu < 1 + \sqrt6$ and repels for $\mu > 1 + \sqrt6$, and $q_1, q_2 \to p_3 = \frac23$ as $\mu \to 3$.
:::

::: proof
The fixed points of $f_\mu^2$ are the roots of a polynomial of degree $4$, and by @ex:orb-logistic-two-cycle they are $0$, $p_\mu$, $q_1$ and $q_2$. For $\mu > 3$ the numbers $q_1 < q_2$ are real and distinct, and they differ from $0$ and $p_\mu$, since a fixed point of $f_\mu$ is not swapped with another point. So $\{ q_1, q_2 \}$ is the only $2$-cycle. Both points are positive, since their sum and product are. The inequality $q_2 < 1$ means $\sqrt{(\mu + 1)(\mu - 3)} < \mu - 1$, which holds since $(\mu + 1)(\mu - 3) = (\mu - 1)^2 - 4$.

By @eq:logi-above-diagonal, $f_\mu(x) > x$ on $(0, p_\mu)$ and $f_\mu(x) < x$ on $(p_\mu, 1)$. If both $q_1$ and $q_2$ were less than $p_\mu$, we would get $q_2 = f_\mu(q_1) > q_1$ and $q_1 = f_\mu(q_2) > q_2$, which is impossible. The same argument excludes the case where both exceed $p_\mu$. The multiplier was computed in @ex:orb-logistic-two-cycle. It lies in $(-1, 1)$ exactly when $4 < (\mu - 1)^2 < 6$, that is, for $3 < \mu < 1 + \sqrt6$, and it is less than $-1$ for $\mu > 1 + \sqrt6$. The last claim follows from the formula, since the root vanishes at $\mu = 3$.
:::

@fig:logi-two-cycle shows the birth. The slope of $f_\mu^2$ at $p_\mu$ is $(2 - \mu)^2$, by @eq:orb-cycle-derivative. It is less than $1$ for $1 < \mu < 3$ and greater than $1$ for $\mu > 3$. As it passes $1$, the graph of $f_\mu^2$ turns about $p_\mu$, and two new crossings with the diagonal appear on both sides of $p_\mu$. They are the points of the $2$-cycle. The fixed point hands its stability over to the cycle: it repels after $\mu = 3$, and the cycle attracts. Chapter 5 studies this bifurcation, the flip, in an arbitrary family of maps; it occurs when a multiplier passes through $-1$.

::: figure fig:logi-two-cycle {fig=n10-logi-two-cycle panels=2 width=1.0}
The birth of the $2$-cycle. (a) The graph of $f_\mu^2$ near $p_\mu$ for $\mu = 2.8$, $3$ and $3.2$, with the diagonal (dashed). Its slope at $p_\mu$ is $(2 - \mu)^2$, which is less than $1$, equal to $1$ and greater than $1$. At $\mu = 3.2$ the graph crosses the diagonal at $q_1 < p_\mu < q_2$. (b) The fixed point $p_\mu$ and the $2$-cycle $q_1, q_2$ against $\mu$, solid where they attract and dashed where they repel. The ticks mark $3$ and $1 + \sqrt6$.
:::

## The cascade

At $\mu_2 = 1 + \sqrt6$ the multiplier of the $2$-cycle passes through $-1$, and the story repeats for $f_\mu^2$. Each point $q_j$ of the cycle is a fixed point of $f_\mu^2$ whose multiplier passes through $-1$. Near $q_j$ the graph of $f_\mu^2$ turns as the graph of $f_\mu$ did near $p_\mu$, and a $2$-cycle of $f_\mu^2$ appears around $q_j$. Together they form a cycle of $f_\mu$ of prime period $4$, which attracts while the $2$-cycle repels. Numerically, the $4$-cycle loses its stability at $\mu_3 = 3.544090$, where an attracting cycle of period $8$ appears, and so on.

This sequence is the **period-doubling cascade** of the logistic family: a sequence $\mu_1 < \mu_2 < \mu_3 < \cdots$ of parameters such that for $\mu_n < \mu < \mu_{n+1}$ the map $f_\mu$ has an attracting cycle of period $2^n$. This cycle is born at $\mu_n$ from the cycle of period $2^{n-1}$, when the multiplier of that cycle passes through $-1$. The first values are

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\mu_n$ | $3$ | $3.449490$ | $3.544090$ | $3.564407$ | $3.568759$ | $3.569692$ |

and they converge to
$$ \mu_\infty = 3.5699456\ldots . $$ {#eq:logi-mu-infinity}
The gaps $\mu_{n+1} - \mu_n$ shrink by factors $4.75$, $4.66$, $4.67$, $4.67$. @sec:logi-feigenbaum explains these factors. At $\mu_\infty$ the map has cycles of every period $2^n$, all repelling, and no other cycles. Beyond $\mu_\infty$ the attractor of @fig:logi-opening fills bands of the interval, and the orbit of $\frac12$ shows no period. The bands are interrupted by windows, where a cycle of another period attracts. The widest window, of period three, is the subject of @sec:logi-li-yorke.

## Computing the bifurcation diagram

A bifurcation diagram, as for the equations of N4, plots the attractor against the parameter. For a map we compute it by following one orbit, dropping its beginning, and recording what is left. Which orbit to follow? @sec:logi-schwarzian proves that if $f_\mu$ has an attracting cycle, then the orbit of the critical point $\frac12$ tends to it, and that there is at most one such cycle. So the orbit of $\frac12$ suffices.

::: algorithm alg:logi-diagram (The attractor of the logistic map)
1. input: a parameter $\mu$, a length $T$ of transient, a largest period $P$, a number $N$ of samples and a tolerance $\varepsilon$
2. $x \leftarrow \frac12$; repeat $T$ times: $x \leftarrow f_\mu(x)$
3. $y \leftarrow x$; for $p = 1, \ldots, P$: $y \leftarrow f_\mu(y)$; if $|y - x| < \varepsilon$, return the $p$ points $y, f_\mu(y), \ldots, f_\mu^{p-1}(y)$ in increasing order and the period $p$
4. return the next $N$ points of the orbit and the period $0$
:::

Step 3 detects a cycle when the orbit has come within $\varepsilon$ of it, and then it returns the least period $p$ with $|f_\mu^p(x) - x| < \varepsilon$. The function `Attractor` of the Go package `logistic` follows the algorithm.

```go file=examples/N10/logistic/logistic.go region=diagram
x := 0.5
for k := 0; k < transient; k++ {
    x = F(mu, x)
}
y := x
for p := 1; p <= maxPeriod; p++ {
    y = F(mu, y)
    if math.Abs(y-x) < tol {
        pts := make([]float64, p)
        for i := range pts {
            pts[i] = y
            y = F(mu, y)
        }
        sort.Float64s(pts)
        return pts, p
    }
}
pts := make([]float64, samples)
for i := range pts {
    x = F(mu, x)
    pts[i] = x
}
return pts, 0
```

The tests run it with $T = 5000$, $P = 64$ and $\varepsilon = 10^{-9}$. They find the periods $1$, $2$, $4$ and $8$ at $\mu = 2.5$, $3.2$, $3.5$ and $3.55$, the periods $3$ and $5$ at $\mu = 3.83$ and $3.74$, and no period at $\mu = 3.9$. @fig:logi-opening follows the same orbits at $260$ values of $\mu$, with a transient of $1000$. It uses $5000$ samples in place of a detected period, and shades the cells of a grid by the number of samples that fall in them.

::: pitfall pit:logi-near-flip
Near a flip the attracting cycle has a multiplier close to $-1$ before it, and the new cycle has a multiplier close to $1$ after it. So the orbits approach the cycle slowly, and a transient of fixed length may not be enough. At $\mu = 3.45$, slightly above $\mu_2$, the $4$-cycle has the multiplier $0.99$. After $T = 1000$ steps from $\frac12$ the point $x$ has $|f_\mu^4(x) - x| = 3 \cdot 10^{-6}$, far above $\varepsilon = 10^{-9}$. The algorithm then reports no period, though an attracting cycle exists. Near $\mu_n$ the diagram shows a branch that is thicker than the cycle.
:::

::: check chk:logi-period-doubling
1. Compute the $2$-cycle of $f_\mu$ for $\mu = 1 + \sqrt5$, and its multiplier.
2. What is the multiplier of the $2$-cycle at $\mu = 1 + \sqrt6$, and what happens to the cycle there?
3. At $\mu = 3.5$ the orbit of $\frac12$ tends to a $4$-cycle. Does $f_{3.5}$ have a $2$-cycle, and does it attract?
:::
