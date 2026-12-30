---
title: "From the graph to the formula"
---

So far we have gone from a formula to a graph. Now we go the other way. When the multiplicities of the real roots add up to the degree, the roots and their multiplicities fix the polynomial up to one number. One more point fixes that number. At the end we return to the box of the chapter opening.

## Roots fix the polynomial up to a factor

::: proposition prop:pgr-from-roots (A polynomial from its roots)
Let $p$ have degree $n$ and the leading coefficient $c$. Suppose that the different real roots $r_1, \dots, r_m$ of $p$ have the multiplicities $k_1, \dots, k_m$ with $k_1 + \dots + k_m = n$. Then
$$ p(x) = c\,(x - r_1)^{k_1} \cdots (x - r_m)^{k_m}. $$
:::

::: proof
By @thm:pgr-count, $p(x) = (x - r_1)^{k_1} \cdots (x - r_m)^{k_m} \, s(x)$. The product of the powers has degree $n$, the same as $p$. So $s$ has degree 0: it is a nonzero constant. By @prop:pgr-leading-product, the leading coefficient of $p$ is this constant, so $s = c$.
:::

When we read a graph, we see the roots and whether the graph crosses or touches. If the degree is known and the multiplicities add up to it, the polynomial is $c$ times a known product. One more point of the graph gives $c$.

::: example ex:pgr-read-cubic (A cubic from its graph)
A cubic crosses the $x$-axis at $-2$, 1 and 3, and its graph passes through $(0, 6)$. Find it.

Three simple roots use up the degree 3. So $p(x) = c(x + 2)(x - 1)(x - 3)$. Then $p(0) = c \cdot 2 \cdot (-1) \cdot (-3) = 6c$. From $6c = 6$ we get $c = 1$, and $p(x) = (x + 2)(x - 1)(x - 3) = x^3 - 2x^2 - 5x + 6$.
:::

::: example ex:pgr-read-quartic (A quartic with a touch)
The graph of a polynomial of degree 4 touches the $x$-axis at $-1$, crosses it at 2 and at 4, and passes through $(0, 4)$. Find the polynomial.

A touch means an even multiplicity, at least 2. The crossings need odd multiplicities, at least 1 each. Since $2 + 1 + 1 = 4$ is the degree, these are the exact multiplicities. So $p(x) = c(x + 1)^2 (x - 2)(x - 4)$, and $p(0) = c \cdot 1 \cdot (-2) \cdot (-4) = 8c = 4$. So $c = \frac12$ and
$$ p(x) = \tfrac12 (x + 1)^2 (x - 2)(x - 4). $$
@fig:pgr-read shows both graphs.
:::

::: figure fig:pgr-read {fig=s17-pgr-read width=1}
(a) The cubic $y = (x + 2)(x - 1)(x - 3)$ through $(0, 6)$. (b) The quartic $y = \frac12 (x + 1)^2 (x - 2)(x - 4)$ through $(0, 4)$, with the touch at $-1$.
:::

::: pitfall pit:pgr-degree-unknown (A graph does not show the degree)
Without the degree, the roots do not fix the polynomial. The graphs of $(x + 2)(x - 1)(x - 3)$ and $(x + 2)(x - 1)(x - 3)(x^2 + 1)$ have the same roots, the same signs and the same ends, since $x^2 + 1 > 0$. A factor without real roots leaves no mark on the $x$-axis. A drawing that shows only a window of the graph cannot tell them apart for certain. By @thm:rft-interpolation, $n + 1$ points fix a polynomial of degree at most $n$, but only when we know the bound $n$.
:::

## The box again

We return to the card of 30 cm by 20 cm. The volume is
$$ V(x) = x(30 - 2x)(20 - 2x) = 4x(15 - x)(10 - x), \qquad 0 < x < 10. $$
As a polynomial on all of $\mathbb{R}$, $V$ has the simple roots 0, 10 and 15, and the leading term $4x^3$. On $(0, 10)$ the factors $x$, $15 - x$ and $10 - x$ are positive, so $V(x) > 0$, as a volume must be. The values of $V$ outside $(0, 10)$ have no meaning for the box, but they help us draw the graph: it crosses at 0, 10 and 15.

::: example ex:pgr-box (A box of one litre)
For which cuts $x$ does the box hold 1000 cm³, one litre?

We solve $4x(15 - x)(10 - x) = 1000$, that is, $x(15 - x)(10 - x) = 250$. Multiply out: $x^3 - 25x^2 + 150x - 250 = 0$. The candidates for rational roots divide 250. Try $x = 5$: $125 - 625 + 750 - 250 = 0$. Synthetic division gives
$$ x^3 - 25x^2 + 150x - 250 = (x - 5)(x^2 - 20x + 50). $$
The quadratic has the roots $10 \pm \sqrt{50} = 10 \pm 5\sqrt2$. Only $10 - 5\sqrt2 \approx 2.93$ lies in $(0, 10)$. So there are two cuts: $x = 5$ cm, with the box $20 \times 10 \times 5$, and $x = 10 - 5\sqrt2 \approx 2.93$ cm. @fig:pgr-box shows the graph of $V$ and the line $V = 1000$.
:::

::: figure fig:pgr-box {fig=s17-pgr-box width=0.7}
The graph of $V(x) = 4x(15 - x)(10 - x)$ for $0 \le x \le 10$ and the dotted line $V = 1000$. They meet at $x = 10 - 5\sqrt2 \approx 2.93$ and at $x = 5$. Between these cuts the box holds more than one litre.
:::

The sign chart of $V(x) - 1000 = 4(x - 5)(x^2 - 20x + 50)$ tells us more. The roots are $10 - 5\sqrt2$, 5 and $10 + 5\sqrt2$, all simple, and the leading coefficient is positive. From the right, the signs are $+$, $-$, $+$, $-$. So on $(0, 10)$ the box holds more than one litre exactly when $10 - 5\sqrt2 < x < 5$. The largest volume lies somewhere in this interval. The graph shows a top near $x = 3.9$ with $V \approx 1056$. N1 finds its exact place with the derivative.

::: check chk:pgr-from-graph
1. A cubic touches the $x$-axis at 3, crosses it at $-1$, and passes through $(0, -9)$. Find it.
2. The graph of a polynomial of degree 4 is symmetric about the $y$-axis, touches the $x$-axis at 2, and passes through $(0, 8)$. Find it.
3. From a card of 16 cm by 10 cm we cut squares of side $x$ cm from the corners. For which $x$ is the volume 144 cm³?
:::
