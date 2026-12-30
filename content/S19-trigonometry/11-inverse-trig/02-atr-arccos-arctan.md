---
title: The arccosine and the arctangent
---

For the cosine and the tangent we use the same method. The only question is which part of the domain to keep.

## The arccosine

The cosine is not increasing on $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$: it takes the value $\frac12$ at $-\frac{\pi}{3}$ and at $\frac{\pi}{3}$. On $[0, \pi]$, the cosine decreases from 1 to $-1$ (@exr:wav-cos-decreasing). So it takes each value of $[-1, 1]$ exactly once there.

::: definition def:atr-arccosine (Arccosine)
Let $y$ be a number with $-1 \le y \le 1$. The **arccosine** of $y$, written $\arccos y$, is the angle $x$ with
$$ 0 \le x \le \pi \qquad \text{and} \qquad \cos x = y . $$
The function $\arccos$ has the domain $[-1, 1]$ and the range $[0, \pi]$.
:::

The angle $\arccos y$ is the principal value of the solutions of $\cos x = y$. Its graph is @fig:atr-graphs (a).

::: example ex:atr-arccos (Values of the arccosine)
$\arccos\frac12 = \frac{\pi}{3}$ and $\arccos 0 = \frac{\pi}{2}$. Also $\arccos\left(-\frac{\sqrt3}{2}\right) = \frac{5\pi}{6}$, since $\frac{5\pi}{6}$ is in $[0, \pi]$ and its cosine is $-\frac{\sqrt3}{2}$. The arccosine of a negative number is larger than $\frac{\pi}{2}$. It is never a negative angle.
:::

This is why a calculator finds an obtuse angle of a triangle with the cosine, and not with the sine. The law of cosines of Chapter 4 gives the cosine of an angle of a triangle, and the arccosine of it is the angle, acute or obtuse. The sine of an obtuse angle is the sine of an acute angle too, and so the arcsine cannot tell them apart.

::: proposition prop:atr-arccos-neg (The arccosine of a negative number)
For every $y$ in $[-1, 1]$, $\arccos(-y) = \pi - \arccos y$.
:::

::: proof
Let $x = \arccos y$, with $0 \le x \le \pi$. Then $0 \le \pi - x \le \pi$, and $\cos(\pi - x) = -\cos x = -y$ (@thm:uci-symmetry). So $\pi - x$ is the arccosine of $-y$.
:::

## The arctangent

The tangent increases on the open interval $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ and takes every real value there, by @thm:wav-tangent of Chapter 7. So every real number is the tangent of exactly one angle in this interval.

::: definition def:atr-arctan (Arctangent)
Let $y$ be a real number. The arctangent of $y$, written $\arctan y$, is the angle $x$ with
$$ -\frac{\pi}{2} < x < \frac{\pi}{2} \qquad \text{and} \qquad \tan x = y . $$
The function $\arctan$ has the domain $\mathbb{R}$ and the range $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$.
:::

The graph of the arctangent is @fig:atr-graphs (b). The vertical asymptotes of the tangent become the horizontal lines $y = \pm\frac{\pi}{2}$. The arctangent comes closer and closer to them, but it never reaches them. The arctangent is odd, as the arcsine is: $\arctan(-y) = -\arctan y$.

::: figure fig:atr-graphs {fig=s19-atr-graphs width=1}
(a) The graph of $y = \arccos x$. It decreases from $\pi$ at $x = -1$ to 0 at $x = 1$. (b) The graph of $y = \arctan x$. It increases and stays between the dashed lines $y = -\frac{\pi}{2}$ and $y = \frac{\pi}{2}$.
:::

::: example ex:atr-arctan (Values of the arctangent)
$\arctan 1 = \frac{\pi}{4}$, $\arctan\sqrt3 = \frac{\pi}{3}$ and $\arctan\left(-\frac{1}{\sqrt3}\right) = -\frac{\pi}{6}$. With a calculator, $\arctan 100 \approx 1.5608$, a little less than $\frac{\pi}{2} \approx 1.5708$.
:::

::: example ex:atr-slope (The angle of a road)
A road sign says that a road rises 12 m on each 100 m of horizontal distance. The slope is $0.12$, so the road makes the angle $\arctan 0.12 \approx 6.84^\circ$ with the horizontal. For a line with the slope $m$, Chapter 5 gives the angle of inclination $\alpha$ with $\tan\alpha = m$ (@prop:uci-slope). For $m \ge 0$ this angle is $\arctan m$. For $m < 0$ it is $\pi + \arctan m$, since the angle of inclination lies in $[0, \pi)$.
:::

::: check chk:atr-arccos-arctan
1. Find $\arccos\left(-\frac12\right)$, $\arccos\frac{\sqrt2}{2}$ and $\arctan(-1)$.
2. Why is $\arccos\left(\cos\left(-\frac{\pi}{3}\right)\right)$ not equal to $-\frac{\pi}{3}$? Find its value.
3. A triangle has the sides 4, 5 and 7. Find its largest angle with the law of cosines and the arccosine.
:::
