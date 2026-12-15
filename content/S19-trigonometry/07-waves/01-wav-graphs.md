---
title: "The graphs of sine and cosine"
---

By Chapter 6, the sine and the cosine are functions of a real number. In this section we draw their graphs and prove what the graphs show: the waves repeat, they stay between $-1$ and 1, and they reach every value in between.

## From the circle to the graph

The number $t$ gives the point $P(t) = (\cos t, \sin t)$ on the unit circle. As $t$ grows from 0 to $2\pi$, the point goes once round the circle, counterclockwise from $(1, 0)$. Its height $\sin t$ goes from 0 up to 1 at $t = \frac{\pi}{2}$, down through 0 at $t = \pi$ to $-1$ at $t = \frac{3\pi}{2}$, and back to 0 at $t = 2\pi$. To draw the graph of $y = \sin x$, we unwrap the circle: we put the arc $t$ on the $x$-axis and keep the height, as in @fig:wav-unwrap.

::: figure fig:wav-unwrap {fig=s19-wav-unwrap width=0.95}
The point $P(t)$ on the unit circle and the point $(t, \sin t)$ of the graph are at the same height.
:::

The exact values of Chapter 2 give points of the graph. In radians:

| $x$ | 0 | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\frac{2\pi}{3}$ | $\frac{3\pi}{4}$ | $\frac{5\pi}{6}$ | $\pi$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\sin x$ | 0 | 0.5 | 0.71 | 0.87 | 1 | 0.87 | 0.71 | 0.5 | 0 |
| $\cos x$ | 1 | 0.87 | 0.71 | 0.5 | 0 | $-0.5$ | $-0.71$ | $-0.87$ | $-1$ |

For $\pi < x < 2\pi$ the rule $\sin(\pi + t) = -\sin t$ of @prop:rad-symmetry gives the same values with the opposite sign. By @prop:rad-repeat, the values repeat after $2\pi$, to the right and to the left. @fig:wav-sine shows the graph for $-2\pi \le x \le 2\pi$.

::: figure fig:wav-sine {fig=s19-wav-sine width=0.95}
The graph of $y = \sin x$. It repeats after every interval of the length $2\pi$.
:::

## Periodic functions

::: definition def:wav-periodic (Periodic function)
Let $f$ be a function and $p > 0$ a number. Suppose that for every $x$ in the domain of $f$, the numbers $x + p$ and $x - p$ are in the domain and $f(x + p) = f(x)$. Then $f$ is a **periodic function**, and $p$ is a period of $f$. If $f$ has a smallest positive period, we call it the **period** of $f$.
:::

If $p$ is a period of $f$, then $f(x + 2p) = f(x + p) = f(x)$. So $2p$, $3p$ and every whole multiple of $p$ are periods too. Thus a periodic function has many periods, and "the period" means the smallest one. A constant function is periodic, and every $p > 0$ is a period of it. It has no smallest period, so it has no period in our sense.

The graph of a periodic function with the period $p$ is made of copies of one piece of the length $p$. If you know the graph on one interval of the length $p$, you can draw all of it.

::: theorem thm:wav-period (The period of the sine and the cosine)
The sine and the cosine are periodic, and $2\pi$ is the period of each.
:::

::: proof
By @prop:rad-repeat, $2\pi$ is a period of both functions. Let $p > 0$ be a period of the sine. Then $\sin\left(\frac{\pi}{2} + p\right) = \sin\frac{\pi}{2} = 1$. The only point of the unit circle with the height 1 is $(0, 1)$. So $P\left(\frac{\pi}{2} + p\right) = P\left(\frac{\pi}{2}\right)$, and the two angles are coterminal. By @prop:uci-coterminal in radians, $p = 2k\pi$ for a whole number $k$. As $p > 0$, $k \ge 1$ and $p \ge 2\pi$.

For the cosine, let $p > 0$ be a period. Then $\cos p = \cos 0 = 1$. The only point of the unit circle with $x = 1$ is $(1, 0)$, so $P(p) = P(0)$ and again $p = 2k\pi$ with $k \ge 1$.
:::

The proof uses one value where the function is largest. A point where the function takes its largest value comes back only after a full turn.

## Values, zeros and the largest value

::: proposition prop:wav-range (The sine and the cosine take every value from $-1$ to 1)
For every number $c$ with $-1 \le c \le 1$ there is a number $t$ with $-\frac{\pi}{2} \le t \le \frac{\pi}{2}$ and $\sin t = c$, and a number $s$ with $0 \le s \le \pi$ and $\cos s = c$.
:::

::: proof
Let $Q = \left(\sqrt{1 - c^2}, c\right)$. By the distance formula, $OQ = \sqrt{1 - c^2 + c^2} = 1$, so $Q$ lies on the unit circle. Its first coordinate is not negative, so $Q$ lies on the right half of the circle, from $(0, -1)$ to $(0, 1)$. The arc from $(1, 0)$ to $Q$ has the length at most $\frac{\pi}{2}$. Go counterclockwise when $c \ge 0$ and clockwise when $c < 0$. This gives a number $t$ with $|t| \le \frac{\pi}{2}$ and $P(t) = Q$, so $\sin t = c$. For the cosine, use the point $\left(c, \sqrt{1 - c^2}\right)$ on the upper half of the circle, which is $P(s)$ for some $s$ with $0 \le s \le \pi$.
:::

