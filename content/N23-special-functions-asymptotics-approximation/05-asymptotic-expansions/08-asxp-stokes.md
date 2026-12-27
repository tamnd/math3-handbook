---
title: The best term, and a jump
---

## Where to stop

We return to $S(x)$ and the sums $s_N(x)$ of its first $N$ terms. Let $R_N(x) = S(x) - s_N(x)$ be the error. The formula @eq:asxp-euler-remainder gives its sign, a bound from above and a bound from below.

::: proposition prop:asxp-euler-error (The error of Euler's series) {lean="none: Mathlib has the gamma integral but not this integral"}
Let $x > 0$ and $N \ge 0$. Then $R_N(x)$ has the sign $(-1)^N$ of the first omitted term, and
$$ \frac{N! \, x^N}{1 + (N + 1) x} \le |R_N(x)| < N! \, x^N . $$ {#eq:asxp-two-bounds}
If $0 < x \le 1$ and $N = \lfloor \frac1x \rfloor$, then
$$ |R_N(x)| < \frac{e}{\sqrt x} \, e^{-1/x} . $$ {#eq:asxp-best}
:::

The number $N = \lfloor \frac1x \rfloor$ is the best choice in the bound $N! \, x^N$. The quotient of this bound for $N$ and for $N - 1$ is $Nx$. So the bound decreases while $N \le \frac1x$ and increases afterwards.

::: proof
By @eq:asxp-euler-remainder, $(-1)^N R_N(x) = x^N \int_0^\infty \frac{t^N e^{-t}}{1 + xt} \, dt$. The integral is positive and less than $\int_0^\infty t^N e^{-t} \, dt = N!$. This gives the sign and the upper bound.

For the lower bound let $m = N + 1$. The function $t \mapsto \frac{1}{1 + xt}$ is convex, so it lies above its tangent at $m$:
$$ \frac{1}{1 + xt} \ge \frac{1}{1 + xm} - \frac{x (t - m)}{(1 + xm)^2} . $$
We multiply by $t^N e^{-t}$ and integrate. Since $\int_0^\infty t^{N+1} e^{-t} \, dt = (N + 1)! = m \, N!$, the term with $t - m$ gives 0, and the first term gives $\frac{N!}{1 + xm}$.

Now let $N = \lfloor \frac1x \rfloor \ge 1$ and $y = \frac1x$, so $N \le y \le N + 1$. We must show that $N! \, y^{-N} \le e \sqrt y \, e^{-y}$, that is
$$ N! \, e^{\psi(y)} \le e \qquad \text{with} \qquad \psi(y) = y - \big( N + \tfrac12 \big) \ln y . $$
The function $\psi$ is convex, so on $[N, N+1]$ it is largest at an endpoint. Let $d_N = N! \, e^N N^{-N - 1/2}$. At $y = N$ the left side is $d_N$. At $y = N + 1$ it is $N! \, e^{N+1} (N + 1)^{-N - 1/2} = d_{N+1}$. So it is enough that $d_1 \ge d_2 \ge \cdots$, because $d_1 = e$. We have
$$ \ln \frac{d_N}{d_{N+1}} = \big( N + \tfrac12 \big) \ln \Big( 1 + \frac1N \Big) - 1 , \qquad \ln \Big( 1 + \frac1N \Big) = \int_N^{N+1} \frac{dt}{t} \ge \frac{1}{N + \frac12} . $$
The last step holds because the convex function $\frac1t$ lies above its tangent at the midpoint. So $\ln \frac{d_N}{d_{N+1}} \ge 0$.
:::

To stop a divergent expansion before its smallest term is called **optimal truncation**. For $S$ it means that the last term has the number $n = N - 1$ with $N = \lfloor \frac1x \rfloor$. By @eq:asxp-two-bounds the error is then between $\frac{1}{2 + x}$ and 1 times the first omitted term. So the bound @eq:asxp-best cannot be much better.

| $x$ | $N$ | Error $\lvert R_N(x) \rvert$ | First omitted term | Bound @eq:asxp-best |
| --- | --- | --- | --- | --- |
| $0.2$ | $5$ | $1.83 \cdot 10^{-2}$ | $3.84 \cdot 10^{-2}$ | $4.10 \cdot 10^{-2}$ |
| $0.1$ | $10$ | $1.77 \cdot 10^{-4}$ | $3.63 \cdot 10^{-4}$ | $3.90 \cdot 10^{-4}$ |
| $0.05$ | $20$ | $1.15 \cdot 10^{-8}$ | $2.32 \cdot 10^{-8}$ | $2.51 \cdot 10^{-8}$ |

The rule needs no formula for the terms. In the Go package `examples/N23/asymptotics` this function stops at the first term that is smaller than its successor.

```go file=examples/N23/asymptotics/asymptotics.go region=best
func SumBest(term func(n int) float64) (sum float64, n int, omitted float64) {
    t := term(0)
    for t != 0 {
        next := term(n + 1)
        if math.Abs(next) > math.Abs(t) {
            break
        }
        sum += t
        t = next
        n++
    }
    return sum, n, math.Abs(t)
}
```

With a fixed number of terms the error is a power of $x$. With optimal truncation it is exponentially small, like $e^{-1/x}$. In @sec:asxp-definition the function $e^{-1/x}$ was invisible for the powers of $x$. The best partial sum reaches this size, but it goes no further.

## Around the point 0

What does $S(x)$ do for complex $x$? The integrand has a pole at $t = -\frac1x$. For $x$ in the slit plane this pole is not on the path $[0, \infty)$. If $x$ comes to the negative axis, the pole comes to the path, and we must turn the path away from it. @fig:asxp-jump shows the two sides.

::: figure fig:asxp-jump {fig=n23-asxp-jump width=1}
Left: the plane of $x$ with the cut $(-\infty, 0]$. The point $-y$ can be reached from above, with the limit $S_+(-y)$, and from below, with the limit $S_-(-y)$. Right: the plane of $t$. The path for $S_+$ runs below the pole $t = \frac1y$ of the integrand, and the path for $S_-$ runs above it. The difference is an integral around the pole.
:::

::: proposition prop:asxp-euler-jump (The jump and the larger sector) {lean="none: Mathlib has the residue theorem only in special cases"}
1. The integral @eq:asxp-integral converges for each $x$ in the slit plane, and $S$ is holomorphic there. For $y > 0$ the limits $S_\pm(-y) = \lim_{\varepsilon \to 0+} S(-y \pm i\varepsilon)$ exist, and
$$ S_+(-y) - S_-(-y) = - \frac{2\pi i}{y} \, e^{-1/y} . $$ {#eq:asxp-jump}
2. $S$ has a continuation $\tilde S$ to the points $x = r e^{i\theta}$ with $r > 0$ and $|\theta| < \frac{3\pi}2$ on the surface of the logarithm. For $0 < \delta < \pi$, $|\theta| \le \frac{3\pi}2 - \delta$ and each $N \ge 0$
$$ \Big| \tilde S(x) - \sum_{n=0}^{N-1} (-1)^n n! \, x^n \Big| \le \frac{N! \, |x|^N}{(\sin \frac\delta2)^{N+2}} . $$ {#eq:asxp-large-sector}
3. For $\pi < \theta < \frac{3\pi}2$ we have $\tilde S(x) = S(x) + \frac{2\pi i}{x} \, e^{1/x}$. Here $S(x)$ on the right is the value in the slit plane.
:::

::: proof
*Turned paths.* For $|\varphi| < \frac\pi2$ let
$$ S^{[\varphi]}(x) = \int_{\arg t = \varphi} \frac{e^{-t}}{1 + xt} \, dt . $$
On the path $|e^{-t}| = e^{-|t| \cos \varphi}$, and $1 + xt \ne 0$ if $\theta + \varphi$ is not an odd multiple of $\pi$. For $-\pi < \theta + \varphi < \pi$ the integral converges, and it is holomorphic in $x$ by @lem:gmfn-parameter. For $\varphi = 0$ this is $S$ on the slit plane.

Let $\varphi_1 < \varphi_2$ both satisfy $-\pi < \theta + \varphi_j < \pi$. Then $1 + xt \ne 0$ in the closed sector between the two paths. The integral over the arc $|t| = \rho$ in this sector tends to 0 as $\rho \to \infty$, because $e^{-t}$ is exponentially small there. So $S^{[\varphi_1]}(x) = S^{[\varphi_2]}(x)$ by @thm:cint-simply-connected. Thus the functions $S^{[\varphi]}$ fit together. For each $\theta$ with $|\theta| < \frac{3\pi}2$ there is an allowed angle $\varphi$. This defines $\tilde S$.

*The bound.* For $\theta + \varphi \in (-\pi, \pi)$ the identity @eq:asxp-geometric with $u = xt$ gives, for the integral over the ray,
$$ S^{[\varphi]}(x) - s_N(x) = (-x)^N \int_{\arg t = \varphi} \frac{t^N e^{-t}}{1 + xt} \, dt , $$
because $\int_{\arg t = \varphi} t^n e^{-t} \, dt = n!$ by the same turn of the path. Let $0 \le \theta \le \frac{3\pi}2 - \delta$. We take $\varphi = 0$ if $\theta \le \pi - \frac\delta2$, and $\varphi = -\frac\pi2 + \frac\delta2$ otherwise. In both cases $|\theta + \varphi| \le \pi - \frac\delta2$. A point $w$ with $|\arg w| \le \pi - \frac\delta2$ has a distance of at least $\sin \frac\delta2$ from $-1$, so $|1 + xt| \ge \sin \frac\delta2$. And $\cos \varphi \ge \sin \frac\delta2$, so $\int_0^\infty s^N e^{-s \cos \varphi} \, ds = \frac{N!}{(\cos \varphi)^{N+1}} \le \frac{N!}{(\sin \frac\delta2)^{N+1}}$. The product is @eq:asxp-large-sector. For $\theta < 0$ take the conjugates.

*The jump.* Fix $\varphi_0 \in (0, \frac\pi2)$. For $x = -y + i\varepsilon$ the angle $\theta$ is a little less than $\pi$, and $\varphi = -\varphi_0$ is allowed for all $\theta$ near $\pi$. So the limit is $S_+(-y) = S^{[-\varphi_0]}(-y)$. In the same way $S_-(-y) = S^{[\varphi_0]}(-y)$. The difference is the integral of $\frac{e^{-t}}{1 - yt}$ over the path that comes from infinity on $\arg t = \varphi_0$ and goes to infinity on $\arg t = -\varphi_0$. We close it with the arc $|t| = \rho$ from $-\varphi_0$ to $\varphi_0$ on the right. This closed curve goes around $t = \frac1y$ once, counterclockwise. The residue there is $-\frac1y e^{-1/y}$, and the arc contributes 0 in the limit. The residue theorem (@thm:res-residue-theorem) gives @eq:asxp-jump.

*Beyond the cut.* Consider $D(x) = \tilde S(x) - \frac{2\pi i}{x} e^{1/x}$ and the function $\tilde S(x e^{-2\pi i})$ for $\pi - \varphi_0 < \theta < \frac{3\pi}2$. Both are holomorphic. On the ray $\theta = \pi$ we have $x = -y$ and $\frac{2\pi i}{x} e^{1/x} = -\frac{2\pi i}{y} e^{-1/y}$, so by @eq:asxp-jump both are equal to $S_-(-y)$. By the identity theorem (@thm:cif-identity) they agree everywhere. For $\pi < \theta < \frac{3\pi}2$ the second function is $S(x)$ in the slit plane.
:::

::: example ex:asxp-jump (The value at -0.1)
At $x = -0.1$ all terms of the series are positive. The sum of ten terms is $1.13159$, and the sum of eleven terms is $1.13195$. The two limits are
$$ S_\pm(-0.1) = 1.1314702 \mp 0.0014263 \, i . $$
All partial sums are real, but the values of the function are not. The imaginary part is $\mp 10\pi \, e^{-10}$, half of the jump. No partial sum can show it. It is smaller than each power of $x$, but near $x = -0.1$ it is larger than the error of the real part, which is $1.2 \cdot 10^{-4}$ for ten terms.
:::

## The Stokes phenomenon

Follow $\tilde S(x)$ on a small circle $|x| = r$, from $\theta = 0$ upwards. By @eq:asxp-large-sector it has the same expansion $1 - x + 2! \, x^2 - \cdots$ until $\theta$ comes close to $\frac{3\pi}2$. But at $\theta = \pi$ something happens that this expansion cannot show. For $\theta < \pi$ the function is $S(x)$. For $\theta > \pi$ it is
$$ \tilde S(x) = S(x) + \frac{2\pi i}{x} \, e^{1/x} . $$ {#eq:asxp-connection}

At $\theta = \pi$ the new term is as small as it can be, because $\frac1x = -\frac1r$. It is beyond all orders, so for a fixed number of terms it is hidden behind the error of the partial sum when $r$ is small. Its size is $\frac{2\pi}r e^{\cos \theta / r}$, and it grows as $\theta$ grows from $\pi$ to $2\pi$. At $\theta = \frac{3\pi}2$ it is $\frac{2\pi}r$, and it is not small any more. For $\frac{3\pi}2 < \theta < \frac{5\pi}2$ it is exponentially large. The right side of @eq:asxp-connection still continues $\tilde S$ there, but the series is no expansion of it. So the angle $\frac{3\pi}2$ in @prop:asxp-euler-jump is the best possible.

This is the **Stokes phenomenon**. One holomorphic function needs different combinations of a divergent expansion and an exponential in different sectors. The coefficient of the exponential changes on a ray where the exponential is smallest, and there it is invisible for the powers of $x$. On the same ray all terms of the divergent series have the same sign, or the same argument. We call it a *Stokes line*. The change makes the function continuous, not discontinuous. The jump of the integral $S$ and the new term cancel.

Stokes found this for the solutions of $w'' = xw$, the equation of Airy. A change of variable gives this equation the form of @thm:asxp-irregular (@exr:asxp-liouville). One solution decays as $x \to +\infty$. If you follow it around infinity, a multiple of the other solution appears in the same way as the term in @eq:asxp-connection. The equation is linear, so this multiple is a constant. It is called a *Stokes multiplier*. For $S$ the multiplier is $2\pi i$. Chapter 6 computes the expansions of Airy's functions on both sides of 0.

::: pitfall pit:asxp-hidden (Small terms can grow)
An exponential that is beyond all orders in one direction can be the largest term in another direction. If you know $f \sim \sum a_n z^n$ in a sector, then you know nothing about $f$ outside of it. Always write the sector next to the expansion.
:::

::: check chk:asxp-stokes
1. How many terms of the series do you need for the best approximation of $S(0.04)$, and what error does @eq:asxp-best guarantee?
2. Compute the imaginary part of $S_+(-0.2)$.
3. For which $\theta$ with $0 \le \theta < 3\pi$ does the term $\frac{2\pi i}{x} e^{1/x}$ tend to 0 as $x = re^{i\theta} \to 0$?
:::
