---
title: The integral as a function of its upper end
---

In Chapter 10 the ends of an interval of integration were fixed. Here the upper end varies. Throughout the chapter, $f$ is integrable on $[a, b]$. By additivity (@thm:integral-properties) it is then integrable on each interval $[a, x]$ with $a < x \le b$, so the following definition makes sense.

::: definition def:integral-function (Integral function)
Let $f$ be integrable on $[a, b]$. The **integral function** of $f$ with the base point $a$ is the function $F : [a, b] \to \mathbb{R}$ with
$$ F(x) = \int_a^x f(t) \, dt . $$ {#eq:ftc-integral-function}
In particular $F(a) = 0$.
:::

::: lean def:integral-function
:::

The letter $t$ in @eq:ftc-integral-function is a dummy variable, as the index $k$ of a sum $\sum_{k=1}^{n} a_k$. The value $F(x)$ depends on $x$, but not on the name of the variable of integration. Another base point $c$ in $[a, b]$ gives the function $x \mapsto \int_c^x f$, which is $F(x) - F(c)$ by @eq:ri-additivity-any-order. It differs from $F$ by a constant.

::: example ex:ftc-integral-functions (Two integral functions)
1. For $f(t) = t$ on $[0, b]$, the integral function is $F(x) = \int_0^x t \, dt = x^2/2$, by @exr:ri-integral-x.
2. Let $f(t) = -1$ for $t < 0$ and $f(t) = 1$ for $t \ge 0$, on $[-1, 1]$. For $x \le 0$, $F(x) = \int_{-1}^x (-1) \, dt = -(x + 1)$. For $x > 0$, additivity gives $F(x) = F(0) + \int_0^x 1 \, dt = -1 + x$. So $F(x) = |x| - 1$. The function $f$ jumps at 0, but $F$ is continuous there, with a corner.
:::

The second example shows a general fact. Integration makes a function smoother: a jump of $f$ becomes a corner of $F$. The next proposition says that $F$ is always continuous, and it gives a bound for the change of $F$.

::: proposition prop:integral-function-continuous (The integral function is continuous)
Let $f$ be integrable on $[a, b]$, with $|f(t)| \le B$ for all $t \in [a, b]$, and let $F$ be its integral function. Then
$$ |F(y) - F(x)| \le B \, |y - x| \qquad\text{for all } x, y \in [a, b] . $$ {#eq:ftc-lipschitz}
In particular $F$ is uniformly continuous on $[a, b]$.
:::

::: proof
Let $x < y$. By additivity, $F(y) - F(x) = \int_x^y f$. On $[x, y]$ we have $-B \le f(t) \le B$, so by @eq:ri-integral-bounds
$$ -B(y - x) \le \int_x^y f \le B(y - x) , $$
which is @eq:ftc-lipschitz. For $x > y$ exchange the two points, and for $x = y$ both sides are 0. Given $\varepsilon > 0$, take $\delta = \varepsilon/B$ if $B > 0$, and any $\delta > 0$ if $B = 0$. Then $|y - x| < \delta$ gives $|F(y) - F(x)| < \varepsilon$, so $F$ is uniformly continuous.
:::

::: lean prop:integral-function-continuous
:::

The bound @eq:ftc-lipschitz has a picture. The region between $x$ and $y$ lies inside a rectangle of width $|y - x|$ and height $B$ above and below the axis, so its signed area is at most $B |y - x|$ in absolute value.

::: pitfall pit:ftc-dummy-variable
Do not write $\int_a^x f(x) \, dx$. The letter $x$ then names the upper end, a fixed number, and also the variable that runs from $a$ to $x$. In @eq:ftc-integral-function the two roles have two letters. The same rule holds for sums: $\sum_{k=1}^{k} a_k$ makes no sense.
:::

::: check chk:ftc-integral-function
1. Find the integral function of $f(t) = 2t + 1$ on $[0, 3]$. Use linearity and @exr:ri-integral-x.
2. Let $f(t) = 1$ for $t \le 1$ and $f(t) = 3$ for $t > 1$, on $[0, 2]$. Find its integral function $F$, and the smallest $B$ for which @eq:ftc-lipschitz holds.
3. Dirichlet's function $D$ is bounded on $[0, 1]$. Does it have an integral function?
:::
