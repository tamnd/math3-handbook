---
title: "Slope and area, side by side"
---

Calculus begins with two questions about a curve. How steep is it at a point? How much area lies under it? For a curve both answers need a limit. In this section we answer both for $y = 2^x$, and we see that each answer undoes the other.

## The slope of 2 to the x at 0

The graph of $y = 2^x$ passes through $(0, 1)$. A line through $(0, 1)$ and a second point $(h, 2^h)$ of the graph is a *secant*, and its slope is
$$ s(h) = \frac{2^h - 1}{h}, \qquad h \ne 0. $$
As $h$ shrinks, the secant turns towards the line that touches the curve at $(0, 1)$. @fig:rfc-secants shows three secants and the values of $s(h)$.

| $h$ | 1 | 0.5 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|---|
| $s(h)$ | 1 | 0.8284 | 0.7177 | 0.69556 | 0.69339 |
| $s(-h)$ | 0.5 | 0.5858 | 0.6697 | 0.69075 | 0.69291 |

The two rows close in on one number from both sides. It is $0.693\,1\ldots$, and S18 met it as $\ln 2 = 0.693\,147\ldots$

::: figure fig:rfc-secants {fig=s24-rfc-secants width=1}
(a) The curve $y = 2^x$ with secants from $(0, 1)$ for $h = 1$, $h = \frac12$ and $h = -1$. The dashed line through $(0, 1)$ has slope $\ln 2$. (b) The secant slope $s(h)$ for $-1 \le h \le 1$. It is not defined at $h = 0$, where the hollow point at height $\ln 2$ sits.
:::

::: proposition prop:rfc-secant (The secant slopes of 2 to the x)
For $0 < h \le 1$,
$$ s(-h) < \ln 2 < s(h) \qquad\text{and}\qquad s(h) - s(-h) < h. $$
So both $s(h)$ and $s(-h)$ are within $h$ of $\ln 2$, and $s(h)$ tends to $\ln 2$ as $h$ tends to 0 from either side.
:::

::: proof
Write $2^h = e^{h \ln 2}$ and put $y = h \ln 2 > 0$. By @lem:rfc-exp-line, $e^y > 1 + y$, so $2^h - 1 > h \ln 2$ and $s(h) > \ln 2$. With $-y$ in place of $y$, $e^{-y} > 1 - y$, so $1 - 2^{-h} < h \ln 2$ and $s(-h) = \frac{1 - 2^{-h}}{h} < \ln 2$.

Next, $1 - 2^{-h} = 2^{-h}(2^h - 1)$, so $s(-h) = 2^{-h} s(h)$, and
$$ s(h) - s(-h) = s(h)\left(1 - 2^{-h}\right) = h \, s(h) \, s(-h) = h \cdot 2^h s(-h)^2. $$
Since $2^h \le 2$ and $s(-h) < \ln 2$, the last factor is less than $2(\ln 2)^2 = 0.96 < 1$. So $s(h) - s(-h) < h$. The number $\ln 2$ lies between $s(-h)$ and $s(h)$, so both are within $h$ of it.
:::

The number $\ln 2$ is the *slope of the curve* $y = 2^x$ at $(0, 1)$. @sec:sec-shrinking makes this name precise for any curve: the [[slope-of-curve|slope of a curve]] at a point is the number that the secant slopes tend to. The line $y = 1 + x \ln 2$ through $(0, 1)$ with this slope is the tangent, the dashed line of @fig:rfc-secants.

For $y = b^x$ the same proof gives the slope $\ln b$ at $(0, 1)$. So $y = e^x$ is the one curve $y = b^x$ that crosses the $y$-axis with slope exactly 1.

::: pitfall pit:rfc-tiny-h (Do not put h equal to 0, and do not make h too small)
At $h = 0$ the secant slope is $\frac{0}{0}$, which has no value. The slope of the curve is what the secant slopes approach. A calculator brings a second trap: it keeps about 16 digits, and $2^h - 1$ for tiny $h$ loses most of them. In double precision, $h = 10^{-12}$ gives $0.69322$, $h = 10^{-15}$ gives $0.66613$, and $h = 10^{-16}$ gives $0$.
:::

## The area under 2 to the x

Now the second question: what is the area under $y = 2^x$ above $[0, 1]$? Cut $[0, 1]$ into $n$ strips of width $\frac1n$. Since the curve rises, the rectangle with the height at the left end of a strip lies under the curve, and the one with the height at the right end covers it. Adding up gives the *left sum* $L_n$ and the *right sum* $R_n$:
$$ L_n = \frac1n \sum_{k=0}^{n-1} 2^{k/n}, \qquad R_n = \frac1n \sum_{k=1}^{n} 2^{k/n}. $$
The area $A$ lies between them. @fig:rfc-rectangles shows the case $n = 4$.

::: figure fig:rfc-rectangles {fig=s24-rfc-rectangles width=1}
Four strips under $y = 2^x$ on $[0, 1]$. (a) Rectangles with the left heights lie under the curve, with total area $L_4 = 1.321$. (b) Rectangles with the right heights cover the region, with total area $R_4 = 1.571$.
:::

