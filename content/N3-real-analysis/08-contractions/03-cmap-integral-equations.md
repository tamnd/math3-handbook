---
title: Integral equations
---

In an integral equation the unknown is a function, and it appears under an integral sign. Two forms are standard. In the first, the integral runs over a fixed interval. In the second, its upper end is the variable.

::: definition def:cmap-integral-equation (Integral equations of the second kind)
Let $g \in C[a, b]$ and $\lambda \in \mathbb{R}$. Let $k$ be a continuous function on the square $[a, b]^2$. The **integral equation** of Fredholm for the unknown $f \in C[a, b]$ is
$$ f(x) = g(x) + \lambda \int_a^b k(x, y) f(y) \, dy \qquad (a \le x \le b) . $$ {#eq:cmap-fredholm}
Let $k$ be a continuous function on the triangle $\Delta = \{ (t, s) : a \le s \le t \le b \}$. The integral equation of Volterra is
$$ f(t) = g(t) + \lambda \int_a^t k(t, s) f(s) \, ds \qquad (a \le t \le b) . $$ {#eq:cmap-volterra}
The function $k$ is the [kernel]{.idx} of the equation.
:::

The words "second kind" mean that the unknown also appears outside the integral. In an equation of the first kind, such as $\int_a^b k(x, y) f(y) \, dy = g(x)$, it does not, and these equations behave much worse.

## Fredholm equations with a small kernel

Let $K$ be the integral operator $Kf(x) = \int_a^b k(x, y) f(y) \, dy$ on $C[a, b]$, with the max norm. @sec:nsp-operators showed that $K$ is a bounded linear map with
$$ \lVert K \rVert \le \max_{x} \int_a^b |k(x, y)| \, dy \le M (b - a) , \qquad M = \max |k| . $$
The equation @eq:cmap-fredholm is $f - \lambda K f = g$, the equation @eq:cmap-linear with $T = \lambda K$. So by @prop:cmap-neumann it has exactly one solution when $|\lambda| \, \lVert K \rVert < 1$, and the solution is
$$ f = \sum_{n = 0}^\infty \lambda^n K^n g = g + \lambda K g + \lambda^2 K^2 g + \cdots . $$
Each term is an integral of $g$ against an iterated kernel, and the iterates $f_{n+1} = g + \lambda K f_n$ compute the partial sums.

::: example ex:cmap-fredholm (A kernel of rank one)
Take $k(x, y) = xy$ on $[0, 1]^2$ and $g = 1$, so the equation is $f(x) = 1 + \lambda \int_0^1 x y f(y) \, dy$. Here $\lVert K \rVert = \tfrac12$, so the contraction principle gives a solution for $|\lambda| < 2$. The equation says that $f(x) = 1 + \lambda c x$, with the number $c = \int_0^1 y f(y) \, dy$. Put this form into the definition of $c$:
$$ c = \int_0^1 y (1 + \lambda c y) \, dy = \tfrac12 + \tfrac{\lambda c}{3} , \qquad c = \frac{3}{2(3 - \lambda)} . $$
So for each $\lambda \ne 3$ there is exactly one solution, $f(x) = 1 + 3 \lambda x / \big( 2 (3 - \lambda) \big)$. The terms of the series are $K^n 1 = x/(2 \cdot 3^{n-1})$ for $n \ge 1$, so the Neumann series converges for $|\lambda| < 3$, beyond the range $|\lambda| < 2$ of the contraction principle.
:::

The example shows the limits of the method. The condition $|\lambda| \, \lVert K \rVert < 1$ is sufficient and not necessary, and for $|\lambda| > 3$ a solution exists while the series diverges. Fredholm found the solution for all $\lambda$ outside a discrete set by other means, and N7 treats his theory.

## Volterra equations

For a Volterra equation the method works for every $\lambda$. Let $V$ be the Volterra operator with the kernel $k$:
$$ Vf(t) = \int_a^t k(t, s) f(s) \, ds . $$
The norm of $\lambda V$ can be large. Its powers are small, since each application of $V$ adds a factor $t - a$ and a factor from the integral of a power.

::: theorem thm:cmap-volterra (Volterra equations)
Let $k$ be continuous on the triangle $\Delta$, with $M = \max_\Delta |k|$. Then $V$ is a bounded linear map of $C[a, b]$, and
$$ |V^n f(t)| \le \frac{M^n (t - a)^n}{n!} \, \lVert f \rVert_\infty \qquad (a \le t \le b, \ n \ge 0) . $$ {#eq:cmap-volterra-bound}
For each $g \in C[a, b]$ and each $\lambda \in \mathbb{R}$ the equation @eq:cmap-volterra has exactly one solution $f \in C[a, b]$. For each $f_0 \in C[a, b]$ the iterates $f_{n+1} = g + \lambda V f_n$ converge to it uniformly on $[a, b]$.
:::

::: proof
First, $Vf$ is continuous. The triangle $\Delta$ is compact, so $k$ is uniformly continuous on it by @thm:mcont-heine-cantor. Let $\varepsilon > 0$, and take $\delta > 0$ with $|k(t', s) - k(t, s)| < \varepsilon$ when $|t' - t| < \delta$ and both points lie in $\Delta$. For $a \le t < t' \le b$ with $t' - t < \delta$,
$$ |Vf(t') - Vf(t)| \le \int_a^t |k(t', s) - k(t, s)| \, |f(s)| \, ds + \int_t^{t'} |k(t', s)| \, |f(s)| \, ds \le \big( (b - a) \varepsilon + M \delta \big) \lVert f \rVert_\infty . $$
The right side is small when $\varepsilon$ and $\delta$ are small. The map $V$ is linear, and $|Vf(t)| \le M (t - a) \lVert f \rVert_\infty$, so $V$ is bounded.

The bound @eq:cmap-volterra-bound holds for $n = 0$. If it holds for $n$, then
$$ |V^{n+1} f(t)| \le \int_a^t M \, \frac{M^n (s - a)^n}{n!} \, \lVert f \rVert_\infty \, ds = \frac{M^{n+1} (t - a)^{n+1}}{(n + 1)!} \, \lVert f \rVert_\infty . $$
So $\lVert (\lambda V)^n \rVert \le c_n$ with $c_n = (|\lambda| M (b - a))^n / n!$. The series $\sum c_n$ converges, to $e^{|\lambda| M (b - a)}$. By @prop:cmap-neumann, $I - \lambda V$ is a bijection of $C[a, b]$, which gives exactly one solution $f$.

For the iterates, induction gives $f_n = \sum_{k < n} (\lambda V)^k g + (\lambda V)^n f_0$. The first term converges to $f$, and the second has the norm at most $c_n \lVert f_0 \rVert_\infty \to 0$.
:::

The map $F(h) = g + \lambda V h$ need not be a contraction for the max norm. Its powers are: $F^n(h) - F^n(h') = (\lambda V)^n (h - h')$, so $F^n$ is a contraction once $c_n < 1$. @exr:cmap-power-contraction shows that a map with a contracting power has a unique fixed point. @sec:cmap-picard finds a norm for which $F$ itself is a contraction.

::: example ex:cmap-volterra-cosh (Iterates of a Volterra equation)
Take $f(t) = 1 + \int_0^t (t - s) f(s) \, ds$ on $[0, b]$, so $\lambda = 1$ and $k(t, s) = t - s$. From $f_0 = 1$,
$$ f_1(t) = 1 + \int_0^t (t - s) \, ds = 1 + \frac{t^2}{2} , \qquad f_2(t) = 1 + \frac{t^2}{2} + \frac{t^4}{24} , $$
and by induction $f_n(t) = \sum_{k \le n} t^{2k}/(2k)!$. The limit is $\cosh t$. Write the integral as $t \int_0^t f(s) \, ds - \int_0^t s f(s) \, ds$. By @thm:ftc-first, a solution of the equation satisfies $f'(t) = \int_0^t f(s) \, ds$ and $f'' = f$, with $f(0) = 1$ and $f'(0) = 0$. So the Volterra equation is an initial value problem in integral form.
:::

::: check chk:cmap-integral-equations
1. Show that $f(x) = \tfrac12 \int_0^1 \sin(x + y) f(y) \, dy + x$ has exactly one continuous solution on $[0, 1]$.
2. Find the first two iterates of $f(t) = 1 + \int_0^t f(s) \, ds$ from $f_0 = 1$, and the solution.
3. For the Volterra operator with $k = 1$ on $[0, 1]$, find $V^n 1$ and $\lVert V^n \rVert$.
:::
