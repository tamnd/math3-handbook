---
title: The secant method
---

Newton's method needs $f'$. Often $f'$ has no formula, or costs more than $f$. The slope of the line through the last two points replaces it, and the method keeps most of the speed.

::: definition def:nle-secant (Secant method)
From two starting points $x_0 \ne x_1$ the **secant method** takes
$$ x_{n + 1} = x_n - f(x_n) \frac{x_n - x_{n - 1}}{f(x_n) - f(x_{n - 1})} \qquad (n \ge 1) , $$ {#eq:nle-secant}
the zero of the line through $(x_{n - 1}, f(x_{n - 1}))$ and $(x_n, f(x_n))$, as long as $f(x_n) \ne f(x_{n - 1})$.
:::

::: lean def:nle-secant
:::

```go file=examples/C1/roots/newton.go region=secant
if f1 == f0 {
    break
}
dx := f1 * (xs[n] - xs[n-1]) / (f1 - f0)
xs = append(xs, xs[n]-dx)
if math.Abs(dx) <= tol {
    break
}
f0, f1 = f1, f(xs[n+1])
```

A non-example: regula falsi takes the zero of a chord too, but through the ends of a bracket, not through the last two points. That keeps the bracket and costs the speed, as @prop:nle-regula-falsi-linear shows. The secant method keeps no bracket.

On $x^3 - 2x - 5$ from $x_0 = 3$ and $x_1 = 2$ the Go example prints $n$, $x_n$, $e_n$ and $e_{n + 1}/(e_n e_{n - 1})$:

```text
1 2 -9.46e-02 0.4173
2 2.0588235294117645 -3.57e-02 0.5942
3 2.0965586368192448  2.01e-03 0.5707
4 2.0945105535565185 -4.09e-05 0.5625
5 2.0945514353309673 -4.62e-08 0.5631
```

Then $x_6$ has the error $1.1 \cdot 10^{-12}$ and $x_7 = p$. The quotients tend to the constant $C = f''(p)/(2 f'(p)) = 0.5630$ of Newton's method.

## The order of the secant method

::: theorem thm:nle-secant-order (The secant method has order φ) {lean="none: the proof needs the error formula of linear interpolation at each step and an induction with the Fibonacci numbers, and it is long"}
Let $f$ be twice continuously differentiable on $I = [p - r, p + r]$ with $f(p) = 0$, $\lvert f' \rvert \ge m > 0$ and $\lvert f'' \rvert \le M$ on $I$, and put $K = M/(2m)$.

1. If $x_{n - 1} \ne x_n$ lie in $I$, then $e_{n + 1} = \dfrac{f''(\xi_n)}{2 f'(\eta_n)} e_n e_{n - 1}$ for some $\xi_n, \eta_n \in I$.
2. If $x_0, x_1 \in I$ and $\delta = K \max(\lvert e_0 \rvert, \lvert e_1 \rvert) < 1$, then all points lie in $I$ and $K \lvert e_n \rvert \le \delta^{F_n}$, where $F_0 = F_1 = 1$ and $F_{n + 1} = F_n + F_{n - 1}$.
:::

::: proof
1. Let $L$ be the line through the two points; its slope is $f'(\eta_n)$ by the mean value theorem, and $L(x_{n + 1}) = 0$. Fix $x \in I$ different from $x_{n - 1}, x_n$, and choose $c$ so that $\varphi(t) = f(t) - L(t) - c (t - x_n)(t - x_{n - 1})$ vanishes at $t = x$. Then $\varphi$ has three zeros, so by Rolle's theorem $\varphi''(\xi) = f''(\xi) - 2c = 0$ for some $\xi \in I$. At $x = p$ this gives $-L(p) = \tfrac12 f''(\xi) e_n e_{n - 1}$, while $L(p) = L(p) - L(x_{n + 1}) = -f'(\eta_n) e_{n + 1}$. If $p$ is one of the two points, both sides vanish.
2. Put $d_n = K \lvert e_n \rvert$. Part 1 gives $d_{n + 1} \le d_n d_{n - 1}$ as long as the points lie in $I$, and then $\lvert e_{n + 1} \rvert \le d_{n - 1} \lvert e_n \rvert \le \lvert e_n \rvert$, so they do. Induction gives $d_n \le \delta^{F_n}$.
:::

Since $F_n$ grows like $\phi^{n + 1}/\sqrt{5}$ with the golden ratio $\phi = (1 + \sqrt{5})/2 = 1.618$, the number of correct digits in the bound grows by the factor $\phi$ in each step. The same number comes out of a guess $\lvert e_{n + 1} \rvert \approx A \lvert e_n \rvert^q$. Put it into $\lvert e_{n + 1} \rvert \approx \lvert C \rvert \lvert e_n \rvert \lvert e_{n - 1} \rvert$ and compare the powers of $\lvert e_n \rvert$: $q = 1 + 1/q$, so $q = \phi$ and $A = \lvert C \rvert^{1/\phi}$. For our example $A = 0.7011$. @exr:nle-secant-full proves that this is the asymptotic error constant.

## Cost per digit

Let one value of $f$ cost 1 and one value of $f'$ cost $\theta$. A Newton step costs $1 + \theta$ and multiplies the digits by 2; a secant step costs 1 and multiplies them by $\phi$. Per unit of cost the digits grow by the factors $2^{1/(1 + \theta)}$ and $\phi$. The secant method wins when
$$ 1 + \theta > \frac{\log 2}{\log \phi} = 1.4404 , \qquad \text{that is} \qquad \theta > 0.44 . $$ {#eq:nle-cost}
@fig:nle-orders counts every value of $f$ or $f'$ as 1, so $\theta = 1$.

::: figure fig:nle-orders {fig=c1-nle-orders width=0.9}
The errors of six methods on $x^3 - 2x - 5$ against the number of values of $f$ and $f'$. Bisection and regula falsi fall along straight lines, with the rates $\tfrac12$ and $0.3684$. The Illinois, secant and Newton curves bend down. Brent's method (dots) needs 8 values.
:::

::: pitfall pit:nle-secant-form
Write the step as a correction to $x_n$, as in @eq:nle-secant. The equal form $(x_{n - 1} f(x_n) - x_n f(x_{n - 1}))/(f(x_n) - f(x_{n - 1}))$ subtracts two nearly equal products near the root, and loses digits by cancellation.
:::

::: check chk:nle-secant
1. Do one secant step for $x^2 - 2$ from $x_0 = 1$ and $x_1 = 2$.
2. Find the first $n$ with $F_n \ge 100$. What does this say about the bound of @thm:nle-secant-order?
3. If $f'$ costs as much as $f$, which method gives more digits per unit of cost?
:::
