---
title: "Intervals and natural domains"
---

The formula $\frac{1}{x - 2}$ gives a number for $x = 5$, but not for $x = 2$, because we cannot divide by 0. The formula $\sqrt{3 - x}$ gives a number for $x = -1$, but not for $x = 7$, because a negative number has no square root among the real numbers. So a formula decides which inputs it accepts. In this section we name such sets of inputs and find them.

## Intervals

The domains in this book are usually pieces of the number line without gaps. Such a piece has a short name.

::: definition def:dom-interval (Interval)
Let $a < b$ be real numbers. An **interval** is one of the following sets of real numbers $x$.

| Name | Condition | Ends included |
|---|---|---|
| $[a, b]$ | $a \le x \le b$ | both |
| $(a, b)$ | $a < x < b$ | none |
| $[a, b)$ | $a \le x < b$ | only $a$ |
| $(a, b]$ | $a < x \le b$ | only $b$ |
| $[a, \infty)$ | $x \ge a$ | $a$ |
| $(a, \infty)$ | $x > a$ | none |
| $(-\infty, b]$ | $x \le b$ | $b$ |
| $(-\infty, b)$ | $x < b$ | none |
| $(-\infty, \infty)$ | every real $x$ | none |

A square bracket includes the end, and a round bracket leaves it out.
:::

The interval $[a, b]$ is closed, and $(a, b)$ is open. The sign $\infty$ is read "infinity". It is not a number. The interval $[a, \infty)$ has no right end: it goes on to the right without a limit. So a bracket next to $\infty$ is always round. The interval $(-\infty, \infty)$ is the whole number line $\mathbb{R}$.

On a number line we draw an interval as a thick segment or a thick ray. An included end gets a filled dot, and an end that is left out gets a hollow dot (@fig:dom-intervals).

::: figure fig:dom-intervals {fig=s17-dom-intervals width=0.8}
Four intervals on the number line, from the top: $[-1, 3]$, $(-1, 3)$, $[2, \infty)$ and $(-\infty, 1)$. A filled dot is an end in the interval; a hollow dot is an end outside it.
:::

Some domains have a gap. The set of all real numbers except 2 consists of two intervals, $(-\infty, 2)$ and $(2, \infty)$. We write it $(-\infty, 2) \cup (2, \infty)$. The sign $\cup$ joins two sets: a number is in $P \cup Q$ when it is in $P$, or in $Q$, or in both.

::: pitfall pit:dom-interval-order (Brackets and order)
The smaller number comes first: write $(-1, 3)$, not $(3, -1)$. Do not confuse the interval $(-1, 3)$ with the point $(-1, 3)$ of the plane. The context tells which one is meant. If the context does not, write "the interval $(-1, 3)$".
:::

## The natural domain

A function needs a domain. When a problem gives only a formula, we use a standard agreement.

::: definition def:dom-natural (Natural domain)
Let a function be given by a formula in $x$. Its **natural domain** is the set of all real numbers $x$ for which the formula gives a real number.
:::

At this level, two things can go wrong in a formula. A denominator can be 0, and the number under a square root can be negative. So we find the natural domain in two steps. First write a condition for each denominator ($\ne 0$) and for each square root ($\ge 0$). Then solve all the conditions together.

::: example ex:dom-natural
(a) $f(x) = \frac{1}{x - 2}$. The condition is $x - 2 \ne 0$, so the natural domain is $(-\infty, 2) \cup (2, \infty)$.

(b) $g(x) = \sqrt{3 - x}$. The condition is $3 - x \ge 0$, that is, $x \le 3$. The natural domain is $(-\infty, 3]$. @fig:dom-natural shows both graphs.

(c) $h(x) = \frac{\sqrt{x}}{x - 4}$. The conditions are $x \ge 0$ and $x \ne 4$. The natural domain is $[0, 4) \cup (4, \infty)$.

(d) $k(x) = \sqrt{x - 1} + \sqrt{5 - x}$. The conditions are $x \ge 1$ and $x \le 5$. The natural domain is $[1, 5]$.

(e) $m(x) = \frac{1}{x^2 + 1}$. The denominator is at least 1 for every $x$, because $x^2 \ge 0$. There is no condition, and the natural domain is $\mathbb{R}$.
:::

