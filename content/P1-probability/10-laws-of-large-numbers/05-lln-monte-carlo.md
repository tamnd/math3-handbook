---
title: Monte Carlo integration
---

How do you compute $\int_0^2 e^{-x^2} \, dx$? The function has no elementary antiderivative. The numerical rules of the calculus course (N1, Chapter 13) evaluate it at a grid of points and work well in one dimension. Now take an integral over a cube in 10 dimensions. A grid with only 10 points on each side has $10^{10}$ points, too many for any computer. The laws of large numbers give a method that does not care about the dimension: evaluate the function at random points and take the mean.

## The method

Let $U$ be uniform on $[a, b]$. Its density is $\frac{1}{b-a}$ on $[a, b]$, so for a function $g$ that is integrable on $[a, b]$,
$$ \mathbb{E}\big[(b - a) \, g(U)\big] = \int_a^b (b - a) \, g(x) \, \frac{1}{b - a} \, dx = \int_a^b g(x) \, dx . $$
So the integral is the mean of the random variable $Y = (b - a) \, g(U)$. Draw i.i.d. copies $U_1, \ldots, U_n$ and take the mean of the values $Y_i = (b-a) \, g(U_i)$. By the strong law (@thm:strong-law), the mean converges to the integral almost surely. By Hoeffding's inequality (@thm:hoeffding), if $m \le g \le M$ on $[a, b]$, then $Y_i$ lies in an interval of the length $(b - a)(M - m)$, and the error is at most
$$ \varepsilon_n = (b - a)(M - m) \sqrt{\frac{\ln(2/\delta)}{2n}} $$
with a probability at least $1 - \delta$. This is the method of **Monte Carlo integration**. Nicholas Metropolis and Stanisław Ulam named it after the casino in 1949, and it was first used on the early electronic computers, for problems of nuclear physics [@metropolis1949].

::: algorithm alg:monte-carlo (Monte Carlo integration with an error bar)
1. given $g$ on $[a, b]$ with $m \le g \le M$, a count $n$ and a risk $\delta$
2. set $\overline{y} = 0$
3. for $i = 1, 2, \ldots, n$
4. | draw $u$ uniform in $[a, b]$, and set $y = (b - a) \, g(u)$
5. | set $\overline{y} = \overline{y} + (y - \overline{y}) / i$
6. set $\varepsilon = (b - a)(M - m) \sqrt{\ln(2/\delta) / (2n)}$
7. return the estimate $\overline{y}$ and the error bar $\varepsilon$
:::

::: lean alg:monte-carlo
:::

Step 5 updates the mean of the first $i$ values with no large sum. The Go function `Mean` of `examples/P1/montecarlo` runs the loop for any bounded random variable, given as a function `draw` that returns one sample. It also keeps the sum of squared deviations, for the standard error of Chapter 11.

```go file=examples/P1/montecarlo/montecarlo.go region=mean
mean, m2 := 0.0, 0.0
for i := 1; i <= n; i++ {
    y := draw(rng)
    d := y - mean
    mean += d / float64(i) // the mean of the first i samples
    m2 += d * (y - mean)   // the sum of squared deviations from it
}
half := HoeffdingHalfWidth(lo, hi, n, delta)
```

To integrate, `draw` returns $(b - a) \, g(U)$:

```go file=examples/P1/montecarlo/montecarlo.go region=integrate
w := b - a
draw := func(r *rand.Rand) float64 {
    return w * g(a+w*r.Float64()) // (b - a) g(U) with U uniform on [a, b]
}
return Mean(rng, n, draw, w*glo, w*ghi, delta)
```

For $\int_0^2 e^{-x^2} \, dx$, with $0 \le g \le 1$, $10^5$ points and $\delta = 0.001$, the program gives $0.8853 \pm 0.0123$. The exact value is $\frac{\sqrt\pi}{2} \operatorname{erf}(2) \approx 0.8821$, inside the interval.

## Estimating $\pi$

