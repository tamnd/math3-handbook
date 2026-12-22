---
title: Rates that change with time
---

The file of British coal mining disasters has the dates of the $191$ explosions between $1851$ and $1962$ that killed ten or more men [@jarrett1979; @canty2025]. Of these, $125$ came in the first $40$ years and $66$ in the last $72$. A constant rate does not describe this. We need a rate $\lambda(t)$ that depends on the time.

Let $\lambda \colon [0, \infty) \to [0, \infty)$ be measurable, with $m(t) = \int_0^t \lambda(s) \, ds < \infty$ for each $t$. A Poisson point process on $[0, \infty)$ with the intensity $\lambda(t) \, dt$ is a **nonhomogeneous Poisson process** with the rate function $\lambda$. The number of points in $(s, t]$ has the law $\operatorname{Poisson}(m(t) - m(s))$. The points have distinct times, since the intensity has no atoms.

## Change of time

::: proposition prop:ppp-time-change (Time change)
Let $m(\infty) = \lim_{t \to \infty} m(t) \in [0, \infty]$.

1. Let $(M_t)_{t \ge 0}$ be a Poisson process of rate $1$. Then $N_t = M_{m(t)}$ counts, almost surely for all $t$, the points up to $t$ of a nonhomogeneous Poisson process with the rate function $\lambda$.
2. Let $T_1 < T_2 < \cdots$ be the points of a nonhomogeneous Poisson process with the rate function $\lambda$. Then $m(T_1), m(T_2), \ldots$ are the points of a homogeneous Poisson process of rate $1$ on $[0, m(\infty))$.
:::

::: proof
The function $m$ is continuous and increasing, with $m(0) = 0$.

1. Let $Y_1 < Y_2 < \cdots$ be the arrival times of $(M_t)$. By @ex:ppp-line and @prop:ppp-restriction, those in $(0, m(\infty))$ form a Poisson point process with Lebesgue measure as the intensity. For $0 < y < m(\infty)$ let $g(y) = \min\{t : m(t) \ge y\}$. The minimum exists since $m$ is continuous. Then $g(y) \le t$ if and only if $y \le m(t)$. So the image of Lebesgue measure on $(0, m(\infty))$ under $g$ gives $[0, t]$ the mass $m(t)$. The sets $[0, t]$ form a π-system, so the image is $\lambda(s) \, ds$ by N6, @prop:salg-sigma-finite-uniqueness. By @thm:ppp-mapping the points $g(Y_i)$ form a Poisson point process with the intensity $\lambda(s) \, ds$. The number of $i$ with $g(Y_i) \le t$ is the number with $Y_i \le m(t)$, which is $M_{m(t)}$. The null event that some $Y_i$ is equal to $m(\infty)$ is left out.

2. For $0 \le y < m(\infty)$ let $t$ be the largest number with $m(t) = y$. Then $\{s : m(s) \le y\} = [0, t]$, and its mass is $m(t) = y$. So the image of $\lambda(s) \, ds$ under $m$ is Lebesgue measure on $[0, m(\infty))$, and @thm:ppp-mapping gives the claim. The function $m$ keeps the order of the points, and the images are distinct almost surely.
:::

So a nonhomogeneous process is a homogeneous one seen on a clock that runs at the speed $\lambda(t)$. Part 1 gives a second sampler besides @alg:ppp-thin, and part 2 gives a check of a model: after the time change with a correct $m$, the gaps are independent with the law $\operatorname{Exp}(1)$.

## The likelihood

