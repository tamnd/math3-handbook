---
title: Exercises
---

::: exercise exr:are-four-sums {level=1}
For $f(x) = x^2 + 1$ on $[0, 2]$ with $n = 4$ strips, compute $L_4$, $R_4$, $M_4$ and $T_4$. Which of them are below the area, and which above?
:::

::: exercise exr:are-line {level=1}
Show that the right and left sums of $f(x) = x$ on $[0, b]$ with $n$ strips are $R_n = \frac{b^2}{2}\left(1 + \frac1n\right)$ and $L_n = \frac{b^2}{2}\left(1 - \frac1n\right)$, and find their common limit. Compare it with the area of the triangle under the line.
:::

::: exercise exr:are-how-many {level=1}
How many strips make the gap between the left and right sums at most $0.001$ for (a) $e^x$ on $[0, 1]$; (b) $\frac1x$ on $[1, 10]$; (c) $x^3$ on $[1, 2]$?
:::

::: exercise exr:are-areas {level=1}
Find the exact areas: (a) under $x^2$ from 0 to 6; (b) under $x^3$ from 0 to 2; (c) between the line $y = x$ and the parabola $y = x^2$; (d) under $3x^2 + 2$ from 0 to 1. For (d), compare the sums of $3x^2 + 2$ with the sums of $x^2$.
:::

::: exercise exr:are-segment {level=1}
Find the area of the segment cut off from $y = x^2$ by (a) the line $y = x + 2$; (b) the line $y = 4$.
:::

::: exercise exr:are-braking {level=2}
A car brakes, and its speed is read every 2 seconds: 30, 26, 20, 12 and 0 m/s at $t = 0, 2, 4, 6, 8$. Give a lower and an upper bound for the braking distance, and an estimate from the trapezoid sum. Why are the bounds valid?
:::

::: exercise exr:are-negative {level=2}
Prove that the area under $x^2$ from $a$ to $b$ is $\frac{b^3 - a^3}{3}$ when $a < 0 < b$ and when $a < b \le 0$. Use the symmetry of the parabola.
:::

::: exercise exr:are-sqrt-exact {level=2}
Show that the area under $\sqrt x$ from 0 to 4 is $\frac{16}{3}$. The region under the graph and the region between the graph and the $y$-axis together fill a rectangle, and the second region is the region under the parabola $x = y^2$ seen sideways.
:::

::: exercise exr:are-signed-cube {level=2}
Find the signed area between the graph of $x^3$ and the $x$-axis from $-1$ to $2$, and the total area between them. Check that the signed area equals $\frac{2^4 - (-1)^4}{4}$.
:::

::: exercise exr:are-sketch {level=2}
Let $A$ be the area function of $f(t) = 2 - t$ from 0. Find $A(x)$ for $0 \le x \le 4$ from the areas of triangles, and sketch its graph. Where does $A$ increase, where does it decrease, and where is it largest? Explain this from the sign of $f$.
:::

::: exercise exr:are-simpson {level=3}
For one strip on $[0, b]$, Simpson's rule $\frac{2M_1 + T_1}{3}$ is $\frac{b}{6}\left(f(0) + 4f\left(\frac b2\right) + f(b)\right)$. Show that it gives the exact area for $f = 1$, $x$, $x^2$ and $x^3$. Deduce that it is exact for every cubic polynomial $px^3 + qx^2 + rx + s$ that is positive on $[0, b]$.
:::

::: exercise exr:are-fourth {level=3}
Use the formula $\sum_{k=1}^{n} k^4 = \frac{n(n + 1)(2n + 1)(3n^2 + 3n - 1)}{30}$ to prove that the area under $x^4$ from 0 to $b$ is $\frac{b^5}{5}$. Compare with @ex:are-fourth-power.
:::

::: exercise exr:are-log3 {level=3}
Compute $M_4$ and $T_4$ for $\frac1x$ on $[1, 3]$, and show that $\ln 3$ lies between them. Then use @prop:are-stretch to show that the area under $\frac1x$ from 1 to 9 is twice the area from 1 to 3.
:::

::: exercise exr:are-harmonic {level=3}
Compare the sum $H_n = 1 + \frac12 + \dots + \frac1n$ with rectangles of width 1 under and above $\frac1x$, and prove that
$$ \ln(n + 1) < H_n \le 1 + \ln n. $$
Deduce that $H_n \to \infty$, and estimate $H_{1000}$.
:::

::: exercise exr:are-circle {level=4}
The quarter of the unit circle in the first quadrant is the region under $y = \sqrt{1 - x^2}$ from 0 to 1, of area $\frac{\pi}{4}$. Compute $L_4$ and $R_4$ and deduce bounds for $\pi$. How many strips does @prop:are-gap need for $\pi$ within $0.01$? Explain why the midpoint sum does better.
:::

::: exercise exr:are-exp {level=4}
Show that the right sum of $e^t$ on $[0, 1]$ with $n$ strips is
$$ R_n = (e - 1) \cdot \frac{h\,e^h}{e^h - 1}, \qquad h = \frac{1}{n}, $$
using the sum of a geometric series @thm:gsm-sum. Use @prop:enum-chord to prove that $R_n \to e - 1$. The same steps show that the area under $e^t$ from 0 to $x$ is $e^x - 1$. What is the slope of this area function at $x$?
:::

## Talk about it

1. A friend says: "The area under a curve is a sum of infinitely many rectangles of width zero." What is right in this, and what goes wrong? How does this chapter say it without infinitely small widths?
2. The trip counter of a car shows the distance travelled. Could it show the change in position instead? What would it show after a return trip?
3. When would you choose the trapezoid sum, and when the midpoint sum? Think of a function given by a table of measurements.

Project: Choose a curved shape from a map or a photograph, such as a lake or a leaf, and draw it on squared paper. Estimate its area in four ways: by counting squares, with left and right sums along one direction, with the trapezoid sum, and with the midpoint sum. Double the number of strips and repeat. Make a table of the estimates, and explain which method settles fastest and why.
