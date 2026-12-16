---
title: "Slopes of powers and roots"
---

How steep is the graph of $y = x^3$ at the point $(2, 8)$? The secant slope for the step $h \ne 0$ is
$$ \frac{(2 + h)^3 - 8}{h} = \frac{12h + 6h^2 + h^3}{h} = 12 + 6h + h^2. $$
For $h = 0.1$ it is $12.61$, for $h = -0.1$ it is $11.41$, and for $h = \pm 0.01$ it is $12.0601$ and $11.9401$. If $h_n \to 0$, then $6h_n \to 0$ and $h_n^2 \to 0$ by @thm:sql-rules, so the slopes tend to 12. The slope is 12. The same steps work for every power, with the binomial theorem of S21 in place of the expansion of $(2 + h)^3$.

## Whole powers

::: theorem thm:sec-power (The slope of a power)
Let $n \ge 1$ be a whole number. The graph of $y = x^n$ has the slope $n a^{n-1}$ at the point $(a, a^n)$.
:::

::: proof
For $n = 1$ every secant of $y = x$ is the line itself, with the slope $1 = 1 \cdot a^0$. Let $n \ge 2$. By the [[binomial-theorem-school|binomial theorem]],
$$ (a + h)^n = a^n + n a^{n-1} h + \binom{n}{2} a^{n-2} h^2 + \dots + h^n. $$
Subtract $a^n$ and divide by $h \ne 0$:
$$ \frac{(a + h)^n - a^n}{h} = n a^{n-1} + h \left( \binom{n}{2} a^{n-2} + \binom{n}{3} a^{n-3} h + \dots + h^{n-2} \right). $$
Let $h_k \ne 0$ and $h_k \to 0$ as $k \to \infty$. Each power $h_k^j$ with $j \ge 1$ tends to 0 by the product rule, so the bracket tends to $\binom{n}{2} a^{n-2}$ by the rules for sums. Then $h_k$ times the bracket tends to $0 \cdot \binom{n}{2} a^{n-2} = 0$, and the secant slopes tend to $n a^{n-1}$.
:::

The proof shows more than the limit. The secant slope is the number $n a^{n-1}$ plus a term with a factor $h$, and this term is what the shrinking step removes. @fig:sec-powers shows the tangents at $(1, 1)$, where the slope of $x^n$ is $n$.

::: figure fig:sec-powers {fig=s24-sec-powers width=0.95}
(a) The graphs of $y = x^2$, $y = x^3$ and $y = x^4$ all pass through $(1, 1)$. Their tangents there, dashed, have the slopes 2, 3 and 4. (b) The graphs of $y = \sqrt x$ and $y = \frac1x$ also pass through $(1, 1)$, with tangents of slopes $\frac12$ and $-1$.
:::

::: pitfall pit:sec-binomial (The power of a sum)
$(a + h)^n$ is not $a^n + h^n$. With this mistake the secant slope of $x^n$ would be $\frac{h^n}{h} = h^{n-1}$, which tends to 0 for $n \ge 2$, and every power would be flat everywhere. The middle terms of the binomial theorem carry the slope.
:::

## Sums and multiples

A polynomial is a sum of multiples of powers, so we need one more rule.

::: proposition prop:sec-sum-rule (Slopes of sums and multiples)
Suppose that the graphs of $f$ and $g$ have the slopes $p$ and $q$ at $x = a$, and let $c$ be a number. Then the graph of $f + g$ has the slope $p + q$ at $a$, and the graph of $cf$ has the slope $cp$. A constant function has the slope 0 everywhere.
:::

::: proof
For $h \ne 0$, the secant slope of $f + g$ is
$$ \frac{f(a + h) + g(a + h) - f(a) - g(a)}{h} = \frac{f(a + h) - f(a)}{h} + \frac{g(a + h) - g(a)}{h}, $$
the sum of the secant slopes of $f$ and $g$. For a sequence $h_n \to 0$ of nonzero steps, the two parts tend to $p$ and $q$, and the sum rule of @thm:sql-rules gives $p + q$. For $cf$ the secant slope is $c$ times the secant slope of $f$, and the rule for multiples gives $cp$. For a constant function every secant is level, with the slope 0.
:::

