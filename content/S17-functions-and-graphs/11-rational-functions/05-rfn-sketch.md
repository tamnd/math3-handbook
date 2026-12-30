---
title: "Sketching rational functions"
---

We now have all the pieces: the domain and the holes, the vertical asymptotes with their sides, the asymptote far away, and the roots. One more fact joins them: a rational function, like a polynomial, keeps its sign between neighbouring special numbers.

## The sign chart of a rational function

::: theorem thm:rfn-sign (The sign of a rational function)
Let $f = \frac pq$ be in lowest terms, where $p$ and $q$ are products of a number, linear factors and quadratics $x^2 + bx + d$ with $b^2 - 4d < 0$, and $p \ne 0$. List the real roots of $p$ and of $q$ together in increasing order. Then $f$ has constant sign on each interval between neighbouring numbers of the list, on the left of the first and on the right of the last. At each number of the list, the sign changes when its multiplicity, as a root of $p$ or of $q$, is odd, and it stays the same when this multiplicity is even.
:::

::: proof
For $x$ in the domain, $q(x) \ne 0$, so $q(x)^2 > 0$ and
$$ f(x) = \frac{p(x)}{q(x)} = \frac{p(x)\,q(x)}{q(x)^2}. $$
So $f(x)$ has the sign of the polynomial $p(x)\,q(x)$. Since $p$ and $q$ have no common root, the real roots of $pq$ are the numbers of the list, and each has the multiplicity that it has in $p$ or in $q$. The polynomial $pq$ is a product of the form in @thm:pgr-sign-between, so it has constant sign on each of the intervals. By @thm:pgr-cross-touch, its sign changes at a root of odd multiplicity and stays the same at a root of even multiplicity.
:::

So the sign chart of a rational function is made as in Chapter 10, with the roots of the numerator and the roots of the denominator as the marks. On the right of the last mark, the sign is the sign of the quotient of the leading coefficients. At the roots of the numerator the value is 0; at the roots of the denominator there is no value.

## A method for sketching

To sketch the graph of a rational function $f = \frac pq$:

1. Factor $p$ and $q$. Write down the domain. Cancel common factors, and mark the holes (@thm:rfn-hole-or-asymptote).
2. Find the $y$-intercept $f(0)$, if 0 is in the domain, and the $x$-intercepts, the roots of the new numerator that are in the domain.
3. Draw the vertical asymptotes, the roots of the new denominator. Find the direction on each side (@thm:rfn-vertical).
4. Find the horizontal or slant asymptote (@thm:rfn-horizontal, @thm:rfn-slant), the side on which the graph lies, and the points where it meets the asymptote.
5. Make a sign chart (@thm:rfn-sign).
6. Look for symmetry, and compute a few values. Then draw each branch from the information, without crossing a vertical asymptote.

::: example ex:rfn-sketch-one (Two asymptotes and a crossing)
Sketch $f(x) = \frac{x - 1}{x^2 - 4}$.

1. $f(x) = \frac{x - 1}{(x - 2)(x + 2)}$. The domain is all $x$ except $\pm 2$. There is no common factor, so no hole.
2. $f(0) = \frac{-1}{-4} = \frac14$. The only $x$-intercept is 1.
3. At 2: $\frac{p(2)}{s(2)} = \frac14 > 0$ with $k = 1$, so the graph goes up on the right of $x = 2$ and down on the left. At $-2$: $\frac{p(-2)}{s(-2)} = \frac{-3}{-4} > 0$, so again it goes up on the right and down on the left.
4. The degrees are 1 and 2, so $y = 0$ is the horizontal asymptote. The graph meets it at $x = 1$.
5. The marks are $-2$, 1 and 2, all simple. On the right the sign is $+$. Going left: $-$ on $(1, 2)$, $+$ on $(-2, 1)$, $-$ on $(-\infty, -2)$.
6. On $(-\infty, -2)$ the graph comes from the $x$-axis below it and goes down along $x = -2$. On $(-2, 2)$ it comes down from the top along $x = -2$, passes through $\left(0, \frac14\right)$ and $(1, 0)$, and goes down along $x = 2$. On $(2, \infty)$ it comes from the top and falls towards the $x$-axis (@fig:rfn-sketch).
:::

::: figure fig:rfn-sketch {fig=s17-rfn-sketch width=1}
(a) The graph of $y = \frac{x - 1}{x^2 - 4}$ with the vertical asymptotes $x = \pm 2$, dotted. The middle branch falls from the top to the bottom and crosses the $x$-axis at 1. (b) The graph of $y = \frac{x^2}{x^2 - 1}$ with the asymptotes $x = \pm 1$ and $y = 1$, dotted. The middle branch touches the $x$-axis at its highest point, the origin.
:::

