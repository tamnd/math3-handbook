---
title: Brownian motion from Kolmogorov
---

Chapter 1 gives a process with the right laws, and the last section repairs its paths. Only a moment is missing. Let $Z \sim N(0, 1)$. Integration by parts gives $\mathbb{E}[Z^{2m}] = (2m - 1) \, \mathbb{E}[Z^{2m - 2}]$, so
$$ \mathbb{E}[Z^{2m}] = (2m - 1)!! = 1 \cdot 3 \cdot 5 \cdots (2m - 1) . $$ {#eq:bmc-double-factorial}
If $X_t - X_s \sim N(0, \lvert t - s \rvert)$, the increment has the law of $\lvert t - s \rvert^{1/2} Z$, and
$$ \mathbb{E} \lvert X_t - X_s \rvert^{2m} = (2m - 1)!! \, \lvert t - s \rvert^m . $$ {#eq:bmc-increment-moments}

::: theorem thm:bmc-existence (Existence of Brownian motion) {lean="none: a continuous Brownian motion needs the Kolmogorov-Chentsov theorem, and Mathlib has IsBrownianReal but no construction"}
There is a probability space with a Brownian motion $(B_t)_{t \ge 0}$ such that $B_0 = 0$ and every path is continuous.
:::

::: proof
The function $\min(s, t)$ is positive semidefinite on $[0, \infty)$ (@eq:brown-min-psd). So by @cor:kext-existence there is a Gaussian process $X$ with the mean $0$ and the covariance $\min(s, t)$. Its increments satisfy $\operatorname{Var}(X_t - X_s) = t + s - 2 \min(s, t) = \lvert t - s \rvert$. By @eq:bmc-increment-moments with $m = 2$,
$$ \mathbb{E} \lvert X_t - X_s \rvert^4 = 3 \lvert t - s \rvert^2 . $$ {#eq:bmc-fourth}
This is @eq:bmc-moment with $\alpha = 4$, $\beta = 1$ and $C_T = 3$. So @thm:bmc-kolmogorov-chentsov gives a modification $\tilde X$ with every path continuous. It has the same finite-dimensional laws as $X$, so it is a Brownian motion. In particular $\tilde X_0 = 0$ almost surely. Put $B_t = \tilde X_t - \tilde X_0$. This process is indistinguishable from $\tilde X$, it starts at $0$, and all its paths are continuous.
:::

The second moment is not enough: $\mathbb{E} \lvert X_t - X_s \rvert^2 = \lvert t - s \rvert$ has the exponent $1$, as for the Poisson process. The two processes have increments of the same variance at the rate $1$. The fourth moment tells them apart, since a rare jump of size $1$ keeps all its moments of the order $\lvert t - s \rvert$.

With $\alpha = 4$ and $\beta = 1$ the paths have the Hölder orders below $\frac14$. Higher moments do better.

::: corollary cor:bmc-holder (Hölder orders below 1/2) {lean="none: the proof rests on the Kolmogorov-Chentsov theorem, which is not in Lean yet"}
Let $B$ be a Brownian motion. Almost surely, for each $\gamma \in (0, \frac12)$ and each $T > 0$, the path of $B$ is Hölder continuous of order $\gamma$ on $[0, T]$.
:::

::: proof
Let $m \ge 2$. By @eq:bmc-increment-moments, @eq:bmc-moment holds with $\alpha = 2m$ and $\beta = m - 1$. So $B$ has a modification $\tilde B^{(m)}$ whose paths are Hölder continuous on each $[0, T]$ of each order below $\frac{m - 1}{2m} = \frac12 - \frac1{2m}$. Almost every path of $B$ is continuous. So by @prop:bmc-indistinguishable $B$ is indistinguishable from $\tilde B^{(m)}$, and there is an event $\Omega_m$ of probability $1$ on which the two paths are equal. On $\bigcap_{m \ge 2} \Omega_m$ the path of $B$ is Hölder continuous on $[0, T]$ of each order below $\frac12$, since $\frac12 - \frac{1}{2m} \to \frac12$.
:::

A program cannot check all pairs $s, t$ of a fine grid, but it can check the steps of all dyadic grids. By @eq:bmc-chain the number
$$ K_n(\gamma) = \max_{j \le n} 2^{j \gamma} M_j $$ {#eq:bmc-dyadic-quotient}
controls the Hölder quotient of the path on $D_n$, up to a factor that depends on $\gamma$ only. And $K_n(\gamma)$ is itself a maximum of Hölder quotients. @fig:bmc-holder shows it for one path.

::: figure fig:bmc-holder {fig=p4-bmc-holder width=1.0}
The dyadic Hölder quotient $K_n(\gamma)$ of one simulated path with $2^{20}$ steps, from numpy seed $2$, for the orders $\gamma = 0.4$, $0.5$ and $0.6$. For $\gamma = 0.4$ it keeps the value $2.38$ from $n = 3$ on. From $n = 4$ to $n = 20$ it grows from $2.93$ to $5.59$ for $\gamma = 0.5$, and from $3.61$ to $22.38$ for $\gamma = 0.6$.
:::

## Two constructions

This is the second construction of Brownian motion, after Lévy's. Lévy's is a sum of explicit functions with independent normal coefficients, and a program can follow it: each level fills in the midpoints of the last.

::: algorithm alg:bmc-levy (Lévy's midpoints) {lean="none: this library has only the covariances of one step, not the joint law"}
Given the values at the two ends of an interval of length $h$, the midpoint value is their mean plus an independent $N(0, h/4)$ variable. After $n$ levels the path is known at the times $k 2^{-n}$, with the exact joint law.

```go file=examples/P4/brownian/brownian.go region=levy
// LevyPath returns a Brownian path at the times k/2^n. Level j fills the
// midpoints of the intervals of length h = 2^(1-j): the mean of the two ends
// plus a normal variable with the variance h/4.
func LevyPath(rng *rand.Rand, n int) []float64 {
    size := 1 << n
    b := make([]float64, size+1)
    b[size] = rng.NormFloat64()
    for gap := size; gap > 1; gap /= 2 {
        sd := math.Sqrt(float64(gap)/float64(size)) / 2
        for k := 0; k < size; k += gap {
            b[k+gap/2] = (b[k]+b[k+gap])/2 + sd*rng.NormFloat64()
        }
    }
    return b
}
```
:::

The construction of this section gives no such recipe. In return it needs only the laws and a moment bound, so it works for every process of Section 10.8. The two processes have the same law on the space of continuous functions, since a law there is fixed by its finite-dimensional laws. This law is Wiener measure (@def:brown-wiener-measure).

::: check chk:bmc-existence
1. Find $\mathbb{E} \lvert B_t - B_s \rvert^6$, and the Hölder orders that it gives.
2. Which moment do you need to get the order $0.45$ from the Kolmogorov-Chentsov theorem?
3. Why may the proof of @cor:bmc-holder not take $m = \infty$ at once?
:::
