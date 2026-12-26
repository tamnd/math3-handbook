---
title: Antiderivatives and the second form
---

The first form produces a function with a given derivative. Such functions have a name.

::: definition def:antiderivative (Antiderivative)
Let $f$ be a function on an interval $I$. A function $G$ on $I$ is an **antiderivative** of $f$ on $I$ when $G$ is differentiable on $I$ and $G'(x) = f(x)$ for all $x \in I$. If $I$ contains an end point, the derivative there is one-sided, as in @def:differentiable-on.
:::

::: lean def:antiderivative
:::

For example, $x^3/3$ and $x^3/3 + 7$ are antiderivatives of $x^2$ on $\mathbb{R}$, by the power rule (@prop:power-rule). The first form gives antiderivatives of each continuous function.

::: corollary cor:ftc-antiderivative-exists (Continuous functions have antiderivatives)
Each continuous function $f$ on $[a, b]$ has an antiderivative on $[a, b]$, namely its integral function $F(x) = \int_a^x f$.
:::

::: proof
This is @cor:ftc-continuous.
:::

::: lean cor:ftc-antiderivative-exists
:::

## Two antiderivatives differ by a constant

If $G$ is an antiderivative of $f$, then so is $G + C$ for each constant $C$, since a constant has the derivative 0. @fig:ftc-antiderivative-family shows such a family. On an interval there are no other antiderivatives.

::: figure fig:ftc-antiderivative-family {fig=n1-antiderivative-family width=0.8}
The antiderivatives $F(x) + C$ of $f(x) = x^2 - 1$ on $[-2, 2]$, with $F(x) = x^3/3 - x$ and $C = -1, -0.5, 0, 0.5, 1$. Each curve is a vertical shift of $F$. At $x_0 = 1.5$ the five tangents are parallel, with the slope $f(1.5) = 1.25$.
:::

::: proposition prop:antiderivatives-differ-by-constant (Antiderivatives differ by a constant)
Let $G$ and $H$ be antiderivatives of the same function $f$ on an interval $I$. Then there is a constant $C$ with $G(x) = H(x) + C$ for all $x \in I$.
:::

::: proof
Let $D = G - H$. Then $D$ is differentiable on $I$, with $D' = f - f = 0$ (@thm:derivative-rules). Let $x < y$ be two points of $I$. The function $D$ is continuous on $[x, y]$, since a differentiable function is continuous (@thm:differentiable-continuous), and the one-sided case at an end point has the same proof. Also $D$ is differentiable on $(x, y)$. The mean value theorem (@thm:mean-value) gives a point $c$ in $(x, y)$ with
$$ D(y) - D(x) = D'(c) (y - x) = 0 . $$
So $D$ takes the same value $C$ at all points of $I$. This is @prop:zero-derivative-constant for the function $D$.
:::

::: lean prop:antiderivatives-differ-by-constant
:::

::: pitfall pit:ftc-not-an-interval
The proposition needs an interval. The function $D(x) = 0$ for $x < 0$ and $D(x) = 1$ for $x > 0$ has the derivative 0 at each point of its domain $\mathbb{R} \setminus \{0\}$, but it is not constant. So on a domain with a gap, two antiderivatives can differ by one constant on one side of the gap and by another constant on the other side. For $1/x^2$ on $\mathbb{R} \setminus \{0\}$, each function equal to $-1/x + C_1$ for $x < 0$ and to $-1/x + C_2$ for $x > 0$ is an antiderivative.
:::

## The second form

The second form computes an integral from any antiderivative. It does not need the integral function, and it does not need $f$ to be continuous.

::: theorem thm:ftc-second (Fundamental theorem of calculus, second form)
Let $G$ be differentiable on $[a, b]$, and let its derivative $G'$ be integrable on $[a, b]$. Then
$$ \int_a^b G'(x) \, dx = G(b) - G(a) . $$ {#eq:ftc-second}
:::

::: proof
Let $P = \{x_0, \dots, x_n\}$ be a partition of $[a, b]$. On each piece $[x_{k-1}, x_k]$ the function $G$ is continuous and it is differentiable on $(x_{k-1}, x_k)$. By the mean value theorem (@thm:mean-value) there is a point $c_k$ in $(x_{k-1}, x_k)$ with
$$ G(x_k) - G(x_{k-1}) = G'(c_k) \, \Delta x_k . $$
The value $G'(c_k)$ lies between the infimum $m_k$ and the supremum $M_k$ of $G'$ on the piece. We multiply by $\Delta x_k > 0$ and add over $k$. The middle sum telescopes:
$$ L(G', P) \le \sum_{k=1}^{n} \big( G(x_k) - G(x_{k-1}) \big) = G(b) - G(a) \le U(G', P) . $$
So the number $G(b) - G(a)$ lies between the lower sum and the upper sum of $G'$ for each partition $P$. Since $G'$ is integrable, its integral is the only number with this property (@def:riemann-integral). So $\int_a^b G' = G(b) - G(a)$.
:::

::: lean thm:ftc-second
:::

The proof uses no limit of sums. For each partition, the mean value theorem picks one tag in each piece so that the Riemann sum (@def:riemann-sum) is exactly $G(b) - G(a)$. The difference $G(b) - G(a)$ is a sum of small changes, and each small change is a slope times a width.

