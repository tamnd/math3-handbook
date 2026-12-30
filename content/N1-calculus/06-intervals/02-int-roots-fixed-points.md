---
title: Roots and fixed points
---

The intermediate value theorem turns a question about existence into two values with opposite signs. This section uses it three times: for roots of polynomials, for fixed points of maps, and for horizontal chords of a graph.

A polynomial of even degree may have no real root, as $x^2 + 1$ shows. A polynomial of odd degree has one. For $p(x) = x^3 - 10x^2 - 5$ the values at $0$, $1$ and $5$ are all negative, but for large $x$ the term $x^3$ is larger than the others together, so $p(x) > 0$ there. For negative $x$ with a large $|x|$, the term $x^3$ is negative and again larger in absolute value than the others together, so $p(x) < 0$.

::: proposition prop:odd-degree-root (Polynomials of odd degree have a real root)
Let $p(x) = c_n x^n + c_{n-1} x^{n-1} + \dots + c_0$ with $n$ odd and $c_n \ne 0$. Then $p(c) = 0$ for some real $c$.
:::

::: proof
Divide by $c_n$, so that $c_n = 1$. Let $S = |c_0| + |c_1| + \dots + |c_{n-1}|$ and $M = \max(1, 2S)$. For $|x| \ge M$,
$$ \left| \frac{c_{n-1}}{x} + \frac{c_{n-2}}{x^2} + \dots + \frac{c_0}{x^n} \right| \le \frac{|c_{n-1}| + \dots + |c_0|}{|x|} = \frac{S}{|x|} \le \frac12 , $$
since $|x|^j \ge |x|$ for $j \ge 1$. Then $p(x) = x^n (1 + r(x))$, where $r(x)$ is the sum on the left, and $1 + r(x) \ge \tfrac12 > 0$. So $p(M)$ has the sign of $M^n > 0$, and $p(-M)$ has the sign of $(-M)^n < 0$, because $n$ is odd. The polynomial $p$ is continuous by @prop:polynomials-continuous, and @thm:intermediate-value on $[-M, M]$ gives a root.
:::

::: lean prop:odd-degree-root
:::

For $x^3 - 10x^2 - 5$ the proof gives $S = 15$ and $M = 30$. Then $p(30) = 17995 > 0$ and $p(-30) = -36005 < 0$. The bound is generous: the root lies between 10 and 11, since $p(10) = -5$ and $p(11) = 116$.

A fixed point is the second use. A map that sends an interval into itself moves most points. The question is whether some point stays where it is.

::: definition def:int-fixed-point (Fixed point)
Let $f : D \to \mathbb{R}$. A point $p \in D$ with $f(p) = p$ is a **fixed point** of $f$.
:::

::: lean def:int-fixed-point
:::

On the graph, a fixed point is a point where the graph meets the diagonal $y = x$. @fig:int-fixed-point shows two maps of $[0, 1]$ into $[0, 1]$. A graph in the unit square starts on the left side, at or above the diagonal, and ends on the right side, at or below it. If it is drawn without lifting the pen, it must meet the diagonal.

::: figure fig:int-fixed-point {fig=n1-fixed-point-diagonal width=0.9}
Continuous maps of $[0, 1]$ into $[0, 1]$ and the diagonal $y = x$. (a) $f(x) = 0.9 - 0.8x + 0.3x^2$ starts above the diagonal and ends below it, and has one fixed point $p \approx 0.5505$. (b) $f(x) = x - 3(x - 0.2)(x - 0.5)(x - 0.85)$ has the three fixed points $0.2$, $0.5$ and $0.85$.
:::

::: proposition prop:fixed-point-interval (Fixed points in an interval)
Let $f : [a, b] \to [a, b]$ be continuous. Then $f$ has a fixed point.
:::

::: proof
Let $g(x) = f(x) - x$, which is continuous on $[a, b]$. Since $f(a) \ge a$ and $f(b) \le b$, we have $g(a) \ge 0 \ge g(b)$. By @thm:intermediate-value there is a $p \in [a, b]$ with $g(p) = 0$, that is $f(p) = p$.
:::

::: lean prop:fixed-point-interval
:::

::: example ex:int-fixed-points (Fixed points)
1. Let $f(x) = (x^2 + 1)/3$ on $[0, 1]$. For $0 \le x \le 1$ we get $\tfrac13 \le f(x) \le \tfrac23$, so $f$ maps $[0, 1]$ into itself, and it has a fixed point. The equation $x^2 + 1 = 3x$ gives $p = (3 - \sqrt5)/2 \approx 0.382$; the other solution $(3 + \sqrt5)/2$ is not in $[0, 1]$.
2. The map $f(x) = x^2$ on $[0, 1]$ has the two fixed points $0$ and $1$. The proposition promises at least one, not exactly one.
3. Non-examples. The map $x \mapsto x + 1$ on $\mathbb{R}$ has no fixed point; $\mathbb{R}$ is not a closed bounded interval. The map $x \mapsto x/2$ on $(0, 1]$ has no fixed point; the interval is not closed. The map of $[0, 1]$ with $f(x) = 1$ for $x < \tfrac12$ and $f(x) = 0$ for $x \ge \tfrac12$ has no fixed point; it is not continuous.
:::

The third use is a chord. A path in the hills starts and ends at the same height. Is there a horizontal chord of the profile, of half the length of the path? @fig:int-chord shows such chords for one profile.

::: figure fig:int-chord {fig=n1-universal-chord width=0.8}
The graph of $f(x) = 4x(1 - x)(0.4 + x)$ on $[0, 1]$, with $f(0) = f(1) = 0$. It has a horizontal chord of length $\tfrac12$, whose ends are on the graph at the same height, and one of length $\tfrac13$.
:::

::: proposition prop:int-half-chord (A horizontal chord of half the length)
Let $f$ be continuous on $[0, 1]$ with $f(0) = f(1)$. Then there is an $x \in [0, \tfrac12]$ with $f(x + \tfrac12) = f(x)$.
:::

::: proof
Let $g(x) = f(x + \tfrac12) - f(x)$ for $x \in [0, \tfrac12]$. It is continuous, and
$$ g(0) + g(\tfrac12) = \big(f(\tfrac12) - f(0)\big) + \big(f(1) - f(\tfrac12)\big) = f(1) - f(0) = 0 . $$
So $g(0)$ and $g(\tfrac12)$ are $0$ or have opposite signs. In both cases @thm:intermediate-value gives an $x \in [0, \tfrac12]$ with $g(x) = 0$.
:::

::: lean prop:int-half-chord
:::

The same idea with $g(x) = f(x + \tfrac1n) - f(x)$ gives a chord of length $1/n$ for each $n \ge 1$. For lengths that are not of the form $1/n$ the statement can fail; @exr:int-universal-chord gives both parts.

::: pitfall pit:int-into-itself
@prop:fixed-point-interval needs a map of $[a, b]$ into the same interval $[a, b]$. The map $f(x) = x + 1$ is continuous on $[0, 1]$, with values in the closed interval $[1, 2]$, and it has no fixed point. The proof fails at the start: $f(b) \le b$ is false.
:::

::: check chk:int-roots-fixed-points
1. Give the $M$ of the proof of @prop:odd-degree-root for $p(x) = x^3 + 4x - 2$, and check the signs of $p(M)$ and $p(-M)$.
2. Show that $f(x) = 1 - x^3$ has a fixed point in $[0, 1]$, and locate it in an interval of length $\tfrac14$.
3. Why does @prop:fixed-point-interval not apply to $f(x) = 2x$ on $[0, 1]$, although $f$ has the fixed point 0?
:::
