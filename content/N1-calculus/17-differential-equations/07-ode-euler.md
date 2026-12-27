---
title: Euler's method
---

For an equation without a solution formula we can still compute the solution. The direction field shows the way: from the start point, follow the segment of the field for a short step, then follow the segment at the new point, and so on.

::: definition def:euler-method (Euler's method)
Let $f : D \to \mathbb{R}$, $(x_0, y_0) \in D$ and $h > 0$. **Euler's method** with the step $h$ computes the points $x_k = x_0 + kh$ and the values
$$ y_{k+1} = y_k + h\, f(x_k, y_k), \qquad k = 0, 1, 2, \dots , $$ {#eq:ode-euler-step}
as long as $(x_k, y_k) \in D$. The value $y_k$ is the approximation to $y(x_k)$, and the broken line through the points $(x_k, y_k)$ is the Euler polygon.
:::

::: lean def:euler-method
:::

::: algorithm alg:euler-method (Euler's method)
1. input: the function $f$, the start $(x_0, y_0)$, the step $h > 0$ and the number of steps $n$
2. for $k = 0, 1, \dots, n - 1$: set $x_k = x_0 + kh$ and $y_{k+1} = y_k + h f(x_k, y_k)$
3. return $y_0, y_1, \dots, y_n$
:::

::: lean alg:euler-method
:::

The Go program of this chapter does exactly this.

```go file=examples/N1/euler/euler.go region=euler
for k := 0; k < n; k++ {
    x := x0 + float64(k)*h
    ys[k+1] = ys[k] + h*f(x, ys[k])
}
```

For $y' = y$, $y(0) = 1$, a step gives $y_{k+1} = (1 + h) y_k$, so $y_k = (1 + h)^k$. With $h = 1/n$ the value at $x = 1$ is $y_n = (1 + 1/n)^n$, which tends to $e$ by @def:euler-number. This is the interest of @ex:ode-interest, added $n$ times a year. @fig:ode-euler-method shows the Euler polygons for three steps.

::: figure fig:ode-euler-method {fig=n1-euler-method width=0.8}
Euler polygons for $y' = y$, $y(0) = 1$ on $[0, 2]$ with the steps $h = 0.5$, $0.25$ and $0.1$, and the solution $e^x$ (in colour). At $x = 2$ they give $1.5^4 = 5.06$, $1.25^8 = 5.96$ and $1.1^{20} = 6.73$, against $e^2 = 7.39$. Each polygon stays below $e^x$, because $1 + h < e^h$ and so $(1 + h)^k < e^{kh}$.
:::

## The error of Euler's method

The error at $x_k$ has two sources. In each step the method follows a straight line, while the solution curves; this is the local error. And from the second step on, the method uses the slope at $(x_k, y_k)$ in place of the slope at $(x_k, y(x_k))$, so errors of earlier steps are carried on. The Lipschitz condition controls the second source.

::: proposition prop:euler-method-error (The error of Euler's method)
Let $f$ satisfy a Lipschitz condition in $y$ with the constant $L > 0$ on $[x_0, x_0 + T] \times \mathbb{R}$. Let $y$ be a solution of @eq:ode-ivp on $[x_0, x_0 + T]$ that is twice differentiable, with $|y''| \le K$ there. Let $h > 0$ and $nh \le T$. Then the Euler values satisfy, for $k = 0, 1, \dots, n$,
$$ |y(x_k) - y_k| \le \frac{Kh}{2L} \left( e^{L(x_k - x_0)} - 1 \right) . $$ {#eq:ode-euler-bound}
:::

::: proof
By Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange), for each $k < n$ there is a $\xi_k$ between $x_k$ and $x_{k+1}$ with
$$ y(x_{k+1}) = y(x_k) + h\, y'(x_k) + \tfrac12 h^2 y''(\xi_k) = y(x_k) + h f(x_k, y(x_k)) + \tau_k, \qquad |\tau_k| \le \tfrac12 K h^2 . $$
Subtract @eq:ode-euler-step, and let $e_k = y(x_k) - y_k$. Then $e_{k+1} = e_k + h\big( f(x_k, y(x_k)) - f(x_k, y_k) \big) + \tau_k$, and the Lipschitz condition gives
$$ |e_{k+1}| \le (1 + hL)\, |e_k| + \tfrac12 K h^2 . $$
Since $e_0 = 0$, induction on $k$ gives
$$ |e_k| \le \tfrac12 K h^2 \sum_{j=0}^{k-1} (1 + hL)^j = \tfrac12 K h^2\, \frac{(1 + hL)^k - 1}{hL} = \frac{Kh}{2L} \big( (1 + hL)^k - 1 \big) . $$
Finally $1 + hL \le e^{hL}$, so $(1 + hL)^k \le e^{Lkh} = e^{L(x_k - x_0)}$.
:::

::: lean prop:euler-method-error
:::

So at a fixed point $x$ the error is at most a constant times $h$: if the step is halved, the bound is halved. A method with this property has order 1. For $y' = y$ on $[0, 1]$ we have $L = 1$ and $|y''| = e^x \le e$, so the bound at $x = 1$ is $\tfrac12 e (e - 1)\, h = 2.34\, h$. The true error is close to $\tfrac12 e\, h = 1.36\, h$.

## Heun's method

Euler's method uses only the slope at the left end of each step. Heun's method first makes an Euler step to guess the right end, and then steps with the mean of the slopes at the two ends. This is the trapezoidal rule of Chapter 13 for the integral in @eq:ode-integral-equation.

::: algorithm alg:heun-method (Heun's method)
1. input: the function $f$, the start $(x_0, y_0)$, the step $h > 0$ and the number of steps $n$
2. for $k = 0, 1, \dots, n - 1$:
3. $\quad$ set $s_1 = f(x_k, y_k)$ and $s_2 = f(x_k + h, y_k + h s_1)$
4. $\quad$ set $y_{k+1} = y_k + \tfrac12 h (s_1 + s_2)$
5. return $y_0, y_1, \dots, y_n$
:::

::: lean alg:heun-method
:::

```go file=examples/N1/euler/euler.go region=heun
for k := 0; k < n; k++ {
    x := x0 + float64(k)*h
    s1 := f(x, ys[k])             // the slope at the left end
    s2 := f(x+h, ys[k]+h*s1)      // the slope at the Euler guess for the right end
    ys[k+1] = ys[k] + h*(s1+s2)/2 // step with the mean slope
}
```

The error of Heun's method at a fixed $x$ is at most a constant times $h^2$, if $f$ is smooth enough. The proof follows the proof of @prop:euler-method-error, with a local error of size $h^3$. The tests of the example compute both methods for $y' = y$, $y(0) = 1$, and print the error at $x = 1$ for $h = 1/n$. This run was on a Linux server with Go 1.26:

| $n$ | $h$ | Euler error | ratio | Heun error | ratio |
| --- | --- | --- | --- | --- | --- |
| 10 | 0.1 | $1.2454 \times 10^{-1}$ | | $4.2010 \times 10^{-3}$ | |
| 20 | 0.05 | $6.4984 \times 10^{-2}$ | 1.916 | $1.0908 \times 10^{-3}$ | 3.851 |
| 40 | 0.025 | $3.3218 \times 10^{-2}$ | 1.956 | $2.7788 \times 10^{-4}$ | 3.925 |
| 640 | 0.0015625 | $2.1206 \times 10^{-3}$ | 1.997 | $1.1048 \times 10^{-6}$ | 3.995 |
| 1280 | 0.00078125 | $1.0611 \times 10^{-3}$ | 1.999 | $2.7636 \times 10^{-7}$ | 3.998 |

The table leaves out the rows for $n = 80, 160, 320$. The ratio is the error for the step $2h$ divided by the error for $h$. It tends to 2 for Euler and to 4 for Heun. At $n = 1280$ the program prints $n \cdot \text{error} = 1.3582$ for Euler, against $e/2 = 1.3591$, and $n^2 \cdot \text{error} = 0.4528$ for Heun, against $e/6 = 0.4530$. @fig:ode-euler-error shows the same errors on logarithmic scales, where they lie on lines with the slopes 1 and 2.

::: figure fig:ode-euler-error {fig=n1-euler-error width=0.8}
The error at $x = 1$ for $y' = y$, $y(0) = 1$, against the step $h$, on logarithmic scales: Euler's method (filled points) and Heun's method (hollow points, in colour), for $h = 0.1 \cdot 2^{-j}$, $j = 0, \dots, 7$. The dashed lines have the slopes 1 and 2. To gain one more correct digit, Euler needs 10 times as many steps, and Heun about 3.2 times as many.
:::

The logistic equation $y' = y(1 - y)$, $y(0) = 0.1$ gives the same picture. The true value is $y(4) = 0.858486$. With $h = 0.1$ the same run printed the errors $1.96 \times 10^{-3}$ for Euler and $3.46 \times 10^{-4}$ for Heun, and with $h = 0.01$ the errors $1.84 \times 10^{-4}$ and $3.49 \times 10^{-6}$.

Each step also adds a rounding error of about $10^{-16}$ in `float64`. For $y' = y$ even $n = 10^9$ steps give the error $1.359 \times 10^{-9}$ at $x = 1$, equal to $\tfrac12 e h$ to four digits, so here rounding does not matter yet.

::: pitfall pit:ode-euler-unstable (A small step is not small enough)
For $y' = -20y$, $y(0) = 1$, the solution $e^{-20x}$ decays fast. Euler's method gives $y_k = (1 - 20h)^k$. With $h = 0.125$ this is $(-1.5)^k$, which oscillates and grows: $y_{8} = 25.6$ at $x = 1$, where the solution is $2 \times 10^{-9}$. The values decay only for $h < 0.1$. The error bound @eq:ode-euler-bound is still true, but with $L = 20$ its factor $e^{20}$ makes it useless. Such equations are called stiff, and they need other methods (@exr:ode-euler-stability).
:::

::: check chk:ode-euler
1. Make two Euler steps with $h = 0.5$ for $y' = x + y$, $y(0) = 1$, and compare with the solution $y = 2e^x - x - 1$ at $x = 1$.
2. Show that one step of Heun's method for $y' = y$ gives $y_1 = 1 + h + h^2/2$, and compare with $e^h$.
3. By which factor must $h$ shrink to gain one correct digit with Euler's method? With Heun's method?
:::