We write
$$ [G]_a^b = G(b) - G(a) . $$
For a continuous integrand the second form follows also from the first form, as the next remark shows.

::: remark rem:ftc-second-from-first
Let $f$ be continuous on $[a, b]$ and let $G$ be an antiderivative of $f$ on $[a, b]$. The integral function $F$ is also an antiderivative (@cor:ftc-antiderivative-exists), so $G = F + C$ by @prop:antiderivatives-differ-by-constant. Then
$$ [G]_a^b = \big( F(b) + C \big) - \big( F(a) + C \big) = F(b) - F(a) = \int_a^b f . $$
This proof needs $f$ continuous. The proof of @thm:ftc-second needs only that $G'$ is integrable.
:::

## Computing integrals

The second form changes the computation of an integral into the search for an antiderivative.

::: example ex:ftc-powers (Powers)
For each integer $n \ge 0$, the power rule (@prop:power-rule) gives $(x^{n+1})' = (n + 1) x^n$. So $x^{n+1}/(n+1)$ is an antiderivative of $x^n$ on $\mathbb{R}$, and for all real $a$ and $b$
$$ \int_a^b x^n \, dx = \frac{b^{n+1} - a^{n+1}}{n + 1} . $$
For $n = 1$ and $n = 2$ this is @exr:ri-integral-x, which needs sums of squares when you use the definition. With linearity, each polynomial has a polynomial antiderivative. The integral of $f(x) = 0.6 + 1.2x - 0.35x^2$ on $[0, 3]$ from @fig:ri-riemann-sum-tags is
$$ \int_0^3 f = \Big[ 0.6x + 0.6x^2 - \frac{0.35}{3} x^3 \Big]_0^3 = 1.8 + 5.4 - 3.15 = 4.05 . $$
:::

::: example ex:ftc-roots (Roots and negative powers)
1. For $x > 0$, @cor:der-rational-power gives $\big( \tfrac23 x^{3/2} \big)' = x^{1/2}$. So
$$ \int_1^4 \sqrt{x} \, dx = \Big[ \tfrac23 x^{3/2} \Big]_1^4 = \tfrac23 (8 - 1) = \tfrac{14}{3} . $$
2. On $[0, 1]$ the function $G(x) = \tfrac23 x^{3/2}$ also has a right derivative at 0:
$$ \lim_{h \to 0^+} \frac{G(h) - G(0)}{h} = \lim_{h \to 0^+} \tfrac23 h^{1/2} = 0 = \sqrt{0} . $$
So $G$ is an antiderivative of $\sqrt{x}$ on $[0, 1]$, and $\int_0^1 \sqrt{x} \, dx = \tfrac23$. Chapter 10 used this value in a project.
3. On $[1, 2]$, $(-1/x)' = 1/x^2$, so $\int_1^2 dx/x^2 = \big[ -1/x \big]_1^2 = -\tfrac12 + 1 = \tfrac12$.
:::

::: pitfall pit:ftc-unbounded
The computation
$$ \int_{-1}^{1} \frac{dx}{x^2} = \Big[ -\frac1x \Big]_{-1}^{1} = -1 - 1 = -2 $$
is wrong. The integrand is positive, so a negative value is impossible by the order property (@thm:integral-properties). The function $1/x^2$ is not defined at 0 and it is unbounded near 0, so it is not integrable on $[-1, 1]$, and $-1/x$ is not an antiderivative on $[-1, 1]$. Before you use the second form, check that $G$ is differentiable on the whole closed interval. Chapter 12 gives the integral a meaning as an improper integral, and shows that it is infinite.
:::

The second form does not need a continuous derivative. Chapter 7 studied the function $G(x) = x^2 \sin(1/x)$ for $x \ne 0$ with $G(0) = 0$ (@exr:der-x2-sin). Its derivative is
$$ G'(x) = 2x \sin(1/x) - \cos(1/x) \quad (x \ne 0) , \qquad G'(0) = 0 , $$
where $\sin$ and $\cos$ are the functions of Chapter 16. On $[-1, 1]$ the derivative is bounded by 3 and it is continuous except at 0, so it is integrable (@exr:ri-finitely-many-discontinuities). The second form gives $\int_{-1}^1 G' = G(1) - G(-1) = 2 \sin 1$. The first form gives no information at 0, since $G'$ is not continuous there.

::: remark rem:ftc-hypotheses
The hypothesis that $G'$ is integrable cannot be dropped. A derivative can be unbounded on a closed interval (@exr:ftc-needs-integrable), and then it is not integrable. Volterra found in 1881 a function $G$ with a bounded derivative on $[0, 1]$ that is not integrable (@exr:ftc-volterra). For such a $G$ the left side of @eq:ftc-second has no meaning in the sense of Chapter 10. The Lebesgue integral of the volume on measure and integration removes the second problem but not the first.
:::

::: check chk:ftc-second
1. Compute $\int_0^2 (3x^2 - 4x + 1) \, dx$ and $\int_1^9 \frac{dx}{\sqrt{x}}$.
2. Find all antiderivatives of $f(x) = 2x$ on $\mathbb{R}$, and the one with $G(1) = 5$.
3. Why can you not use the second form for $\int_{-1}^1 x^{-1/3} \, dx$ with the antiderivative $\tfrac32 x^{2/3}$?
:::
