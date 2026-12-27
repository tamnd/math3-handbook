---
title: Computing oscillatory integrals
---

## The trapezoidal rule on a good path

An integral like $\int_0^\infty \cos \big( \frac{t^3}3 + xt \big) \, dt$ is hard for a numerical rule: the integrand does not decrease, and its waves become shorter and shorter. On a path of steepest descent the integrand is positive up to slow factors, and it decreases fast. In addition it is holomorphic. By @thm:eums-trapezoid-line this is the case in which the trapezoidal rule has an exponentially small error. So the plan is short: find the path, choose a variable on it, and add the values at equal steps.

For $\mathrm{Ai}(x)$ with $x > 0$ the path can be written with one formula. The condition $\operatorname{Im} (\frac{t^3}3 - xt) = 0$ for $t = a + ib$ is $b = 0$ or $a^2 - \frac{b^2}3 = x$, a hyperbola. We take its right branch in the form
$$ t = \sqrt x \, \big( \cosh\theta + i \sqrt3 \sinh\theta \big) = 2 \sqrt x \cosh \Big( \theta + \frac{i\pi}3 \Big) , \qquad \theta \in \mathbb{R} . $$ {#eq:sdpt-airy-path}
Its ends have the directions $e^{\pm i\pi/3}$. With $4\cosh^3 y - 3\cosh y = \cosh 3y$ the exponent becomes $\frac{t^3}3 - xt = \zeta \cosh(3\theta + i\pi) = -\zeta \cosh 3\theta$. The factor $\frac{dt}{d\theta} = \sqrt x \, (\sinh\theta + i\sqrt3 \cosh\theta)$ has an odd part that gives no contribution. So
$$ \mathrm{Ai}(x) = \frac{\sqrt{3x}}{2\pi} \int_{-\infty}^\infty e^{-\zeta \cosh 3\theta} \cosh\theta \, d\theta , \qquad \zeta = \tfrac23 x^{3/2} . $$ {#eq:sdpt-airy-cosh}
Both sides are holomorphic for $|\operatorname{Arg} x| < \frac\pi3$, where $\operatorname{Re} \zeta > 0$ (@lem:gmfn-parameter). So @eq:sdpt-airy-cosh holds there too.

*The strip.* Let $F(\theta) = e^{-\zeta \cosh 3\theta} \cosh\theta$ and $\beta = |\operatorname{Arg} \zeta| < \frac\pi2$. For $\theta = u + iv$ with $\beta + 3|v| < \frac\pi2$ we have $\cosh 3\theta = \cosh 3u \cos 3v + i \sinh 3u \sin 3v$ and
$$ \operatorname{Re} (\zeta \cosh 3\theta) \ge |\zeta| \cosh 3u \, \big( \cos\beta \cos 3v - \sin\beta \, |\sin 3v| \big) = |\zeta| \cosh 3u \cos(\beta + 3|v|) . $$
So for each $a < \frac13 (\frac\pi2 - \beta)$ the function $F$ satisfies the hypotheses of @thm:eums-trapezoid-line in the strip $|\operatorname{Im} \theta| < a$, with $M = \int_{-\infty}^\infty \cosh u \, e^{-|\zeta| \cosh 3u \cos(\beta + 3a)} \, du$. For real $x$ each $a < \frac\pi6$ is allowed. So the error of the rule with the step $h$ is $O(e^{-2\pi a/h})$.

We use the values at $\theta = 0, h, \dots, (N-1)h$. Since $F$ is even,
$$ \mathrm{Ai}(x) \approx \frac{\sqrt{3x}}{\pi} \, h \, \Big( \frac{F(0)}2 + \sum_{k=1}^{N-1} F(kh) \Big) . $$ {#eq:sdpt-airy-rule}
The step must be small for the error of the rule, and $Nh$ must be so large that $e^{-\zeta \cosh 3Nh}$ is small against $e^{-\zeta}$.

| $N$ | $h$ for $x = 1$ | Relative error | $h$ for $x = 5$ | Relative error |
| --- | --- | --- | --- | --- |
| $5$ | $0.25$ | $4.6 \cdot 10^{-6}$ | $0.15$ | $3.6 \cdot 10^{-7}$ |
| $10$ | $0.15$ | $9.7 \cdot 10^{-10}$ | $0.1$ | $2.2 \cdot 10^{-11}$ |
| $20$ | $0.08$ | $1.8 \cdot 10^{-18}$ | $0.05$ | $9.3 \cdot 10^{-26}$ |

The table was computed with 40 digits. With the 16 digits of a usual computer number the rounding is larger than the last errors. @fig:sdpt-nodes shows the nodes. For a comparison, the expansion of $\mathrm{Ai}(5)$ in @thm:sdpt-airy with two corrections has the relative error $7.8 \cdot 10^{-5}$, and it cannot reach every accuracy at a fixed $x$.

::: figure fig:sdpt-nodes {fig=n23-sdpt-nodes width=1}
Left: the path @eq:sdpt-airy-path for $x = 5$ and the 19 nodes $\theta = kh$ with $|k| \le 9$ and $h = 0.1$. Right: the relative error of the rule for $\mathrm{Ai}(5)$ and $\mathrm{Ai}(1)$ against $\frac1h$, with all terms of the sum, on a logarithmic scale.
:::

## Finding the path

For other functions no formula for the path is known. Then a program can find it.

*Saddle points.* Solve $f'(z) = 0$ with Newton's method from several starting points. The [[argument-principle]] tells how many zeros there are in a given region, so we can see if one is missing.

*The path.* From a simple saddle point $z_0$ go a short step in a direction $\omega$ with $f''(z_0) \, \omega^2 < 0$. Then take steps in the direction $-\overline{f'(z)}$, in which $\operatorname{Re} f$ falls fastest. After each step go back to the curve $\operatorname{Im} f = \operatorname{Im} f(z_0)$ with some steps of Newton's method. The following program does this. The argument `f` returns the values of $f$, $f'$ and $f''$.

```go file=examples/N23/steepest/path.go region=trace
// Trace follows the path of steepest descent of Re f from the simple saddle
// point z0 to the side of the direction dir. It returns z0 and n more points
// with the distance of about h. The function argument returns the value and
// the first two derivatives.
func Trace(f func(complex128) (w, d1, d2 complex128),
    z0, dir complex128, h float64, n int) []complex128 {
    w0, _, d2 := f(z0)
    u := cmplx.Sqrt(-1 / d2) // now d2 u^2 = -1
    if real(u*cmplx.Conj(dir)) < 0 {
        u = -u
    }
    z := z0 + u*complex(h/cmplx.Abs(u), 0)
    path := []complex128{z0}
    for {
        for i := 0; i < 3; i++ { // Newton steps back to Im f = Im w0
            w, d1, _ := f(z)
            z -= complex(0, imag(w-w0)) / d1
        }
        path = append(path, z)
        if len(path) > n {
            return path
        }
        _, d1, _ := f(z)
        z -= complex(h/cmplx.Abs(d1), 0) * cmplx.Conj(d1)
    }
}
```

*The test.* Before we use a path, we must know that it gives the same integral. There are three points to check.

1. Between the old and the new path there is no singularity of $f$ or $g$, and no branch cut is crossed.
2. The new path ends in the same valleys as the old one. If an end is at infinity, show that the arcs between the two paths contribute nothing in the limit, as in the proof of @thm:sdpt-airy.
3. The highest saddle point of the new path is really necessary. If the path can pass below it, then its term does not belong to the integral.

As a numerical check, compute the integral on two different paths with a moderate $x$, for instance a polygon and the path of the program.

::: pitfall pit:sdpt-not-crossed (A saddle point that gives no term)
For $\mathrm{Ai}(x)$ with $x > 0$ the exponent has the saddle points $\sqrt x$ and $-\sqrt x$, with the values $-\zeta$ and $+\zeta$. The second one is higher. If we added a term for each solution of $f'(z) = 0$, we would get a function of the size $e^\zeta$, and $\mathrm{Ai}(x)$ is of the size $e^{-\zeta}$. The path from $\infty e^{-i\pi/3}$ to $\infty e^{i\pi/3}$ does not cross $-\sqrt x$, so this point gives no term. A saddle point counts only if the moved path goes through it. The two paths of $\mathrm{Bi}(x)$ do go through $-\sqrt x$, and there its term is the leading one.
:::

::: check chk:sdpt-computing
1. How many values of $F$ does @eq:sdpt-airy-rule need for $\mathrm{Ai}(5)$ with a relative error below $10^{-10}$, by the table?
2. Why does the error for a fixed $h$ not go to 0 if $N$ grows?
3. What happens in @eq:sdpt-airy-cosh when $\operatorname{Arg} x$ tends to $\frac\pi3$?
:::
