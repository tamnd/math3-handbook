---
title: Solutions
---

## Check yourself

::: answer chk:atr-arcsine
1. $\arcsin\frac{\sqrt3}{2} = \frac{\pi}{3}$, $\arcsin\left(-\frac12\right) = -\frac{\pi}{6}$ and $\arcsin(-1) = -\frac{\pi}{2}$.
2. $\sin(\arcsin 0.3) = 0.3$. Next, $\sin\frac{2\pi}{3} = \frac{\sqrt3}{2}$, so $\arcsin\left(\sin\frac{2\pi}{3}\right) = \frac{\pi}{3}$.
3. $\arcsin 0.25 \approx 14.48^\circ \approx 0.2527$.
:::

::: answer chk:atr-arccos-arctan
1. $\arccos\left(-\frac12\right) = \frac{2\pi}{3}$, $\arccos\frac{\sqrt2}{2} = \frac{\pi}{4}$ and $\arctan(-1) = -\frac{\pi}{4}$.
2. The arccosine is never negative. Since $\cos\left(-\frac{\pi}{3}\right) = \frac12$, the value is $\arccos\frac12 = \frac{\pi}{3}$.
3. The largest angle $C$ is opposite to the side 7. Then $\cos C = \frac{16 + 25 - 49}{2 \cdot 4 \cdot 5} = -0.2$, and $C = \arccos(-0.2) \approx 101.54^\circ$.
:::

::: answer chk:atr-rules
1. $\frac{\pi}{2}$, by @thm:atr-complement.
2. Let $a = \arccos\frac{5}{13}$. Then $\sin a = \frac{12}{13}$ and $\tan a = \frac{12}{5}$. Next, $\cos\left(\arctan\frac34\right) = \frac{1}{\sqrt{1 + 9/16}} = \frac45$.
3. Let $a = \arctan x$. Then $\cos 2a = 2\cos^2 a - 1 = \frac{2}{1 + x^2} - 1 = \frac{1 - x^2}{1 + x^2}$.
:::

::: answer chk:atr-sums
1. $\frac14 \cdot \frac35 = \frac{3}{20} < 1$, and $\frac{1/4 + 3/5}{1 - 3/20} = \frac{17/20}{17/20} = 1$. So the sum is $\arctan 1 = \frac{\pi}{4}$.
2. $\frac{1/2 + 1/4}{1 - 1/8} = \frac{3/4}{7/8} = \frac67$, so the sum is $\arctan\frac67$.
3. No, since $(-2)(-3) = 6 > 1$. The arctangent is odd, so the sum is $-(\arctan 2 + \arctan 3) = -\frac{3\pi}{4}$.
:::

## Exercises

::: solution exr:atr-values
(a) $\frac{\pi}{4}$ (b) $\frac{3\pi}{4}$ (c) $\frac{\pi}{6}$ (d) $-\frac{\pi}{3}$ (e) $\pi$ (f) $0$
:::

::: solution exr:atr-calculator
(a) $\arcsin 0.3 \approx 0.3047 \approx 17.46^\circ$, $\arccos(-0.8) \approx 2.4981 \approx 143.13^\circ$ and $\arctan 4 \approx 1.3258 \approx 75.96^\circ$.

(b) $x \approx 17.46^\circ$ and $x \approx 180^\circ - 17.46^\circ = 162.54^\circ$. The calculator gives only the first one.
:::

::: solution exr:atr-domain
(a) No, since $1.2 > 1$. (b) No, since $\sqrt2 > 1$. (c) Yes, since $\frac{\pi}{4} \approx 0.785$ lies in $[-1, 1]$. (d) Yes, the arctangent is defined for every real number.
:::

::: solution exr:atr-cancel
(a) $0.4$ (b) $\frac{\pi}{7}$ (c) $\frac{\pi}{7}$, since $\sin\frac{6\pi}{7} = \sin\frac{\pi}{7}$ (d) $\frac{\pi}{3}$ (e) $-\frac{\pi}{4}$, since $\tan\frac{3\pi}{4} = -1$
:::

::: solution exr:atr-compose
(a) $\frac{12}{13}$ (b) $\cos\left(\arcsin\frac35\right) = \frac45$, so the tangent is $\frac34$. (c) $\frac{1}{\sqrt5}$ (d) $\frac{-3/4}{\sqrt{1 + 9/16}} = -\frac35$
:::

::: solution exr:atr-ramp
(a) $\arctan\frac{1}{12} \approx 4.76^\circ$. (b) $\arctan 0.08 \approx 4.57^\circ$. (c) The cosine of the angle is $\frac{1.5}{4} = 0.375$, so the angle is $\arccos 0.375 \approx 67.98^\circ$.
:::

