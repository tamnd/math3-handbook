---
title: "Equations that algebra cannot solve"
---

A logarithm solves $2^x = 8$, but no rearrangement solves $2^x = x + 2$: the unknown sits in an exponent and in a sum at once. The same is true of $\cos x = x$ and $x e^x = 1$. We find their solutions to as many decimals as we like with two tools: a graph that shows where they are, and a sign change that traps each one.

## Count the solutions with a graph

Write the equation as $f(x) = g(x)$, draw both graphs, and count the crossings. @fig:rfc-crossings shows our three equations.

::: figure fig:rfc-crossings {fig=s24-rfc-crossings width=1}
(a) The line $y = x$ crosses $y = \cos x$ once, near $x = 0.74$. (b) The line $y = x + 2$ crosses $y = 2^x$ twice, near $x = -1.69$ and at $x = 2$. (c) For $x > 0$, $y = e^x$ crosses $y = \frac{1}{x}$ once, near $x = 0.57$.
:::

The frame of a sketch turns the picture into a proof of the count.

::: example ex:rfc-count (How many solutions?)
*$\cos x = x$.* For $x > 1$, $\cos x \le 1 < x$. For $x < -1$, $\cos x \ge -1 > x$. So every solution lies in $[-1, 1]$. On $[-1, 0]$ the cosine is positive and $x$ is not, so there is no solution there. On $[0, 1]$, $\cos x$ decreases and $x$ increases, so the difference $\cos x - x$ decreases and is zero at most once. There is exactly one solution if there is one at all.

*$x e^x = 1$.* For $x \le 0$, the left side is at most 0. For $x > 0$, both factors increase, so the left side increases and takes the value 1 at most once.

*$2^x = x + 2$.* Here $x = 2$ is a solution: $4 = 4$. On the left, at $x = -2$ the curve is above the line ($\frac14 > 0$), and at $x = -1$ it is below ($\frac12 < 1$). So the graphs cross between $-2$ and $-1$.
:::

The last argument is the second tool: the difference $2^x - x - 2$ changes sign between $-2$ and $-1$.

## The sign change theorem

S17 used @thm:pgr-ivt for polynomials: a polynomial that changes sign has a zero in between. The same holds for every function whose graph has no breaks, in this sense. A function $f$ is *continuous* on $[a, b]$ if whenever a sequence $x_n$ in $[a, b]$ tends to $c$, the values $f(x_n)$ tend to $f(c)$. Take the basic functions of Chapter 1 except the floor function. Every function that is built from them by sums, products, quotients and compositions has this property at every point of its domain. The floor function does not have it: $\lfloor x \rfloor$ jumps at each integer.

::: theorem thm:rfc-sign-change (A sign change traps a zero)
Let $f$ be continuous on $[a, b]$ with $f(a)$ and $f(b)$ of opposite signs. Then $f(c) = 0$ for some $c$ with $a < c < b$.
:::

::: proof
We build the zero by halving. Put $a_0 = a$ and $b_0 = b$. Given $[a_n, b_n]$ with a sign change, take its midpoint $m$. If $f(m) = 0$, we are done. Otherwise $f(m)$ has the sign opposite to $f(a_n)$ or to $f(b_n)$. Keep the half on which the sign changes, and call it $[a_{n+1}, b_{n+1}]$.

If the process never stops, the left ends $a_n$ never decrease and are at most $b$, so by @thm:sql-monotone they tend to some number $c$. The lengths are $b_n - a_n = \frac{b - a}{2^n}$, which tend to 0, so $b_n$ tends to $c$ as well. The values $f(a_n)$ all have one sign and the values $f(b_n)$ all have the other. By continuity both $f(a_n)$ and $f(b_n)$ tend to $f(c)$. A limit of numbers that are all at least 0 is at least 0, and a limit of numbers that are all at most 0 is at most 0. So $f(c) = 0$, and $c$ is neither $a$ nor $b$, where $f$ is not zero. N1 fills in the meaning of continuity and checks the claim about the basic functions.
:::

The proof is also a recipe, and it needs only the sign of $f$ at a point.

::: definition def:rfc-bisection (The bisection method)
Let $f$ be continuous on $[a, b]$ with a sign change. The **bisection method** repeats one step: take the midpoint $m$ of the current interval, compute the sign of $f(m)$, and keep the half on which the sign changes. After $n$ steps it reports the midpoint of the last interval.
:::

::: proposition prop:rfc-halving (The halving bound)
After $n$ steps of the bisection method on $[a, b]$, the interval has length $\frac{b - a}{2^n}$ and contains a zero $c$ of $f$. Its midpoint $m_n$ satisfies
$$ |m_n - c| \le \frac{b - a}{2^{n+1}}. $$
:::

