---
title: Computing
---

## A good program for the exchange method

Four choices make the exchange method fast and safe.

*The polynomial.* The coefficients of the powers of $x$ are a poor choice for large $n$, because the linear equations are then sensitive to rounding. It is better to keep the values of $p$ at the $n + 2$ current points. Let $c_i = \prod_{j \ne i} (x_i - x_j)^{-1}$, which are weights as in @eq:chba-weights for $\mathcal{P}_n$, and let $\ell(t) = \prod_i (t - x_i)$. The formula of @prop:dual-lagrange with the $n + 2$ points is $p(t) = \ell(t) \sum_i \frac{c_i \, p(x_i)}{t - x_i}$. We divide by the same formula for the constant 1 and get the *barycentric formula*
$$ p(t) = \Big( \sum_{i=0}^{n+1} \frac{c_i}{t - x_i} \, p(x_i) \Big) \Big/ \Big( \sum_{i=0}^{n+1} \frac{c_i}{t - x_i} \Big) . $$ {#eq:chba-barycentric}
The weights may have a common factor. So one can scale them to $\sum |c_i| = 1$, and nothing overflows. The same weights give the level by @eq:chba-leveled, and no linear equations are left to solve. In the listing `p.W` has the scaled weights, and `p.Y` gets the values of $p$ at the points.

```go file=examples/N23/bestapprox/exchange.go region=leveled
for i := range x {
    p.Y[i] = f(x[i])
    p.Level += p.W[i] * p.Y[i]
}
for i := range x {
    if i%2 == 0 {
        p.Y[i] -= p.Level
    } else {
        p.Y[i] += p.Level
    }
}
```

The function `Eval` is @eq:chba-barycentric. If $t$ is one of the points, it returns the stored value.

```go file=examples/N23/bestapprox/exchange.go region=eval
num, den := 0.0, 0.0
for i, x := range p.X {
    if t == x {
        return p.Y[i]
    }
    c := p.W[i] / (t - x)
    num += c * p.Y[i]
    den += c
}
return num / den
```

*The start.* Good first points are the $n + 2$ points where $T_{n+1}$ is $\pm 1$, moved to $[a, b]$. Then the first level is the bound @eq:chba-chebyshev-bound, which is often close to the distance. For $e^x$ and $n = 2$ it is $0.0443369$, and the distance is $0.0450174$.

*The largest error.* This is the expensive part, since the function $f - p$ has at least $n + 2$ local extreme points near the end. The program looks at a grid with more points near the ends of the interval, and then it refines each local maximum of $|f - p|$. If it finds only a part of the maxima, the level is still a true lower bound, but the number $M$ is too small.

*The end.* The program stops if $M \le (1 + \tau) |h|$. Rounding sets a limit to $\tau$: the values $f(x) - p(x)$ have an error of about $10^{-16}$ in arithmetic with 53 binary digits. So the relative accuracy of the level is about $10^{-16} / \operatorname{dist}(f, V)$.

::: example ex:chba-many-degrees (The exponential function again)
With $\tau = 10^{-6}$ the program gives the following distances for $e^x$ on $[-1, 1]$.

| $n$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $E_n(e^x)$ | $0.278802$ | $0.0450174$ | $0.00552837$ | $5.46668 \cdot 10^{-4}$ | $4.52055 \cdot 10^{-5}$ |

The last polynomial has six coefficients, and its error curve is the one of @fig:chba-alternation.
:::

## Is the best polynomial worth the work?

Interpolation at $n + 1$ well chosen points is a linear map $I$ from $C[-1, 1]$ to $\mathcal{P}_n$ with $Iq = q$ for $q \in \mathcal{P}_n$. Let $\Lambda$ be its norm, so $\lVert If \rVert \le \Lambda \lVert f \rVert$. For the best polynomial $p$ we have $f - If = (f - p) - I(f - p)$, and so
$$ \lVert f - If \rVert \le (1 + \Lambda) \, E_n(f) . $$ {#eq:chba-near-best}
For the points $\cos \frac{i\pi}{n}$, $0 \le i \le n$, we computed $\Lambda = 2.421$, $2.868$ and $3.894$ for $n = 10$, $20$ and $100$. So interpolation at these points has an error of at most 5 times the best one for $n \le 100$, and it needs no iteration.

For $|x|$ the interpolation error at these points is $0.0592200$ for $n = 10$ and $0.0297870$ for $n = 20$. This is $2.127$ and $2.130$ times $E_n(|x|)$. So for most purposes one takes the interpolation, and perhaps a slightly larger $n$. The best polynomial is worth its price when a function is computed many times with a fixed small degree, as in a library of elementary functions. The lower bound of @prop:chba-lower-bound is useful in all cases: it tells how much a better polynomial could gain.

::: pitfall pit:chba-coefficients (Rounding the coefficients)
The best polynomial with real coefficients is not the best one with coefficients of 24 or 53 binary digits. After rounding, the error is larger, and the alternation is lost. In @ex:chba-rounded the error grows from $0.0450$ to $0.0461$ after rounding to $0.99$, $1.13$ and $0.554$. Always compute the error of the rounded polynomial again.
:::

## Rational functions

For the type $(m, n)$ one can also exchange points, now $m + n + 2$ of them. But the equations for the level are no longer linear, and near a corner of $f$ the points accumulate exponentially. The coefficients of $p$ and $q$ are then of no use in arithmetic with 53 binary digits. Filip, Nakatsukasa, Trefethen and Beckermann write $r$ as a quotient of two sums $\sum \frac{\alpha_i}{x - t_i}$ and $\sum \frac{\beta_i}{x - t_i}$ and choose the points $t_i$ again in each step [@filip2018]. In their paper of 2018 this gives the best approximation of $|x|$ of the type $(80, 80)$, with the error $4.39 \cdot 10^{-12}$, in less than 15 seconds on a desktop machine.

The algorithm AAA of Nakatsukasa, Sète and Trefethen gives up the best error [@nakatsukasasetetrefethen2018]. It uses a similar quotient of sums, which interpolates $f$ at the points $t_i$. In each step it adds the point with the largest error, and it finds the weights by least squares on a finite set of samples. It needs no interval: the samples can lie on any set in the real line or in the complex plane.

*The state on December 27, 2026.* The survey of Nakatsukasa and Trefethen [@nakatsukasatrefethen2026] compares the two ways. For real functions on an interval, the exchange method has a good implementation in barycentric form, the command `minimax` of the system Chebfun. It is much slower than AAA, and its result is typically more accurate by about one digit. For rational functions on other sets the exchange method does not apply. There one can begin with AAA and improve the result by a repeated weighted least squares method. This often converges, but not always.

::: check chk:chba-computing
1. Show that all $c_i$ in @eq:chba-barycentric may be multiplied by the same number. Why is $\sum_i \frac{c_i}{t - x_i}$ not 0 for $t \ne x_i$?
2. An interpolating polynomial for $f$ has the largest error $3 \cdot 10^{-7}$, and @eq:chba-chebyshev-bound gives $E_n(f) \ge 1.4 \cdot 10^{-7}$. By which factor can the best polynomial of the same degree be better?
3. Why can a grid that misses a maximum make the program stop too early?
:::
