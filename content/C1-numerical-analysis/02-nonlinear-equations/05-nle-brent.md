---
title: Safe and fast
---

Bisection always converges and gains one binary digit per step. Newton's method and the secant method converge fast near a simple root. But they can fail from a poor start: for $f(x) = x^{1/3}$ the Newton step is $x - 3x = -2x$, which doubles the distance from the root at every step. A good program should be as fast as the secant method near the root and never much slower than bisection. This section builds such a method.

## Inverse quadratic interpolation

Three points give more information than two. Fitting a parabola $y = Q(x)$ through them and solving $Q(x) = 0$ needs a square root and gives zero, one or two roots, so it is a non-example of a good step. Instead, fit $x$ as a function of $y$.

Let $a, b, c$ be three points with distinct values $f_a, f_b, f_c$. **Inverse quadratic interpolation** takes the interpolating polynomial $x = q(y)$ of degree 2 with $q(f_a) = a$, $q(f_b) = b$, $q(f_c) = c$, and the new point $q(0)$. Lagrange's formula gives
$$ q(0) = \frac{a f_b f_c}{(f_a - f_b)(f_a - f_c)} + \frac{b f_a f_c}{(f_b - f_a)(f_b - f_c)} + \frac{c f_a f_b}{(f_c - f_a)(f_c - f_b)} . $$ {#eq:nle-iqi}
Near a simple root the method has the order $1.839$, the real root of $q^3 = q^2 + q + 1$ [@brent1973]. @fig:nle-brent shows one step.

::: figure fig:nle-brent {fig=c1-nle-brent width=0.85}
One step of inverse quadratic interpolation for $x^3 - 2x - 5$ through the points at $x = 1.5$, $2.5$ and $3$. The dashed sideways parabola $x = q(y)$ cuts the axis at $2.013$. The secant through the first two points gives $1.951$, which is $1.8$ times farther from the root.
:::

## Brent's method

**Brent's method** keeps three points: $b$, the best point so far; $a$, the previous $b$; and $c$, with $f(b) f(c) < 0$, so that a root lies between $b$ and $c$. Each step does the following [@brent1973, Chapter 4].

1. If $\lvert f(c) \rvert < \lvert f(b) \rvert$, swap $b$ and $c$, so that $b$ is the best point.
2. Stop if $\lvert c - b \rvert / 2 \le \tau = 4u \lvert b \rvert + t$, with a user tolerance $t$, or if $f(b) = 0$.
3. Try a step from $b$: by @eq:nle-iqi through $a, b, c$ if $a \ne c$, else by the secant through $a$ and $b$.
4. Accept the trial point if it lies within $3/4$ of the way from $b$ to $c$, and if the step is less than half of the step before the last. Else take the midpoint of $b$ and $c$.
5. Move $b$ to $a$ and the new point to $b$, by at least $\tau$; keep as $c$ an old point at which $f$ has the other sign.

Step 4 forces the steps to shrink, and step 5 keeps the bracket. The Go function `Brent` in `brent.go` follows Brent's procedure `zero` [@brent1971]. On $x^3 - 2x - 5$ from $[2, 3]$ with $t = 0$ it prints the kind of each step, the new point and its error, and then the result:

```text
1 secant            2.0588235294117645 -3.57e-02
2 inverse quadratic 2.0956589322913497  1.11e-03
3 secant            2.094528891117347 -2.26e-05
4 secant            2.0945514674640098 -1.41e-08
5 inverse quadratic 2.094551481542327  4.44e-16
6 secant            2.0945514815423261 -4.44e-16
2.094551481542327
```

After six steps the bracket holds the two floating point numbers next to $p$, and the result is one unit in the last place from $p$. No bisection step was needed. Brent proved that his method always converges, and that it needs at most about $N^2$ values of $f$, where $N$ is the number that bisection needs for the same tolerance [@brent1973, Chapter 4]. The proof uses the shrinking steps of step 4; see @exr:nle-brent-guarantee. On easy functions the method is as fast as the secant method, and @fig:nle-orders places it with the superlinear methods.

On $(x - 10^{-3})^{1/3}$ over $[-1, 7]$ with $t = 10^{-12}$, where Newton's method fails, Brent's method needs 31 steps and bisection 43. A Go test checks that Brent's method never needs more than three times the bisection count on this function.

::: pitfall pit:nle-no-bracket
Brent's method needs a change of sign. It cannot find the double root of $(x - 1)^2$, and on $[a, b]$ with an odd number of roots it finds one of them, not a chosen one.
:::

::: check chk:nle-brent
1. Find $q(0)$ of @eq:nle-iqi for the points $x = 0, 1, 2$ with the values $-1, 1, 5$.
2. Why does Brent's method keep the point $c$ even when $a$ and $b$ are closer to the root?
3. When does step 3 fall back from inverse quadratic interpolation to the secant step?
:::
