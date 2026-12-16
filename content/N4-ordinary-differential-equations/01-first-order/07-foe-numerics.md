---
title: Solving by a program
---

Most equations of this book have no formula for their solutions, and the running example $y' = y^2 - t$ is one of them. A program computes approximate values instead. N1 gave two methods (@alg:euler-method and @alg:heun-method): [[euler-method]] has order 1, so halving the step halves the error, and Heun's method has order 2. This section adds the method that most programs use for problems that are not stiff, and tests the three methods on an equation with a known solution.

## The classical Runge-Kutta method

Euler's method takes the slope at the start of a step. Heun's method takes the mean of the slopes at the start and at a predicted end. The method of order 4 takes four slopes: one at the start, two at the midpoint and one at the end.

::: algorithm alg:foe-rk4 (The classical Runge-Kutta method)
1. input: the function $f$, the start $(t_0, y_0)$, the step $h > 0$ and the number of steps $n$
2. for $k = 0, 1, \dots, n - 1$:
3. $\quad$ set $s_1 = f(t_k, y_k)$ and $s_2 = f(t_k + \tfrac12 h, y_k + \tfrac12 h s_1)$
4. $\quad$ set $s_3 = f(t_k + \tfrac12 h, y_k + \tfrac12 h s_2)$ and $s_4 = f(t_k + h, y_k + h s_3)$
5. $\quad$ set $y_{k+1} = y_k + \tfrac16 h (s_1 + 2 s_2 + 2 s_3 + s_4)$ and $t_{k+1} = t_0 + (k + 1) h$
6. return $y_0, y_1, \dots, y_n$
:::

The Go package `rk` of this volume has the three methods for $y$ in $\mathbb{R}^n$. A field is a function `Field` of $t$ and a slice $y$, and a method takes one step. Steps 3 to 5 are these lines of the function `RK4`.

```go file=examples/N4/rk/rk.go region=rk4
k1 := f(t, y)
k2 := f(t+h/2, axpy(y, h/2, k1))
k3 := f(t+h/2, axpy(y, h/2, k2))
k4 := f(t+h, axpy(y, h, k3))
z := make([]float64, len(y))
for i := range y {
    z[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
}
return z
```

Here `axpy(y, a, x)` is $y + a x$. The function `Solve` runs a method over the grid and is the loop of step 2.

```go file=examples/N4/rk/rk.go region=solve
h := (t1 - t0) / float64(n)
ts := make([]float64, n+1)
ys := make([][]float64, n+1)
ts[0], ys[0] = t0, append([]float64(nil), y0...)
for k := 0; k < n; k++ {
    ys[k+1] = m(f, ts[k], ys[k], h)
    ts[k+1] = t0 + float64(k+1)*h
}
return ts, ys
```

The weights $\frac16, \frac26, \frac26, \frac16$ come from a known rule. When $f$ depends only on $t$, the equation is $y' = f(t)$ and its solution is an integral. Then $s_2 = s_3 = f(t_k + \frac12 h)$, and the step is
$$ y_{k+1} = y_k + \frac{h}{6} \Big( f(t_k) + 4 f\big(t_k + \tfrac{h}{2}\big) + f(t_k + h) \Big) , $$ {#eq:foe-rk4-simpson}
which is [[simpson-rule]] on $[t_k, t_k + h]$. By @thm:simpson-error its error on one step is at most a constant times $h^5$, and on $n = (t_1 - t_0)/h$ steps it is at most a constant times $h^4$.

## A test with a known solution

For $y' = y$, $y(0) = 1$, the exact value at $t = 1$ is $e$. One step of each method multiplies $y$ by a polynomial in $h$:
$$ 1 + h , \qquad 1 + h + \frac{h^2}{2} , \qquad 1 + h + \frac{h^2}{2} + \frac{h^3}{6} + \frac{h^4}{24} . $$ {#eq:foe-rk-factors}
These are the Taylor polynomials of $e^h$ of degree $1$, $2$ and $4$. With $h = 1/n$, the computed value is the $n$-th power of the factor. The table gives the errors $|y_n - e|$ for $n$ steps of size $h = 1/n$.

| $n$ | Euler | Heun | Runge-Kutta |
| --- | --- | --- | --- |
| 10 | $1.2454 \cdot 10^{-1}$ | $4.2010 \cdot 10^{-3}$ | $2.0843 \cdot 10^{-6}$ |
| 20 | $6.4984 \cdot 10^{-2}$ | $1.0908 \cdot 10^{-3}$ | $1.3580 \cdot 10^{-7}$ |
| 40 | $3.3218 \cdot 10^{-2}$ | $2.7788 \cdot 10^{-4}$ | $8.6662 \cdot 10^{-9}$ |
| 80 | $1.6797 \cdot 10^{-2}$ | $7.0127 \cdot 10^{-5}$ | $5.4730 \cdot 10^{-10}$ |
| 160 | $8.4463 \cdot 10^{-3}$ | $1.7614 \cdot 10^{-5}$ | $3.4385 \cdot 10^{-11}$ |

Each time $n$ doubles, the error of Euler's method is divided by about $2$, that of Heun's method by about $4$, and that of the Runge-Kutta method by about $16$. So the three methods have the orders $1$, $2$ and $4$ on this problem. With $40$ steps, the method of order $4$ is more accurate than Euler's method with ten million steps, at four evaluations of $f$ a step. @fig:foe-rk-errors draws the table on logarithmic axes, where an error $C h^p$ is a line of slope $p$.

::: figure fig:foe-rk-errors {fig=n4-foe-rk-errors width=0.8}
The errors of the table against the step $h$, on logarithmic axes, for $h = 1/10, \dots, 1/320$. The points of the three methods lie near lines of slope $1$ (Euler), $2$ (Heun) and $4$ (Runge-Kutta).
:::

The Go test `TestOrder` of the package runs the three methods on this problem and checks the measured orders. The test `TestSpring` solves the system $x' = v$, $v' = -x$ in $\mathbb{R}^2$, whose solution is $(\cos t, -\sin t)$ for $x(0) = 1$, $v(0) = 0$. The methods work on systems with no change, since the steps use only sums and multiples of vectors. Chapter 2 shows that each equation of order $n$ is a system of $n$ equations of first order, so the same program solves equations of higher order as well.

::: pitfall pit:foe-blow-up-numerics
A program gives a number for each step, even where no solution exists. The solution of $y' = y^2$, $y(0) = 1$ is $1/(1 - t)$, which goes to infinity at $t = 1$. The Runge-Kutta method with $h = 0.1$ gives $y(1) \approx 82.0$, and with $h = 0.05$ it gives $y(1) \approx 164.0$. Both are finite, and neither is close to a value of the solution. The sign of trouble is that the result changes by a large amount when $h$ is halved. A computed value that has not been compared with a run at half the step should not be trusted.
:::

The table shows the order, but it proves nothing about other equations. Why is the error of a method of order $p$ at most a constant times $h^p$ on a bounded interval, and what does the constant depend on? How can a program choose its step from an estimate of the error? These are questions for Chapter 4, which proves that the solutions depend smoothly on their data. That theory is what makes the error bounds possible.

::: check chk:foe-numerics
1. Take one step of the Runge-Kutta method with $h = 1$ for $y' = 2t$, $y(0) = 0$. Why is the result exact?
2. For $y' = -y$, $y(0) = 1$, find the factor of one Runge-Kutta step, and the condition on $h$ under which the computed values decrease.
3. A run with $n = 100$ gives $2.4512$ and a run with $n = 200$ gives $2.4513$, both with the Runge-Kutta method. Estimate the error of the second run.
:::
