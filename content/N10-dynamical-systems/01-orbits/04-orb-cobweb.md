---
title: Graphical analysis
---

The orbit of a map of an interval can be drawn on the graph of the map, without computing a single number. The picture shows at once whether an orbit approaches a fixed point, and the slope of the graph at the fixed point decides it.

## Cobweb diagrams

To go from $x_n$ to $x_{n+1} = f(x_n)$, move vertically from the point $(x_n, x_n)$ on the diagonal to the point $(x_n, f(x_n))$ on the graph. Then move horizontally back to the diagonal, to the point $(x_{n+1}, x_{n+1})$. Repeating the two moves draws a path of vertical and horizontal segments. The path is the **cobweb diagram** of the orbit, and the points where it meets the diagonal are the points of the orbit. A fixed point is a point where the graph crosses the diagonal.

::: algorithm alg:orb-cobweb (The corners of a cobweb diagram)
1. input: a map $f$, a point $x_0$ and a number $n$ of steps
2. start the path at $(x_0, 0)$ and set $x \leftarrow x_0$
3. repeat $n$ times: $y \leftarrow f(x)$; append $(x, y)$ and $(y, y)$ to the path; $x \leftarrow y$
4. return the path
:::

The first segment rises from the axis to the graph, and after it the path alternates between the graph and the diagonal. The function `Cobweb` of the package `iterate` returns the corners, and the figures of this book draw the polygon through them.

```go file=examples/N10/iterate/iterate.go region=cobweb
pts := [][2]float64{{x0, 0}}
x := x0
for k := 0; k < n; k++ {
    y := f(x)
    pts = append(pts, [2]float64{x, y}, [2]float64{y, y})
    x = y
}
return pts
```

@fig:orb-cobweb shows two cobwebs of the logistic map near its fixed point $p_\mu = 1 - 1/\mu$. There $f_\mu'(x) = \mu (1 - 2x)$, so $f_\mu'(p_\mu) = 2 - \mu$. For $\mu = 2.8$ the slope is $-0.8$, and the path winds around $p_\mu$ in a square spiral that shrinks. For $\mu = 3.3$ the slope is $-1.3$, and the spiral grows. If the slope at the fixed point lies between $0$ and $1$, the path is a staircase that climbs or descends towards the fixed point, without winding.

::: figure fig:orb-cobweb {fig=n10-orb-cobweb panels=2 width=1.0}
Cobweb diagrams of the logistic map with the diagonal (dashed). (a) $\mu = 2.8$, from $x_0 = 0.15$: the fixed point $p = \frac{9}{14}$ has $f'(p) = -0.8$, and the path spirals in. (b) $\mu = 3.3$, from $x_0 = 0.69$: the fixed point $p = \frac{23}{33}$ has $f'(p) = -1.3$, and the path spirals out towards a $2$-cycle.
:::

## Attracting and repelling fixed points

::: definition def:orb-attracting-point (Attracting and repelling fixed points)
Let $p$ be a fixed point of a continuous map $f \colon X \to X$. It is an **attracting fixed point** if it has a neighbourhood $U$ with $f(U) \subseteq U$ and $f^n(x) \to p$ for all $x \in U$. It is a **repelling fixed point** if it has a neighbourhood $U$ such that every $x \in U$ with $x \ne p$ has $f^n(x) \notin U$ for some $n$. If $f$ is a $C^1$ map of an interval and $|f'(p)| = 1$, then $p$ is a **neutral fixed point**.
:::

A periodic point $x$ of period $n$ is an attracting or a repelling periodic point if it is an attracting or a repelling fixed point of $f^n$. Whatever $f$ is, a limit of an orbit is fixed: if $f^n(x) \to p$ and $f$ is continuous, then $f(p) = \lim f(f^n(x)) = \lim f^{n+1}(x) = p$.

In N1 the iteration $x_{n+1} = g(x_n)$ converges near a fixed point $p$ with $|g'(p)| < 1$ (@cor:num-local-fixed-point). In the words of this chapter the fixed point is attracting, and the distance to it shrinks geometrically.