::: example ex:sec-cubic (A tangent of a cubic)
Let $f(x) = x^3 - 3x$. By @thm:sec-power and @prop:sec-sum-rule its graph has the slope $3a^2 - 3$ at $x = a$. At the point $(2, 2)$ the slope is $3 \cdot 4 - 3 = 9$, and the tangent is $y = 2 + 9(x - 2)$, that is, $y = 9x - 16$. At $x = 1$ and $x = -1$ the slope is 0, and the tangents there are level.
:::

## The reciprocal and the square root

For $\frac1x$ and $\sqrt x$ there is no binomial theorem in S21, but the secant slope simplifies in another way.

::: proposition prop:sec-reciprocal (The slope of 1 over x)
Let $a \ne 0$. The graph of $y = \frac1x$ has the slope $-\frac{1}{a^2}$ at the point $\left(a, \frac1a\right)$.
:::

::: proof
Take an open interval around $a$ that does not contain 0. For a step $h \ne 0$ with $a + h$ in this interval, bring the fractions to a common denominator:
$$ \frac{1}{h}\left(\frac{1}{a + h} - \frac{1}{a}\right) = \frac{1}{h} \cdot \frac{a - (a + h)}{a(a + h)} = -\frac{1}{a(a + h)}. $$
If $h_n \to 0$, then $a(a + h_n) \to a^2 \ne 0$, and the quotient rule of @thm:sql-rules gives $-\frac{1}{a(a + h_n)} \to -\frac{1}{a^2}$.
:::

::: proposition prop:sec-root (The slope of the square root)
Let $a > 0$. The graph of $y = \sqrt x$ has the slope $\frac{1}{2\sqrt a}$ at the point $(a, \sqrt a)$.
:::

::: proof
For a step $h \ne 0$ with $a + h > 0$, multiply the top and the bottom of the secant slope by the conjugate $\sqrt{a + h} + \sqrt a$. The [[difference-of-squares|difference of two squares]] gives
$$ \frac{\sqrt{a + h} - \sqrt a}{h} = \frac{(a + h) - a}{h\left(\sqrt{a + h} + \sqrt a\right)} = \frac{1}{\sqrt{a + h} + \sqrt a}. $$
If $h_n \to 0$, then $a + h_n \to a$, and $\sqrt{a + h_n} \to \sqrt a$ by @prop:sql-inside. The denominator tends to $2\sqrt a > 0$, and the quotient rule gives the slope $\frac{1}{2\sqrt a}$.
:::

The two results fit the rule of @thm:sec-power. With $n = -1$ the rule $n a^{n-1}$ gives $-a^{-2} = -\frac{1}{a^2}$, and with $n = \frac12$ it gives $\frac12 a^{-1/2} = \frac{1}{2\sqrt a}$. N1 proves the rule for every real exponent.

At $a = 0$ the square root has no slope. Its secant slopes are $\frac{\sqrt h}{h} = \frac{1}{\sqrt h}$ for $h > 0$, and they grow without bound as $h$ shrinks: the graph leaves the origin straight up, along the $y$-axis. The tangent there is upright, and an upright line has no slope.

::: check chk:sec-powers
1. Find the slope of $y = x^5$ at $(-1, -1)$ and at $(2, 32)$.
2. Find the tangent line of $y = x^3 - 2x^2 + 4$ at the point with $x = 2$.
3. Find the slope of $y = \frac1x$ at $\left(2, \frac12\right)$ and of $y = \sqrt x$ at $(9, 3)$.
4. Where does the graph of $y = x^3 - 12x$ have a level tangent?
:::