| $n$ | 4 | 10 | 100 | 1000 |
|---|---|---|---|---|
| $L_n$ | 1.3213 | 1.3933 | 1.4377 | 1.44220 |
| $R_n$ | 1.5713 | 1.4933 | 1.4477 | 1.44320 |

The gap $R_n - L_n$ is $\frac{2 - 1}{n} = \frac1n$, since the sums share all terms but the first and the last. The terms form a [[geometric-sequence|geometric sequence]], and its sum names the limit.

::: proposition prop:rfc-area (The area under 2 to the x)
The left and right sums satisfy $L_n = \frac{1}{s(1/n)}$ and $R_n = \frac{1}{s(-1/n)}$, and both tend to $\frac{1}{\ln 2} = 1.4427\ldots$ So the area under $y = 2^x$ above $[0, 1]$ is $\frac{1}{\ln 2}$.
:::

::: proof
The terms of $L_n$ form a geometric sequence with first term 1 and ratio $q = 2^{1/n}$, and $q^n = 2$. Its sum is $\frac{q^n - 1}{q - 1} = \frac{1}{2^{1/n} - 1}$, so
$$ L_n = \frac{1}{n\left(2^{1/n} - 1\right)} = \frac{1}{s(1/n)}. $$
Each term of $R_n$ is $q$ times a term of $L_n$, so $R_n = 2^{1/n} L_n$. In the proof of @prop:rfc-secant we saw that $s(-h) = 2^{-h} s(h)$, so $R_n = \frac{1}{s(-1/n)}$. By @prop:rfc-secant, both $s(1/n)$ and $s(-1/n)$ tend to $\ln 2$, so by the rules for limits @thm:sql-rules, both sums tend to $\frac{1}{\ln 2}$. The area lies between $L_n$ and $R_n$ for every $n$, so it equals this limit.
:::

So the area is the reciprocal of the slope at 0. That comes from $2 - 1 = 1$: for $3^x$ the area is $\frac{2}{\ln 3}$. The link that holds for every curve comes next.

## How the two questions undo each other

The proof of @prop:rfc-area works on $[0, x]$ for every $x > 0$. With $n$ strips of width $\frac{x}{n}$, the left sum is $\frac{x}{n} \cdot \frac{2^x - 1}{2^{x/n} - 1} = \frac{2^x - 1}{s(x/n)}$, which tends to $\frac{2^x - 1}{\ln 2}$. So the area under $y = 2^t$ from $t = 0$ to $t = x$ is
$$ A(x) = \frac{2^x - 1}{\ln 2}. $$
This is a new function of $x$, the *area function*. What is its slope? The secant slope of $A$ at $x$ is
$$ \frac{A(x + h) - A(x)}{h} = \frac{2^x \left(2^h - 1\right)}{h \ln 2} = 2^x \cdot \frac{s(h)}{\ln 2}, $$
which tends to $2^x$ as $h$ tends to 0. The slope of the area function at $x$ is the height of the curve at $x$. @fig:rfc-strip shows why this holds for every rising curve, not only for $2^x$.

::: figure fig:rfc-strip {fig=s24-rfc-strip width=0.65}
The area $A(x)$ under a rising curve up to $x$, and the thin strip $A(x + h) - A(x)$ from $x$ to $x + h$. The strip lies between a rectangle of height $f(x)$ and one of height $f(x + h)$, marked by the dashed lines.
:::

::: proposition prop:rfc-strip (The slope of the area is the height)
Let $f$ be continuous and increasing, and let $A(x)$ be the area under $y = f(t)$ from a fixed point to $x$. For $h > 0$,
$$ f(x) \le \frac{A(x + h) - A(x)}{h} \le f(x + h). $$
So the secant slopes of $A$ at $x$ tend to $f(x)$ as $h$ tends to 0.
:::

::: proof
The difference $A(x + h) - A(x)$ is the area of the strip under the curve from $x$ to $x + h$. Since $f$ increases, the strip contains the rectangle of width $h$ and height $f(x)$ and lies inside the rectangle of width $h$ and height $f(x + h)$. Divide the three areas by $h$. As $h$ tends to 0, $x + h$ tends to $x$ and $f(x + h)$ tends to $f(x)$ by continuity, so the squeeze @thm:sql-squeeze gives the limit. For $h < 0$ the same argument works with the roles of $x$ and $x + h$ swapped.
:::

Chapter 10 tells the same story for other curves in @thm:are-slope-height: taking the area and then the slope gives back the curve. N1 calls the slope the *derivative* and the area the *integral*, and proves this link, the fundamental theorem of calculus, for every continuous function. With it, an area comes from a function whose slope is the curve, as in @exr:rfc-area-x2.

::: check chk:rfc-slope-area
1. Compute the secant slope $\frac{3^h - 1}{h}$ for $h = 0.01$ and compare it with $\ln 3$.
2. Compute $L_2$ and $R_2$ for the area under $2^x$ on $[0, 1]$.
3. Why does a calculator give a worse slope at $h = 10^{-15}$ than at $h = 10^{-3}$?
4. The area under $y = 2x$ from 0 to $x$ is $A(x) = x^2$. What is the slope of $A$ at $x = 3$, and how does it compare with the height of $y = 2x$ there?
:::
