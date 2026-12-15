---
title: Exercises
---

::: exercise exr:der-definition-practice {level=1}
Compute $f'(a)$ from @def:derivative, with no rules of @sec:der-rules.

1. $f(x) = x^2 + 3x$ at each $a$.
2. $f(x) = 1/(x + 1)$ at each $a \ne -1$.
3. $f(x) = 1/\sqrt x$ at each $a > 0$.
4. $f(x) = x^4$ at each $a$.
:::

::: exercise exr:der-tangent-lines {level=1}
1. Find the tangent line to the graph of $x^3 - x$ at $(1, 0)$, and find the other point where it meets the graph.
2. Find the points of the graph of $x^2$ whose tangent lines pass through the point $(0, -1)$, and give these tangent lines.
:::

::: exercise exr:der-rules-practice {level=1}
Differentiate each function on the set where it is defined, and say which rules you used.

1. $(x^2 + 1)(x^3 - x)$.
2. $\dfrac{1 - x}{1 + x}$.
3. $x^2 \sqrt{1 - x}$ on $(-\infty, 1)$.
4. $\Big(\dfrac{x + 1}{x - 1}\Big)^3$.
:::

::: exercise exr:der-one-sided {level=1}
1. Let $f(x) = |x^2 - 1|$. At which points is $f$ differentiable? Compute the one-sided derivatives at $1$ and at $-1$.
2. Let $g(x) = x^2$ for $x \le 1$ and $g(x) = ax + b$ for $x > 1$. Find the numbers $a$ and $b$ for which $g$ is differentiable at 1.
:::

::: exercise exr:der-higher-practice {level=1}
1. Compute $f''$ for $f(x) = \sqrt{1 + x^2}$.
2. Compute $f^{(n)}$ for $f(x) = 1/(2x + 1)$ on $(-\tfrac12, \infty)$.
3. Find the polynomial $p(x) = ax^2 + bx + c$ with $p(1) = 2$, $p'(1) = 3$ and $p''(1) = 4$.
:::

::: exercise exr:der-integer-powers {level=2}
Let $m \ge 1$ be an integer. Prove that $(x^{-m})' = -m x^{-m - 1}$ for $x \ne 0$ in two ways.

1. With the quotient rule and @prop:power-rule.
2. From @def:derivative, with the identity $u^m - v^m = (u - v)(u^{m - 1} + u^{m - 2} v + \dots + v^{m - 1})$.

Conclude that $(x^n)' = n x^{n - 1}$ for each integer $n$, at each $x \ne 0$.
:::

::: exercise exr:der-x2-sin {level=2}
Let $k(x) = x^2 \sin(1/x)$ for $x \ne 0$ and $k(0) = 0$. Chapter 16 defines $\sin$ and $\cos$ and proves $\sin' = \cos$; use this and $|\sin t| \le 1$.

1. Compute $k'(x)$ for $x \ne 0$. @sec:der-continuity showed that $k'(0) = 0$.
2. Show that $k'$ has no limit at 0. Use the points $1/(2\pi n)$ and $1/(2\pi n + \pi)$.
3. Conclude that $k$ is differentiable on $\mathbb{R}$ but not of class $C^1$.
4. Show that $x^3 \sin(1/x)$, with the value 0 at 0, is of class $C^1$ on $\mathbb{R}$.
:::

::: exercise exr:der-quotient-compute {level=2 compute=true}
Write a program that computes, in `float64`, the difference quotient $q(h) = \big(f(1 + h) - f(1)\big)/h$ for $f(x) = x^3$ and $h = 10^{-1}, 10^{-2}, \dots, 10^{-16}$, and prints the error $|q(h) - 3|$.

1. For which $h$ is the error smallest? Explain why the error first falls and then grows. The relative rounding error of one operation in `float64` is at most about $1.1 \cdot 10^{-16}$.
2. Show that the error of the exact quotient is $3h + h^2$, and that the rounding of $f(1 + h) - f(1)$ adds an error of the size of $10^{-16}/h$. Which $h$ makes the sum of $3h$ and $10^{-16}/h$ smallest?
3. Repeat with the symmetric quotient $\big(f(1 + h) - f(1 - h)\big)/(2h)$. Show that its exact error is $h^2$, and find the best $h$ now.
:::

