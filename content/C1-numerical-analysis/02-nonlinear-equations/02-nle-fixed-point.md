---
title: Fixed point iteration
---

The equation $x = \cos x$ has one root $p = 0.7390851332151607$. The iteration $x_{n + 1} = \cos x_n$ from $x_0 = 1$ needs 87 steps to reach $p$ in double precision. The iteration of $N(x) = x - (x - \cos x)/(1 + \sin x)$ is within $3 \cdot 10^{-5}$ after three steps. This section explains the difference by the derivatives of the map at $p$, and speeds up the slow iteration.

## The order of a fixed point iteration

Let $g$ map an interval into itself. By @thm:contraction-fixed-point a [[contraction]] has one [[fixed-point|fixed point]] $p = g(p)$, and $x_{n + 1} = g(x_n)$ converges to it. By @cor:num-local-fixed-point the convergence is linear with $e_{n + 1}/e_n \to g'(p)$ when $0 < \lvert g'(p) \rvert < 1$. For $g = \cos$ the rate is $-\sin p = -0.6736$, so the errors change sign at each step, as the left cobweb of @fig:nle-cobweb-orders shows. The next definition names the speeds between linear and quadratic.

::: figure fig:nle-cobweb-orders {fig=c1-nle-cobweb-orders width=0.9}
Cobwebs for $x = \cos x$. Left: $g = \cos$ from $x_0 = 1$, with $g'(p) = -0.6736$; the cobweb spirals in. Right: Newton's map $N$ from $x_0 = 0$, which is flat at $p$, so the third point is within $2.8 \cdot 10^{-5}$ of $p$.
:::

