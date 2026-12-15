---
title: Extrema and the order of contact
---

At a critical point $c$ the tangent line is horizontal, and @thm:fermat-extremum gives no more information. The next term of the Taylor polynomial is $\tfrac12 f''(c)(x - c)^2$. If $f''(c) > 0$, this term is a parabola that opens upward, and we expect a local minimum.

::: theorem thm:second-derivative-test (The second derivative test)
Let $f$ be differentiable on an open interval $I$ that contains $c$, let $f'(c) = 0$, and let $f''(c)$ exist.

1. If $f''(c) > 0$, then $f$ has a strict local minimum at $c$.
2. If $f''(c) < 0$, then $f$ has a strict local maximum at $c$.
:::

::: proof
Let $f''(c) > 0$. Since $f'(c) = 0$,
$$ f''(c) = \lim_{x \to c} \frac{f'(x) - f'(c)}{x - c} = \lim_{x \to c} \frac{f'(x)}{x - c} > 0 . $$
So there is a $\delta > 0$ with $(c - \delta, c + \delta) \subseteq I$ such that $f'(x)/(x - c) > 0$ for $0 < |x - c| < \delta$. Then $f'(x) < 0$ for $c - \delta < x < c$, and $f'(x) > 0$ for $c < x < c + \delta$. By @prop:derivative-sign-monotone, $f$ is strictly decreasing on the interval $(c - \delta, c]$ and strictly increasing on the interval $[c, c + \delta)$. So $f(x) > f(c)$ for $0 < |x - c| < \delta$. For 2, apply 1 to $-f$.
:::

::: lean thm:second-derivative-test
:::

The proof does not use the continuity of $f''$. If $f''$ is continuous, Taylor's theorem gives a shorter proof: $f(x) - f(c) = \tfrac12 f''(\xi)(x - c)^2$ with $\xi$ between $c$ and $x$, and $f''(\xi) > 0$ for $x$ near $c$.

::: example ex:tay-second-test (A cubic)
Let $f(x) = x^3 - 3x$. Then $f'(x) = 3(x - 1)(x + 1)$, with the critical points $\pm 1$, and $f''(x) = 6x$. Since $f''(-1) = -6 < 0$ and $f''(1) = 6 > 0$, there is a local maximum at $-1$ and a local minimum at $1$. Panel (a) of @fig:tay-second-derivative-test shows the parabolas $T_2$ at the two points. Near each point the graph lies on the same side of its tangent as the parabola.
:::

::: figure fig:tay-second-derivative-test {fig=n1-second-derivative-test width=0.9}
(a) The graph of $x^3 - 3x$, in ink, with its Taylor polynomials $T_2$ at $-1$ and at $1$, in colour. (b) The functions $x^3$, $x^4$ and $-x^4$, which all have $f'(0) = f''(0) = 0$. The first has no extremum at 0, the second has a minimum and the third a maximum.
:::

When $f''(c) = 0$, the test says nothing. Panel (b) of @fig:tay-second-derivative-test shows the three possible cases. Then we look at the first derivative of higher order that is not 0. @exr:tay-higher-test proves the general rule: if $f'(c) = \dots = f^{(n-1)}(c) = 0$ and $f^{(n)}(c) \ne 0$, then $c$ is a local extremum for even $n$ and not for odd $n$.

The same idea measures how closely a graph follows its tangent line, or any other curve. Two functions $f$ and $g$ have **contact of order** $n$ at $a$ when $f^{(k)}(a) = g^{(k)}(a)$ for $k = 0, 1, \dots, n$ and $f^{(n+1)}(a) \ne g^{(n+1)}(a)$. The **order of contact** is this number $n$. So $T_n$ of $f$ has contact of order at least $n$ with $f$, and the tangent line has contact of order at least 1.

::: example ex:tay-order-contact (Contact with the tangent)
The functions $x^2$, $x^3$ and $x^4$ have contact of orders 1, 2 and 3 with their tangent $y = 0$ at 0. @fig:tay-order-contact shows that the higher the order, the flatter the graph is near 0. The curve $x^2$ stays on one side of the tangent, $x^3$ crosses it, and $x^4$ stays on one side again.
:::

::: figure fig:tay-order-contact {fig=n1-taylor-order-contact width=0.8}
The functions $x^2$, $x^3$ and $x^4$ near 0, with their common tangent $y = 0$. The order of contact is 1, 2 and 3. A graph crosses its tangent when the order is even, and stays on one side when the order is odd.
:::

The parity rule in the caption holds in general. Let $f$ be $n + 1$ times differentiable on an open interval that contains $a$, with $f^{(n+1)}$ continuous at $a$. Let $t$ be the tangent line at $a$, and let $f$ have contact of order $n \ge 1$ with $t$. Then $f''(a) = \dots = f^{(n)}(a) = 0$ and $f^{(n+1)}(a) \ne 0$. By @thm:taylor-lagrange of order $n$,
$$ f(x) - t(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!} (x - a)^{n+1} , $$
and $f^{(n+1)}(\xi)$ has the sign of $f^{(n+1)}(a)$ for $x$ near $a$. If $n$ is odd, then $n + 1$ is even, and $f - t$ has one sign on both sides of $a$. If $n$ is even, then $f - t$ changes its sign at $a$, and the graph crosses the tangent. In particular, at an inflection point with $f''(a) = 0$ and $f'''(a) \ne 0$ the contact has order 2, and the graph crosses the tangent, as for $x^3$.

::: check chk:tay-extrema
1. Find the local extrema of $x^4 - 2x^2$ with the second derivative test.
2. What order of contact does $\cos$ have with the line $y = 1$ at 0?
3. Find a function with $f'(0) = f''(0) = 0$ and a local maximum at 0.
:::