::: solution exr:atr-reciprocal-pair
Let $x > 0$ and $a = \arctan x$, so $0 < a < \frac{\pi}{2}$. Then $0 < \frac{\pi}{2} - a < \frac{\pi}{2}$ and
$$ \tan\left(\frac{\pi}{2} - a\right) = \frac{\cos a}{\sin a} = \frac{1}{\tan a} = \frac1x . $$
So $\frac{\pi}{2} - a = \arctan\frac1x$. For $x < 0$, apply this to $-x > 0$ and use that the arctangent is odd: $\arctan x + \arctan\frac1x = -\left(\arctan(-x) + \arctan\frac{1}{-x}\right) = -\frac{\pi}{2}$.
:::

::: solution exr:atr-double
(a) Let $a = \arcsin x$. Then $\cos 2a = 1 - 2\sin^2 a = 1 - 2x^2$.

(b) Let $a = \arctan x$. By @prop:atr-compositions, $\sin 2a = 2\sin a\cos a = 2 \cdot \frac{x}{\sqrt{1 + x^2}} \cdot \frac{1}{\sqrt{1 + x^2}} = \frac{2x}{1 + x^2}$.

(c) By @eq:dha-tan-double, $\tan 2a = \frac{2/3}{1 - 1/9} = \frac34$.
:::

::: solution exr:atr-two-sums
Since $\frac12 \cdot \frac15 < 1$, $\arctan\frac12 + \arctan\frac15 = \arctan\frac{7/10}{9/10} = \arctan\frac79$. Then $\frac79 \cdot \frac18 < 1$ and $\arctan\frac79 + \arctan\frac18 = \arctan\frac{65/72}{65/72} = \arctan 1 = \frac{\pi}{4}$.
:::

::: solution exr:atr-graph-sketch
(a) The graph of the arcsine stretched by 2 along the $x$ axis. Domain $[-2, 2]$, range $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$.

(b) Domain $[-1, 1]$, range $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. By @thm:atr-complement, $\arccos x - \frac{\pi}{2} = -\arcsin x$, so the graph is the graph of the arcsine reflected in the $x$ axis.

(c) The graph of the arctangent stretched by 2 along the $y$ axis. Domain $\mathbb{R}$, range $(-\pi, \pi)$, with the asymptotes $y = \pm\pi$.
:::

::: solution exr:atr-solve
(a) $x = \sin\frac{\pi}{3} = \frac{\sqrt3}{2}$. (b) $2x - 1 = \cos\frac{\pi}{3} = \frac12$, so $x = \frac34$. (c) $x = \tan 1.5 \approx 14.10$; this is allowed since $1.5 < \frac{\pi}{2}$. (d) No solution, since $2 > \frac{\pi}{2}$ and the arctangent takes only values less than $\frac{\pi}{2}$. (e) No solution, for the same reason.
:::

::: solution exr:atr-sin-sin
(a) For $\frac{\pi}{2} \le x \le \frac{3\pi}{2}$ we have $-\frac{\pi}{2} \le \pi - x \le \frac{\pi}{2}$, and $\sin(\pi - x) = \sin x$. So $\pi - x$ is the arcsine of $\sin x$.

(b) The graph goes up along $y = x$ from $\left(-\frac{\pi}{2}, -\frac{\pi}{2}\right)$ to $\left(\frac{\pi}{2}, \frac{\pi}{2}\right)$, down along $y = \pi - x$ to $\left(\frac{3\pi}{2}, -\frac{\pi}{2}\right)$, and up again along $y = x - 2\pi$. It is a zigzag of straight segments with the period $2\pi$.

(c) The graph is the segment of $y = x$ for $-1 \le x \le 1$. It is not defined outside $[-1, 1]$.
:::

::: solution exr:atr-arccos-arctan
Let $0 < x \le 1$ and $a = \arccos x$, so $0 \le a < \frac{\pi}{2}$. By @prop:atr-compositions, $\tan a = \frac{\sqrt{1 - x^2}}{x}$, and $a$ lies in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, so $a$ is the arctangent of this number.

For $-1 \le x < 0$ the angle $a$ lies in $\left(\frac{\pi}{2}, \pi\right]$. Then $a - \pi$ lies in $\left(-\frac{\pi}{2}, 0\right]$ and has the same tangent. So $\arccos x = \pi + \arctan\frac{\sqrt{1 - x^2}}{x}$.
:::

::: solution exr:atr-inclination
Slope 1: $\frac{\pi}{4} = 45^\circ$. Slope $-1$: $\pi - \frac{\pi}{4} = \frac{3\pi}{4} = 135^\circ$. Slope $\sqrt3$: $\frac{\pi}{3} = 60^\circ$. Slope $-2$: $\pi + \arctan(-2) \approx 2.0344 \approx 116.57^\circ$.
:::

::: hint exr:atr-three-squares-again
In (a), add $\arctan\frac12$ and $\arctan\frac13$ first. In (b), write $\arctan 2 = \frac{\pi}{2} - \arctan\frac12$.
:::

::: solution exr:atr-three-squares-again
(a) By @ex:atr-grid, $\arctan\frac12 + \arctan\frac13 = \frac{\pi}{4} = \arctan 1$. So the sum of the three is $\frac{\pi}{2}$.