::: definition def:nle-superlinear (Superlinear convergence)
Let $x_n \to p$ with $e_n = x_n - p \ne 0$. The sequence has **superlinear convergence** if $e_{n + 1}/e_n \to 0$. If $q \ge 1$ and
$$ \lim_{n \to \infty} \frac{\lvert e_{n + 1} \rvert}{\lvert e_n \rvert^q} = \lambda \quad \text{with} \quad 0 < \lambda < \infty , $$ {#eq:nle-aec}
then $\lambda$ is the **asymptotic error constant** of the order $q$; for $q = 1$ we ask $\lambda < 1$.
:::

::: lean def:nle-superlinear
:::

An order $q > 1$ in this sense gives superlinear convergence. The constant $\lambda$ decides the digits gained for large $n$, while the bound $C$ of @def:order-of-convergence holds for all $n \ge N$. A non-example: $e_n = 1/n!$ converges superlinearly, but $\lvert e_{n + 1} \rvert / \lvert e_n \rvert^q \to \infty$ for every $q > 1$, so no order above 1 has a finite constant.

::: theorem thm:nle-fixed-point-order (The order of a fixed point iteration) {lean="none: the proof needs Taylor's theorem with a remainder at each step and a limit of the error ratios, and it is long"}
Let $q \ge 2$, let $g$ be $q$ times continuously differentiable near a fixed point $p$, and let
$$ g'(p) = \dots = g^{(q - 1)}(p) = 0 \ne g^{(q)}(p) . $$
Then for $x_0$ close to $p$ the iteration converges to $p$, and if $e_n \ne 0$ for all $n$,
$$ \frac{e_{n + 1}}{e_n^q} \to \frac{g^{(q)}(p)}{q!} . $$ {#eq:nle-fp-order}
:::

::: proof
Since $g'(p) = 0$, @cor:num-local-fixed-point gives an interval around $p$ from which the iteration converges. Taylor's theorem with the remainder of Lagrange gives a $\xi_n$ between $x_n$ and $p$ with
$$ e_{n + 1} = g(x_n) - g(p) = \frac{g^{(q)}(\xi_n)}{q!} e_n^q , $$
since the terms of orders 1 to $q - 1$ vanish. As $\xi_n \to p$ and $g^{(q)}$ is continuous, the quotient tends to @eq:nle-fp-order.
:::

For Newton's map $N(x) = x - f(x)/f'(x)$ the quotient rule gives $N'(x) = f(x) f''(x)/f'(x)^2$, so $N'(p) = 0$ at a simple root: order 2 at least. The Go function `FixedPoint` runs $x = \cos x$, and the first line of its output below gives the steps, the last error and the rate $e_{n + 1}/e_n$.

## Aitken's process

If $e_{n + 1} = C e_n$ exactly, then $x_n = p + c C^n$, and three terms determine $p$. With $\Delta x_n = x_{n + 1} - x_n$ and $\Delta^2 x_n = x_{n + 2} - 2 x_{n + 1} + x_n$, **Aitken's Δ² process** replaces $x_n$ by
$$ \hat{x}_n = x_n - \frac{(\Delta x_n)^2}{\Delta^2 x_n} . $$ {#eq:nle-aitken}
For $x_n = p + c C^n$ we get $\Delta x_n = c C^n (C - 1)$ and $\Delta^2 x_n = c C^n (C - 1)^2$, so $\hat{x}_n = p$.

::: proposition prop:nle-aitken (Aitken's process accelerates)
Let $e_{n + 1} = (C + \delta_n) e_n$ with $\lvert C \rvert < 1$, $\delta_n \to 0$ and $e_n \ne 0$. Then $\hat{x}_n$ is defined for large $n$, and $(\hat{x}_n - p)/e_n \to 0$.
:::

::: proof
We have $\Delta x_n = (C - 1 + \delta_n) e_n$ and
$$ \Delta^2 x_n = e_n \bigl( (C + \delta_{n + 1})(C + \delta_n) - 2 (C + \delta_n) + 1 \bigr) = e_n \bigl( (C - 1)^2 + \varepsilon_n \bigr) $$
with $\varepsilon_n \to 0$. Since $C \ne 1$, $\Delta^2 x_n \ne 0$ for large $n$, and
$$ \frac{\hat{x}_n - p}{e_n} = 1 - \frac{(C - 1 + \delta_n)^2}{(C - 1)^2 + \varepsilon_n} \to 1 - 1 = 0 . $$
:::

::: lean prop:nle-aitken
:::

In Go, with `d1` and `d2` for $\Delta x_n$ and $\Delta^2 x_n$:

```go file=examples/C1/roots/fixed.go region=aitken
d1 := x[n+1] - x[n]
d2 := x[n+2] - 2*x[n+1] + x[n]
if d2 == 0 {
    return y
}
y = append(y, x[n]-d1*d1/d2)
```

## Steffensen's method

Aitken's process looks at a finished sequence. **Steffensen's method** restarts the iteration from each Aitken value: from $x_n$ it computes $y = g(x_n)$ and $z = g(y)$, and takes
$$ x_{n + 1} = S(x_n) , \qquad S(x) = x - \frac{(g(x) - x)^2}{g(g(x)) - 2 g(x) + x} . $$ {#eq:nle-steffensen}

```go file=examples/C1/roots/fixed.go region=steffensen
x := xs[n]
y := g(x)
z := g(y)
d := z - 2*y + x
if d == 0 {
    return xs
}
xn := x - (y-x)*(y-x)/d
```

::: theorem thm:nle-steffensen (Steffensen's method has order 2) {lean="none: the proof needs Taylor's theorem with a remainder for g at two points and a limit as x tends to p, and it is long"}
Let $g$ be twice continuously differentiable near a fixed point $p$ with $\lambda = g'(p) \ne 1$. Then for $x$ near $p$, $x \ne p$, the denominator of @eq:nle-steffensen is not 0, and
$$ \frac{S(x) - p}{(x - p)^2} \to \frac{\lambda \, g''(p)}{2 (\lambda - 1)} \qquad (x \to p) . $$
:::

::: proof
Put $h = x - p$, $a = g(x) - p$ and $b = g(g(x)) - p$. A short computation gives
$$ S(x) - p = \frac{h b - a^2}{b - 2a + h} . $$
With $c = g''(p)/2$, Taylor's theorem gives $a = \lambda h + c h^2 + o(h^2)$ and $b = \lambda a + c a^2 + o(a^2) = \lambda^2 h + c (\lambda + \lambda^2) h^2 + o(h^2)$. So $h b - a^2 = c \lambda (\lambda - 1) h^3 + o(h^3)$ and $b - 2a + h = (\lambda - 1)^2 h + o(h)$, which is not 0 for small $h \ne 0$. Divide.
:::

The theorem needs $g'(p) \ne 1$ only, so Steffensen's method also converges near a fixed point that repels, with $\lvert g'(p) \rvert > 1$. Each step costs two values of $g$ and no derivative. For $g = \cos$ the constant is $-0.1487$, and the errors after 2, 4 and 6 evaluations are $-1.1 \cdot 10^{-2}$, $-1.8 \cdot 10^{-5}$ and $-4.9 \cdot 10^{-11}$. The Go example prints the errors of $x_n$ and $\hat{x}_n$, then those of Steffensen's method:

```text
87 steps, error -3.3e-16, rate -0.6736, -sin p = -0.6736
n =  0: x_n  2.61e-01  Aitken -1.11e-02
n =  5: x_n -3.77e-02  Aitken -2.09e-04
n = 10: x_n  5.15e-03  Aitken -3.96e-06
n = 20: x_n  9.93e-05  Aitken -1.47e-09
 2.6e-01 -1.1e-02 -1.8e-05 -4.9e-11 0.0e+00
```

@fig:nle-aitken plots the three sequences against the number of values of $g$.

::: figure fig:nle-aitken {fig=c1-nle-aitken width=0.85}
The errors for $x = \cos x$ against the number of values of $\cos$: fixed point iteration (solid), Aitken's values (dashed) and Steffensen's method (dotted). At $n = 20$ the Aitken error is $1.5 \cdot 10^{-5}$ times the error of $x_{20}$. Steffensen's method reaches $p$ after 8 values.
:::

::: pitfall pit:nle-aitken-noise
Do not apply @eq:nle-aitken to the terms of a sequence that has converged. Then $\Delta^2 x_n$ is a difference of rounding errors, and $\hat{x}_n$ can be far from $p$; the Go code returns when $\Delta^2 x_n = 0$.
:::

::: check chk:nle-fixed-point
1. The equation $x^2 = 2$ has the fixed point form $x = 2/x$. Find $g'(\sqrt{2})$, and describe the iteration from $x_0 = 1$.
2. Apply @eq:nle-aitken to $1, 1/2, 1/4$.
3. Why does Steffensen's method need no derivative, while its order is that of Newton's method?
:::