::: example ex:rfn-sketch-two (An even function)
Sketch $f(x) = \frac{x^2}{x^2 - 1}$.

The function is even, so the graph is symmetric about the $y$-axis. The domain is all $x \ne \pm 1$, and there is no hole. The only root is 0, a double root, so the graph touches the $x$-axis at the origin. At 1, $\frac{p(1)}{s(1)} = \frac12 > 0$ with $k = 1$: up on the right, down on the left. By the symmetry the graph goes up on the left of $x = -1$ and down on the right. The degrees are equal, so $y = 1$ is the horizontal asymptote, and
$$ f(x) - 1 = \frac{1}{x^2 - 1}. $$
This is positive for $|x| > 1$ and negative for $|x| < 1$. So the outer branches lie above the line $y = 1$, and the middle branch lies below it. The sign chart is $+$, $-$, $-$, $+$ with the marks $-1$, 0 and 1, and the sign does not change at the double root 0.

The middle branch comes up from the bottom along $x = -1$, touches the axis at the origin, and goes back down along $x = 1$. For $|x| < 1$, $f(x) \le 0$, with equality only at 0, so the origin is the highest point of the middle branch.
:::

::: example ex:rfn-sketch-slant (A slant asymptote with a top and a bottom)
Sketch $f(x) = \frac{x^2}{x - 1}$.

The domain is all $x \ne 1$. The root 0 is double, so the graph touches the $x$-axis at the origin. At 1, $p(1) = 1 > 0$ and $k = 1$: up on the right, down on the left. Division gives $x^2 = (x - 1)(x + 1) + 1$, so
$$ f(x) = x + 1 + \frac{1}{x - 1}. $$
The line $y = x + 1$ is the slant asymptote. The graph lies above it on the right of 1 and below it on the left. The sign chart: $-$ on $(-\infty, 0)$ and on $(0, 1)$, $+$ on $(1, \infty)$.

For a bottom on the right branch we look for a double root, as in @ex:rfn-x-plus:
$$ f(x) - 4 = \frac{x^2 - 4x + 4}{x - 1} = \frac{(x - 2)^2}{x - 1}. $$
For $x > 1$ this is at least 0, with equality only at $x = 2$. So $(2, 4)$ is the lowest point of the right branch. For $x < 1$, $f(x) = \frac{x^2}{x - 1} \le 0$, with equality only at 0, so the origin is the highest point of the left branch. The range is $(-\infty, 0] \cup [4, \infty)$ (@fig:rfn-bottom).
:::

::: figure fig:rfn-bottom {fig=s17-rfn-bottom width=0.6}
The graph of $y = \frac{x^2}{x - 1}$ with the asymptotes $x = 1$ and $y = x + 1$, dotted. The left branch has its highest point at the origin, where it touches the $x$-axis. The right branch has its lowest point at $(2, 4)$, where the dotted line $y = 4$ touches it.
:::

## Back to the tank

For the tank, $c(t) = 30 - \frac{600}{t + 20}$ increases for $t \ge 0$ (@prop:rfn-reciprocal[part 2]). It is 20 grams per litre at $t = 40$ minutes and 24 at $t = 80$, so $c(t) \ge 24$ exactly when $t \ge 80$.

The branch for $t < -20$ in @fig:rfn-opening belongs to the formula but not to the tank. Chapter 12 turns questions such as "when is $c(t) \ge 24$?" into a general method for inequalities.

::: pitfall pit:rfn-join (Do not join across an asymptote)
A sketch of $\frac{x - 1}{x^2 - 4}$ that connects the right branch to the middle branch across $x = 2$ is wrong: 2 is not in the domain, and the values near 2 are huge. A sketch that draws $\frac{x^2 - 1}{x^2 - x - 2}$ through the point $\left(-1, \frac23\right)$ is wrong as well: this point is a hole. Draw the asymptotes first as dotted lines, and mark holes with an open circle.
:::

::: check chk:rfn-sketch
1. Sketch the graph of $\frac{x + 3}{x - 1}$. Give its centre, its intercepts and its range.
2. Make a sign chart of $\frac{x}{x^2 - 1}$, and sketch its graph. Which symmetry does it have?
3. Find a rational function whose graph has the vertical asymptotes $x = \pm 2$, the horizontal asymptote $y = 3$, and touches the $x$-axis at the origin.
:::
