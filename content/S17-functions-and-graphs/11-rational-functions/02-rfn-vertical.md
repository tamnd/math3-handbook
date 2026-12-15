---
title: "Vertical asymptotes and holes"
---

A rational function has no value at a root of its denominator. Near such a number two things can happen. The values can grow beyond every bound, as for $\frac1x$ near 0. Or they can come close to one number, as for $\frac{x^2 - 1}{x - 1} = x + 1$ near 1. In this section we tell the two cases apart from the formula.

## Vertical asymptotes

::: definition def:rfn-vertical (Vertical asymptote)
Let $f$ be a function that is defined at every $x$ with $0 < |x - a| < r$, for some number $r > 0$. The line $x = a$ is a vertical asymptote of the graph of $f$ when for every number $M > 0$ there is a number $\delta > 0$ such that
$$ |f(x)| > M \quad \text{for every } x \text{ with } 0 < |x - a| < \delta. $$
:::

In words: we can make $|f(x)|$ as large as we like by taking $x$ close enough to $a$, but not equal to $a$. The graph then runs up or down along the line $x = a$. The line $x = a$ is a **vertical asymptote**. By @prop:rfn-reciprocal[part 4], the $y$-axis $x = 0$ is a vertical asymptote of $\frac1x$: for a given $M$ the number $\delta = \frac1M$ works.

::: lemma lem:rfn-near-value (A polynomial stays near its value)
Let $g$ be a polynomial with $g(a) \ne 0$. Then there is a number $\delta > 0$ such that
$$ \tfrac12 |g(a)| < |g(x)| < 2\,|g(a)| \quad \text{for every } x \text{ with } |x - a| < \delta. $$
:::

::: proof
Let $g(a) > 0$. The polynomial $g(x) - \frac12 g(a)$ has the value $\frac12 g(a) > 0$ at $a$. By @lem:pgr-near it stays positive for $|x - a| < \delta_1$, for some $\delta_1 > 0$. So $g(x) > \frac12 g(a) > 0$ there. In the same way the polynomial $2g(a) - g(x)$ has the value $g(a) > 0$ at $a$, so it is positive for $|x - a| < \delta_2$. Let $\delta$ be the smaller of $\delta_1$ and $\delta_2$. For $|x - a| < \delta$ we get $\frac12 g(a) < g(x) < 2g(a)$, and these numbers are all positive. If $g(a) < 0$, apply this to $-g$.
:::

::: theorem thm:rfn-vertical (Roots of the denominator)
Let $f(x) = \frac{p(x)}{q(x)}$, where $p$ and $q$ are polynomials, and let $a$ be a root of $q$ of multiplicity $k$, so that $q(x) = (x - a)^k s(x)$ with $s(a) \ne 0$. Suppose that $p(a) \ne 0$. Then:

1. the line $x = a$ is a vertical asymptote of the graph of $f$;
2. near $a$, the sign of $f(x)$ is the sign of $\frac{p(a)}{s(a)}$ times the sign of $(x - a)^k$. So if $k$ is odd, $f$ has opposite signs on the two sides of $a$, and if $k$ is even, $f$ has the same sign on both sides.
:::

::: proof
The polynomial $q$ has finitely many roots, so there is an $r > 0$ such that $q(x) \ne 0$ for $0 < |x - a| < r$. So $f$ is defined there, as the definition requires.

Apply @lem:rfn-near-value to $p$ and to $s$, and let $\delta_0$ be the smaller of the two numbers $\delta$ that it gives. For $|x - a| < \delta_0$ we have $|p(x)| > \frac12 |p(a)|$ and $|s(x)| < 2|s(a)|$, and $p(x)$ and $s(x)$ have the signs of $p(a)$ and $s(a)$. Put $K = \frac{|p(a)|}{4|s(a)|}$. For $0 < |x - a| < \delta_0$,
$$ |f(x)| = \frac{|p(x)|}{|x - a|^k \, |s(x)|} > \frac{\frac12 |p(a)|}{|x - a|^k \cdot 2|s(a)|} = \frac{K}{|x - a|^k}. $$