::: theorem thm:orb-attracting (Attracting fixed points)
Let $f$ be a $C^1$ map of an open interval $I$ into itself, and let $p \in I$ be a fixed point with $|f'(p)| < 1$. Then $p$ is attracting. More precisely, for every $k$ with $|f'(p)| < k < 1$ there is an $r > 0$ with
$$ |f^n(x) - p| \le k^n |x - p| \qquad (|x - p| \le r , \ n \ge 0) . $$ {#eq:orb-attracting-rate}
:::

::: proof
Since $f'$ is continuous, there is an $r > 0$ with $J = [p - r, p + r] \subseteq I$ and $|f'(y)| \le k$ for all $y \in J$. For $x \in J$ the mean value theorem gives a point $y$ between $x$ and $p$ with
$$ |f(x) - p| = |f(x) - f(p)| = |f'(y)| \, |x - p| \le k |x - p| . $$
So $f(x) \in J$, and by induction $|f^n(x) - p| \le k^n |x - p|$. Since $k^n \to 0$, the orbit of every point of $J$ tends to $p$, and $U$ can be the interior of $J$.
:::

The converse of N1's statement holds in a strong form: an orbit cannot converge to a fixed point with $|f'(p)| > 1$, unless it lands on it.

::: proposition prop:orb-repelling (Repelling fixed points)
Let $f$ be a $C^1$ map of an open interval $I$ into itself, and let $p \in I$ be a fixed point with $|f'(p)| > 1$. Then $p$ is repelling. If $f^n(x) \to p$ for some $x \in I$, then $f^N(x) = p$ for some $N$.
:::

::: proof
Choose $k$ with $1 < k < |f'(p)|$ and $r > 0$ with $J = [p - r, p + r] \subseteq I$ and $|f'(y)| \ge k$ on $J$. For $x \in J$ the mean value theorem gives $|f(x) - p| \ge k |x - p|$. Let $x \in J$, $x \ne p$. If $f^j(x) \in J$ for $0 \le j < m$, then $|f^m(x) - p| \ge k^m |x - p|$. Since $k^m |x - p| \to \infty$, some iterate lies outside $J$, and $p$ is repelling with $U$ the interior of $J$.

Let $f^n(x) \to p$. Then there is an $N$ with $f^n(x)$ in the interior of $J$ for all $n \ge N$. If $f^N(x) \ne p$, the first part applied to $f^N(x)$ gives an iterate outside $J$, which is impossible. So $f^N(x) = p$.
:::

So a fixed point with $|f'(p)| \ne 1$ attracts or repels according to the derivative, and the cobweb shows which. If $0 < f'(p) < 1$ or $f'(p) > 1$ the orbits near $p$ approach or leave it on one side, and if $f'(p) < 0$ they alternate between the two sides. Chapter 2 calls such a fixed point hyperbolic. A fixed point with $f'(p) = 0$ is *superattracting*: then $|f(x) - p| \le C |x - p|^2$ near $p$ if $f$ is of class $C^2$, and the number of correct digits roughly doubles at each step.

::: example ex:orb-cosine
The map $\cos$ sends $[0, 1]$ into $[\cos 1, 1] \subseteq [0, 1]$, and it has one fixed point there, $p = 0.7390851332\ldots$. Its derivative is $-\sin p = -0.6736$, so $p$ attracts, and the orbits alternate around it. The tests of the package `iterate` follow the orbit of $1$ until it agrees with $p$ to $15$ digits.
:::

Newton's method @eq:orb-newton is a map with superattracting fixed points. Its derivative is $N'(x) = g(x) g''(x)/g'(x)^2$, which vanishes at a simple root $r$ of $g$. For $g(x) = x^2 - 2$ the map is $N(x) = \frac12 (x + 2/x)$, and the orbit of $3$ is $3, \frac{11}{6}, 1.4621, 1.414998, 1.4142138$, with $0, 1, 2, 4$ and $7$ correct digits of $\sqrt2$. Panel (a) of @fig:orb-newton shows the cobweb.

::: figure fig:orb-newton {fig=n10-orb-newton panels=2 width=1.0}
Newton's method as a map, with the diagonal (dashed). (a) $N(x) = \frac12 (x + 2/x)$ for $x^2 - 2$: the cobweb from $x_0 = 3$ runs down to $\sqrt2$ in a few steps, since $N'(\sqrt2) = 0$. (b) $N(x) = \frac12 (x - 1/x)$ for $x^2 + 1$, which has no real root: the first $10$ steps from $x_0 = 1.3$ wander on both sides of $0$ and settle nowhere.
:::

## Neutral fixed points

When $|f'(p)| = 1$ the derivative decides nothing, and the next terms of the Taylor expansion take over. @fig:orb-neutral shows two neutral fixed points at $0$, where the graph touches the diagonal.

::: example ex:orb-neutral
1. For $f(x) = x + x^2$ we have $f(0) = 0$ and $f'(0) = 1$. For $x < 0$ near $0$, $f(x) - x = x^2 > 0$ and $f(x) < 0$ when $x > -1$, so the orbit of $x \in (-1, 0)$ increases to a fixed point in $[x, 0]$, which can only be $0$. For $x > 0$ the orbit increases and leaves every neighbourhood of $0$. So $0$ is neither attracting nor repelling: it attracts from the left and repels from the right.
2. For $g(x) = \sin x$ we have $g(0) = 0$ and $g'(0) = 1$, and $0 < \sin x < x$ for $0 < x \le \pi/2$. So the orbit of $x \in (0, \pi/2]$ decreases to a fixed point, which is $0$. The same holds for $x < 0$ by symmetry, so $0$ is attracting, though $g'(0) = 1$.
:::

The convergence at a neutral point is slow. For $g(x) = \sin x$ the expansion $\sin x = x - x^3/6 + O(x^5)$ gives
$$ \frac{1}{\sin^2 x} = \frac{1}{x^2} + \frac13 + O(x^2) , $$
so $1/x_{n+1}^2 - 1/x_n^2 \to \frac13$ along an orbit that tends to $0$. Averaging these differences gives $1/x_n^2 \sim n/3$, that is $x_n \sim \sqrt{3/n}$. In the same way, for $f(x) = x + x^2$ we get $1/f(x) = 1/x - 1 + O(x)$, and $x_n \sim -1/n$. The program of @fig:orb-neutral checks both rates: $n x_n^2$ is within $10\%$ of $3$ at $n = 20000$, and $n x_n$ is within $10\%$ of $-1$ at $n = 2000$. Compare $k^n$ at an attracting fixed point with $f'(p) \ne 0$: after $20000$ steps of $\sin$ the orbit is still about $0.012$ away from $0$.

::: figure fig:orb-neutral {fig=n10-orb-neutral panels=2 width=1.0}
Neutral fixed points at $0$, with the diagonal (dashed). (a) $f(x) = x + x^2$: the orbit of $-0.5$ climbs slowly to $0$, roughly like $-1/n$, and the orbit of $0.06$ climbs away from it. (b) $g(x) = \sin x$: the orbit of $1.3$ decreases to $0$, roughly like $\sqrt{3/n}$.
:::

## Periodic orbits and the chain rule

A periodic point of period $n$ is a fixed point of $f^n$, so the theorem and the proposition above apply to $f^n$. The derivative of $f^n$ can be computed along the cycle.

::: proposition prop:orb-cycle-derivative (Derivative along a cycle)
Let $f$ be a $C^1$ map of an interval and let $x_0$ be a periodic point of period $n$, with the orbit $x_j = f^j(x_0)$. Then
$$ (f^n)'(x_0) = \prod_{j=0}^{n-1} f'(x_j) , $$ {#eq:orb-cycle-derivative}
and $(f^n)'(x_j) = (f^n)'(x_0)$ for every $j$.
:::

::: proof
The chain rule applied to $f^n = f \circ f^{n-1}$ gives $(f^n)'(x_0) = f'(f^{n-1}(x_0)) \, (f^{n-1})'(x_0)$, and induction gives @eq:orb-cycle-derivative. The orbit of $x_j$ is the same cycle, run through from another point, so the product for $x_j$ has the same factors in another order.
:::

The number @eq:orb-cycle-derivative is the multiplier of the cycle. By @thm:orb-attracting and @prop:orb-repelling a cycle attracts if its multiplier has modulus less than $1$ and repels if it has modulus greater than $1$, and this holds at all its points together.

::: example ex:orb-logistic-two-cycle
The $2$-cycles of the logistic map are fixed points of $f_\mu^2$ that $f_\mu$ does not fix. Expanding,
$$ f_\mu^2(x) - x = -x \big( \mu x - (\mu - 1) \big) \big( \mu^2 x^2 - \mu (\mu + 1) x + (\mu + 1) \big) . $$
The first two factors give the fixed points $0$ and $p_\mu$. The quadratic has real roots when $(\mu + 1)(\mu - 3) > 0$, so for $\mu > 3$ there is a $2$-cycle
$$ q_{1,2} = \frac{(\mu + 1) \mp \sqrt{(\mu + 1)(\mu - 3)}}{2\mu} , $$
with $q_1 + q_2 = (\mu + 1)/\mu$ and $q_1 q_2 = (\mu + 1)/\mu^2$. By @eq:orb-cycle-derivative its multiplier is
$$ \mu^2 (1 - 2q_1)(1 - 2q_2) = \mu^2 \big( 1 - 2(q_1 + q_2) + 4 q_1 q_2 \big) = 4 + 2\mu - \mu^2 . $$
It lies in $(-1, 1)$ for $3 < \mu < 1 + \sqrt6 = 3.449$, and there the cycle attracts. At $\mu = 3.3$ the cycle is $\{ 0.4794, 0.8236 \}$ with the multiplier $-0.29$ (@fig:orb-two-cycle). At $\mu = 3$ the cycle is born from the fixed point $p_\mu$, whose derivative $2 - \mu$ passes through $-1$ there. Chapter 5 studies this period-doubling bifurcation, and Chapter 7 follows the cascade of such bifurcations.
:::

::: figure fig:orb-two-cycle {fig=n10-orb-two-cycle panels=2 width=1.0}
The $2$-cycle of the logistic map with $\mu = 3.3$. (a) In the cobweb diagram the cycle $\{ q_1, q_2 \}$ is a square with two corners on the graph and two on the diagonal. (b) The graph of $f^2$ meets the diagonal four times: at the fixed points $0$ and $p$ of $f$, and at $q_1$ and $q_2$. The slope of $f^2$ at $q_1$ and at $q_2$ is $4 + 2\mu - \mu^2 = -0.29$.
:::

::: check chk:orb-cobweb
1. Classify the fixed points of $f_\mu$ for $\mu = 0.5$, $\mu = 2$ and $\mu = 3.5$ as attracting, repelling or neutral.
2. Find the fixed points of $x \mapsto 2x - x^2$ and say whether they attract.
3. The points $0$ and $-1$ form a $2$-cycle of $x \mapsto x^2 - 1$. Compute its multiplier.
:::