::: figure fig:dom-natural {fig=s17-dom-natural width=1}
(a) The graph of $y = \sqrt{3 - x}$ ends at the point $(3, 0)$. Its shadow on the $x$-axis, the natural domain $(-\infty, 3]$, is marked. (b) The graph of $y = \frac{1}{x - 2}$ has two pieces. The vertical line $x = 2$ does not meet it, and the natural domain has a gap at 2.
:::

## Products of two factors

Many conditions lead to a quadratic inequality. One fact about products solves the simple ones.

::: proposition prop:dom-two-factors (The sign of $(x - a)(x - b)$)
Let $a < b$. Then $(x - a)(x - b) > 0$ for $x < a$ and for $x > b$, and $(x - a)(x - b) < 0$ for $a < x < b$.
:::

::: proof
A product of two nonzero numbers is positive when they have the same sign, and negative when they have opposite signs. If $x < a$, then also $x < b$, so both factors are negative and the product is positive. If $x > b$, then also $x > a$, so both factors are positive and the product is positive. If $a < x < b$, then $x - a > 0$ and $x - b < 0$, so the product is negative.
:::

The product is 0 at $x = a$ and at $x = b$. Chapter 12 extends this proposition to products of many factors.

::: example ex:dom-quadratic-condition
Find the natural domain of $f(x) = \frac{1}{\sqrt{x^2 - 4}}$.

The root needs $x^2 - 4 \ge 0$, and the denominator needs $\sqrt{x^2 - 4} \ne 0$. Together, $x^2 - 4 > 0$. Now $x^2 - 4 = (x + 2)(x - 2)$, and @prop:dom-two-factors with $a = -2$ and $b = 2$ gives $x < -2$ or $x > 2$. The natural domain is $(-\infty, -2) \cup (2, \infty)$.
:::

::: example ex:dom-quadratic-root
Find the natural domain of $g(x) = \sqrt{6 + x - x^2}$.

We need $6 + x - x^2 \ge 0$, that is, $x^2 - x - 6 \le 0$, or $(x + 2)(x - 3) \le 0$. By @prop:dom-two-factors the product is negative for $-2 < x < 3$, and it is 0 at the ends. So the natural domain is $[-2, 3]$.
:::

## Domains from a situation

A formula that describes a real situation often has a smaller domain than its natural domain. The situation decides.

::: example ex:dom-situation
(a) A square with the side $s$ cm has the area $A(s) = s^2$ cm$^2$. The formula accepts every real $s$. A side must be positive, so the domain is $(0, \infty)$.

(b) A ball is thrown up. After $t$ seconds its height is $h(t) = 20t - 5t^2$ metres, until it lands. It lands when $20t - 5t^2 = 5t(4 - t) = 0$, at $t = 4$. So the domain is $[0, 4]$. For $t = 5$ the formula gives $-25$, but the ball is not 25 m under the ground.

(c) A box without a lid is made from a square sheet 20 cm by 20 cm. A square of side $x$ cm is cut from each corner, and the sides are folded up. The volume is $V(x) = x(20 - 2x)^2$ cm$^3$. A box needs $x > 0$ and $20 - 2x > 0$, so the domain is $(0, 10)$.
:::

::: pitfall pit:dom-simplify-first (Simplify after the domain)
The formulas $\frac{x^2 - 4}{x - 2}$ and $x + 2$ are not the same function. The first one is not defined at $x = 2$, and the second one is. They agree at every other $x$, because $x^2 - 4 = (x - 2)(x + 2)$. So find the domain before you cancel a factor. Chapter 11 shows that the graph of the first formula is a line with one point missing.
:::

::: check chk:dom-domain
1. Write as intervals: (a) $-2 < x \le 5$ (b) $x \ge 0$ (c) $x < -1$.
2. Find the natural domain: (a) $\frac{3}{2x + 1}$ (b) $\sqrt{2x - 6}$ (c) $\frac{x}{\sqrt{4 - x}}$.
3. Find the natural domain of $\sqrt{x^2 - 9}$.
4. A rectangle has the perimeter 24 cm and the width $w$ cm. Write its area as a function of $w$, and give the domain from the situation.
:::