1. Let $M > 0$, and let $\delta$ be the smallest of the numbers $\delta_0$, 1 and $\frac{K}{M}$. If $0 < |x - a| < \delta$, then $|x - a| < 1$, so $|x - a|^k \le |x - a|$, and
$$ |f(x)| > \frac{K}{|x - a|^k} \ge \frac{K}{|x - a|} > \frac{K}{K/M} = M. $$

2. For $0 < |x - a| < \delta_0$, $f(x) = \frac{p(x)}{s(x)} \cdot \frac{1}{(x - a)^k}$. The first factor has the sign of $\frac{p(a)}{s(a)}$, and the second has the sign of $(x - a)^k$. This power is positive for $x > a$. For $x < a$ it is negative when $k$ is odd and positive when $k$ is even.
:::

The second part tells us the direction on each side. On a side where $f$ is positive, the graph goes up along the asymptote; on a side where $f$ is negative, it goes down. @fig:rfn-vertical shows the three cases.

::: figure fig:rfn-vertical {fig=s17-rfn-vertical width=1}
Vertical asymptotes at $x = 1$, dotted. (a) $y = \frac{x + 1}{x - 1}$: a simple root of the denominator, so the graph goes down on the left and up on the right. (b) $y = \frac{x + 1}{(x - 1)^2}$: a double root, and the graph goes up on both sides. (c) $y = -\frac{x + 1}{(x - 1)^2}$: a double root, and the graph goes down on both sides.
:::

::: example ex:rfn-vertical-find (Two asymptotes and their sides)
Let $f(x) = \frac{x + 1}{x^2 - 4} = \frac{x + 1}{(x - 2)(x + 2)}$. The numerator is not 0 at 2 or at $-2$, so the lines $x = 2$ and $x = -2$ are vertical asymptotes.

At $a = 2$: $k = 1$, $s(x) = x + 2$ and $\frac{p(2)}{s(2)} = \frac34 > 0$. So $f(x) > 0$ close to 2 on the right and $f(x) < 0$ close to 2 on the left. The graph goes up on the right of the line $x = 2$ and down on the left.

At $a = -2$: $k = 1$, $s(x) = x - 2$ and $\frac{p(-2)}{s(-2)} = \frac{-1}{-4} = \frac14 > 0$. Again the graph goes up on the right of $x = -2$ and down on the left. A check: $f(-1.9) = \frac{-0.9}{(-3.9)(0.1)} \approx 2.3 > 0$.
:::

## Holes

When $p(a) = 0$ and $q(a) = 0$, the theorem says nothing. Then $x - a$ is a common factor of $p$ and $q$ (@thm:rft-factor), and we can cancel it. We cancel until no common root is left.

::: theorem thm:rfn-lowest (Lowest terms)
Let $f(x) = \frac{p(x)}{q(x)}$, where $p$ and $q$ are polynomials and neither of them is the zero polynomial. Then there are polynomials $p_1$ and $q_1$ without a common root such that:

1. $f(x) = \frac{p_1(x)}{q_1(x)}$ for every $x$ in the domain of $f$;
2. every root of $q_1$ is a root of $q$.
:::

::: proof
If $p$ and $q$ have no common root, take $p_1 = p$ and $q_1 = q$. Otherwise let $a$ be a common root. By the factor theorem $p(x) = (x - a)u(x)$ and $q(x) = (x - a)v(x)$. For $x$ in the domain, $q(x) \ne 0$, so $x \ne a$ and $v(x) \ne 0$, and
$$ \frac{p(x)}{q(x)} = \frac{(x - a)u(x)}{(x - a)v(x)} = \frac{u(x)}{v(x)}. $$
Every root of $v$ is a root of $q$. The degree of $v$ is one less than the degree of $q$. Repeat the step with $u$ and $v$. Each step lowers the degree of the denominator, so after finitely many steps no common root is left.
:::

We say that $\frac{p_1}{q_1}$ is in lowest terms. The domain of $f$ can be smaller than the domain of $\frac{p_1}{q_1}$: a root $a$ of $q$ may have disappeared from the denominator. Then $\frac{p_1}{q_1}$ has a value at $a$, but $f$ has none.

