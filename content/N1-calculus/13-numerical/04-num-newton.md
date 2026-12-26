---
title: Newton's method
---

Newton's method uses the derivative. Near a point $x_n$ the graph of a differentiable $f$ is close to its tangent line (@def:tangent-line)
$$ y = f(x_n) + f'(x_n)(x - x_n) , $$
and the tangent line meets the axis at one point when $f'(x_n) \ne 0$. That point is the next approximation, as @fig:num-newton-tangents shows.

::: definition def:newton-iteration (Newton's method)
Let $f$ be differentiable on an interval. **Newton's method** for $f(x) = 0$ starts from a point $x_0$ and sets
$$ x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} , \qquad n = 0, 1, 2, \ldots $$ {#eq:num-newton}
as long as $f'(x_n) \ne 0$. It is the fixed point iteration of $N(x) = x - f(x)/f'(x)$.
:::

::: lean def:newton-iteration
:::

::: figure fig:num-newton-tangents {fig=n1-newton-tangents width=1.0}
Newton's method for $f(x) = x^3 - x - 1$ from $x_0 = 2$. In each panel the tangent line at $(x_n, f(x_n))$ meets the axis at $x_{n+1}$: $x_1 = 1.5455$, $x_2 = 1.3596$, $x_3 = 1.3258$. Each panel zooms in on the one before.
:::

From $x_0 = 1.5$ the program of this section prints $n$, $x_n$ and $\lvert x_n - p \rvert$:

```text
0  1.5000000000000000  1.8e-01
1  1.3478260869565217  2.3e-02
2  1.3252003989509069  4.8e-04
3  1.3247181739990537  2.2e-07
4  1.3247179572447898  4.4e-14
5  1.3247179572447461  0.0e+00
```

The number of correct digits about doubles in each step, which is quadratic convergence (@def:order-of-convergence). Bisection needs 52 steps for the result of step 5.

::: example ex:num-heron-newton (Heron's iteration is Newton's method)
For $f(x) = x^2 - c$ with $c > 0$, @eq:num-newton is
$$ x_{n+1} = x_n - \frac{x_n^2 - c}{2 x_n} = \frac12 \Bigl( x_n + \frac{c}{x_n} \Bigr) , $$
which is Heron's iteration @alg:cpl-heron of Chapter 3.
:::

Taylor's theorem explains the doubling: the tangent line at $x_n$ misses the graph at $p$ by an amount of the size $(x_n - p)^2$.

::: theorem thm:newton-quadratic (Quadratic convergence of Newton's method)
Let $f$ be twice differentiable on $I = [p - r, p + r]$ with $f(p) = 0$, and let $m > 0$ and $M_2$ be constants with
$$ \lvert f'(x) \rvert \ge m \quad\text{and}\quad \lvert f''(x) \rvert \le M_2 \qquad \text{for all } x \in I . $$
Put $K = M_2/(2m)$. If $x_0 \in I$ and $K \lvert x_0 - p \rvert < 1$, then all Newton iterates lie in $I$, they converge to $p$, and their errors $e_n = x_n - p$ satisfy
$$ \lvert e_{n+1} \rvert \le K e_n^2 \qquad\text{and}\qquad K \lvert e_n \rvert \le (K \lvert e_0 \rvert)^{2^n} . $$ {#eq:num-newton-quadratic}
:::

::: proof
Suppose $x_n \in I$ and $K \lvert e_n \rvert < 1$. Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange), of order 1 at $x_n$, gives a $\xi$ between $x_n$ and $p$ with
$$ 0 = f(p) = f(x_n) + f'(x_n)(p - x_n) + \frac{f''(\xi)}{2} (p - x_n)^2 . $$
Divide by $f'(x_n)$, which is not 0, and use @eq:num-newton:
$$ x_{n+1} - p = x_n - \frac{f(x_n)}{f'(x_n)} - p = \frac{f''(\xi)}{2 f'(x_n)} (x_n - p)^2 . $$ {#eq:num-newton-error}
Since $\xi$ and $x_n$ lie in $I$, this gives $\lvert e_{n+1} \rvert \le K e_n^2$. Then $\lvert e_{n+1} \rvert \le (K \lvert e_n \rvert) \lvert e_n \rvert < \lvert e_n \rvert \le r$, so $x_{n+1} \in I$, and $K \lvert e_{n+1} \rvert \le (K \lvert e_n \rvert)^2 < 1$. By induction all iterates lie in $I$, and $K \lvert e_n \rvert \le (K \lvert e_0 \rvert)^{2^n}$. Since $K \lvert e_0 \rvert < 1$, the right side tends to 0, so $x_n \to p$.
:::

::: lean thm:newton-quadratic
:::

For $f(x) = x^3 - x - 1$ take $r = 0.12$, so that $I \subseteq [1.2, 1.45]$. On this interval $f'(x) = 3x^2 - 1 \ge 3.32 = m$ and $f''(x) = 6x \le 8.7 = M_2$, so $K = 8.7/6.64 \approx 1.31$. From $x_0 = 1.4$ we have $\lvert e_0 \rvert = 0.0753$ and $K \lvert e_0 \rvert = 0.0986 < 1$. The theorem promises $\lvert e_2 \rvert \le 7.2 \cdot 10^{-5}$ and $\lvert e_3 \rvert \le 6.8 \cdot 10^{-9}$; the computed errors are $2.1 \cdot 10^{-5}$ and $4.2 \cdot 10^{-10}$. By @eq:num-newton-error, $e_{n+1}/e_n^2 \to f''(p)/(2 f'(p)) \approx 0.932$.

The theorem is local: it does not say how to find a start close enough to $p$. For a convex increasing function any start on the right of the root works.

::: proposition prop:num-newton-convex (Newton's method for a convex increasing function)
Let $f$ be twice differentiable on $[a, b]$ with $f' > 0$ and $f'' \ge 0$ there, and let $p \in [a, b]$ with $f(p) = 0$. Then for every $x_0 \in [p, b]$ the Newton iterates decrease and converge to $p$.
:::

::: proof
Let $x_n \in [p, b]$. Then $f(x_n) \ge f(p) = 0$ and $f'(x_n) > 0$, so $x_{n+1} \le x_n$. By @thm:taylor-lagrange there is a $\xi$ between $p$ and $x_n$ with $0 = f(p) = f(x_n) + f'(x_n)(p - x_n) + f''(\xi)(p - x_n)^2/2 \ge f(x_n) + f'(x_n)(p - x_n)$. Divide by $f'(x_n)$ to get $p - x_n + f(x_n)/f'(x_n) \le 0$, that is $x_{n+1} \ge p$. So the iterates decrease and stay in $[p, b]$. By @thm:monotone-convergence they have a limit $q \in [p, b]$. As $f$ and $f'$ are continuous, @cor:cont-sequential applied to $x_{n+1} = x_n - f(x_n)/f'(x_n)$ gives $q = q - f(q)/f'(q)$, that is $f(q) = 0$. As $f$ is strictly increasing, $q = p$.
:::

::: lean prop:num-newton-convex
:::

For $x^3 - x - 1$ on $[1, 2]$ we have $f'(x) \ge 2$ and $f''(x) = 6x > 0$, so every start in $[p, 2]$ works. The next proposition gives the stopping rule of the program.

::: proposition prop:num-newton-stop (The last step bounds the error)
Under the hypotheses of @thm:newton-quadratic, if $K \lvert e_n \rvert \le \tfrac12$ then
$$ \lvert x_n - p \rvert \le 2 \lvert x_{n+1} - x_n \rvert \qquad\text{and}\qquad \lvert x_{n+1} - p \rvert \le 4 K \lvert x_{n+1} - x_n \rvert^2 . $$
:::

::: proof
By the triangle inequality and @eq:num-newton-quadratic, $\lvert e_n \rvert \le \lvert x_{n+1} - x_n \rvert + \lvert e_{n+1} \rvert \le \lvert x_{n+1} - x_n \rvert + (K \lvert e_n \rvert) \lvert e_n \rvert \le \lvert x_{n+1} - x_n \rvert + \lvert e_n \rvert/2$. This gives the first bound. The second follows from $\lvert e_{n+1} \rvert \le K e_n^2$.
:::

::: lean prop:num-newton-stop
:::

::: algorithm alg:newton (Newton's method)
1. given $f$ and $f'$, a start $x$, a tolerance $\tau > 0$ and a step limit $N$
2. for $n = 1, 2, \ldots, N$
3. | if $f'(x) = 0$ then report a flat tangent and stop
4. | set $y = x - f(x)/f'(x)$ and $s = \lvert y - x \rvert$
5. | set $x = y$
6. | if $s \le \tau$ then return $x$
7. report that the limit $N$ was reached
:::

::: lean alg:newton
:::

The Go version also stops when a step gives a value that is not a finite number.

```go file=examples/N1/newton/newton.go region=newton
x = x0
for n = 1; n <= maxSteps; n++ {
    d := df(x)
    if d == 0 {
        return x, n, ErrFlat
    }
    next := x - f(x)/d
    if math.IsNaN(next) || math.IsInf(next, 0) {
        return x, n, ErrNoConvergence
    }
    step := math.Abs(next - x)
    x = next
    if step <= tol {
        return x, n, nil
    }
}
```

Far from the root Newton's method can fail, as @fig:num-newton-failures shows. In (a) the iteration repeats 0 and 1 forever, far from the root $-1.769$. In (c) the cube root gives $N(x) = -2x$, so every step doubles the distance to the root 0, where $f'$ is not defined.

::: figure fig:num-newton-failures {fig=n1-newton-failures width=0.9}
Three failures of Newton's method. (a) A cycle: for $x^3 - 2x + 2$ the steps go from 0 to 1 and back to 0. (b) A nearly flat tangent: for $x^3 - x - 1$ the step from $0.5$ lands at $-5$. (c) A runaway: for the cube root the iterates $1, -2, 4$ move away from the root 0.
:::

A multiple root slows the method down. For $f(x) = (x - 1)^2$ we have $f'(1) = 0$, and $N(x) = x - (x - 1)/2 = (x + 1)/2$. From $x_0 = 2$ the iterates are $2, 1.5, 1.25, 1.125$: the error halves in each step, which is linear convergence with the rate $\tfrac12$, no better than bisection.

::: pitfall pit:num-newton-local (Newton's method is local)
@thm:newton-quadratic promises quadratic convergence only from a start close to a simple root. From an arbitrary start it can cycle, jump far away or find a different root. A safe plan is to use bisection until the hypotheses hold, then Newton's method for the last digits.
:::

::: check chk:num-newton
1. Write Newton's method for $f(x) = x^2 - 5$ and compute $x_1$ and $x_2$ from $x_0 = 2$ as fractions.
2. A Newton iteration has $K = 2$ and $\lvert e_0 \rvert = 0.1$. Bound $\lvert e_3 \rvert$.
3. What does Newton's method do for $f(x) = x^2 + 1$ from $x_0 = 1$?
:::
