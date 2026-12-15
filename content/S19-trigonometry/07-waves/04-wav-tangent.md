---
title: "The graph of the tangent"
---

The tangent $\tan x = \frac{\sin x}{\cos x}$ is not defined where $\cos x = 0$, that is, at $x = \frac{\pi}{2} + k\pi$. Near these points the cosine is small and the tangent is large. In this section we draw the graph and prove that it has vertical asymptotes, with the definition of S17.

## Period, zeros and symmetry

::: proposition prop:wav-tan-period (The tangent has the period $\pi$)
The tangent is an odd periodic function with the period $\pi$. It is 0 exactly at the points $x = k\pi$ with a whole number $k$.
:::

::: proof
The domain of the tangent is the set of all $x \ne \frac{\pi}{2} + k\pi$. If $x$ is in the domain, so are $x + \pi$ and $x - \pi$. By @prop:rad-repeat, $\tan(x + \pi) = \tan x$. So $\pi$ is a period. Let $0 < p < \pi$. Then 0 is in the domain, and $\tan(0 + p)$ is either not defined or equal to $\frac{\sin p}{\cos p}$ with $\sin p > 0$. In both cases it is not $\tan 0 = 0$. So no number in $(0, \pi)$ is a period, and $\pi$ is the smallest one.

The tangent is odd, as $\tan(-x) = \frac{-\sin x}{\cos x} = -\tan x$ by @prop:rad-symmetry. Finally, $\tan x = 0$ exactly when $\sin x = 0$, that is, at $x = k\pi$ by @prop:wav-zeros.
:::

So the tangent repeats twice as often as the sine. To draw its graph, it is enough to know it on one interval of the length $\pi$. We choose the interval $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, between two points where it is not defined.

## One branch

::: theorem thm:wav-tangent (The tangent on one period)
(a) If $-\frac{\pi}{2} < a < b < \frac{\pi}{2}$, then $\tan a < \tan b$.

(b) For every real number $m$ there is exactly one $t$ with $-\frac{\pi}{2} < t < \frac{\pi}{2}$ and $\tan t = m$.
:::

::: proof
(a) If $0 < a < b$, both are acute angles, and @prop:rtt-increasing gives $\tan a < \tan b$. If $a = 0$, then $\tan b > 0 = \tan a$, as $\sin b > 0$ and $\cos b > 0$. For $a < b \le 0$ use the oddness, as in the proof of @prop:wav-increasing. If $a < 0 < b$, then $\tan a < 0 < \tan b$.

(b) Let $r = \sqrt{1 + m^2}$ and $Q = \left(\frac{1}{r}, \frac{m}{r}\right)$. By the distance formula, $OQ = \frac{\sqrt{1 + m^2}}{r} = 1$. So $Q$ lies on the unit circle, and its first coordinate is positive. As in the proof of @prop:wav-range, $Q = P(t)$ for a number $t$ with $-\frac{\pi}{2} < t < \frac{\pi}{2}$. Then $\tan t = \frac{m/r}{1/r} = m$. By (a), two different numbers in the interval have different tangents, so $t$ is unique.
:::

Part (b) also follows from @prop:uci-slope: the line $y = mx$ through the origin has some angle of inclination $t$ between $-\frac{\pi}{2}$ and $\frac{\pi}{2}$, and its slope $m$ is $\tan t$. So the values of the tangent fill the whole number line, unlike the values of the sine and the cosine.

In degrees, part (a) says that the tangent increases on $(-90^\circ, 90^\circ)$. In Chapter 9 this lets us compare two angles of this interval by their tangents.

## The asymptotes

::: theorem thm:wav-asymptote (Asymptotes of the tangent)
For every whole number $k$, the line $x = \frac{\pi}{2} + k\pi$ is a vertical asymptote of the graph of $y = \tan x$.
:::

::: proof
By @prop:wav-tan-period it is enough to prove it for $k = 0$, at $a = \frac{\pi}{2}$. The tangent is defined at every $x$ with $0 < |x - a| < \pi$. Let $0 < |x - a| < \frac{\pi}{3}$. Then $\frac{\pi}{6} < x < \frac{5\pi}{6}$.

First, $\sin x > \frac12$. For $\frac{\pi}{6} < x \le \frac{\pi}{2}$ this holds by @prop:wav-increasing, as $\sin\frac{\pi}{6} = \frac12$. For $\frac{\pi}{2} < x < \frac{5\pi}{6}$ use $\sin x = \sin(\pi - x)$, with $\pi - x$ between $\frac{\pi}{6}$ and $\frac{\pi}{2}$.

Second, $\cos x = \sin\left(\frac{\pi}{2} - x\right)$ by @prop:rad-symmetry. So by @cor:rad-sin-bound, $|\cos x| \le |x - a|$, and $\cos x \ne 0$. Thus
$$ |\tan x| = \frac{\sin x}{|\cos x|} > \frac{1}{2|x - a|} . $$
Now let $M > 0$, and let $\delta$ be the smaller of the numbers $\frac{\pi}{3}$ and $\frac{1}{2M}$. If $0 < |x - a| < \delta$, then $|\tan x| > \frac{1}{2\delta} \ge M$. This is @def:rfn-vertical.
:::

On the left of $\frac{\pi}{2}$ the cosine is positive, so the tangent is large and positive. On the right it is large and negative. @fig:wav-tangent shows three branches of the graph. Each branch rises from the asymptote on its left to the asymptote on its right, and passes through a zero at its centre.

::: figure fig:wav-tangent {fig=s19-wav-tangent width=0.7}
The graph of $y = \tan x$ for $-\frac{3\pi}{2} < x < \frac{3\pi}{2}$, with the asymptotes dashed. The three branches are copies of each other, moved by $\pi$.
:::

::: example ex:wav-tan-solve (All solutions)
Find all $x$ with $\tan x = 1$.

By @thm:wav-tangent there is exactly one solution in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, and it is $\frac{\pi}{4}$. By the period $\pi$, the solutions are $x = \frac{\pi}{4} + k\pi$ for whole numbers $k$. Each branch of the graph meets the line $y = 1$ exactly once.
:::

::: pitfall pit:wav-tan-connect (Do not join the branches)
A graph plotter may draw an almost vertical line at $x = \frac{\pi}{2}$, from the top of one branch to the bottom of the next. This line is not part of the graph. The tangent has no value at $\frac{\pi}{2}$, and it jumps from large positive to large negative values there.
:::

::: check chk:wav-tangent
1. Find all $x$ with $\tan x = 0$ and all $x$ with $\tan x = -\sqrt3$.
2. What is the period of $y = \tan 3x$? Where are its asymptotes?
3. Which is larger, $\tan 1.5$ or $\tan(-1.5)$? Which is larger, $\tan 1.5$ or $\tan 1.6$? Explain with the graph.
:::
