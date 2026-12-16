---
title: "Quotients"
---

Dividing one function by another gives new behaviour: the graph can break apart where the bottom is 0. This section asks what happens there.

## Where the bottom is zero

::: definition def:nfo-quotient (Quotient)
The **quotient of two functions** $\frac{f}{g}$ is the function with
$$ \left(\frac{f}{g}\right)(x) = \frac{f(x)}{g(x)}. $$
It is defined at the numbers $x$ that are in the domains of $f$ and of $g$ and have $g(x) \neq 0$.
:::

Let $a$ be a zero of $g$. Near $a$ the bottom $g(x)$ is small. What the quotient does there depends on the top.

1. If $f(a) \neq 0$, the top stays near $f(a)$ while the bottom shrinks. The quotient grows in size without bound, and the graph has a [[vertical-asymptote|vertical asymptote]] $x = a$.
2. If $f(a) = 0$ too, the top and the bottom shrink together, and the quotient can come close to a number. Then the graph has a [[hole-of-graph|hole]] at $x = a$.

For polynomials the second case can be settled with the factor theorem of S17.

::: proposition prop:nfo-hole (Cancelling a common factor)
Let $p$ and $q$ be polynomials with $p(a) = q(a) = 0$. Then $p(x) = (x - a) p_1(x)$ and $q(x) = (x - a) q_1(x)$ for polynomials $p_1$ and $q_1$, and
$$ \frac{p(x)}{q(x)} = \frac{p_1(x)}{q_1(x)} \quad \text{for every } x \neq a \text{ with } q_1(x) \neq 0. $$
If $q_1(a) \neq 0$, the graph of $\frac{p}{q}$ is the graph of $\frac{p_1}{q_1}$ with the single point at $x = a$ removed.
:::

::: proof
By the [[factor-theorem|factor theorem]], $x - a$ divides $p(x)$ and $q(x)$, which gives $p_1$ and $q_1$. For $x \neq a$ the factor $x - a$ is not 0, and we cancel it. The two functions agree at every $x \neq a$, and only $\frac{p_1}{q_1}$ is defined at $a$.
:::

::: example ex:nfo-hole (A line with a hole)
The quotient $\frac{x^2 - 1}{x - 1}$ is not defined at $x = 1$. For $x \neq 1$,
$$ \frac{x^2 - 1}{x - 1} = \frac{(x - 1)(x + 1)}{x - 1} = x + 1. $$
So its graph is the line $y = x + 1$ with the point $(1, 2)$ missing, as in @fig:nfo-hole. A table shows the values near 1: at $x = 0.99$ the quotient is $1.99$, and at $x = 1.001$ it is $2.001$.
:::

::: figure fig:nfo-hole {fig=s24-nfo-hole width=0.7}
The graph of $y = \frac{x^2 - 1}{x - 1}$ is the line $y = x + 1$ with a hole at $(1, 2)$, drawn as an open circle.
:::

::: example ex:nfo-hole-asymptote (A hole and an asymptote)
Let $r(x) = \frac{x^2 - 4}{x^2 - x - 2}$. The bottom is $(x - 2)(x + 1)$, so $r$ is not defined at 2 and at $-1$. The top is $(x - 2)(x + 2)$. For $x \neq 2$ we cancel and get $\frac{x + 2}{x + 1}$. At $x = 2$ this is $\frac{4}{3}$, so the graph of $r$ has a hole at $(2, \frac{4}{3})$. At $x = -1$ the top $x + 2$ is 1, not 0, so the line $x = -1$ is a vertical asymptote.
:::

## Signs of a quotient

A quotient changes sign only where its top or its bottom changes sign. So a [[sign-chart|sign chart]] with the zeros of both gives the sign everywhere.

::: example ex:nfo-sign (The sign of $\frac{x - 1}{x^2 - 4}$)
Let $q(x) = \frac{x - 1}{x^2 - 4} = \frac{x - 1}{(x - 2)(x + 2)}$. The top is 0 at 1, and the bottom is 0 at $-2$ and 2. These three numbers cut the line into four intervals. Count the negative factors in each:
$$ \begin{array}{c|cccc} & x < -2 & -2 < x < 1 & 1 < x < 2 & x > 2 \\ \hline x - 1 & - & - & + & + \\ x + 2 & - & + & + & + \\ x - 2 & - & - & - & + \\ \hline q(x) & - & + & - & + \end{array} $$
The graph in @fig:nfo-quotient-sign follows this chart. It has vertical asymptotes at $x = \pm 2$, a zero at 1, and it comes close to the $x$-axis far out, because the bottom has the higher degree.
:::

