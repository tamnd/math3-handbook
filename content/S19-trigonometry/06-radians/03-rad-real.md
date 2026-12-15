---
title: "Sine and cosine of a real number"
---

Every real number is the radian measure of exactly one angle in standard position, with its direction and its number of turns. So the sine and the cosine of Chapter 5 become functions of real numbers. In this section we describe these functions and write the rules of Chapter 5 in radians.

## Wrapping the number line

Take the vertical line $x = 1$, which touches the unit circle at $A = (1, 0)$, and put a number line on it with 0 at $A$. Wrap the line round the circle, as a thread round a reel, as in @fig:rad-wrap. The positive half goes counterclockwise and the negative half goes clockwise. The number $t$ lands at the point $P(t)$ at the distance $|t|$ from $A$ along the circle. By @def:rad-radian, this is the point of the angle $t$ in radians.

::: figure fig:rad-wrap {fig=s19-rad-wrap width=0.45}
The number line $x = 1$ wrapped round the unit circle. The numbers 1, 2 and 3 land in the first, the second and the second quadrant. The number $-1$ lands in the fourth quadrant.
:::

The circle has the length $2\pi \approx 6.28$. So the numbers $t$ and $t + 2\pi$ land on the same point. The number 3 lands a little before $(-1, 0)$, which is the point of $\pi \approx 3.14$.

::: definition def:rad-trig (The trigonometric functions)
For every real number $t$, let $P(t)$ be the point of the unit circle for the angle $t$ in radians. Its coordinates are $\cos t$ and $\sin t$:
$$ P(t) = (\cos t, \sin t) . $$
Where $\cos t \ne 0$, let $\tan t = \frac{\sin t}{\cos t}$. The sine, the cosine and the tangent, as functions of a real number, are the **trigonometric functions**.
:::

The sine and the cosine are defined for every real number. The cosine is 0 exactly at the points $(0, 1)$ and $(0, -1)$, that is, for $t = \frac{\pi}{2} + k\pi$ with a whole number $k$. So the domain of the tangent is the set of all real numbers except $\frac{\pi}{2} + k\pi$. By @prop:uci-bounds, the sine and the cosine take values from $-1$ to 1.

::: example ex:rad-values (Exact values)
(a) $\frac{5\pi}{6}$ is $150^\circ$, with the reference angle $\frac{\pi}{6}$ in the second quadrant. So $\sin\frac{5\pi}{6} = \frac12$ and $\cos\frac{5\pi}{6} = -\frac{\sqrt3}{2}$.

(b) $-\frac{\pi}{4}$ lies in the fourth quadrant, so $\cos\left(-\frac{\pi}{4}\right) = \frac{\sqrt2}{2}$ and $\tan\left(-\frac{\pi}{4}\right) = -1$.

(c) $7\pi = \pi + 3 \cdot 2\pi$, so $P(7\pi) = P(\pi) = (-1, 0)$. Then $\sin 7\pi = 0$, $\cos 7\pi = -1$ and $\tan 7\pi = 0$.
:::

## The rules in radians

In radians a full turn is $2\pi$, a half turn is $\pi$ and a quarter turn is $\frac{\pi}{2}$. With these values the rules of Chapter 5 read as follows.

::: proposition prop:rad-repeat (Repetition)
For every real number $t$ and every whole number $k$,
$$ \sin(t + 2k\pi) = \sin t, \qquad \cos(t + 2k\pi) = \cos t , $$
and $\tan(t + k\pi) = \tan t$ wherever $\tan t$ is defined.
:::

::: proof
The angles $t$ and $t + 2k\pi$ differ by $k$ full turns. So they are coterminal, and they have the same point on the unit circle. For the tangent, $\tan(t + \pi) = \tan t$ by the rule for $180^\circ + \theta$ after @thm:uci-symmetry. Use it $|k|$ times, forward or backward.
:::

::: proposition prop:rad-symmetry (Symmetries in radians)
For every real number $t$:

(a) $\sin(-t) = -\sin t$ and $\cos(-t) = \cos t$;

(b) $\sin(\pi - t) = \sin t$ and $\cos(\pi - t) = -\cos t$;

(c) $\sin(\pi + t) = -\sin t$ and $\cos(\pi + t) = -\cos t$;

(d) $\sin\left(\frac{\pi}{2} - t\right) = \cos t$ and $\cos\left(\frac{\pi}{2} - t\right) = \sin t$;

(e) $\sin\left(t + \frac{\pi}{2}\right) = \cos t$ and $\cos\left(t + \frac{\pi}{2}\right) = -\sin t$.
:::

::: proof
Rules (a) to (d) are the rules of @thm:uci-symmetry, and rule (e) is @prop:uci-quarter, with $180^\circ = \pi$ and $90^\circ = \frac{\pi}{2}$.
:::

Rule (a) says that the sine is an odd function (@def:eo-odd) and the cosine is an even function (@def:eo-even). Their domain, the set of all real numbers, is symmetric. Chapter 7 shows these facts on the graphs.

::: proposition prop:rad-turn (A turn moves the points along the circle)
The turn about $O$ through the angle $\varphi$ takes the point $P(t)$ to the point $P(t + \varphi)$, for all real numbers $t$ and $\varphi$.
:::

::: proof
The point $P(t)$ is where a point that starts at $A = (1, 0)$ stops after a turn through $t$. The turn through $\varphi$ takes $A$ to $P(\varphi)$. Do the two turns one after the other: first through $\varphi$, then through $t$. The point that starts at $A$ goes to $P(\varphi)$ and then a further distance $t$ along the circle, with the sign of $t$. In all, it travels the signed distance $\varphi + t$, so it stops at $P(t + \varphi)$. Turns about one centre commute, so the order of the two turns does not matter.
:::

## Values with a calculator

In radian mode a calculator gives $\sin 1 \approx 0.841$ and $\cos 1 \approx 0.540$. The angle 1 lies in the first quadrant, since $0 < 1 < \frac{\pi}{2} \approx 1.571$, so both values are positive. Before you use a calculator, find the quadrant. It tells you the signs.

::: example ex:rad-order (Which is largest?)
Put $\sin 1$, $\sin 2$ and $\sin 3$ in order without a calculator.

By rule (b), $\sin 2 = \sin(\pi - 2)$ and $\sin 3 = \sin(\pi - 3)$, where $\pi - 2 \approx 1.14$ and $\pi - 3 \approx 0.14$. The three numbers 0.14, 1 and 1.14 lie between 0 and $\frac{\pi}{2}$. There the sine increases, by @prop:rtt-increasing. So $\sin 3 < \sin 1 < \sin 2$. A calculator gives $0.141 < 0.841 < 0.909$.
:::

::: pitfall pit:rad-pi-180 (The number $\pi$ is not 180)
The angle $\pi$ is a half turn, and a half turn is $180^\circ$. But the number $\pi$ is about 3.14, not 180. So $\sin\pi = \sin 180^\circ = 0$, but $\sin 180$, the sine of 180 radians, is about $-0.801$. Write "$\pi = 180^\circ$" only with the degree sign.
:::

::: check chk:rad-real
1. Find the exact values: $\sin\frac{4\pi}{3}$, $\cos\frac{7\pi}{4}$, $\tan\left(-\frac{\pi}{6}\right)$, $\cos 5\pi$.
2. In which quadrant does $P(4)$ lie? Give the signs of $\sin 4$, $\cos 4$ and $\tan 4$.
3. Simplify $\sin(t + 4\pi) + \sin(-t)$ and $\cos(\pi - t) + \cos t$.
:::
