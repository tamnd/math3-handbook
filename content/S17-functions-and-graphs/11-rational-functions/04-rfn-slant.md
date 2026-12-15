---
title: "Slant asymptotes"
---

When the numerator has a higher degree than the denominator, the graph leaves every horizontal strip. If the degree is higher by exactly 1, the graph still comes close to a line, but this line is slanted. Chapter 7 met this already: the graph of $\frac{x^2 + 1}{x - 1}$ comes close to the line $y = x + 1$ (@fig:pdiv-fraction-graphs).

## The definition

::: definition def:rfn-slant (Slant asymptote)
Let $f$ be a function that is defined at every $x > r$, for some number $r$, and let $m \ne 0$ and $c$ be numbers. The line $y = mx + c$ is a slant asymptote of the graph of $f$ at the right end when for every number $\varepsilon > 0$ there is a number $M$ such that
$$ |f(x) - (mx + c)| < \varepsilon \quad \text{for every } x > M. $$
At the left end the definition is the same, with $x < -M$.
:::

A **slant asymptote** is the same idea as a horizontal asymptote, with a line of slope $m \ne 0$ in place of a horizontal line. The gap is measured upright, from the point $(x, f(x))$ to the point $(x, mx + c)$ of the line, not at a right angle to the line.

::: theorem thm:rfn-slant (Slant asymptotes from division)
Let $f(x) = \frac{p(x)}{q(x)}$, where the degree of $p$ is one more than the degree of $q$. Let $mx + c$ be the quotient and $r$ the remainder of $p$ by $q$. Then $m \ne 0$, and the line $y = mx + c$ is a slant asymptote of the graph of $f$ at both ends. The slope $m$ is the quotient of the leading coefficients of $p$ and $q$.
:::

::: proof
By @prop:pdiv-quotient-degree the quotient has the degree 1 and the leading coefficient $m = \frac ab$, where $a$ and $b$ are the leading coefficients of $p$ and $q$. So $m \ne 0$. By @prop:pdiv-fraction,
$$ f(x) - (mx + c) = \frac{r(x)}{q(x)}, $$
and $\frac rq$ is proper. By @prop:pdiv-proper-small there are positive numbers $C$ and $M_0$ with $\left|\frac{r(x)}{q(x)}\right| \le \frac{C}{|x|}$ for $|x| \ge M_0$. Given $\varepsilon > 0$, the larger of $M_0$ and $\frac{C}{\varepsilon}$ works as $M$, at both ends.
:::

As for horizontal asymptotes, the sign of the gap $\frac{r(x)}{q(x)}$ tells us on which side of the line the graph lies, and the roots of $r$ tell us where the graph meets the line. The proof of @prop:rfn-side works without change.

::: example ex:rfn-slant-find (Asymptotes by long division)
Let $f(x) = \frac{x^2 + 1}{x - 1}$. Division gives $x^2 + 1 = (x - 1)(x + 1) + 2$, so
$$ f(x) = x + 1 + \frac{2}{x - 1}. $$
The line $x = 1$ is a vertical asymptote, since the numerator is 2 at 1. The line $y = x + 1$ is a slant asymptote. The gap $\frac{2}{x - 1}$ is positive for $x > 1$ and negative for $x < 1$, so the graph lies above the slant line on the right of 1 and below it on the left. It never meets the line, since the remainder 2 is never 0 (@fig:rfn-slant).
:::

::: figure fig:rfn-slant {fig=s17-rfn-slant width=1}
(a) The graph of $y = \frac{x^2 + 1}{x - 1}$ with its asymptotes $x = 1$ and $y = x + 1$, dotted. (b) The graph of $y = x + \frac1x$ with its asymptotes $x = 0$ and $y = x$. Its lowest point on the right branch is $(1, 2)$, and its highest point on the left branch is $(-1, -2)$.
:::

## A bottom found exactly

Double roots found the tops and bottoms of polynomial graphs in Chapter 10 (@prop:pgr-level-touch). The same idea works for rational functions.

::: example ex:rfn-x-plus (The sum of a number and its reciprocal)
Let $f(x) = x + \frac1x$ for $x \ne 0$. It is odd, it has the vertical asymptote $x = 0$, and by @thm:rfn-slant it has the slant asymptote $y = x$, since $f(x) = \frac{x^2 + 1}{x}$. For $x > 0$,
$$ f(x) - 2 = \frac{x^2 - 2x + 1}{x} = \frac{(x - 1)^2}{x} \ge 0, $$
with equality only at $x = 1$. So $(1, 2)$ is the lowest point of the right branch. Since $f$ is odd, $(-1, -2)$ is the highest point of the left branch. A positive number plus its reciprocal is at least 2. @exr:rfn-x-plus-a uses the same idea for the shortest fence around a rectangle.
:::

## Only one line at each end

A function cannot come close to two different lines at the same end. So at each end, a graph has at most one horizontal or slant asymptote.

::: proposition prop:rfn-unique-line (An asymptote line is unique)
If the lines $y = m_1 x + c_1$ and $y = m_2 x + c_2$ are both asymptotes of the graph of $f$ at the right end, with $m_1$ and $m_2$ allowed to be 0, then $m_1 = m_2$ and $c_1 = c_2$. The same holds at the left end.
:::

::: proof
Let $\varepsilon > 0$. For $x$ larger than both numbers $M$ of the definitions, $|f(x) - (m_1 x + c_1)| < \varepsilon$ and $|f(x) - (m_2 x + c_2)| < \varepsilon$, so
$$ |(m_1 - m_2)x + (c_1 - c_2)| < 2\varepsilon. $$
Suppose that $m_1 \ne m_2$. Then the left side is the size of a linear function with a nonzero slope, and it is larger than 1 for all large $x$. This is false for $\varepsilon = \frac12$. So $m_1 = m_2$, and then $|c_1 - c_2| < 2\varepsilon$ for every $\varepsilon > 0$. A number whose size is less than every positive number is 0, so $c_1 = c_2$.
:::

For $m \ge n + 2$ there is no asymptote line at all: the quotient $s$ has the degree $m - n \ge 2$, and the graph comes close to the curve $y = s(x)$ instead. For example, $\frac{x^3 + 1}{x} = x^2 + \frac1x$, and its graph comes close to the parabola $y = x^2$.

::: pitfall pit:rfn-leading-only (The leading terms give the slope only)
For large $x$, $\frac{x^2 + 1}{x - 1}$ is close to $\frac{x^2}{x} = x$ in the sense that the quotient of the two is close to 1. But the gap between $\frac{x^2 + 1}{x - 1}$ and $x$ comes close to 1, not to 0. The slant asymptote is $y = x + 1$, not $y = x$. The leading terms give the slope; the constant term of the line needs the full division.
:::

::: check chk:rfn-slant
1. Find the slant asymptote of $\frac{x^2 - 3x + 1}{x - 2}$, of $\frac{2x^3 + x}{x^2 - 1}$ and of $\frac{x^3 + 1}{x^2 + x + 1}$.
2. Is the graph of $\frac{x^2 - 3x + 1}{x - 2}$ above or below its slant asymptote for large positive $x$? For large negative $x$?
3. Explain why the graph of a rational function cannot have a horizontal asymptote and a slant asymptote at the same end.
:::