::: proof
Each step halves the length, so after $n$ steps it is $\frac{b - a}{2^n}$. Each kept interval has a sign change, so by @thm:rfc-sign-change it contains a zero $c$. A point of an interval is at most half its length from the midpoint.
:::

The bound does not depend on $f$, so we know in advance how many steps we need. Six decimals on $[0, 1]$ need $\frac{1}{2^{n+1}} < 0.000\,000\,5$, that is, $2^{n+1} > 2\,000\,000$. Since $2^{21} = 2\,097\,152$, twenty steps are enough.

::: example ex:rfc-bisect (Bisection for x e to the x equals 1)
Let $f(x) = x e^x - 1$. Then $f(0) = -1$ and $f(1) = e - 1 = 1.718$, so there is a zero in $[0, 1]$, and by @ex:rfc-count it is the only one. @fig:rfc-bisection shows the first steps.

| step | interval | midpoint $m$ | $f(m)$ | keep |
|---|---|---|---|---|
| 1 | $[0, 1]$ | 0.5 | $-0.176$ | right half |
| 2 | $[0.5, 1]$ | 0.75 | $+0.588$ | left half |
| 3 | $[0.5, 0.75]$ | 0.625 | $+0.168$ | left half |
| 4 | $[0.5, 0.625]$ | 0.5625 | $-0.013$ | right half |
| 5 | $[0.5625, 0.625]$ | 0.59375 | $+0.075$ | left half |
| 6 | $[0.5625, 0.59375]$ | 0.578125 | $+0.031$ | left half |

After six steps the zero lies in $[0.5625, 0.578125]$, of length $\frac{1}{64}$. Two more steps give $[0.5664, 0.5703]$, so $x = 0.57$ to two decimals. Twenty steps give $x = 0.567\,143$.
:::

::: figure fig:rfc-bisection {fig=s24-rfc-bisection width=0.65}
The graph of $y = x e^x - 1$ on $[0, 1]$ and the first five intervals of the bisection method, numbered from 0. Each bar is half of the one above it, and every bar contains the zero near $0.567$, marked by the dashed line.
:::

Twenty steps on $\cos x - x$ and $[0, 1]$ give $0.739\,085$, the number of the cosine button in @prop:sql-cos. For $2^x = x + 2$ on $[-2, -1]$, they give $-1.690\,093$.

## Iteration, once more

Chapter 8 met a second method. To solve $x = g(x)$, repeat $x_{n+1} = g(x_n)$ from a guess $x_0$. If the terms tend to $L$ and $g$ is continuous, then $L = g(L)$ is a [[fixed-point-of-function|fixed point]], as the cobweb of @def:sql-cobweb shows.

::: example ex:rfc-iterate (One equation, two rearrangements)
The equation $2^x = x + 2$ can be written as $x = 2^x - 2$ or, for $x > -2$, as $x = \log_2(x + 2)$.

With $g(x) = 2^x - 2$ and $x_0 = 0$, the terms are
$$ 0, \quad -1, \quad -1.5, \quad -1.646, \quad -1.681, \quad -1.688, \quad -1.690, \ldots $$
They close in on the left solution $-1.690$. From $x_0 = 2.1$ they run away: $2.287$, $2.881$, $5.365$, $39.2$. The other solution, 2, repels them.

With $g(x) = \log_2(x + 2)$ and $x_0 = 1$, the terms are $1.585$, $1.842$, $1.942$, $1.979$, $1.992$. They close in on 2, the solution that the first rearrangement could not reach.
:::

At the crossing at 2, the graph of $2^x - 2$ is steeper than the line $y = x$, and the cobweb moves out. The graph of $\log_2(x + 2)$ is flatter there, and the cobweb closes in. N1 proves that iteration converges near a fixed point where the slope of $g$ is less than 1 in size. Bisection needs only a sign change and never fails, but it gains only one binary digit per step.

::: pitfall pit:rfc-false-change (A sign change across a gap, or no sign change at a touch)
The function $\frac{1}{x}$ is $-1$ at $-1$ and $1$ at $1$, yet it has no zero: it is not defined at 0, and bisection closes in on the gap. Check the domain before you trust a sign change. In the other direction, $(x - 1)^2 e^x = 0$ has a solution where the graph touches the axis without crossing it. There is no sign change, and bisection cannot find it.
:::

::: check chk:rfc-equations
1. Show that $x^3 + x = 1$ has a solution in $[0, 1]$, and do two steps of the bisection method.
2. How many steps of bisection on $[2, 3]$ guarantee an error below $0.001$?
3. The function $\tan x$ is negative at $x = 2$ and positive at $x = 4$. Does $\tan x = 0$ have a solution in $(2, 4)$? Does the sign change prove it?
4. Use a graph to count the solutions of $\ln x = x - 2$.
:::
