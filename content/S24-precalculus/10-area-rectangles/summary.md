---
title: Summary
---

1. To find the area under $f \ge 0$ on $[a, b]$, cut the interval into $n$ strips of width $\Delta x = \frac{b - a}{n}$, with points $x_k = a + k\,\Delta x$. The left sum $L_n = \Delta x \sum_{k=0}^{n-1} f(x_k)$ and the right sum $R_n = \Delta x \sum_{k=1}^{n} f(x_k)$ add up the areas of rectangles.
2. For an increasing $f$, $L_n \le A \le R_n$, and for a decreasing $f$ the order turns round. The gap is $|R_n - L_n| = \frac{|f(b) - f(a)|\,(b - a)}{n}$, so the error of either sum shrinks like $\frac1n$.
3. With the sums of squares and cubes and the squeeze, the areas under $x$, $x^2$ and $x^3$ from 0 to $b$ are $\frac{b^2}{2}$, $\frac{b^3}{3}$ and $\frac{b^4}{4}$.
4. The parabolic segment cut off from $y = x^2$ by a chord from $x = a$ to $x = b$ has area $\frac{(b - a)^3}{6}$, which is $\frac43$ of the triangle inside it (Archimedes).
5. The area under $\frac1x$ from $c$ to $ct$ equals the area from 1 to $t$. So the area from 1 to $t$ obeys the law of the product of a logarithm, and it equals $\ln t$. For example, the area from 1 to 2 is $\ln 2 = 0.693$.
6. The midpoint sum $M_n$ takes the heights at the middles of the strips, and the trapezoid sum $T_n = \frac{L_n + R_n}{2}$ uses chords. Both are exact for straight lines, and their errors shrink like $\frac{1}{n^2}$. For a graph that bends upwards, $M_n \le A \le T_n$.
7. The distance travelled at a changing speed is the area under the graph of the speed. With velocity, which has a sign, the change in position is the signed area, and the distance travelled is the total area.
8. The area function $A(x)$ of $f$ from $a$ is the signed area from $a$ to $x$. For an increasing $f$, $f(x) \le \frac{A(x + h) - A(x)}{h} \le f(x + h)$, so the slope of the area function is the height of the curve.
9. To find an area from $a$ to $b$, guess a function $G$ whose slope is $f$. Then the area is $G(b) - G(a)$. This link between slopes and areas is the heart of calculus.

## Symbols

$\Delta x = \frac{b - a}{n}$ is the width of a strip, and $x_k = a + k\,\Delta x$ are the points of the cut. $L_n$, $R_n$, $M_n$ and $T_n$ are the left, right, midpoint and trapezoid sums with $n$ strips, and $m_k$ is the middle of the $k$-th strip. $A(x)$ is the area function, and $H_n = 1 + \frac12 + \dots + \frac1n$ in @exr:are-harmonic.