A point $(U, V)$ uniform in the unit square falls in the quarter disc $x^2 + y^2 \le 1$ with the probability $\frac\pi4$, the area of the quarter disc. So $Y = 4 \cdot \mathbf{1}\{U^2 + V^2 \le 1\}$ has the mean $\pi$, and its values lie in $[0, 4]$. This is a Monte Carlo integral in two dimensions. @fig:lln-monte-carlo-pi shows the points and the estimates.

```go file=examples/P1/montecarlo/montecarlo.go region=pi
draw := func(r *rand.Rand) float64 {
    x, y := r.Float64(), r.Float64()
    if x*x+y*y <= 1 {
        return 4
    }
    return 0
}
return Mean(rng, n, draw, 0, 4, delta)
```

::: figure fig:lln-monte-carlo-pi {fig=p1-monte-carlo-pi width=1}
Estimating $\pi$ by Monte Carlo. (a) 1000 uniform points in the unit square. The points inside the quarter disc are in the accent colour, and 4 times their fraction estimates $\pi$. (b) The estimate against the number of points $n$, on a log scale, with the Hoeffding interval for $\delta = 0.05$ as a tinted band. The band narrows like $\frac{1}{\sqrt n}$ and always contains $\pi$ (the horizontal line) in this run.
:::

With a fixed seed and $\delta = 0.05$, the program printed the following estimates. The last column is the standard error, the sample standard deviation over $\sqrt n$, which Chapter 11 explains.

| points $n$ | estimate | error | Hoeffding $\pm \varepsilon_n$ | standard error |
|---:|---:|---:|---:|---:|
| 100 | 3.44000 | 0.29841 | 0.54324 | 0.13949 |
| 1000 | 3.15600 | 0.01441 | 0.17179 | 0.05164 |
| 10000 | 3.13000 | $-0.01159$ | 0.05432 | 0.01650 |
| 100000 | 3.14016 | $-0.00143$ | 0.01718 | 0.00520 |
| 1000000 | 3.14061 | $-0.00098$ | 0.00543 | 0.00164 |
| 10000000 | 3.14126 | $-0.00033$ | 0.00172 | 0.00052 |

Each factor of 100 in $n$ buys one more correct digit, since the error shrinks like $\frac{1}{\sqrt n}$. This is slow. For a smooth function of one variable, the trapezoidal rule with $n$ points has an error of the order $\frac{1}{n^2}$, much better. But the rate $\frac{1}{\sqrt n}$ of Monte Carlo is the same in each dimension, because Hoeffding's inequality does not see the dimension. The trapezoidal rule in $d$ dimensions with $n$ points has an error of the order $n^{-2/d}$, which is worse than $\frac{1}{\sqrt n}$ for $d > 4$. This is why Monte Carlo is the method of choice for integrals in many dimensions, in physics, in finance and in statistics.

To check the error bars, the tests ran 2000 runs of 1000 points each. The Hoeffding interval with $\delta = 0.05$ contained $\pi$ in 1998 runs. The guarantee is "at least 95 percent", and the true coverage is higher, because Hoeffding's inequality holds for all laws on $[0, 4]$ and is not tight for this one. Chapter 11 gives shorter intervals whose coverage is close to the nominal value, and Chapter 13 reduces the variance itself.

::: pitfall pit:lln-mc-unbounded (Error bars need bounds)
Hoeffding's error bar needs the bounds $m \le g \le M$. For an unbounded function, such as $g(x) = x^{-3/4}$ on $(0, 1]$, the strong law still gives convergence to $\int_0^1 g = 4$, but no error bar of this kind exists. Here $\int_0^1 g^2 = \infty$, so $Y$ has no variance: the estimates move by rare large jumps, and even the standard error misleads.
:::

::: check chk:lln-monte-carlo
1. Write $\int_0^1 \sqrt{1 - x^2} \, dx$ as a mean, and give the Hoeffding error bar for $n = 10^4$ and $\delta = 0.05$.
2. How many points does @alg:monte-carlo need to estimate $\pi$ to $\pm 0.001$ with the risk $0.05$, by Hoeffding's inequality?
3. Why does the error bar of Monte Carlo not depend on the dimension, while the error of a grid rule does?
:::
