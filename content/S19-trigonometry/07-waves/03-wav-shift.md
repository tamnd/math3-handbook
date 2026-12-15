---
title: "Midline and phase shift"
---

The wave of the wheel swings about the line $h = 12$, not about the axis. A wave of the tide may start its rise at 3 in the morning, not at midnight. To describe such waves we move the graph of $y = A\sin Bx$ up or down and to the left or the right.

## Sinusoids

::: definition def:wav-sinusoid (Sinusoid, midline and phase shift)
Let $A \ne 0$, $B > 0$, $h$ and $D$ be numbers. A function of the form
$$ f(x) = A\sin\big(B(x - h)\big) + D $$
is a **sinusoid**. The line $y = D$ is its **midline**, and the number $h$ is a **phase shift** of $f$.
:::

The graph of the sinusoid is the graph of $y = A\sin Bx$ moved $h$ to the right and $D$ up, by @thm:tr-combined. When $h < 0$ the move is to the left, and when $D < 0$ the move is down. The moves do not change the shape of the wave, so they do not change the period or the amplitude.

::: theorem thm:wav-sinusoid (The parts of a sinusoid)
Let $f(x) = A\sin\big(B(x - h)\big) + D$ with $A \ne 0$ and $B > 0$. Then:

(a) $f$ is periodic with the period $\frac{2\pi}{B}$;

(b) the largest value of $f$ is $D + |A|$ and the smallest value is $D - |A|$, so the amplitude is $|A|$;

(c) the midline $y = D$ lies halfway between the largest and the smallest value;

(d) if $A > 0$, the graph crosses the midline upwards at $x = h$, and a full wave runs from $h$ to $h + \frac{2\pi}{B}$.
:::

::: proof
Let $g(x) = A\sin Bx$, so that $f(x) = g(x - h) + D$. For (a), a number $p > 0$ is a period of $f$ exactly when $g(x - h + p) = g(x - h)$ for every $x$. As $x - h$ runs over all real numbers, this says that $p$ is a period of $g$. So the periods of $f$ and $g$ are the same, and @thm:wav-stretch gives the smallest one.

For (b), the values of $g$ fill $[-|A|, |A|]$ by @thm:wav-stretch. Adding $D$ moves every value up by $D$. Part (c) follows: $\frac{(D + |A|) + (D - |A|)}{2} = D$. For (d), $f(h) = A\sin 0 + D = D$. For $h < x < h + \frac{\pi}{B}$, the number $B(x - h)$ lies between 0 and $\pi$. So $\sin B(x - h) > 0$, and $f(x) > D$ when $A > 0$. The graph is on the midline at $h$ and above it to the right of $h$.
:::

The phase shift is not unique. The numbers $h$ and $h + \frac{2\pi}{B}$ give the same function, because $\sin$ has the period $2\pi$. Usually we choose the phase shift with the smallest size $|h|$.

A cosine wave is a sinusoid too. By @prop:rad-symmetry (e), $\cos u = \sin\left(u + \frac{\pi}{2}\right)$, so
$$ A\cos\big(B(x - h)\big) + D = A\sin\left(B\left(x - h + \frac{\pi}{2B}\right)\right) + D . $$
This sinusoid has the phase shift $h - \frac{\pi}{2B}$. In practice we write a wave with the sine or with the cosine, whichever gives the simpler $h$.

::: example ex:wav-shift (Reading a sinusoid)
Draw $y = 3\sin\left(2x - \frac{\pi}{3}\right) + 1$.

Take the factor 2 out of the bracket: $2x - \frac{\pi}{3} = 2\left(x - \frac{\pi}{6}\right)$. So $A = 3$, $B = 2$, $h = \frac{\pi}{6}$ and $D = 1$. The period is $\pi$, the amplitude is 3, the midline is $y = 1$, the largest value is 4 and the smallest value is $-2$. A wave starts at $x = \frac{\pi}{6}$ on the midline, going up. A quarter of a period later, at $x = \frac{\pi}{6} + \frac{\pi}{4} = \frac{5\pi}{12}$, it reaches 4. @fig:wav-shift shows the graph.
:::

::: figure fig:wav-shift {fig=s19-wav-shift width=0.6}
The graph of $y = 3\sin\big(2\left(x - \frac{\pi}{6}\right)\big) + 1$, with the midline $y = 1$ dashed and the amplitude 3 marked. The dots show the starts of two waves, at $\frac{\pi}{6}$ and $\frac{7\pi}{6}$.
:::

::: pitfall pit:wav-phase (Take out the factor first)
The graph of $y = \sin\left(2x - \frac{\pi}{3}\right)$ is not the graph of $y = \sin 2x$ moved $\frac{\pi}{3}$ to the right. The move is $\frac{\pi}{6}$, because $\sin\left(2x - \frac{\pi}{3}\right) = \sin\big(2\left(x - \frac{\pi}{6}\right)\big)$. In general $\sin(Bx - c)$ has the phase shift $\frac{c}{B}$. Check at one point: the wave starts where $Bx - c = 0$.
:::

## A formula from a graph

Suppose a wave has the shape of the sine, and we can read from its graph the largest value $M$, the smallest value $m$ and the period $T$. Then a formula $y = A\sin\big(B(x - h)\big) + D$ with $A > 0$ comes in four steps.

1. The amplitude is $A = \frac{M - m}{2}$.
2. The midline is $y = D$ with $D = \frac{M + m}{2}$.
3. The period gives $B = \frac{2\pi}{T}$.
4. For $h$, take a point where the graph crosses the midline going up. It lies a quarter of a period before a highest point.

::: example ex:wav-from-graph (A wave from two points)
A wave of the shape of the sine has a highest point at $(1, 5)$, and the next lowest point is $(4, -1)$. Find a formula.

The amplitude is $A = \frac{5 - (-1)}{2} = 3$ and the midline is $D = \frac{5 + (-1)}{2} = 2$. From a highest point to the next lowest point is half a period, so $T = 2 \cdot 3 = 6$ and $B = \frac{2\pi}{6} = \frac{\pi}{3}$. The wave crosses the midline going up a quarter of a period before the top, at $h = 1 - \frac{6}{4} = -\frac12$. So
$$ y = 3\sin\left(\frac{\pi}{3}\left(x + \frac12\right)\right) + 2 . $$
Check: at $x = 1$ the bracket is $\frac{\pi}{3} \cdot \frac32 = \frac{\pi}{2}$ and $y = 3 + 2 = 5$. At $x = 4$ it is $\frac{3\pi}{2}$ and $y = -3 + 2 = -1$. With the cosine the formula is shorter, $y = 3\cos\left(\frac{\pi}{3}(x - 1)\right) + 2$, as the cosine starts at its highest point.
:::

::: check chk:wav-shift
1. Give the amplitude, the period, the midline and a phase shift of $y = 2\sin\left(3x + \frac{\pi}{2}\right) - 4$.
2. What are the largest and the smallest values of $y = 5 - 3\cos 2x$?
3. A wave has a lowest point at $(0, 1)$ and the next highest point at $(5, 9)$. Write a formula with the cosine.
:::