::: exercise exr:der-even-odd {level=2}
1. Let $f$ be differentiable on $\mathbb{R}$ and even: $f(-x) = f(x)$ for all $x$. Prove that $f'$ is odd. Prove that the derivative of an odd function is even.
2. Let $f$ be differentiable on $\mathbb{R}$ with $f(x + p) = f(x)$ for all $x$. Prove that $f'(x + p) = f'(x)$ for all $x$.
3. Give a function $f$ on $\mathbb{R}$ whose derivative is even but which is not odd.
:::

::: exercise exr:der-tangent-pair {level=2}
1. Find the two lines through the point $(1, -3)$ that are tangent to the graph of $x^2$.
2. Show that each tangent line to the graph of $1/x$ for $x > 0$ forms a triangle with the two axes, and that each such triangle has the area 2.
:::

::: exercise exr:der-inverse-practice {level=2}
Let $f(x) = x^3 + 3x + 1$.

1. Show that $f$ is strictly increasing on $\mathbb{R}$, and let $g$ be its inverse. Compute $g'(5)$ and $g'(1)$.
2. Let $f$ be twice differentiable with $f' \ne 0$, and let $g = f^{-1}$. Show that $g''(b) = -f''(a)/f'(a)^3$ with $a = g(b)$. Compute $g''(5)$.
:::

::: exercise exr:der-caratheodory {level=3}
1. Prove that $f$ is differentiable at $a$ if and only if there is a function $\varphi$, continuous at $a$, with $f(x) - f(a) = \varphi(x)(x - a)$ for all $x$ near $a$. Prove that then $\varphi(a) = f'(a)$.
2. Prove @thm:chain-rule with this form. For $f \circ g$, write $f(u) - f(b) = \psi(u)(u - b)$ and $g(x) - g(a) = \varphi(x)(x - a)$.
3. Prove the product rule with this form.
:::

::: exercise exr:der-leibniz {level=3}
1. Let $f$ and $g$ be $n$ times differentiable on an open interval. Prove the rule of Leibniz
$$ (fg)^{(n)} = \sum_{k=0}^{n} \binom nk f^{(k)} g^{(n - k)} $$
by induction on $n$. Use $\binom nk + \binom n{k-1} = \binom{n+1}k$.
2. Compute the $n$-th derivative of $x^2/(1 - x)$ on $(-\infty, 1)$ for $n \ge 3$.
:::

::: exercise exr:der-symmetric {level=3}
Let $f$ be differentiable at $a$.

1. Prove that $\big(f(a + h) - f(a - h)\big)/(2h) \to f'(a)$ as $h \to 0$. Show with $|x|$ that this limit can exist at a point where $f$ is not differentiable.
2. Let $x_n < a < y_n$ with $x_n \to a$ and $y_n \to a$. Prove that $\big(f(y_n) - f(x_n)\big)/(y_n - x_n) \to f'(a)$. Write the quotient as a weighted mean of two difference quotients at $a$.
3. Show that part 2 can fail when $a < x_n < y_n$. Use $f(x) = x^2 \sin(1/x)$ with $f(0) = 0$ and $\sin$ from Chapter 16, at suitable points near 0.
:::

::: exercise exr:der-only-at-zero {level=3}
1. Let $|f(x)| \le x^2$ for all $x$ near 0. Prove that $f$ is differentiable at 0 with $f'(0) = 0$.
2. Let $f(x) = x^2$ for rational $x$ and $f(x) = 0$ for irrational $x$. Prove that $f$ is differentiable at 0 and at no other point.
3. Give a function that is differentiable at exactly the two points $0$ and $1$.
:::

::: exercise exr:der-double-root {level=3}
Let $p$ be a polynomial and $a$ a number.

1. Prove that $p(a) = p'(a) = 0$ if and only if $p(x) = (x - a)^2 q(x)$ for a polynomial $q$.
2. Deduce that the line $y = mx + c$ is the tangent line to the graph of $p$ at $a$ if and only if $(x - a)^2$ divides $p(x) - mx - c$.
3. Use part 2 to find the tangent line of $x^4 - 2x^3$ at $x = 1$ without derivatives, and check it with @prop:power-rule. Find the line that is tangent to the graph of $x^4 - 2x^2$ at two points.
:::

::: exercise exr:der-baire {level=4 source=baire1899}
Let $f$ be differentiable on an open interval $I$. The derivative $f'$ need not be continuous (@exr:der-x2-sin). Prove that the points of $I$ where $f'$ is continuous are dense in $I$: each open interval inside $I$ contains such a point. Use that $f'$ is the limit of the continuous functions $g_n(x) = n\big(f(x + 1/n) - f(x)\big)$, and the nested interval property of Chapter 1.
:::
