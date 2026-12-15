---
title: "One value gives the others"
---

Suppose we know $\sin t = \frac35$. The Pythagorean identity gives $\cos^2 t = 1 - \frac{9}{25} = \frac{16}{25}$, so $\cos t$ is $\frac45$ or $-\frac45$. One value does not fix the other, as @fig:idn-quadrants (a) shows: two points of the unit circle have the height $\frac35$. The quadrant of $t$ decides which one is $P(t)$.

::: figure fig:idn-quadrants {fig=s19-idn-quadrants width=0.95}
(a) The two points of the unit circle with the sine $\frac35$. (b) The two points where the line $y = 2x$ meets the unit circle; both give the tangent 2.
:::

## From the sine or the cosine

::: proposition prop:idn-from-sine (The cosine from the sine)
For every real number $t$,
$$ \cos t = \sqrt{1 - \sin^2 t} \quad \text{if } \cos t \ge 0, \qquad \cos t = -\sqrt{1 - \sin^2 t} \quad \text{if } \cos t < 0 . $$
In the same way, $\sin t = \pm\sqrt{1 - \cos^2 t}$, with the sign of $\sin t$.
:::

::: proof
By @eq:idn-pythagorean, $\cos^2 t = 1 - \sin^2 t$. For a number $c$, $\sqrt{c^2} = |c|$. So $|\cos t| = \sqrt{1 - \sin^2 t}$, and $\cos t$ is this root with the sign of $\cos t$.
:::

The sign of $\cos t$ comes from the quadrant: the cosine is positive in the first and the fourth quadrant, and negative in the second and the third. The sine is positive in the first and the second quadrant.

::: example ex:idn-from-sine (From the sine)
Let $\sin t = \frac35$ with $\frac{\pi}{2} < t < \pi$. Find $\cos t$ and $\tan t$.

The point $P(t)$ lies in the second quadrant, so $\cos t < 0$. Thus $\cos t = -\sqrt{1 - \frac{9}{25}} = -\frac45$, and $\tan t = \frac{3/5}{-4/5} = -\frac34$.
:::

::: example ex:idn-from-cosine (From the cosine)
Let $\cos t = -\frac{5}{13}$ with $\pi < t < \frac{3\pi}{2}$. Find $\sin t$ and $\tan t$.

In the third quadrant the sine is negative. So $\sin t = -\sqrt{1 - \frac{25}{169}} = -\sqrt{\frac{144}{169}} = -\frac{12}{13}$, and $\tan t = \frac{-12/13}{-5/13} = \frac{12}{5}$. The tangent is positive in the third quadrant, as it should be.
:::

There is also a quick method with a triangle. Draw a right triangle with the acute angle $\alpha$ and $\cos\alpha = \frac{5}{13}$: the adjacent side 5, the hypotenuse 13, and the opposite side $\sqrt{169 - 25} = 12$. Then $\sin\alpha = \frac{12}{13}$ and $\tan\alpha = \frac{12}{5}$ by @def:rtt-trig. The angle $\alpha$ is the reference angle of $t$, and the signs come from the quadrant.

## From the tangent

::: proposition prop:idn-from-tan (The sine and the cosine from the tangent)
Let $t$ be a real number with $\cos t \ne 0$, and let $m = \tan t$. Then
$$ \cos^2 t = \frac{1}{1 + m^2}, \qquad \sin^2 t = \frac{m^2}{1 + m^2}, \qquad \sin t = m\cos t . $$
:::

::: proof
The first equation is @eq:idn-tangent. The third is the definition $\tan t = \frac{\sin t}{\cos t}$. Square it and use the first: $\sin^2 t = m^2\cos^2 t = \frac{m^2}{1 + m^2}$.
:::

The tangent repeats with the period $\pi$, and $P(t)$ and $P(t + \pi)$ are opposite points of the circle. So the tangent fixes $P(t)$ only up to this choice, as in @fig:idn-quadrants (b). The quadrant decides again.

::: example ex:idn-from-tan (From the tangent)
Let $\tan t = 2$ with $\pi < t < \frac{3\pi}{2}$. Find $\sin t$ and $\cos t$.

By @prop:idn-from-tan, $\cos^2 t = \frac{1}{5}$. In the third quadrant $\cos t < 0$, so $\cos t = -\frac{1}{\sqrt5} = -\frac{\sqrt5}{5}$. Then $\sin t = 2\cos t = -\frac{2\sqrt5}{5}$. Check: $\frac15 + \frac45 = 1$.
:::

::: example ex:idn-letters (All values in terms of the sine)
Let $0 < t < \frac{\pi}{2}$ and $s = \sin t$. Write $\cos t$ and $\tan t$ in terms of $s$.

In the first quadrant all values are positive, so $\cos t = \sqrt{1 - s^2}$ and $\tan t = \frac{s}{\sqrt{1 - s^2}}$. For $s = \frac12$ this gives $\cos t = \frac{\sqrt3}{2}$ and $\tan t = \frac{1}{\sqrt3}$, the values of $\frac{\pi}{6}$.
:::

::: pitfall pit:idn-root (The root of a square)
$\sqrt{\cos^2 t}$ is $|\cos t|$, not $\cos t$. For $t = \pi$, $\sqrt{\cos^2\pi} = \sqrt{1} = 1$, but $\cos\pi = -1$. Whenever you take a square root, decide the sign separately, from the quadrant.
:::

::: check chk:idn-one-value
1. Let $\cos t = \frac{8}{17}$ with $\frac{3\pi}{2} < t < 2\pi$. Find $\sin t$ and $\tan t$.
2. Let $\tan t = -\frac34$ with $\frac{\pi}{2} < t < \pi$. Find $\sin t$ and $\cos t$.
3. Let $\sin t = -1$. What is $\cos t$? Is $\tan t$ defined?
:::
