---
title: Exercises
---

::: exercise exr:sec-rates {level=1}
Find the average rate of change: (a) of $f(x) = x^2 - 4x$ between 0 and 2, and between 1 and 4; (b) of $g(x) = \sqrt x$ between 1 and 9; (c) of $\sin x$ between 0 and $\frac{\pi}{2}$.
:::

::: exercise exr:sec-units {level=1}
A car leaves home. After 10, 25 and 40 minutes it is 6, 21 and 30 km from home. Find its average speed in km/h over each of the three stretches and over the whole trip.
:::

::: exercise exr:sec-cube-table {level=1}
Show that the secant slope of $y = x^3$ at $(1, 1)$ for the step $h \ne 0$ is $3 + 3h + h^2$. Make a table for $h = \pm 0.1$ and $\pm 0.01$, and find the slope.
:::

::: exercise exr:sec-polys {level=1}
Find the slope of the graph of $f(x) = 2x^3 - 5x + 1$ at $x = 0$, $1$ and $2$, and the tangent line at the point with $x = 1$.
:::

::: exercise exr:sec-train {level=1}
A train runs 60 km at 80 km/h and the next 60 km at 120 km/h. Find its average speed over the 120 km. Why is it not 100 km/h?
:::

::: exercise exr:sec-reciprocal-square {level=2}
Simplify the secant slope of $y = \frac{1}{x^2}$ at $x = a \ne 0$, and show that the slope there is $-\frac{2}{a^3}$. Does this fit the rule $n a^{n-1}$?
:::

::: exercise exr:sec-root-tangent {level=2}
Find the tangent line of $y = \sqrt x$ at $(4, 2)$. Use it to estimate $\sqrt{4.1}$, and compare with a calculator.
:::

::: exercise exr:sec-e-tangent {level=2}
Find the tangent lines of $y = e^x$ at $(0, 1)$ and at $(1, e)$. Show that the second one passes through the origin.
:::

::: exercise exr:sec-sin-cos {level=2}
Find the slope function of $f(x) = \sin x + \cos x$. Find its zeros in $[0, 2\pi]$, and decide which of them are peaks and which are valleys of $f$.
:::

::: exercise exr:sec-sketch {level=2}
Sketch the slope functions of (a) $|x|$; (b) $\sqrt x$ for $x > 0$; (c) a road that climbs steadily, levels off at the top of a hill at $x = 3$, and then falls more and more steeply.
:::

::: exercise exr:sec-chord-midpoint {level=2}
Show that the secant of $y = x^2$ between $x = a$ and $x = b$ has the same slope as the tangent at the midpoint $x = \frac{a + b}{2}$. Show the same for every parabola $y = px^2 + qx + r$.
:::

::: exercise exr:sec-ball {level=2}
A ball is thrown straight up. After $t$ seconds it has the height $y = 20t - 5t^2$ metres. Find its speed at $t = 1$ and $t = 3$, the time when it is highest, the largest height, and its speed when it lands.
:::

::: exercise exr:sec-symmetric {level=2}
The symmetric quotient is $\frac{f(a + h) - f(a - h)}{2h}$. Show that it is the average of the secant slopes for the steps $h$ and $-h$. Compute it for $x^2$ and for $x^3$. Then use the table of @sec:sec-exp-sin to compute it for $2^x$ at 0 with $h = 0.1$ and $0.01$, and compare with $\ln 2 = 0.693\,147$.
:::

::: exercise exr:sec-factor {level=3}
Check that $b^n - a^n = (b - a)\left(b^{n-1} + b^{n-2} a + \dots + a^{n-1}\right)$. Use it to prove @thm:sec-power without the binomial theorem. Then show that $n a^{n-1} < \frac{b^n - a^n}{b - a} < n b^{n-1}$ for $0 < a < b$ and $n \ge 2$.
:::

::: exercise exr:sec-tan {level=3}
Show that the graph of $\tan x$ has the slope $\frac{1}{\cos^2 a}$ at every point $a$ with $\cos a \ne 0$. What is its slope at the origin?
:::

::: exercise exr:sec-hyperbola-triangle {level=3}
Let $a > 0$. The tangent of $y = \frac1x$ at $\left(a, \frac1a\right)$ makes a triangle with the two axes. Show that its area is 2 for every $a$, and that the point of contact is the midpoint of the side on the tangent.
:::

::: exercise exr:sec-fermat {level=3}
Fermat found the largest product $x(10 - x)$ in this way: he wrote $\frac{f(x + e) - f(x)}{e}$, simplified, and then put $e = 0$. Do this, and find $x$. Then find the cheapest can of @sec:ieq-optimize, of volume 1000 cm$^3$, from the zero of the slope function of $S(r) = 2\pi r^2 + \frac{2000}{r}$.
:::

::: exercise exr:sec-cube-root {level=4}
Let $f(x) = \sqrt[3]{x}$, defined for all real numbers. Prove that its graph has the slope $\frac{1}{3\sqrt[3]{a^2}}$ at every $a \ne 0$, and no slope at the origin. Does this fit the rule $n a^{n-1}$?
:::

::: exercise exr:sec-product {level=4}
Suppose that the graphs of $f$ and $g$ have the slopes $p$ and $q$ at $a$. Prove that $f(a + h_n) \to f(a)$ whenever $h_n \to 0$, and that the graph of $fg$ has the slope $f(a)\,q + g(a)\,p$ at $a$. Use this to find the slope functions of $x \sin x$ and $x e^x$, and the valley of $x e^x$.
:::

## Talk about it

1. In one instant a moving car covers no distance. How can it have a speed at an instant? Compare this puzzle, which goes back to Zeno, with @def:sec-slope.
2. Is a tangent of a curve the same as a line that meets the curve once? Test the idea on $y = x^3$ at $(1, 1)$, whose tangent $y = 3x - 2$ meets the curve again, and on the upright line $x = 1$, which meets $y = x^2$ once.
3. A classmate computes $\frac{2^h - 1}{h}$ on a calculator with $h = 10^{-15}$ and gets a wrong answer, or 0. Why can a step be too small for a calculator, when the definition lets $h$ shrink for ever?

Project: Find, with a spreadsheet, the base $b$ for which the graph of $b^x$ has the slope 1 at $(0, 1)$. Compute $\frac{b^h - 1}{h}$ with $h = \pm 0.0001$ for $b = 2$ and $b = 3$, then for the midpoint of the interval of bases, and halve the interval again and again, as in the bisection of Chapter 8. Stop when the interval has the length $0.001$. Compare your base with $e = 2.718\,28\ldots$, and explain the answer with @thm:sec-exp and @cor:sec-base.