::: definition def:rfn-hole (Hole)
Let $f$ be a rational function, and let $\frac{p_1}{q_1}$ be in lowest terms with $f(x) = \frac{p_1(x)}{q_1(x)}$ for every $x$ in the domain of $f$. Let $a$ be a number that is not in the domain of $f$, with $q_1(a) \ne 0$. Then the graph of $f$ has a hole at the point $\left(a, \frac{p_1(a)}{q_1(a)}\right)$.
:::

A **hole** is a single point that is missing from a curve. Near $a$ the graph of $f$ is the graph of $\frac{p_1}{q_1}$, a curve without a break, from which the one point above $a$ is removed. The point of the hole does not depend on the choice of $\frac{p_1}{q_1}$. If $\frac{p_2}{q_2}$ is another such fraction, then $p_1 q_2 - p_2 q_1$ has infinitely many roots, all the numbers of the domain, so it is the zero polynomial (@cor:rft-zero), and $\frac{p_1(a)}{q_1(a)} = \frac{p_2(a)}{q_2(a)}$.

::: theorem thm:rfn-hole-or-asymptote (Hole or asymptote)
Let $f$ be a rational function with $f = \frac{p_1}{q_1}$ in lowest terms on its domain, as in @thm:rfn-lowest, and let $a$ be a number that is not in the domain of $f$. If $q_1(a) \ne 0$, the graph of $f$ has a hole at $a$. If $q_1(a) = 0$, the line $x = a$ is a vertical asymptote of the graph of $f$.
:::

::: proof
The first case is @def:rfn-hole. In the second case $p_1(a) \ne 0$, since $p_1$ and $q_1$ have no common root. By @thm:rfn-vertical, $x = a$ is a vertical asymptote of $\frac{p_1}{q_1}$. The domain of $f$ misses only finitely many numbers, so for $x$ close enough to $a$, $x \ne a$, $f(x) = \frac{p_1(x)}{q_1(x)}$. So $x = a$ is a vertical asymptote of $f$ as well.
:::

::: example ex:rfn-hole (A hole and an asymptote)
Let $f(x) = \frac{x^2 - 1}{x^2 - x - 2}$. Factor: $f(x) = \frac{(x - 1)(x + 1)}{(x - 2)(x + 1)}$. The domain is all $x$ except 2 and $-1$. The common factor $x + 1$ cancels, and $f(x) = \frac{x - 1}{x - 2}$ on the domain, in lowest terms.

At $-1$ the new denominator is $-3 \ne 0$, so the graph has a hole at $\left(-1, \frac{-2}{-3}\right) = \left(-1, \frac23\right)$. At 2 the new denominator is 0, so $x = 2$ is a vertical asymptote. Since $\frac{x - 1}{x - 2} = 1 + \frac{1}{x - 2}$, the graph is a moved hyperbola with centre $(2, 1)$ and one missing point (@fig:rfn-hole).
:::

::: figure fig:rfn-hole {fig=s17-rfn-hole width=0.6}
The graph of $y = \frac{x^2 - 1}{x^2 - x - 2}$. It is the hyperbola $y = 1 + \frac{1}{x - 2}$ with the vertical asymptote $x = 2$ (dotted), and with a hole at $\left(-1, \frac23\right)$, drawn as an open circle.
:::

::: pitfall pit:rfn-every-root (Not every root gives an asymptote)
"The vertical asymptotes are at the roots of the denominator" is true only for a fraction in lowest terms. For $\frac{x^2 - 4}{x - 2}$ the denominator is 0 at 2, but the graph is the line $y = x + 2$ with a hole at $(2, 4)$. A common root does not always give a hole either: $\frac{x - 1}{(x - 1)^2} = \frac{1}{x - 1}$ keeps the asymptote $x = 1$. Always cancel common factors first, and keep a list of the numbers that you removed from the domain.
:::

::: check chk:rfn-vertical
1. Find the vertical asymptotes and the holes of $\frac{x - 3}{x^2 - 9}$, of $\frac{x^2 + 1}{x^2 - 1}$ and of $\frac{x}{x^3 - x}$.
2. For $f(x) = \frac{2 - x}{(x + 1)^2}$, does the graph go up or down on each side of $x = -1$?
3. Find a rational function whose graph has the vertical asymptote $x = 3$ and a hole at $(1, 2)$, and no other vertical asymptote or hole.
:::
