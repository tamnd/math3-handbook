---
title: "The Pythagorean identity"
---

The sine and the cosine of the same number are not independent. If you know one of them, you know the other up to its sign. In this section we prove the equation that links them, and two equations that follow from it.

## Sine and cosine together

::: theorem thm:idn-pythagorean (The Pythagorean identity)
For every real number $t$,
$$ \sin^2 t + \cos^2 t = 1 . $$ {#eq:idn-pythagorean}
:::

::: proof
By @def:rad-trig, the point $P(t) = (\cos t, \sin t)$ lies on the unit circle. So its distance from $O = (0, 0)$ is 1. By the distance formula @eq:pyt-distance,
$$ 1 = OP(t) = \sqrt{(\cos t - 0)^2 + (\sin t - 0)^2} = \sqrt{\cos^2 t + \sin^2 t} . $$
Square both sides.
:::

The equation @eq:idn-pythagorean is the **Pythagorean identity**. Its name comes from the proof. The distance formula is the theorem of Pythagoras for the right triangle in @fig:idn-opening, with the legs $|\cos t|$ and $|\sin t|$ and the hypotenuse 1. For $0 < t < \frac{\pi}{2}$ it is part (c) of @prop:rtt-basic. Now it holds for every real number. In degrees it reads $\sin^2\theta + \cos^2\theta = 1$ for every angle $\theta$.

::: example ex:idn-check (A check with exact values)
For $t = \frac{5\pi}{6}$, $\sin t = \frac12$ and $\cos t = -\frac{\sqrt3}{2}$. Then $\sin^2 t + \cos^2 t = \frac14 + \frac34 = 1$. The minus sign of the cosine does not matter, because the square of a negative number is positive.
:::

Three forms of the identity are useful:
$$ \sin^2 t = 1 - \cos^2 t, \qquad \cos^2 t = 1 - \sin^2 t, \qquad (1 - \cos t)(1 + \cos t) = \sin^2 t . $$
The third form uses the difference of two squares @thm:sp-difference-squares: $(1 - \cos t)(1 + \cos t) = 1 - \cos^2 t$.

## The tangent

Divide the identity by $\cos^2 t$. This is allowed where $\cos t \ne 0$, that is, where $\tan t$ is defined.

::: corollary cor:idn-tangent (The tangent and the cosine)
For every real number $t$ with $\cos t \ne 0$,
$$ 1 + \tan^2 t = \frac{1}{\cos^2 t} . $$ {#eq:idn-tangent}
:::

::: proof
Divide both sides of @eq:idn-pythagorean by $\cos^2 t$:
$$ \frac{\sin^2 t}{\cos^2 t} + 1 = \frac{1}{\cos^2 t} . $$
The first term is $\left(\frac{\sin t}{\cos t}\right)^2 = \tan^2 t$.
:::

So a large tangent goes with a small cosine. For example, $\tan t = 3$ gives $\cos^2 t = \frac{1}{10}$, and $|\cos t| = \frac{1}{\sqrt{10}} \approx 0.316$. In the same way, dividing by $\sin^2 t$ where $\sin t \ne 0$ gives
$$ \frac{1}{\tan^2 t} + 1 = \frac{1}{\sin^2 t} \quad \text{where } \sin t \ne 0 \text{ and } \cos t \ne 0 . $$

## Every point of the circle

The Pythagorean identity says that the point $(\cos t, \sin t)$ lies on the unit circle. The converse is true too: every point of the unit circle has this form.

::: proposition prop:idn-converse (Two numbers with squares summing to 1)
Let $a$ and $b$ be numbers with $a^2 + b^2 = 1$. Then there is a number $t$ with $\cos t = a$ and $\sin t = b$. There is exactly one such $t$ with $0 \le t < 2\pi$.
:::

::: proof
The point $Q = (a, b)$ has the distance $\sqrt{a^2 + b^2} = 1$ from $O$, so it lies on the unit circle. Let $t$ be the length of the arc from $(1, 0)$ to $Q$, going counterclockwise. Then $0 \le t < 2\pi$ and $P(t) = Q$, so $\cos t = a$ and $\sin t = b$. Two numbers in $[0, 2\pi)$ have different points on the circle, as they are not coterminal. So $t$ is unique in this interval.
:::

For example, $\left(\frac35\right)^2 + \left(\frac45\right)^2 = 1$. So there is a number $t$ with $\cos t = \frac35$ and $\sin t = \frac45$. It lies between 0 and $\frac{\pi}{2}$, and a calculator gives $t \approx 0.927$. Every Pythagorean triple $a^2 + b^2 = c^2$ gives such a point $\left(\frac{a}{c}, \frac{b}{c}\right)$.

::: example ex:idn-sum-abs (A lower bound)
Prove that $|\sin t| + |\cos t| \ge 1$ for every $t$.

Both sides are positive or zero, so it is enough to compare their squares. By @eq:idn-pythagorean,
$$ \big(|\sin t| + |\cos t|\big)^2 = \sin^2 t + 2|\sin t \cos t| + \cos^2 t = 1 + 2|\sin t\cos t| \ge 1 . $$
Equality holds exactly when $\sin t = 0$ or $\cos t = 0$, that is, at the multiples of $\frac{\pi}{2}$.
:::

::: check chk:idn-pythagorean
1. Check the Pythagorean identity for $t = \frac{4\pi}{3}$ with exact values.
2. Find $\cos^2 t$ when $\tan t = \frac12$.
3. Is there a number $t$ with $\sin t = 0.6$ and $\cos t = 0.7$? Give a reason.
:::