::: figure fig:nfo-quotient-sign {fig=s24-nfo-quotient-sign width=0.85}
The graph of $y = \frac{x - 1}{x^2 - 4}$ with its vertical asymptotes $x = -2$ and $x = 2$ (dashed) and its zero at $x = 1$. The signs below the axis come from the chart of the three factors.
:::

The tangent is a quotient too: $\tan x = \frac{\sin x}{\cos x}$. Its bottom is 0 at the odd multiples of $\frac{\pi}{2}$, and there the top is $\pm 1$. So the graph of $\tan x$ has a vertical asymptote at each of these numbers, as S19 showed.

## The quotient $\frac{\sin x}{x}$

At $x = 0$ the top and the bottom of $\frac{\sin x}{x}$ are both 0. The factor theorem does not apply, because $\sin x$ is not a polynomial. So what happens near 0? A table, in radians, suggests an answer:
$$ \begin{array}{c|ccccc} x & 1 & 0.5 & 0.1 & 0.01 & 0.001 \\ \hline \frac{\sin x}{x} & 0.8415 & 0.9589 & 0.99833 & 0.9999833 & 0.999999833 \end{array} $$
The values come close to 1. The function is even, so the same holds for negative $x$. This is the [[small-angle-approximation|small-angle approximation]] $\sin x \approx x$ of S19. The unit circle proves it.

::: theorem thm:nfo-sinc (A squeeze for $\frac{\sin x}{x}$)
For $0 < |x| < \frac{\pi}{2}$,
$$ \cos x < \frac{\sin x}{x} < 1. $$
:::

::: proof
Both sides are even functions of $x$, so let $0 < x < \frac{\pi}{2}$. Draw the unit circle with the centre $O$, the point $A = (1, 0)$, the point $P = (\cos x, \sin x)$ at the angle $x$, and the point $T = (1, \tan x)$ where the line $OP$ meets the vertical line through $A$. The triangle $OAP$ lies inside the sector $OAP$, and the sector lies inside the triangle $OAT$. The three areas are $\frac{1}{2} \sin x$, $\frac{1}{2} x$ and $\frac{1}{2} \tan x$, because a sector of angle $x$ in a circle of radius 1 has the area $\frac{x}{2}$. So
$$ \sin x < x < \frac{\sin x}{\cos x}. $$
The first inequality gives $\frac{\sin x}{x} < 1$. Multiply the second by the positive number $\frac{\cos x}{x}$ to get $\cos x < \frac{\sin x}{x}$.
:::

As $x$ comes close to 0, $\cos x$ comes close to 1, and $\frac{\sin x}{x}$ is squeezed between $\cos x$ and 1. So $\frac{\sin x}{x}$ comes close to 1 too. In the language of this book, the graph of $\frac{\sin x}{x}$ has a hole at $(0, 1)$. N1 Calculus gives "comes close to" an exact meaning. @fig:nfo-sinc shows the whole graph: far from 0 it is a wave inside the envelope $y = \pm \frac{1}{x}$, by @prop:nfo-envelope.

::: figure fig:nfo-sinc {fig=s24-nfo-sinc width=0.9}
The graph of $y = \frac{\sin x}{x}$ for $-4\pi \le x \le 4\pi$, with a hole at $(0, 1)$. Away from 0 it lies inside the envelope $y = \pm \frac{1}{|x|}$ (dashed), and its zeros are the nonzero multiples of $\pi$.
:::

::: pitfall pit:nfo-cancel-sin (Cancel factors, not letters)
In $\frac{\sin x}{x}$ the letter $x$ is not a factor of $\sin x$, so "cancelling the $x$" to get $\sin$ makes no sense. Cancel only a common factor, as in @prop:nfo-hole.
:::

::: check chk:nfo-quotients
1. Find the domain of $\frac{x + 3}{x^2 - 9}$. Where does its graph have a hole, and where a vertical asymptote?
2. Where is $\frac{x(x - 3)}{x + 1}$ negative?
3. Use the table method with $x = 0.1$ and $x = 0.01$ to guess what $\frac{1 - \cos x}{x^2}$ comes close to near 0.
4. Why is $\frac{\sin x}{x}$ an even function?
:::
