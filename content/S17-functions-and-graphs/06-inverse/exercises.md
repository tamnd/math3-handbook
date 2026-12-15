---
title: Exercises
---

::: exercise exr:finv-test {level=1}
Which functions are one-to-one? Give a proof, or two inputs with the same output.

(a) $4 - 7x$ (b) $x^2 + 1$ (c) $x^3 - x$ (d) $\frac{1}{x + 2}$ (e) $|x|$ (f) $\sqrt x$
:::

::: exercise exr:finv-formula {level=1}
Find the inverse, with its domain.

(a) $5x - 2$ (b) $\frac{x + 4}{3}$ (c) $x^3 - 8$ (d) $\frac1x + 2$ for $x \ne 0$
:::

::: exercise exr:finv-table {level=1}
The functions $f$ and $g$ on $\{1, 2, 3, 4, 5\}$ have these values.

| $x$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $f(x)$ | 4 | 5 | 1 | 3 | 2 |
| $g(x)$ | 2 | 3 | 2 | 5 | 1 |

(a) Make the table of $f^{-1}$, and find $f^{-1}\big(f^{-1}(1)\big)$.

(b) Explain why $g$ has no inverse.
:::

::: exercise exr:finv-values {level=1}
Let $f(x) = 2x^3 + 1$. Find $f^{-1}(17)$, $f^{-1}(1)$, $f^{-1}(-15)$ and $f^{-1}(-53)$ without a formula for $f^{-1}$.
:::

::: exercise exr:finv-graph-points {level=1}
An increasing function $f$ has the points $(-2, -3)$, $(0, 1)$, $(1, 4)$ and $(3, 5)$ on its graph.

(a) Give four points of the graph of $f^{-1}$, and find $f^{-1}(4)$.

(b) Draw the four points of each graph and the line $y = x$ in one picture.
:::

::: exercise exr:finv-kelvin {level=1}
A temperature of $C$ degrees Celsius is $K = C + 273.15$ kelvin.

(a) Find the inverse function, which takes kelvin to degrees Celsius.

(b) Water boils at 100 degrees Celsius at sea level. How many kelvin is this? What is 0 kelvin in degrees Celsius?
:::

::: exercise exr:finv-fraction {level=2}
Let $f(x) = \frac{2x - 1}{x + 3}$ with $x \ne -3$. Find $f^{-1}$, the range of $f$, and the range of $f^{-1}$. Check that $f^{-1}(f(0)) = 0$.
:::

::: exercise exr:finv-restrict {level=2}
Let $f(x) = x^2 + 6x$.

(a) Write $f$ in vertex form.

(b) Find the inverses of the restrictions of $f$ to $[-3, \infty)$ and to $(-\infty, -3]$, with their domains.

(c) For the restriction to $[-3, \infty)$, find $f^{-1}(16)$ and check it.
:::

::: exercise exr:finv-increasing {level=2}
Let $f(x) = x^3 + 3x$.

(a) Prove that $f$ is increasing.

(b) Find $f^{-1}(4)$, $f^{-1}(14)$ and $f^{-1}(-36)$.

(c) Find all points where the graphs of $f$ and $f^{-1}$ meet.
:::

::: exercise exr:finv-compose {level=2}
Let $f(x) = 2x + 1$ and $g(x) = x^3$.

(a) Find $(g \circ f)^{-1}$ in two ways: by solving $y = (2x + 1)^3$, and with @thm:finv-composite.

(b) Find $(f \circ g)^{-1}$.
:::

::: exercise exr:finv-self {level=2}
(a) Show that $f(x) = \frac{3x + 4}{x - 3}$ with $x \ne 3$ is its own inverse.

(b) Find the number $k$ such that $g(x) = \frac{kx + 1}{x - 2}$ with $x \ne 2$ is its own inverse.
:::

::: exercise exr:finv-meet {level=2}
(a) Find the points where the graph of $y = x^2$ for $x \ge 0$ meets the graph of its inverse.

(b) Show that the graph of $y = x^2 + 1$ for $x \ge 0$ does not meet the graph of its inverse. Draw both graphs.
:::

::: exercise exr:finv-moved {level=2}
Let $g(x) = (x - 2)^3 + 1$.

(a) Find $g^{-1}$ by solving $y = g(x)$.

