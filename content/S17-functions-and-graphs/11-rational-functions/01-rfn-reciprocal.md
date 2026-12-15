---
title: "Rational functions and the reciprocal"
---

A quotient of two polynomials is in general not a polynomial. Quotients give a new family of functions, as the fractions $\frac{m}{n}$ give new numbers beyond the integers.

## Rational functions

::: definition def:rfn-rational (Rational function)
A function $f$ is a rational function when there are polynomials $p$ and $q$, with $q$ not the zero polynomial, such that
$$ f(x) = \frac{p(x)}{q(x)} $$
for every $x$ in the domain of $f$. Unless a problem says otherwise, the domain is the natural domain, all real $x$ with $q(x) \ne 0$.
:::

So **rational functions** are the algebraic fractions of Chapter 7, read as functions. Every polynomial $p$ is a rational function, with $q = 1$. The concentration $\frac{30t}{t + 20}$, the function $\frac{x}{x^2 + 1}$ of Chapter 1 and $\frac{x^3 - 1}{x^2 - 4}$ are rational functions. The function $\frac{1}{\sqrt{x}}$ is not, and neither is $|x|$, although we do not prove these two facts here.

By @thm:rft-at-most-n, the denominator $q$ has at most $n$ roots, where $n$ is its degree. So the natural domain of a rational function is the whole line without at most $n$ numbers.

::: example ex:rfn-domain (Natural domains)
(a) $\frac{2x - 1}{x^2 - 5x + 6}$: the denominator is $(x - 2)(x - 3)$, so the domain is all real $x$ except 2 and 3.

(b) $\frac{x}{x^2 + 1}$: the denominator is at least 1, so the domain is $\mathbb{R}$.

(c) $\frac{x^2 - 1}{x - 1}$: the domain is all $x \ne 1$. For these $x$ the value is $x + 1$, but the function is not the polynomial $x + 1$, since it has no value at 1. Section 2 calls the missing point a hole.
:::

## The reciprocal function

The simplest rational function that is not a polynomial is the reciprocal $f(x) = \frac1x$, with the domain $x \ne 0$.

::: proposition prop:rfn-reciprocal (The reciprocal function)
Let $f(x) = \frac1x$ for $x \ne 0$.

1. $f$ is odd, and $f(f(x)) = x$ for every $x \ne 0$.
2. $f$ is decreasing on $(0, \infty)$ and decreasing on $(-\infty, 0)$.
3. The range of $f$ is all $y \ne 0$.
4. For every $M > 0$: if $0 < |x| < \frac1M$, then $|f(x)| > M$, and if $|x| > M$, then $|f(x)| < \frac1M$.
:::

::: proof
1. $f(-x) = \frac{1}{-x} = -\frac1x = -f(x)$, and $f(f(x)) = \frac{1}{1/x} = x$.

2. Let $0 < a < b$. Then $f(a) - f(b) = \frac1a - \frac1b = \frac{b - a}{ab} > 0$, since $b - a > 0$ and $ab > 0$. So $f(a) > f(b)$. For $a < b < 0$ the same computation works, since again $ab > 0$.

3. The value $\frac1x$ is never 0, since $x \cdot \frac1x = 1$. For $y \ne 0$, the number $x = \frac1y$ satisfies $f(x) = y$.

4. If $0 < |x| < \frac1M$, then $|f(x)| = \frac{1}{|x|} > M$. If $|x| > M$, then $|f(x)| = \frac{1}{|x|} < \frac1M$.
:::

Part 1 says that $f$ is its own inverse (@prop:finv-self), so the graph is its own mirror image in the line $y = x$. Part 4 is the main fact. Near 0 the values are large in size, and far from 0 they are small. The graph runs up along the positive $y$-axis, runs down along the negative $y$-axis, and comes close to the $x$-axis at both ends. It never meets either axis. The curve is a hyperbola, and its two parts are its branches.

The function $g(x) = \frac{1}{x^2}$ behaves in the same way near 0 and far away, with one difference. It is even and positive, so both branches lie above the $x$-axis. @fig:rfn-reciprocal shows the two graphs.

::: figure fig:rfn-reciprocal {fig=s17-rfn-reciprocal width=1}
(a) The graph of $y = \frac1x$. It has one branch in the first quarter of the plane and one in the third, and the dotted line $y = x$ is a line of symmetry. (b) The graph of $y = \frac{1}{x^2}$. Both branches lie above the $x$-axis, and the graph is symmetric about the $y$-axis.
:::

## Moved hyperbolas