By @prop:uci-bounds the values never leave $[-1, 1]$. So the set of values of the sine is the interval $[-1, 1]$, and so is the set of values of the cosine.

::: proposition prop:wav-zeros (Zeros and extreme values)
Let $k$ be any whole number.

(a) $\sin x = 0$ exactly when $x = k\pi$, and $\cos x = 0$ exactly when $x = \frac{\pi}{2} + k\pi$.

(b) $\sin x = 1$ exactly when $x = \frac{\pi}{2} + 2k\pi$, and $\sin x = -1$ exactly when $x = -\frac{\pi}{2} + 2k\pi$.

(c) $\cos x = 1$ exactly when $x = 2k\pi$, and $\cos x = -1$ exactly when $x = \pi + 2k\pi$.
:::

::: proof
(a) $\sin x = 0$ exactly when $P(x)$ lies on the $x$-axis, so $P(x) = (1, 0)$ or $P(x) = (-1, 0)$. These are the points of the angles $2k\pi$ and $\pi + 2k\pi$, which together are the multiples of $\pi$. The cosine is 0 at the points $(0, \pm 1)$ of the angles $\frac{\pi}{2} + 2k\pi$ and $-\frac{\pi}{2} + 2k\pi$, which together are $\frac{\pi}{2} + k\pi$. Parts (b) and (c) are the four points $(0, 1)$, $(0, -1)$, $(1, 0)$ and $(-1, 0)$, each with its coterminal angles.
:::

## Where the sine increases

::: proposition prop:wav-increasing (The sine increases from $-\frac{\pi}{2}$ to $\frac{\pi}{2}$)
If $-\frac{\pi}{2} \le a < b \le \frac{\pi}{2}$, then $\sin a < \sin b$.
:::

::: proof
First let $0 \le a < b \le \frac{\pi}{2}$. If $0 < a$ and $b < \frac{\pi}{2}$, both are acute angles, and @prop:rtt-increasing gives $\sin a < \sin b$. If $a = 0$, then $\sin a = 0 < \sin b$, as $P(b)$ lies above the $x$-axis. If $b = \frac{\pi}{2}$, then $\sin b = 1$ and $\sin a < 1$ by @prop:wav-zeros. So the sine increases on $\left[0, \frac{\pi}{2}\right]$.

Now let $-\frac{\pi}{2} \le a < b \le 0$. Then $0 \le -b < -a \le \frac{\pi}{2}$, so $\sin(-b) < \sin(-a)$. The sine is odd by @prop:rad-symmetry, so $-\sin b < -\sin a$ and $\sin a < \sin b$. Finally, if $a < 0 < b$, then $\sin a < 0 < \sin b$.
:::

By the rule $\sin(\pi - x) = \sin x$, the graph on $\left[\frac{\pi}{2}, \frac{3\pi}{2}\right]$ is the mirror image of the graph on $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ in the line $x = \frac{\pi}{2}$. So the sine decreases from 1 to $-1$ there. In one period the sine rises for half a period and falls for half a period.

## The graph of the cosine

By rule (e) of @prop:rad-symmetry, $\cos x = \sin\left(x + \frac{\pi}{2}\right)$ for every $x$. This is $\sin(x - h)$ with $h = -\frac{\pi}{2}$. By @thm:tr-horizontal, the graph of the cosine is the graph of the sine moved $\frac{\pi}{2}$ to the left, as in @fig:wav-cosine. So the two graphs have the same shape. Everything we proved for the sine moves over to the cosine: the cosine decreases from 1 to $-1$ on $[0, \pi]$ and increases on $[\pi, 2\pi]$.

::: figure fig:wav-cosine {fig=s19-wav-cosine width=0.95}
The graph of $y = \cos x$ (solid) is the graph of $y = \sin x$ (dashed) moved $\frac{\pi}{2}$ to the left.
:::

The sine is odd and the cosine is even. So by @thm:eo-odd-graph the graph of the sine is symmetric about the origin, and by @thm:eo-even-graph the graph of the cosine is symmetric in the $y$-axis. The figures show both symmetries.

::: example ex:wav-compare (Compare without a calculator)
Which is larger, $\sin 1$ or $\sin 1.5$? Which is larger, $\cos 2$ or $\cos 3$?

Both 1 and 1.5 lie in $\left[0, \frac{\pi}{2}\right]$, where the sine increases. So $\sin 1 < \sin 1.5$. Both 2 and 3 lie in $[0, \pi]$, where the cosine decreases. So $\cos 2 > \cos 3$. A calculator gives $0.841 < 0.997$ and $-0.416 > -0.990$.
:::

::: pitfall pit:wav-degrees (Degrees on the axis)
You can draw $y = \sin x$ with $x$ in degrees, and the wave has the period $360$. But then one unit on the $x$-axis is $\frac{1}{360}$ of a turn, and the wave is flat and long. With radians, the slope of the graph at the origin is 1, as @thm:rad-squeeze suggests. In this book the $x$-axis of a trigonometric graph is in radians unless it shows the sign $^\circ$.
:::

::: check chk:wav-graphs
1. Find all $x$ with $\sin x = 0$ and $0 \le x \le 4\pi$, and all $x$ with $\cos x = -1$ and $-2\pi \le x \le 2\pi$.
2. On which intervals of $[0, 2\pi]$ does the cosine increase? Where is it positive?
3. Is $\frac{\pi}{2}$ a period of the sine? Give a reason with one value of $x$.
:::
