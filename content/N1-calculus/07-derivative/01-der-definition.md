---
title: The derivative at a point
---

Let $f$ be defined on an open interval that contains the point $a$. For a step $h \ne 0$ with $a + h$ in the interval, the line through the points $(a, f(a))$ and $(a + h, f(a + h))$ of the graph has the slope
$$ \frac{f(a + h) - f(a)}{h} . $$
This is the **difference quotient** of $f$ at $a$ with the step $h$: the rise of the graph divided by the run, as in @fig:der-difference-quotient. It is the average rate of change of $f$ between $a$ and $a + h$. The quotient is defined for each $h \ne 0$ near 0, and it is not defined at $h = 0$, where it is $0/0$. So its value "at" $h = 0$ can only be a limit, in the sense of @def:function-limit.

::: figure fig:der-difference-quotient {fig=n1-difference-quotient width=0.8}
The difference quotient is the slope of the secant line through $(a, f(a))$ and $(a + h, f(a + h))$: the rise $f(a + h) - f(a)$ divided by the run $h$. For $h < 0$ the second point lies to the left of $a$, and the quotient is again the slope of the line through the two points.
:::

::: definition def:derivative (Derivative)
Let $f$ be defined on an open interval that contains $a$. The **derivative** of $f$ at $a$ is the limit
$$ f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h} , $$ {#eq:der-derivative}
when this limit exists.
:::

::: lean def:derivative
:::

::: definition def:differentiable-at (Differentiable at a point)
The function $f$ is **differentiable** at $a$ when the limit of @eq:der-derivative exists, that is, when $f$ has a derivative at $a$.
:::

::: lean def:differentiable-at
:::

With $x = a + h$ the same limit is
$$ f'(a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a} , $$
and we use the two forms side by side. The derivative is a number. It is the slope of the graph at the point $(a, f(a))$, and the rate of change of $f$ at $a$. When $f(t)$ is the position of a body at the time $t$, the derivative $f'(t)$ is its speed.

::: example ex:der-from-definition (Derivatives from the definition)
1. A constant $f(x) = c$ has the quotient $(c - c)/h = 0$ for each $h \ne 0$, so $f'(a) = 0$.
2. A linear function $f(x) = mx + c$ has the quotient $mh/h = m$, so $f'(a) = m$ at each $a$.
3. For $f(x) = x^2$ the quotient is $\big((a + h)^2 - a^2\big)/h = (2ah + h^2)/h = 2a + h$ for $h \ne 0$, and it tends to $2a$. So $f'(a) = 2a$.
4. For $f(x) = x^3$ the quotient is $3a^2 + 3ah + h^2$, which tends to $3a^2$.
5. For $f(x) = 1/x$ and $a \ne 0$, take $|h| < |a|$, so that $a + h \ne 0$. Then
$$ \frac{1}{h} \Big( \frac{1}{a + h} - \frac{1}{a} \Big) = \frac{a - (a + h)}{h \, a (a + h)} = \frac{-1}{a(a + h)} , $$
which tends to $-1/a^2$ by @prop:cont-limit-algebra. So $f'(a) = -1/a^2$.
6. For $f(x) = \sqrt x$ and $a > 0$, take $|h| < a$. We multiply the numerator and the denominator by $\sqrt{a + h} + \sqrt a$:
$$ \frac{\sqrt{a + h} - \sqrt a}{h} = \frac{(a + h) - a}{h \big(\sqrt{a + h} + \sqrt a\big)} = \frac{1}{\sqrt{a + h} + \sqrt a} . $$
The square root is continuous at $a$ (@ex:cont-sqrt), so the quotient tends to $1/(2\sqrt a)$.
:::

In the fourth case, at $a = 1$, the quotient is $3 + 3h + h^2$. The table gives its values for some steps on both sides of 0.

| $h$ | $0.1$ | $0.01$ | $0.001$ | $-0.001$ | $-0.01$ | $-0.1$ |
| --- | --- | --- | --- | --- | --- | --- |
| quotient | $3.31$ | $3.0301$ | $3.003001$ | $2.997001$ | $2.9701$ | $2.71$ |

The values approach 3 from above for $h > 0$ and from below for $h < 0$. A table of this kind suggests the limit, and the algebra of the example proves it. For a function given by a program, only the table is available; @exr:der-quotient-compute shows that rounding errors then limit how small the step can be.

For the falling stone of the introduction, $s(t) = 5t^2$ gives $s'(t) = 10t$ by the third case. So the speed at the time 1 is 10 metres per second, as the averages suggested.

::: definition def:tangent-line (Tangent line)
Let $f$ be differentiable at $a$. The **tangent line** to the graph of $f$ at $(a, f(a))$ is the line through this point with the slope $f'(a)$:
$$ y = f(a) + f'(a)(x - a) . $$
:::

::: lean def:tangent-line
:::

For $f(x) = x^3$ at $a = 1$ the tangent line is $y = 1 + 3(x - 1) = 3x - 2$. It meets the graph again: $x^3 - 3x + 2 = (x - 1)^2 (x + 2)$, so the line and the graph meet at $x = 1$ and at $x = -2$. The double factor $(x - 1)^2$ is the algebraic sign of a tangent; Chapter 9 makes this precise as an order of contact.

::: pitfall pit:der-tangent-touch
At school a tangent to a circle is a line that meets the circle at one point and stays on one side of it. For graphs both properties can fail. The tangent of $x^3$ at 1 meets the graph again at $-2$. The tangent of $x^3$ at 0 is the line $y = 0$, and the graph crosses it: it is below the line for $x < 0$ and above it for $x > 0$. The definition of a tangent line is the slope $f'(a)$, and nothing else.
:::

A function can have a derivative at each point of an interval. Then the derivative is itself a function.

::: definition def:differentiable-on (Differentiable on an interval)
Let $f$ be defined on an open interval $I$. The function $f$ is **differentiable** on $I$ when it is differentiable at each point of $I$. Then the function $f' : I \to \mathbb{R}$ with the value $f'(x)$ at $x$ is the derivative of $f$ on $I$. On a closed interval $[a, b]$, the function $f$ is differentiable when it is differentiable on $(a, b)$ and the one-sided limits
$$ f'_+(a) = \lim_{h \to 0^+} \frac{f(a + h) - f(a)}{h} , \qquad f'_-(b) = \lim_{h \to 0^-} \frac{f(b + h) - f(b)}{h} $$
exist. These are the right derivative at $a$ and the left derivative at $b$.
:::

::: lean def:differentiable-on
:::

So $(x^2)' = 2x$ on $\mathbb{R}$, and $(1/x)' = -1/x^2$ on each of the intervals $(-\infty, 0)$ and $(0, \infty)$. Leibniz wrote the derivative of $f$ as $\frac{df}{dx}$, and for $y = f(x)$ also as $\frac{dy}{dx}$. The notation recalls the difference quotient, a small change of $f$ divided by a small change of $x$, but it is one symbol and not a fraction. In this notation, $\frac{d}{dx} x^3 = 3x^2$ and $\frac{d}{dx}\sqrt x = \frac{1}{2\sqrt x}$ for $x > 0$.

@fig:der-derivative-graph draws a function above its derivative. The graph of $f'$ records the slope of the graph of $f$ at each point. It is positive where the graph rises, negative where it falls, and 0 at the three points where the tangent is horizontal. Chapter 8 proves the link between the sign of $f'$ and the rise and fall of $f$.

::: figure fig:der-derivative-graph {fig=n1-derivative-graph width=0.8}
Above, the graph of $f(x) = x^4 - 2x^2$. Below, on the same $x$-axis, its derivative $f'(x) = 4x^3 - 4x$, from @prop:power-rule. The dots mark $x = -1, 0, 1$, where the tangent of $f$ is horizontal and $f'$ is 0. Between these points $f'$ has one sign, and $f$ rises or falls.
:::

::: check chk:der-definition
1. Compute $f'(2)$ for $f(x) = x^2 - 3x$ from the definition.
2. Find the tangent line to the graph of $1/x$ at the point $(2, \tfrac12)$.
3. For $f(x) = |x - 1| + x$, compute the right and the left derivative at 1.
:::