In Chapter 2 we wrote $\frac{x + 1}{x - 2} = 1 + \frac{3}{x - 2}$ (@ex:tr-fraction-moved). Its graph is the graph of $\frac1x$ stretched by 3, moved 2 to the right and 1 up. The same works for every quotient of two linear polynomials.

::: proposition prop:rfn-moebius (A quotient of linear polynomials)
Let $f(x) = \frac{ax + b}{cx + d}$ with $c \ne 0$, and let $D = ad - bc$. Then for every $x \ne -\frac{d}{c}$,
$$ f(x) = \frac{a}{c} - \frac{D}{c^2} \cdot \frac{1}{x + \frac{d}{c}}. $$
If $D \ne 0$, the graph of $f$ is the graph of $\frac1x$, stretched by the factor $\frac{|D|}{c^2}$, mirrored in the $x$-axis when $D > 0$, and moved so that its centre is the point $\left(-\frac dc, \frac ac\right)$. If $D = 0$, then $f$ has the constant value $\frac ac$ on its domain.
:::

::: proof
Divide $ax + b$ by $cx + d$. The quotient is the number $\frac ac$, and
$$ ax + b = \frac ac (cx + d) + b - \frac{ad}{c} = \frac ac (cx + d) - \frac{D}{c}. $$
Divide by $cx + d = c\left(x + \frac dc\right)$:
$$ f(x) = \frac ac - \frac{D}{c} \cdot \frac{1}{c\left(x + \frac dc\right)} = \frac ac - \frac{D}{c^2} \cdot \frac{1}{x + \frac dc}. $$
This is $A \cdot \frac{1}{x - h} + k$ with $A = -\frac{D}{c^2}$, $h = -\frac dc$ and $k = \frac ac$, and @thm:tr-combined gives the moves. If $D = 0$, the second term is 0.
:::

The centre $\left(-\frac dc, \frac ac\right)$ is the point where the two lines $x = -\frac dc$ and $y = \frac ac$ meet. By @thm:eo-centre the graph is symmetric about this point, since $\frac{A}{t}$ is odd in $t$. The graph comes close to both lines, as @fig:rfn-moved shows.

::: figure fig:rfn-moved {fig=s17-rfn-moved width=0.6}
The graph of $y = \frac{3x - 1}{x - 2} = 3 + \frac{5}{x - 2}$. It is the graph of $\frac1x$ stretched by 5 and moved so that its centre is $(2, 3)$. The dotted lines $x = 2$ and $y = 3$ cross at the centre.
:::

::: example ex:rfn-moebius (Three linear quotients)
(a) $\frac{3x - 1}{x - 2}$: here $3x - 1 = 3(x - 2) + 5$, so the value is $3 + \frac{5}{x - 2}$. The centre is $(2, 3)$, and the branches lie in the upper right and the lower left of the centre, as for $\frac1x$.

(b) $\frac{x}{1 - x}$: here $x = -(1 - x) + 1$, so the value is $-1 + \frac{1}{1 - x} = -1 - \frac{1}{x - 1}$. The centre is $(1, -1)$, and the minus sign mirrors the branches: they lie in the upper left and the lower right of the centre.

(c) $\frac{2x + 4}{x + 2}$: here $D = 2 \cdot 2 - 4 \cdot 1 = 0$, and indeed $2x + 4 = 2(x + 2)$. The function has the value 2 for every $x \ne -2$. Its graph is the line $y = 2$ without the point $(-2, 2)$.
:::

The proposition also gives the range. If $D \ne 0$, the term $\frac{1}{x + d/c}$ takes every value except 0 (@prop:rfn-reciprocal), so $f$ takes every value except $\frac ac$. This is the range that we found in @ex:dom-range-fraction for $\frac{x + 1}{x - 2}$.

::: pitfall pit:rfn-decreasing (Decreasing on each branch)
The function $\frac1x$ decreases on $(-\infty, 0)$ and on $(0, \infty)$. It is wrong to say "$\frac1x$ is decreasing", without the intervals, and then to conclude from $-1 < 2$ that $\frac{1}{-1} > \frac12$. To compare two values, first check that the two numbers lie on the same branch.
:::

::: check chk:rfn-reciprocal
1. Find the natural domain of $\frac{x + 3}{x^2 - 9}$, of $\frac{1}{x^2 + 2x + 2}$ and of $\frac{x^2}{x^3 - x}$.
2. Write $\frac{2x + 5}{x + 1}$ as $k + \frac{A}{x - h}$. Give the centre of its graph and its range.
3. For which $x$ is $\frac{1}{x^2} > 100$? For which $x$ is $\frac{1}{x^2} < 0.01$?
:::