(b) Find $g^{-1}$ with @ex:finv-moved, and compare.

(c) Describe the graph of $g^{-1}$ as a moved copy of the graph of $y = \sqrt[3]{x}$.
:::

::: exercise exr:finv-disc {level=2}
A disc of radius $r$ cm has the area $A(r) = \pi r^2$ square centimetres.

(a) Why do we take the domain $[0, \infty)$ for $A$? Find the inverse function, which takes the area to the radius.

(b) Find the radius of a disc with the area 50 cm², to 0.01 cm.
:::

::: exercise exr:finv-mobius {level=3}
Let $f(x) = \frac{ax + b}{cx + d}$ with $c \ne 0$ and $ad - bc \ne 0$, for $x \ne -\frac dc$.

(a) Show that $f^{-1}(x) = \frac{dx - b}{-cx + a}$ for $x \ne \frac ac$.

(b) Show that $f$ is its own inverse exactly when $a + d = 0$.

(c) What happens when $ad - bc = 0$? Try $\frac{2x + 4}{x + 2}$.
:::

::: exercise exr:finv-root-sum {level=3}
Let $f(x) = x + \sqrt x$ for $x \ge 0$.

(a) Show that $f$ is increasing, and find its range.

(b) Find $f^{-1}(6)$ and $f^{-1}(12)$.

(c) Find a formula for $f^{-1}$. Use the inner function $u = \sqrt x$, as in Chapter 5.
:::

::: exercise exr:finv-pieces {level=3}
Let $f(x) = 2x$ for $x \le 1$ and $f(x) = x + 1$ for $x > 1$.

(a) Show that $f$ is increasing.

(b) Find $f^{-1}$ as a function in pieces.

(c) Draw the graphs of $f$ and $f^{-1}$ in one picture.
:::

::: exercise exr:finv-one-sided {level=3}
Let $f(x) = \sqrt x$ for $x \ge 0$, and $g(x) = x^2$ for all real $x$.

(a) Show that $g(f(x)) = x$ for every $x \ge 0$.

(b) Show that $f(g(x)) = x$ is false for some $x$.

(c) Explain why (a) and (b) do not contradict @prop:finv-check. Which restriction of $g$ is $f^{-1}$?

(d) Prove in general: if $g(f(x)) = x$ for every $x$ in the domain of $f$, then $f$ is one-to-one.
:::

::: exercise exr:finv-cubic {level=3}
Let $f(x) = x^3 + 3x^2 + 3x + 5$.

(a) Write $f(x) = (x + p)^3 + q$ for suitable numbers $p$ and $q$.

(b) Show that $f$ is one-to-one, and find $f^{-1}$.

(c) Find $f^{-1}(12)$ and $f^{-1}(4)$.
:::

::: exercise exr:finv-herschel {level=4 source=miller2026trig}
In 1813 John Herschel introduced the exponent $-1$ for an inverse function. This exercise shows why the sign fits the iterates of Chapter 5. Let $f$ be one-to-one with the domain $A$ and the range $A$. For $n \ge 1$ put $f^{-n} = (f^{-1})^n$, the $n$-th iterate of $f^{-1}$.

(a) Prove that $f^n$ is one-to-one and $(f^n)^{-1} = f^{-n}$ for every $n \ge 1$.

(b) Prove that $f^m \circ f^{-n} = f^{m - n}$ for $m \ge n \ge 1$.

(c) Let $f(x) = 2x + 1$. Show that $f^n(x) + 1 = 2^n (x + 1)$ for every integer $n$: positive, zero and negative.

(d) For $f(x) = 2x$, read $f^{-1}(x)$ as $\frac{1}{f(x)}$ for a moment. Show that then $f\big(f^{-1}(x)\big) \ne x$ for $x = 2$. Which rule of the iterates breaks?
:::

## Talk about it

1. Give examples from daily life of processes that can be undone, and of processes that cannot. What makes the difference?
2. Why does a one-to-one function need both a domain and a range to have an inverse? What goes wrong if we forget the range?
3. The vertical line test and the horizontal line test look alike. How are they related through the mirror in the line $y = x$?
4. When you restrict a function to get an inverse, you make a choice. Who makes this choice for the square root? Could another choice be useful?
