---
title: Exercises
---

::: exercise exr:num-float-facts {level=1}
1. What is the distance between neighbouring floating point numbers in $[1024, 2048)$?
2. Which of $0.375$, $0.2$, $10^{20}$ and $2^{-1050}$ are floating point numbers in the sense of @def:num-float?
:::

::: exercise exr:num-contraction-check {level=1}
Decide whether $g$ is a contraction on $I$. If it is, give a constant $L$ and the fixed point.

1. $g(x) = x/2 + 1/x$ on $I = [1, 2]$.
2. $g(x) = x^2$ on $I = [0, \tfrac13]$.
3. $g(x) = 1 + 1/x$ on $I = [\tfrac32, 2]$.
4. $g(x) = x - x^3$ on $I = [-\tfrac12, \tfrac12]$.
:::

::: exercise exr:num-trapezoid-hand {level=1}
The integral $\int_0^1 dx/(1 + x^2)$ equals $\pi/4 = 0.785398\ldots$; Chapter 16 proves this.

1. Compute $T_2$, $T_4$ and $S_4$ as fractions and as decimals.
2. Compare the errors with the bounds of @thm:trapezoidal-error and @thm:simpson-error. Use $\lvert f'' \rvert \le 2$ and $\lvert f^{(4)} \rvert \le 24$ on $[0, 1]$.
:::

::: exercise exr:num-panels {level=1}
How many panels does @thm:trapezoidal-error ask for to compute $\ln 3 = \int_1^3 dx/x$ within $10^{-8}$? How many does @thm:simpson-error ask for?
:::

::: exercise exr:num-heron-newton {level=2}
Early computers had no division. This exercise computes $1/a$ for $a > 0$ with additions and products only.

1. Show that Newton's method for $f(x) = 1/x - a$ is $x_{n+1} = x_n (2 - a x_n)$.
2. Show that $1 - a x_{n+1} = (1 - a x_n)^2$. Deduce that the iteration converges to $1/a$ if and only if $0 < x_0 < 2/a$, and that the convergence is quadratic.
:::

::: exercise exr:num-exactness {level=2}
1. Prove @eq:num-simpson-panel: if $q$ is a polynomial of degree at most 2, then $\int_{c-h}^{c+h} q = \tfrac{h}{3} (q(c - h) + 4 q(c) + q(c + h))$. Reduce to $c = 0$ and check the formula for $1$, $t$ and $t^2$.
2. Show that the formula holds for $t^3$ but fails for $t^4$.
:::

::: exercise exr:num-cube-root {level=2}
1. Show that Newton's method for $x^3 - 2$ is $x_{n+1} = \tfrac13 (2 x_n + 2/x_n^2)$.
2. Compute $x_1$, $x_2$, $x_3$ from $x_0 = 1$ as fractions, and their errors.
3. Use @prop:num-newton-convex to show that the iteration converges to $\sqrt[3]{2}$ from every $x_0 > 0$.
:::

::: exercise exr:num-richardson-difference {level=2}
The central difference $D(h) = (f(x + h) - f(x - h))/(2h)$ approximates $f'(x)$.

1. Use @thm:taylor-lagrange to show $D(h) = f'(x) + c h^2 + O(h^4)$ for a function with five bounded derivatives, with $c = f'''(x)/6$.
2. For $f(x) = 1/x$ at $x = 1$, compute $D(0.1)$, $D(0.05)$ and the Richardson value @eq:num-richardson with $p = 2$. Compare with $f'(1) = -1$.
:::

::: exercise exr:num-compute {level=2 compute=true}
Use the programs of this chapter or your own.

1. Newton's own example: solve $x^3 - 2x - 5 = 0$ by Newton's method from $x_0 = 2$. How many steps give all 16 digits? How many does bisection on $[2, 3]$ need?
2. Compute $\int_0^1 4/(1 + x^2)\,dx = \pi$ by $T_n$, $S_n$ and Romberg's method. For each, find the smallest $n$, or the smallest number of rows, that gives 10 correct digits.
:::

