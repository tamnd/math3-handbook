---
title: Exercises
---

::: exercise exr:rfc-sketch-xex {level=1}
Sketch $y = x e^{-x}$ from its pieces, with a table at $x = -1, 0, 0.5, 1, 2, 3, 5$.
:::

::: exercise exr:rfc-sketch-rational {level=2}
Sketch $y = \frac{x}{x^2 + 1}$. Show that it is odd, that it tends to 0 at both ends, and that $|y| \le \frac12$ with equality only at $x = \pm 1$.
:::

::: exercise exr:rfc-domain-hunt {level=2}
@sec:nfo-domain-hunt found the domain of $f(x) = \frac{\ln(4 - x^2)}{x - 1}$. Finish the sketch: find the zeros and the sign of $f$, and what happens near $x = -2$, $x = 1$ and $x = 2$.
:::

::: exercise exr:rfc-ellipse-hyperbola {level=1}
Sketch $\frac{x^2}{9} - \frac{y^2}{4} = 1$ from its pieces, with a table for $x = 3, 4, 5, 6$, and compare with @fig:rfc-ellipse.
:::

::: exercise exr:rfc-bisect-cubic {level=1}
Show that $x^3 = x + 1$ has a solution in $[1, 2]$, and do five steps of the bisection method.
:::

::: exercise exr:rfc-steps {level=1}
How many steps of the bisection method on $[0, 4]$ guarantee that the midpoint is within $10^{-4}$ of a zero? Within $10^{-8}$?
:::

::: exercise exr:rfc-count-roots {level=2}
How many solutions does $e^x = 3x$ have? Find intervals of length $0.1$ that contain them.
:::

::: exercise exr:rfc-iterate {level=2}
The equation $x e^x = 1$ can be written as $x = e^{-x}$. Iterate $x_{n+1} = e^{-x_n}$ from $x_0 = 0.5$ for six steps. Do the terms approach $0.567$ from one side or both? Explain with a cobweb.
:::

::: exercise exr:rfc-secant-3x {level=1}
Compute the secant slopes $\frac{3^h - 1}{h}$ for $h = \pm 0.1$ and $h = \pm 0.01$. Between which two numbers does the slope of $y = 3^x$ at 0 lie?
:::

::: exercise exr:rfc-secant-sym {level=2}
Show that the symmetric slope $\frac{2^h - 2^{-h}}{2h}$ is the average of $s(h)$ and $s(-h)$. Compute it for $h = 0.1$. Why is it closer to $\ln 2$ than either?
:::

::: exercise exr:rfc-area-x2 {level=2}
Use $1^2 + 2^2 + \cdots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$ to find the right sum $R_n$ for the area under $y = x^2$ over $[0, 1]$, and its limit. Then check that the area function $A(x) = \frac{x^3}{3}$ has the slope $x^2$, using its secant slopes.
:::

::: exercise exr:rfc-area-ex {level=3}
Show that the left sum for the area under $y = e^x$ over $[0, 1]$ with $n$ strips is $\frac{e - 1}{n\left(e^{1/n} - 1\right)}$. Use @thm:rfc-five to show that it tends to $e - 1$.
:::

::: exercise exr:rfc-approx-mental {level=1}
Estimate with a linear approximation, and compare with a calculator: $\sqrt{4.2}$, $\sqrt{8.9}$, $1.003^{10}$, $e^{-0.02}$, $\ln 0.97$, $\sin 0.05$.
:::

::: exercise exr:rfc-cube-root {level=2}
Show that $(1 + x)^{1/3} \approx 1 + \frac{x}{3}$ near 0, by cubing $1 + \frac{x}{3}$. Use it to estimate $\sqrt[3]{28}$ and $\sqrt[3]{1.06}$.
:::

::: exercise exr:rfc-tangent-at-4 {level=2}
Find the linear approximation of $\sqrt{x}$ at $x = 4$. Show that its error is at most $\frac{h^2}{64}$ at $x = 4 + h$ with $h \ge 0$, and use it to estimate $\sqrt{4.41}$.
:::

::: exercise exr:rfc-rule-70 {level=3}
Money grows by $r\%$ a year. The rule of 70 says that it doubles in about $\frac{70}{r}$ years. Use part 5 of @thm:rfc-five to show that the true doubling time $n = \frac{\ln 2}{\ln(1 + r/100)}$ satisfies $\frac{69.3}{r} \le n \le \frac{69.3}{r} + 0.7$. Check this for $r = 2, 5, 10$.
:::

::: exercise exr:rfc-hump-general {level=3}
Let $k \ge 1$ be a whole number. Show that $x^k e^{-x}$ increases on $[0, k]$ and decreases on $[k, \infty)$, so that its largest value for $x \ge 0$ is $\frac{k^k}{e^k}$. Sketch the curves for $k = 1, 2, 3$ on one set of axes.
:::

::: exercise exr:rfc-log-area {level=4}
Cut $[1, 2]$ into $n$ strips at the points $1, q, q^2, \ldots, q^n = 2$, with $q = 2^{1/n}$. Show that the rectangles under $y = \frac1x$ with the right heights have total area $n\left(1 - 2^{-1/n}\right) = s(-\tfrac1n)$, and those with the left heights have total area $s(\tfrac1n)$. Conclude that the area under $\frac1x$ from 1 to 2 is $\ln 2$.
:::

## Talk about it

1. A graphing program draws $x^2 e^{-x}$ in a second. What does the sketch by hand give that the screen does not?
2. The bisection method never fails, and iteration sometimes does. Why would anyone use iteration?
3. Engineers write $\sin\theta \approx \theta$ below $10^\circ$. Is that error small?

Project: the curve $y = x^x = e^{x\ln x}$ for $x > 0$. Sketch it, and find its lowest point by a table (it is at $x = \frac1e$, with value $0.6922$). Solve $x^x = 2$ by bisection, estimate the area over $[0, 1]$ with rectangles (it is $0.78343$), and estimate the slope at $x = 1$.
