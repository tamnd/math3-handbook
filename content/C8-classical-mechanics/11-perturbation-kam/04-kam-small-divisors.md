---
title: Small divisors
---

Averaging works up to the time $1/\varepsilon$. For longer times we want to remove the perturbation by a change of variables. This leads to one linear equation. Its solution has denominators that can be as small as we like, and the whole theory turns on this fact.

## The homological equation

We look for a symplectic change of variables near the identity that makes $H_0 + \varepsilon H_1$ depend on the actions only, up to terms of the size $\varepsilon^2$. By @prop:hjac-generating we can take the generating function $\langle\varphi, J\rangle + \varepsilon S(\varphi, J)$. Then $I = J + \varepsilon\,\partial S/\partial\varphi$, and
$$ H_0(I) + \varepsilon H_1(\varphi, I) = H_0(J) + \varepsilon\Bigl( \bigl\langle\nu(J), \tfrac{\partial S}{\partial\varphi}\bigr\rangle + H_1(\varphi, J) \Bigr) + O(\varepsilon^2) . $$ {#eq:kam-first-order}
The bracket must not depend on $\varphi$. Its mean is the mean of $H_1$. For a fixed $J$ we write $h(\varphi) = H_1(\varphi, J)$, with the Fourier coefficients $h_z$. So the condition is the homological equation
$$ \Bigl\langle\nu, \frac{\partial S}{\partial\varphi}\Bigr\rangle = -(h - h_0) . $$ {#eq:kam-homological}
Take Fourier coefficients on both sides. The coefficient with the index $z \in \mathbb{Z}^n$ gives $i\langle z, \nu\rangle S_z = -h_z$ for $z \ne 0$.

::: proposition prop:kam-homological (Solution of the homological equation)
Let $\nu \in \mathbb{R}^n$ and let $h$ be a continuous function on $T^n$.

1. Let $h$ be a trigonometric polynomial. There is a solution $S$ of class $C^1$ if and only if $\langle z, \nu\rangle \ne 0$ for each $z \ne 0$ with $h_z \ne 0$. Then one solution is
$$ S(\varphi) = -\sum_{z \ne 0,\, h_z \ne 0}\frac{h_z}{i\langle z, \nu\rangle}e^{i\langle z, \varphi\rangle} . $$ {#eq:kam-homological-series}

2. Suppose that $\lvert\langle z, \nu\rangle\rvert \ge \gamma\lvert z\rvert^{-\tau}$ for all $z \ne 0$, with $\gamma > 0$ and $\tau > 0$. Suppose also that $\lvert h_z\rvert \le M(1 + \lvert z\rvert)^{-r}$ with $r > \tau + n + 1$. Then the series @eq:kam-homological-series converges to a solution of class $C^1$, and this solution is unique up to a constant.
:::

::: proof
*Claim 1.* Let $S$ be a $C^1$ solution. Partial integration gives the coefficient $iz_jS_z$ for $\partial S/\partial\varphi_j$. So $i\langle z, \nu\rangle S_z = -h_z$ for $z \ne 0$, and $h_z \ne 0$ forces $\langle z, \nu\rangle \ne 0$. If the condition holds, then @eq:kam-homological-series is a finite sum, and one differentiates it term by term.

*Claim 2.* Here $\lvert z\rvert$ is the greatest of the numbers $\lvert z_j\rvert$. The terms of the series, and of its first derivatives, are at most $\lvert z\rvert\cdot\lvert h_z\rvert\cdot\lvert z\rvert^\tau/\gamma \le (M/\gamma)\lvert z\rvert^{\tau + 1 - r}$. At most $2n\,3^{n - 1}m^{n - 1}$ vectors $z$ have $\lvert z\rvert = m$. So the sum over all $z$ is at most a constant times $\sum_mm^{\tau + n - r}$, and this converges because $\tau + n - r < -1$. By @prop:nsp-m-test the series and the series of the derivatives converge uniformly, so $S$ is of class $C^1$ and has the derivatives we expect. The function $h$ has an absolutely convergent Fourier series, so it is the sum of this series. Indeed the difference is continuous and has all Fourier coefficients $0$, so it is $0$ by @thm:sw-complex. Hence $S$ solves the equation.

The difference $u$ of two solutions satisfies $\langle\nu, \partial u/\partial\varphi\rangle = 0$. So $u$ is constant on each orbit $\varphi + t\nu$. Since $\nu$ is nonresonant, each orbit is dense by @prop:larn-weyl, and $u$ is constant.
:::

::: lean prop:kam-homological
:::

::: example ex:kam-pendulum-first (The fast pendulum to the second order)
Let $n = 1$ and $H = \frac12I^2 + \varepsilon\cos\varphi$ with $I > 0$. This is a pendulum that turns over. Here $\nu(J) = J$, so $J\,\partial S/\partial\varphi = -\cos\varphi$ and $S = -\frac1J\sin\varphi$. We put $I = J - \frac\varepsilon J\cos\varphi$ into $H$:
$$ H = \frac{J^2}2 - \varepsilon\cos\varphi + \frac{\varepsilon^2\cos^2\varphi}{2J^2} + \varepsilon\cos\varphi = \frac{J^2}2 + \frac{\varepsilon^2}{2J^2}\cos^2\varphi . $$ {#eq:kam-pendulum-first}
The term of the first order is gone. The mean of the rest suggests $E = \frac12J^2 + \varepsilon^2/(4J^2)$ up to higher orders. The true action confirms this. It is the mean of $\sqrt{2(E - \varepsilon\cos\varphi)}$ over $\varphi$, and this is $\sqrt{2E}\,\bigl( 1 - \varepsilon^2/(16E^2) + \cdots \bigr)$. The divisor is $J$. The formulas are useless for small $J$, where the pendulum swings and does not turn over.
:::

The numbers $\langle z, \nu\rangle$ are the **small divisors** of the problem. They are never $0$ for a nonresonant $\nu$. But they come close to $0$, and the next proposition says how close they must come.

@fig:kam-divisors compares a nonresonant vector with a resonant one.

::: figure fig:kam-divisors {fig=c8-kam-divisors width=0.95}
The least value of $\lvert\langle z, \nu\rangle\rvert$ for $0 < \lvert z\rvert \le m$, on logarithmic scales, for $\nu = (1, \alpha)$. (a) For the golden number $\alpha = (\sqrt5 - 1)/2$ the least value stays above the line $0.38/m$. (b) For the rational number $\alpha = 3/5$ it is $0$ from $m = 5$ on, and the graph stops there.
:::

## Diophantine frequencies

::: definition def:kam-diophantine (Diophantine condition)
A vector $\nu \in \mathbb{R}^n$ satisfies the **Diophantine condition** with the constants $\gamma > 0$ and $\tau > 0$ if
$$ \lvert\langle z, \nu\rangle\rvert \ge \frac\gamma{\lvert z\rvert^\tau} \qquad \text{for all } z \in \mathbb{Z}^n , \; z \ne 0 , $$ {#eq:kam-diophantine}
where $\lvert z\rvert = \max_j\lvert z_j\rvert$. We also say that $\nu$ is Diophantine.
:::

::: lean def:kam-diophantine
:::

From here on $\tau$ is this exponent. It is not the slow time of @sec:kam-averaging.

::: proposition prop:kam-dirichlet (Dirichlet: small divisors always exist)
Let $n \ge 2$, $\nu \in \mathbb{R}^n$ and $\lvert\nu\rvert_1 = \lvert\nu_1\rvert + \cdots + \lvert\nu_n\rvert$. For each integer $N \ge 1$ there is a $z \in \mathbb{Z}^n$ with $0 < \lvert z\rvert \le N$ and
$$ \lvert\langle z, \nu\rangle\rvert \le \frac{\lvert\nu\rvert_1}{N^{n - 1}} . $$ {#eq:kam-dirichlet}
So no vector satisfies @eq:kam-diophantine with $\tau < n - 1$.
:::

::: proof
Consider the $(N + 1)^n$ vectors $w$ with entries in $\{0, 1, \dots, N\}$. The numbers $\langle w, \nu\rangle$ lie in an interval of the length $N\lvert\nu\rvert_1$. Divide it into $(N + 1)^n - 1$ equal parts. Two different vectors $w$ and $w'$ have their numbers in the same part. Then $z = w - w'$ is not $0$, $\lvert z\rvert \le N$, and
$$ \lvert\langle z, \nu\rangle\rvert \le \frac{N\lvert\nu\rvert_1}{(N + 1)^n - 1} \le \frac{N\lvert\nu\rvert_1}{N^n} = \frac{\lvert\nu\rvert_1}{N^{n - 1}} . $$ {#eq:kam-pigeonhole}
If $\nu$ satisfied @eq:kam-diophantine with $\tau < n - 1$, then $\gamma N^{-\tau} \le \lvert\nu\rvert_1N^{-(n - 1)}$ for all $N$. This is false for large $N$.
:::

::: lean prop:kam-dirichlet
:::

::: proposition prop:kam-diophantine-measure (Most vectors are Diophantine)
Let $\tau > n - 1$. The set of all $\nu \in \mathbb{R}^n$ that satisfy @eq:kam-diophantine for no $\gamma > 0$ has measure zero.
:::

::: lean prop:kam-diophantine-measure
:::

You prove this in @exr:kam-diophantine-measure. For a fixed $z$ the bad vectors lie in the slab $\lvert\langle z, \nu\rangle\rvert < \gamma\lvert z\rvert^{-\tau}$ about a hyperplane. The slabs are infinitely many and dense, but their total volume in a ball is at most a constant times $\gamma$. @fig:kam-diophantine shows them for $n = 2$.

::: figure fig:kam-diophantine {fig=c8-kam-diophantine width=0.7}
The unit square of vectors $\nu$ for $n = 2$. Each grey strip holds vectors with $\lvert\langle z, \nu\rangle\rvert < \gamma\lvert z\rvert^{-\tau}$ for one $z$, with $\gamma = 0.1$, $\tau = 1.5$ and $\lvert z\rvert \le 12$. The strips go through $0$ and become thin as $\lvert z\rvert$ grows. What remains is white. The accent line has the golden slope, and away from $0$ it runs in the white part.
:::

The union of all strips is strange. It is open and dense, since it contains a dense set of resonant vectors, and it is still small in measure. Two meanings of the word "most" differ here.

::: example ex:kam-golden (The golden number)
Let $\nu = (1, \alpha)$ with $\alpha = (\sqrt5 - 1)/2$. This vector is Diophantine with $\tau = n - 1 = 1$, the smallest value that @prop:kam-dirichlet allows. You prove in @exr:kam-golden that $\gamma = (3 - \sqrt5)/2 \approx 0.382$ is possible. The records come from Fibonacci numbers.

| $\lvert z\rvert$ | 1 | 2 | 3 | 5 | 8 | 13 |
| --- | --- | --- | --- | --- | --- | --- |
| $z$ | $(1, -1)$ | $(-1, 2)$ | $(-2, 3)$ | $(-3, 5)$ | $(-5, 8)$ | $(-8, 13)$ |
| $\lvert\langle z, \nu\rangle\rvert$ | 0.3820 | 0.2361 | 0.1459 | 0.0902 | 0.0557 | 0.0344 |
| $\lvert z\rvert\cdot\lvert\langle z, \nu\rangle\rvert$ | 0.3820 | 0.4721 | 0.4377 | 0.4508 | 0.4458 | 0.4477 |
:::

## The Lindstedt series

The Diophantine condition has nothing to do for one frequency. But the idea of Lindstedt is already visible there: develop the frequency in powers of $\varepsilon$ together with the solution.

::: definition def:kam-lindstedt-series (Lindstedt series)
Let $x'' + x = \varepsilon f(x, x')$. A **Lindstedt series** for the periodic solution with $x(0) = A$ and $x'(0) = 0$ is a pair of power series
$$ x = x_0(s) + \varepsilon x_1(s) + \varepsilon^2x_2(s) + \cdots , \qquad \nu = 1 + \varepsilon\nu_1 + \varepsilon^2\nu_2 + \cdots , \qquad s = \nu t , $$ {#eq:kam-lindstedt}
that solve the equation in each order of $\varepsilon$, where all $x_k$ have the period $2\pi$ in $s$.
:::

::: lean def:kam-lindstedt-series
:::

::: algorithm alg:kam-lindstedt (One order of the Lindstedt series)
*Input:* the terms $x_0, \dots, x_{k-1}$ and $\nu_1, \dots, \nu_{k-1}$.

1. Put @eq:kam-lindstedt into $\nu^2x_{ss} + x = \varepsilon f(x, \nu x_s)$ and collect the terms with $\varepsilon^k$. This gives $x_k'' + x_k = r_k(s)$, where $r_k$ contains the unknown number $\nu_k$.
2. Choose $\nu_k$ so that $r_k$ has no term with $\cos s$. If a term with $\sin s$ remains, then stop: there is no such series.
3. Solve for $x_k$ with $x_k(0) = 0$ and $x_k'(0) = 0$, one Fourier term at a time.

*Output:* $\nu_k$ and $x_k$.
:::

Step 2 removes the secular terms. A force $\cos s$ on an oscillator of frequency $1$ gives the solution $\frac12s\sin s$, and this is not periodic. This is the case $\langle z, \nu\rangle = 0$ of @prop:kam-homological in another form.

::: proposition prop:kam-lindstedt-duffing (The frequency of the Duffing oscillator)
Let $x'' + x + \varepsilon x^3 = 0$ with $x(0) = A$, $x'(0) = 0$, and let $\delta = \varepsilon A^2 \ge 0$. The Lindstedt series begins with
$$ \nu = 1 + \tfrac38\varepsilon A^2 + O(\varepsilon^2) , \qquad x = A\cos s + \varepsilon\,\frac{A^3}{32}(\cos 3s - \cos s) + O(\varepsilon^2) . $$ {#eq:kam-duffing-series}
The true frequency satisfies
$$ 1 + \tfrac38\delta - \tfrac{57}{256}\delta^2 \le \nu \le 1 + \tfrac38\delta . $$ {#eq:kam-duffing-bounds}
:::

::: lean prop:kam-lindstedt-duffing
:::

You prove this in @exr:kam-duffing. The bounds matter: they turn a formal series into a statement about the true frequency. The package checks them with the period integral of @prop:phpl-period.

```go file=examples/C8/kam/kam.go region=duffing
force := func(x float64) float64 { return -x - eps*x*x*x }
step := func(x, v, h float64) (float64, float64) {
    k1, l1 := v, force(x)
    k2, l2 := v+h/2*l1, force(x+h/2*k1)
    k3, l3 := v+h/2*l2, force(x+h/2*k2)
    k4, l4 := v+h*l3, force(x+h*k3)
    return x + h/6*(k1+2*k2+2*k3+k4), v + h/6*(l1+2*l2+2*l3+l4)
}
t, x, v := math.Pi/2/(1+3*eps*a*a/8), a, 0.0
for i := 0; i < m; i++ {
    x, v = step(x, v, t/float64(m))
}
for i := 0; i < 20 && math.Abs(x) > 1e-14*a; i++ {
    s := -x / v
    x, v = step(x, v, s)
    t += s
}
return math.Pi / 2 / t
```

| $\varepsilon$ | $A$ | $\nu$ | $1 + \frac38\varepsilon A^2$ | difference |
| --- | --- | --- | --- | --- |
| 0.01 | 1 | 1.003742 | 1.003750 | 0.000008 |
| 0.1 | 1 | 1.036717 | 1.037500 | 0.000783 |
| 0.1 | 2 | 1.138908 | 1.150000 | 0.011092 |
| 0.1 | 3 | 1.289811 | 1.337500 | 0.047689 |
| 1 | 1 | 1.317776 | 1.375000 | 0.057224 |

The first order is good for the frequency even where the curves move far from the harmonic motion, as @fig:kam-duffing shows.

::: figure fig:kam-duffing {fig=c8-kam-duffing width=0.95}
The Duffing oscillator $x'' + x + \varepsilon x^3 = 0$. (a) The frequency against $\varepsilon A^2$ (accent), the first order $1 + \frac38\varepsilon A^2$ (dashed) and the lower bound of @eq:kam-duffing-bounds (light). (b) For $\varepsilon = 0.1$ and $A = 3$, the solution (accent), the curve $A\cos t$ with the wrong frequency $1$ (light), and $A\cos(\nu_*t)$ with $\nu_* = 1 + \frac38\varepsilon A^2$ (dashed).
:::

With two or more frequencies the Lindstedt series has the denominators of @prop:kam-homological in each order. If they converged on an open set of actions, the system would have $n$ integrals. By a theorem of Poincaré this is false in general [@poincare1892], and you prove a case of it in @exr:kam-poincare. That leaves the question whether they converge for a fixed Diophantine frequency vector.

::: check chk:kam-small-divisors
1. Solve @eq:kam-homological for $h = \cos\varphi_1 + \cos(\varphi_1 - \varphi_2)$ and $\nu = (1, \alpha)$. For which $\alpha$ is there no solution?
2. Is $\nu = (1, \sqrt2, 1 + \sqrt2)$ Diophantine?
3. What goes wrong in @alg:kam-lindstedt for the damped equation $x'' + x = -\varepsilon x'$?
:::