::: exercise exr:num-simpson-sharp {level=2}
Take $f(x) = x^4$ on $[-1, 1]$ and $n = 2$. Compute $S_2(f)$ and its error, and show that the error equals the bound of @thm:simpson-error. So the constant $\tfrac1{180}$ cannot be made smaller.
:::

::: exercise exr:num-double-root {level=3}
Let $f(x) = (x - p)^2 q(x)$, where $q$ is twice differentiable with $q(p) \ne 0$.

1. Show that Newton's method converges only linearly near $p$, with $e_{n+1}/e_n \to \tfrac12$.
2. Show that the modified iteration $x_{n+1} = x_n - 2 f(x_n)/f'(x_n)$ converges quadratically near $p$.
3. Why can bisection not find $p$? With rounding errors $\eta$ in the values of $f$, how close to $p$ can any method get? Compare with $\eta/\mu$ of @prop:num-bisection-rounding.
:::

::: exercise exr:num-midpoint {level=3}
The midpoint rule is $M_n(f) = h \sum_{k=1}^n f(a + (k - \tfrac12) h)$.

1. Prove $\lvert M_n(f) - \int_a^b f \rvert \le (b - a) h^2 M_2/24$.
2. Show that $M_n(f) \le \int_a^b f$ when $f'' \ge 0$, so the midpoint rule and the trapezoidal rule bracket the integral of a convex function.
3. Show that $(T_n + 2 M_n)/3 = S_{2n}$.
:::

::: exercise exr:num-secant {level=3}
The secant method replaces the tangent by the line through the last two points:
$$ x_{n+1} = x_n - f(x_n) \frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})} . $$

1. Run four steps for $x^3 - x - 1$ from $x_0 = 1$ and $x_1 = 2$.
2. Show that near a simple root $e_{n+1} \approx C e_n e_{n-1}$ with $C = f''(p)/(2 f'(p))$.
3. With $d_n = -\log_{10} \lvert e_n \rvert$, deduce $d_{n+1} \approx d_n + d_{n-1}$, and show that the order is the golden ratio $(1 + \sqrt 5)/2 \approx 1.618$.
:::

::: exercise exr:num-kantorovich {level=4 source=ortega2000}
Kantorovich's theorem needs information at the start only. Let $f$ be differentiable on an interval $J$, with $\lvert f'(x) - f'(y) \rvert \le \gamma \lvert x - y \rvert$ for $x, y \in J$. Let $x_0 \in J$ with $f'(x_0) \ne 0$, and put $\beta = 1/\lvert f'(x_0) \rvert$, $\eta = \lvert f(x_0)/f'(x_0) \rvert$ and $\kappa = \beta \gamma \eta$. Suppose $\kappa \le \tfrac12$ and that $J$ contains $[x_0 - t^*, x_0 + t^*]$ with $t^* = (1 - \sqrt{1 - 2\kappa})/(\beta \gamma)$.

1. Let $t_0 = 0$ and let $t_n$ be the Newton iterates for the quadratic $\phi(t) = \tfrac12 \beta\gamma t^2 - t + \eta$ from $t_0$. Show that $t_n$ increases to the smaller root $t^*$ of $\phi$.
2. Prove by induction that $\lvert x_{n+1} - x_n \rvert \le t_{n+1} - t_n$. Use the bound $\lvert f(x_{n+1}) \rvert \le \tfrac{\gamma}{2} \lvert x_{n+1} - x_n \rvert^2$ and a lower bound for $\lvert f'(x_{n+1}) \rvert$.
3. Deduce that $x_n$ converges to a root $p$ of $f$ with $\lvert p - x_0 \rvert \le t^*$.
:::

## Talk about it

- A friend says: "Newton's method doubles the digits in each step, so it is always better than bisection." Discuss when this is true. Find three equations where bisection is the better choice.
- The a posteriori bound of @thm:contraction-fixed-point and the stopping rule of @prop:num-newton-stop both use the last step. Discuss why a small step does not prove a small error for a general sequence, and what extra fact makes it work in each case.
- A small project: a Romberg program that stops when two neighbouring diagonal entries agree. Test it on $x^4$, $\sqrt x$ and $\lvert x - \tfrac13 \rvert$, and explain where the stopping rule is wrong.
