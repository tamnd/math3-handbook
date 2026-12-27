---
title: The mean value theorem for integrals
---

The mean of $n$ numbers $y_1, \dots, y_n$ is their sum divided by $n$. A Riemann sum with equal pieces, $\frac{b - a}{n} \sum f(x_k)$, divided by $b - a$, is the mean of $n$ values of $f$. As the pieces get finer, these means tend to $\frac{1}{b - a} \int_a^b f$. So for $f$ integrable on $[a, b]$ we call
$$ \mu = \frac{1}{b - a} \int_a^b f $$
the mean value of $f$ on $[a, b]$. In terms of area, $\mu$ is the height of the rectangle over $[a, b]$ that has the same area as the region under the graph, as in @fig:ri-mean-value-integral. If the temperature in a room is $f(t)$ at the time $t$, the mean temperature over a day is $\mu$.

::: figure fig:ri-mean-value-integral {fig=n1-mean-value-integral width=0.8}
The function $f(x) = 1 + x - 0.3x^2$ on $[0, 3]$ has the integral $4.8$, so its mean value is $\mu = 1.6$. The dashed rectangle of height $\mu$ over $[0, 3]$ has the same area as the shaded region. The graph meets the height $\mu$ at $c_1 \approx 0.785$ and $c_2 \approx 2.549$.
:::

By @eq:ri-integral-bounds the mean value lies between the infimum and the supremum of $f$. For a continuous function both are values, and the intermediate value theorem fills the gap.

::: proposition prop:mean-value-integral (Mean value theorem for integrals)
Let $f$ be continuous on $[a, b]$. Then there is a point $c \in [a, b]$ with
$$ \int_a^b f = f(c) \, (b - a) . $$
:::

::: proof
By @thm:continuous-integrable $f$ is integrable. By the extreme value theorem (@thm:extreme-value) there are points $s, t \in [a, b]$ with $f(s) \le f(x) \le f(t)$ for all $x \in [a, b]$. By @eq:ri-integral-bounds,
$$ f(s) \le \mu = \frac{1}{b - a} \int_a^b f \le f(t) . $$
By the intermediate value theorem (@thm:intermediate-value) on the closed interval between $s$ and $t$, there is a point $c$ between them with $f(c) = \mu$. If $s = t$, take $c = s$. Then $\int_a^b f = \mu (b - a) = f(c)(b - a)$.
:::

::: lean prop:mean-value-integral
:::

::: example ex:ri-mean-numbers (The numbers of the figure)
For $f(x) = 1 + x - 0.3x^2$ on $[0, 3]$, linearity and the integrals $\int_0^3 1 \, dx = 3$, $\int_0^3 x \, dx = \tfrac92$ and $\int_0^3 x^2 \, dx = 9$ (@exr:ri-integral-x) give
$$ \int_0^3 f = 3 + \frac92 - 0.3 \cdot 9 = 4.8 , \qquad \mu = 1.6 . $$
The equation $1 + c - 0.3c^2 = 1.6$, that is $0.3c^2 - c + 0.6 = 0$, has the roots $c = (1 \pm \sqrt{0.28})/0.6$, about $0.785$ and $2.549$. Both lie in $[0, 3]$, so the point of the theorem need not be unique.
:::

For $x^2$ on $[0, 1]$ the mean value is $\tfrac13$, and the point is $c = 1/\sqrt3 \approx 0.577$. It is not the midpoint $\tfrac12$: the graph is steeper on the right, and the large values there pull the mean up.

::: example ex:ri-mean-fails (A jump breaks the theorem)
Let $f = 0$ on $[0, 1)$ and $f = 1$ on $[1, 2]$. By additivity and @exr:ri-change-one-point, $\int_0^2 f = 0 + 1 = 1$, so the mean value is $\tfrac12$. The function never takes the value $\tfrac12$, so no point $c$ exists. Continuity is needed.
:::

A second form puts a weight inside the integral. Chapter 13 uses this form for the error bounds of numerical integration.

::: proposition prop:ri-weighted-mean-value (Mean value theorem with a weight)
Let $f$ and $g$ be continuous on $[a, b]$, with $g(x) \ge 0$ for all $x$. Then there is a point $c \in [a, b]$ with
$$ \int_a^b f g = f(c) \int_a^b g . $$
:::

::: proof
The product $fg$ is continuous, so it is integrable. Let $f(s)$ and $f(t)$ be the minimum and the maximum of $f$. Since $g \ge 0$, we have $f(s) g(x) \le f(x) g(x) \le f(t) g(x)$ for all $x$, and the order rule with linearity gives
$$ f(s) \int_a^b g \le \int_a^b fg \le f(t) \int_a^b g . $$
If $\int_a^b g = 0$, the outer terms are 0, so $\int fg = 0$, and each $c$ works. Otherwise $\int g > 0$, and the quotient $\int fg / \int g$ lies in $[f(s), f(t)]$. By @thm:intermediate-value it is $f(c)$ for some $c$ between $s$ and $t$.
:::

::: lean prop:ri-weighted-mean-value
:::

With $g = 1$ this is @prop:mean-value-integral. Without the sign condition on $g$ the result fails: on $[-1, 1]$ with $f(x) = g(x) = x$, $\int fg = \tfrac23$ by @exr:ri-integral-x, but $\int g = 0$.

The proof of the next fact uses continuity in a different way. It says that a continuous function that is positive at one point has a positive integral.

::: proposition prop:ri-positive-integral (A positive value gives a positive integral)
Let $f$ be continuous on $[a, b]$ with $f(x) \ge 0$ for all $x$, and $f(x_0) > 0$ for some $x_0 \in [a, b]$. Then $\int_a^b f > 0$.
:::

::: proof
By @prop:cont-sign there is a $\delta > 0$ with $f(x) > f(x_0)/2$ for all $x \in [a, b]$ with $|x - x_0| < \delta$. Let $[p, q]$ be the intersection of $[a, b]$ with $[x_0 - \delta/2, x_0 + \delta/2]$; then $p < q$, and $f(x) > f(x_0)/2$ on $[p, q]$. Let $h = f(x_0)/2$ on $[p, q]$ and $h = 0$ elsewhere on $[a, b]$. Then $f \ge h$. By additivity, $\int_a^b h = 0 + h \cdot (q - p) + 0 > 0$, where @exr:ri-change-one-point handles the values at $p$ and $q$. The order rule gives $\int f \ge \int h > 0$.
:::

::: lean prop:ri-positive-integral
:::

So a continuous function $f \ge 0$ with $\int_a^b f = 0$ is the zero function. @exr:ri-positive shows that continuity is needed for this.

::: check chk:ri-mean-value
1. Find the mean value of $f(x) = x$ on $[a, b]$, and the point $c$ of @prop:mean-value-integral.
2. Find all points $c$ of @prop:mean-value-integral for $f(x) = x^2$ on $[-1, 1]$.
3. Use @prop:ri-weighted-mean-value with $g(x) = x$ to show that $\int_0^1 x f(x) \, dx = \tfrac12 f(c)$ for some $c \in [0, 1]$, for each continuous $f$.
:::
