---
title: Newton's method
---

[[newton-method|Newton's method]] $x_{n + 1} = x_n - f(x_n)/f'(x_n)$ of @def:newton-iteration on $x^3 - 2x - 5$ from $x_0 = 3$ reaches $p$ in six steps. The Go example prints $n$, $x_n$, $e_n$ and $e_{n + 1}/e_n^2$, and then a run of a second example below:

```text
0 3  9.05e-01 0.3238
1 2.3599999999999999  2.65e-01 0.4633
2 2.1271967801588163  3.26e-02 0.5485
3 2.095136036933634  5.85e-04 0.5627
4 2.0945516738242675  1.92e-07 0.5645
 3.0e-04 6.8e-08 3.3e-15 -2.2e-16
```

The quotients tend to $f''(p)/(2 f'(p)) = 6p/(2(3p^2 - 2)) = 0.5630$. Then $x_5$ has the error $2.1 \cdot 10^{-14}$ and $x_6 = p$. The step in Go:

```go file=examples/C1/roots/newton.go region=newton
x := xs[n]
dx := f(x) / df(x)
xs = append(xs, x-dx)
if math.Abs(dx) <= tol || math.IsNaN(dx) {
    break
}
```

## The local theorem

@thm:newton-quadratic bounds the errors by $K e_n^2$. The next theorem gives the exact error and its limit.

::: theorem thm:nle-newton-local (Local convergence of Newton's method) {lean="none: the proof needs Taylor's theorem with a remainder at each step and an induction that keeps the points in the interval, and it is long"}
Let $f$ be twice continuously differentiable on $I = [p - r, p + r]$ with $f(p) = 0$, $\lvert f' \rvert \ge m > 0$ and $\lvert f'' \rvert \le M$ on $I$, and put $K = M/(2m)$.

1. If $x_n \in I$, then $e_{n + 1} = \dfrac{f''(\xi_n)}{2 f'(x_n)} e_n^2$ for some $\xi_n$ between $x_n$ and $p$.
2. If $x_0 \in I$ and $K \lvert e_0 \rvert < 1$, then all $x_n$ lie in $I$, $\lvert e_{n + 1} \rvert \le K e_n^2$, and $x_n \to p$.
3. If moreover $e_n \ne 0$ for all $n$, then $e_{n + 1}/e_n^2 \to f''(p)/(2 f'(p))$.
:::

::: proof
1. Taylor's theorem at $x_n$ gives $0 = f(p) = f(x_n) - f'(x_n) e_n + \tfrac12 f''(\xi_n) e_n^2$. Divide by $f'(x_n)$ and use $x_{n + 1} = x_n - f(x_n)/f'(x_n)$.
2. Part 1 gives $\lvert e_{n + 1} \rvert \le K e_n^2 = (K \lvert e_n \rvert) \lvert e_n \rvert < \lvert e_n \rvert$, so $x_{n + 1} \in I$ and $K \lvert e_{n + 1} \rvert < K \lvert e_n \rvert$. By induction $K \lvert e_n \rvert \le (K \lvert e_0 \rvert)^{2^n} \to 0$.
3. $\xi_n \to p$ and $x_n \to p$, and $f''$ and $f'$ are continuous.
:::

For $x^3 - 2x - 5$ and $r = 0.5$ we get $m = f'(p - r) = 5.628$, $M = f''(p + r) = 15.57$ and $K = 1.383$. Then $K r = 0.69 < 1$, so every $x_0$ in $[1.59, 2.59]$ works. The start $x_0 = 3$ lies outside, and the next proposition covers it.

::: proposition prop:nle-newton-convex (Monotone convergence) {lean="none: the proof needs Taylor's theorem with a remainder at each step and a monotone limit, and it is long"}
Let $f$ be twice differentiable on $[a, b]$ with a root $p$. Let $f'$ have no zero and $f''$ one sign ($\ge 0$ or $\le 0$) on $[a, b]$. If $f' f'' \ge 0$, Newton's method converges monotonically to $p$ from every $x_0 \in [p, b]$; if $f' f'' \le 0$, from every $x_0 \in [a, p]$.
:::

::: proof
For $f' > 0$ and $f'' \ge 0$ this is @prop:num-newton-convex. Newton's method gives the same points for $-f$ as for $f$, and $-f$ changes the signs of $f'$ and $f''$. For $\tilde{f}(x) = f(-x)$ on $[-b, -a]$ the points are $-x_n$, and the sign of $f'$ changes while that of $f''$ does not. These two changes reduce the other three cases to the first.
:::

For $x^3 - 2x - 5$ on $[2, 3]$ both derivatives are positive, so $x_0 = 3$ converges, from above. A non-example: $f(x) = x^3 - 2x + 2$ from $x_0 = 0$ gives $x_1 = 1$ and $x_2 = 0$, a cycle that never converges. Here $f''$ changes sign at 0.

## Division and square roots

Newton's method for $f(x) = 1/x - a$ gives $x_{n + 1} = x_n (2 - a x_n)$, with no division. The residual $r_n = 1 - a x_n$ satisfies $r_{n + 1} = r_n^2$. For $f(y) = 1/y^2 - a$ the step is $y_{n + 1} = y_n (3 - a y_n^2)/2$, and $r_n = 1 - a y_n^2$ satisfies $r_{n + 1} = (3 r_n^2 + r_n^3)/4$. Then $\sqrt{a} = a \cdot (1/\sqrt{a})$. For $a = 2$ from $y_0 = 0.7$, so $r_0 = 0.02$, the last line of the output shows $r_1$ to $r_4$, which reach the level of rounding in three steps.

## Basins of attraction

The set of starts from which Newton's method converges to a root is its basin of attraction. In the complex plane the basins can have a complex shape, as @fig:nle-newton-basins shows for $z^3 = 1$.

::: figure fig:nle-newton-basins {fig=c1-nle-newton-basins width=0.6}
The basins of the three cube roots of 1 for Newton's method $z \leftarrow z - (z^3 - 1)/(3 z^2)$, one tint per root. The picture has the symmetry of a rotation by $120^\circ$. Near each line where two basins meet, all three tints appear at every scale.
:::

## Multiple roots

At a root of multiplicity $m \ge 2$ we have $f'(p) = 0$, and @thm:nle-newton-local does not apply.

::: proposition prop:nle-multiple-root (Newton's method at a multiple root)
Let $f(x) = (x - p)^m h(x)$ with $m \ge 2$, $h$ continuously differentiable and $h(p) \ne 0$. Then Newton's map $N$ has $(N(x) - p)/(x - p) \to (m - 1)/m$, so the convergence is linear. The modified map $N_m(x) = x - m f(x)/f'(x)$ satisfies
$$ \frac{N_m(x) - p}{(x - p)^2} \to \frac{h'(p)}{m h(p)} \qquad (x \to p) . $$
:::

::: proof
Put $e = x - p$. Then $f'(x) = e^{m - 1} (m h + e h')$, so $f/f' = e h/(m h + e h')$. Hence
$$ N(x) - p = e \Bigl( 1 - \frac{h}{m h + e h'} \Bigr) , \qquad N_m(x) - p = \frac{e^2 h'}{m h + e h'} , $$
with $h$ and $h'$ at $x$. Let $x \to p$.
:::

::: lean prop:nle-multiple-root
:::

Take $f(x) = (x - 1)^3 (x + 2)$, stored as $x^4 - x^3 - 3x^2 + 5x - 2$, from $x_0 = 2$. The plain errors shrink by $2/3$, and the modified errors satisfy $e_{n + 1} \approx e_n^2/9$, since $h'(1)/(3 h(1)) = 1/9$. The Go example prints the plain errors at $n = 10$ and $30$, the quotient $e_{20}/e_{19}$, and the modified errors:

```text
plain: 2.0e-02 5.9e-06 rate 0.6667
 7.7e-02 6.4e-04 4.5e-08 4.5e-08
```

Neither run reaches 1. Near the root $f(x) \approx 3 e^3$, while the rounding errors of Horner's method are of the order of $u \sum \lvert a_i \rvert = 12u$ by @thm:flp-horner-backward, so the computed $f$ is noise once $\lvert e \rvert \lesssim (4u)^{1/3} = 7.6 \cdot 10^{-6}$. An $m$-fold root is found only to about $u^{1/m}$; see @fig:nle-multiple-root.

::: figure fig:nle-multiple-root {fig=c1-nle-multiple-root width=0.85}
Newton's method at the triple root of $(x - 1)^3 (x + 2)$ from $x_0 = 2$. The plain errors (dots) fall by $2/3$ per step and stop at $4.4 \cdot 10^{-6}$, where $f$ computes to 0. The modified steps reach $4.5 \cdot 10^{-8}$ in three steps. The dashed line is $(4u)^{1/3}$.
:::

::: pitfall pit:nle-newton-unsafe
Do not run Newton's method without a bracket or a bound on the number of steps. A zero of $f'$ sends the next point far away, and a cycle never ends.
:::

::: check chk:nle-newton
1. Do two Newton steps for $x^2 - 2$ from $x_0 = 2$.
2. Show that $1 - a x_{n + 1} = (1 - a x_n)^2$ for the division step.
3. Which rate does Newton's method have at a double root, and how do you restore order 2?
:::