(b) By @eq:atr-reciprocal, $\arctan 1 = \frac{\pi}{2} - \arctan 1$, $\arctan 2 = \frac{\pi}{2} - \arctan\frac12$ and $\arctan 3 = \frac{\pi}{2} - \arctan\frac13$. Add the three rules and use (a): the sum is $\frac{3\pi}{2} - \frac{\pi}{2} = \pi$.
:::

::: hint exr:atr-half-seventh
First find $2\arctan\frac12 = \arctan\frac12 + \arctan\frac12$ as one arctangent.
:::

::: solution exr:atr-half-seventh
Since $\frac12 \cdot \frac12 < 1$, $2\arctan\frac12 = \arctan\frac{1}{1 - 1/4} = \arctan\frac43$. Next, $\frac43 \cdot \left(-\frac17\right) < 1$, and the arctangent is odd, so
$$ \arctan\frac43 - \arctan\frac17 = \arctan\frac{4/3 - 1/7}{1 + 4/21} = \arctan\frac{25/21}{25/21} = \arctan 1 = \frac{\pi}{4} . $$
:::

::: hint exr:atr-one-seventh
By @exr:atr-double, $2\arctan\frac13 = \arctan\frac34$.
:::

::: solution exr:atr-one-seventh
By @thm:atr-arctan-sum with $\frac13 \cdot \frac13 < 1$, $2\arctan\frac13 = \arctan\frac{2/3}{8/9} = \arctan\frac34$. Then $\frac34 \cdot \frac17 < 1$ and
$$ \arctan\frac34 + \arctan\frac17 = \arctan\frac{3/4 + 1/7}{1 - 3/28} = \arctan\frac{25/28}{25/28} = \frac{\pi}{4} . $$
:::

::: hint exr:atr-arcsin-sum
Let $a = \arcsin\frac35$ and $b = \arcsin\frac{5}{13}$. Find $\sin(a + b)$ and $\cos(a + b)$.
:::

::: solution exr:atr-arcsin-sum
Both angles are acute, with $\cos a = \frac45$ and $\cos b = \frac{12}{13}$. By the addition formulas,
$$ \sin(a + b) = \frac35 \cdot \frac{12}{13} + \frac45 \cdot \frac{5}{13} = \frac{56}{65} , \qquad \cos(a + b) = \frac45 \cdot \frac{12}{13} - \frac35 \cdot \frac{5}{13} = \frac{33}{65} . $$
The angle $a + b$ lies in $(0, \pi)$ and its cosine is positive, so it lies in $\left(0, \frac{\pi}{2}\right)$. Thus $a + b$ is the arcsine of $\frac{56}{65}$.
:::

::: hint exr:atr-arctan-sum-cases
Follow the proof of @thm:atr-arctan-sum. Find the sign of $\cos(a + b)$.
:::

::: solution exr:atr-arctan-sum-cases
Let $a = \arctan x$ and $b = \arctan y$. Both lie in $\left(0, \frac{\pi}{2}\right)$, so $0 < a + b < \pi$. As in the proof of the theorem, $\cos(a + b) = \cos a \cos b\,(1 - xy)$.

(a) If $xy = 1$, then $\cos(a + b) = 0$, so $a + b = \frac{\pi}{2}$.

(b) If $xy > 1$, then $\cos(a + b) < 0$, so $\frac{\pi}{2} < a + b < \pi$. The angle $a + b - \pi$ lies in $\left(-\frac{\pi}{2}, 0\right)$ and has the same tangent $\frac{x + y}{1 - xy}$. So $a + b - \pi = \arctan\frac{x + y}{1 - xy}$.

(c) $\arctan 2 + \arctan 3 = \pi + \arctan(-1) = \frac{3\pi}{4}$.
:::

::: hint exr:atr-telescoping
In (a), use @thm:atr-arctan-sum with $x = \frac1n$ and $y = -\frac{1}{n + 1}$. In (b), write each term as a difference.
:::

::: solution exr:atr-telescoping
(a) Here $xy = -\frac{1}{n(n + 1)} < 1$, and
$$ \frac{\frac1n - \frac{1}{n + 1}}{1 + \frac{1}{n(n + 1)}} = \frac{\frac{1}{n(n + 1)}}{\frac{n(n + 1) + 1}{n(n + 1)}} = \frac{1}{n^2 + n + 1} . $$
(b) The terms are the values for $n = 1, 2, \ldots, N$. By (a), the sum is
$$ \left(\arctan 1 - \arctan\frac12\right) + \left(\arctan\frac12 - \arctan\frac13\right) + \cdots + \left(\arctan\frac1N - \arctan\frac{1}{N + 1}\right) . $$
All the middle terms cancel, and the sum is $\frac{\pi}{4} - \arctan\frac{1}{N + 1}$.

(c) When $N$ becomes large, $\frac{1}{N + 1}$ comes close to 0, and so does its arctangent. The sum comes close to $\frac{\pi}{4}$.
:::