Let the process be observed on a window $[a, b)$, with the points $x_1 < \cdots < x_n$, and let $m = \int_a^b \lambda(s) \, ds$. By @prop:ppp-conditional, given the number $n$ the points are $n$ independent draws from the density $\lambda / m$, in increasing order. So the ordered points have the density
$$ e^{-m} \frac{m^n}{n!} \cdot n! \prod_{i=1}^{n} \frac{\lambda(x_i)}{m} = e^{-m} \prod_{i=1}^{n} \lambda(x_i) , $$ {#eq:ppp-likelihood}
with the factor $\mathbb{P}(N = n)$ included. A fit chooses the rate function in a family that makes @eq:ppp-likelihood largest for the observed points. This is the method of maximum likelihood.

For the constant rate $r$ the logarithm is $n \ln r - r (b - a)$, with the largest value at $r = n/(b - a)$. For a rate with the value $r_1$ before a time $c$ and $r_2$ from $c$ on, let $n_1$ and $n_2$ be the numbers of points before and after $c$. For a fixed $c$ the best rates are $r_1 = n_1/(c - a)$ and $r_2 = n_2/(b - c)$, and the logarithm is then
$$ \ell(c) = n_1 \ln \frac{n_1}{c - a} + n_2 \ln \frac{n_2}{b - c} - n . $$ {#eq:ppp-profile}
Between two neighbouring points $n_1$ and $n_2$ do not change, and $\ell$ is convex in $c$, since $-\ln$ is convex. So its largest value lies at an end of the gap, and we have to try only the points $x_i$, once with $x_i$ counted before the change and once after.

::: algorithm alg:ppp-changepoint (Fitting a rate with one change)
```go file=examples/P4/pointproc/pointproc.go region=changepoint
// TwoLevel is a fitted rate with the value R1 on [a, C) and R2 on [C, b].
type TwoLevel struct {
    C, R1, R2 float64
    N1, N2    int     // the numbers of points before C and from C on
    Gain      float64 // log-likelihood minus that of a constant rate
}

// level returns n ln(n/s), the largest value of n ln(r) - r s + n over r.
func level(n int, s float64) float64 {
    if n == 0 {
        return 0
    }
    return float64(n) * math.Log(float64(n)/s)
}

// FitTwoLevel maximizes the likelihood of a two-level rate on [a, b] over
// both rates and the change time, for sorted points x inside (a, b). With k
// points before C the profile is convex in C, so only the ends of the gaps
// between points can be best. At C = x[i] the point x[i] counts after the
// change or, for C right after x[i], before it. The gain is convex in k too, so
// a split of two points at one time is never the only best one.
func FitTwoLevel(x []float64, a, b float64) TwoLevel {
    n := len(x)
    best := TwoLevel{Gain: math.Inf(-1)}
    for i, c := range x {
        for k := i; k <= i+1; k++ {
            gain := level(k, c-a) + level(n-k, b-c) - level(n, b-a)
            if gain > best.Gain {
                best = TwoLevel{c, float64(k) / (c - a), float64(n-k) / (b - c), k, n - k, gain}
            }
        }
    }
    return best
}

```
:::

::: example ex:ppp-coal (When did the coal mines become safer?)
Take the window from the start of $1851$ to the end of $1962$, which is $112$ years. The constant rate that fits best is $191/112 = 1.705$ disasters a year. The two-level fit has its change directly after the disaster of $10$ March $1890$. Its rates are $125/39.19 = 3.190$ a year before and $66/72.81 = 0.906$ a year after. So the rate falls by a factor of about $3.5$ (@fig:ppp-coal).

The two-level family contains the constant rates, so its best likelihood is never smaller. The gain in the logarithm is $36.56$. Is this more than chance gives? The Go test simulates $10^4$ processes with the constant rate $1.705$ on the same window, with seed $6$, and fits a change to each. The largest gain in these runs is $13.69$. So a constant rate does not explain the data. In $2000$ processes simulated from the fitted two-level rate, the fitted change time has the standard deviation $2.0$ years.
:::

::: figure fig:ppp-coal {fig=p4-ppp-coal width=1.0}
The number of coal mining disasters up to each date from $1851$ to $1962$, and the mean $m(t)$ of the fitted two-level rate, with the slopes $3.190$ and $0.906$ a year. The dashed line is the constant rate $1.705$.
:::

The two-level rate is a simple description, and not a mechanism. The true rate may have changed over several years, and the data show neither the number of miners nor the number of mines.

::: check chk:ppp-nonhomogeneous
1. Customers arrive at the rate $\lambda(t) = 6t$ per hour during the first hour. Find the probability that nobody comes in the first half hour, and the law of the arrival time of a customer given that exactly one came in the hour.
2. How can you sample the arrival times of question 1 from exponential gaps?
3. In @eq:ppp-profile, why does the data set of the disasters not allow $c \to a$ to win by a rate $n_1/(c - a)$ that tends to infinity?
:::
