---
title: The cosine of a difference
---

Take the angles $a = 90^\circ$ and $b = 30^\circ$. Then $\cos(a - b) = \cos 60^\circ = \frac12$. But $\cos 90^\circ - \cos 30^\circ = 0 - \frac{\sqrt3}{2}$, which is negative. So the cosine of a difference is not the difference of the cosines. In this section we find the true rule.

## Two chords of the same length

Let $a$ and $b$ be any two angles. On the unit circle, the angle $a$ has the point $P = (\cos a, \sin a)$, and the angle $b$ has the point $Q = (\cos b, \sin b)$. The chord $PQ$ joins them. Its length depends only on the angle $a - b$ between the rays $OP$ and $OQ$, and not on where the two points are on the circle. @fig:afm-chords shows the idea.

::: figure fig:afm-chords {fig=s19-afm-chords width=1}
(a) The points $P$ of the angle $a$ and $Q$ of the angle $b$, with the chord $PQ$. (b) The turn through $-b$ about $O$ takes $Q$ to $A = (1, 0)$ and $P$ to the point $P'$ of the angle $a - b$. The two chords have the same length.
:::

Turn the whole picture about the origin $O$ through the angle $-b$. By Chapter 5, the turn takes the point of $b$ to the point of $b - b = 0$, which is $A = (1, 0)$. It takes the point of $a$ to the point of $a - b$, which is $P' = \left(\cos(a - b), \sin(a - b)\right)$. A turn is a rigid motion, so it keeps distances (@def:mov-rigid). So the chord $PQ$ and the chord $P'A$ have the same length.

::: theorem thm:afm-cos-difference (The cosine of a difference)
For all angles $a$ and $b$,
$$ \cos(a - b) = \cos a \cos b + \sin a \sin b . $$ {#eq:afm-cos-difference}
:::

::: proof
We compute $PQ^2$ and $P'A^2$ with the distance formula @eq:pyt-distance. First,
$$ PQ^2 = (\cos a - \cos b)^2 + (\sin a - \sin b)^2 . $$
Expand the two squares:
$$ PQ^2 = \cos^2 a + \sin^2 a + \cos^2 b + \sin^2 b - 2\cos a \cos b - 2\sin a \sin b . $$
By Chapter 8, $\cos^2 a + \sin^2 a = 1$ and $\cos^2 b + \sin^2 b = 1$. So
$$ PQ^2 = 2 - 2(\cos a \cos b + \sin a \sin b) . $$
In the same way, with $c = a - b$,
$$ P'A^2 = (\cos c - 1)^2 + (\sin c - 0)^2 = \cos^2 c + \sin^2 c - 2\cos c + 1 = 2 - 2\cos c . $$
The two chords have the same length, so $PQ^2 = P'A^2$. This gives $2 - 2(\cos a \cos b + \sin a \sin b) = 2 - 2\cos(a - b)$. Subtract 2 from both sides and divide by $-2$.
:::

The proof does not look at the quadrants of $a$ and $b$, and it does not need $a > b$. It holds for all angles, in degrees or in radians, because the turn and the distance formula do not care about the size of the angles. If $P = Q$, both chords have the length 0, and the formula gives $\cos 0 = \cos^2 a + \sin^2 a = 1$, which is true.

## First uses

::: example ex:afm-cos-15 (The cosine of $15^\circ$)
Since $15^\circ = 45^\circ - 30^\circ$, @thm:afm-cos-difference gives
$$ \cos 15^\circ = \cos 45^\circ \cos 30^\circ + \sin 45^\circ \sin 30^\circ = \frac{\sqrt2}{2} \cdot \frac{\sqrt3}{2} + \frac{\sqrt2}{2} \cdot \frac12 = \frac{\sqrt6 + \sqrt2}{4} . $$
A calculator in degree mode gives $\cos 15^\circ \approx 0.9659$, and $\frac{\sqrt6 + \sqrt2}{4} \approx \frac{2.4495 + 1.4142}{4} \approx 0.9659$.
:::

The formula also gives back the symmetries of Chapter 5. We use the values $\cos 0 = 1$, $\sin 0 = 0$, $\cos\frac{\pi}{2} = 0$ and $\sin\frac{\pi}{2} = 1$, which come from the points $(1, 0)$ and $(0, 1)$.

::: proposition prop:afm-even-complement (Two symmetries from the formula)
For every angle $x$,

(a) $\cos(-x) = \cos x$;

(b) $\cos\left(\frac{\pi}{2} - x\right) = \sin x$ and $\sin\left(\frac{\pi}{2} - x\right) = \cos x$.
:::

::: proof
(a) Put $a = 0$ and $b = x$ in @eq:afm-cos-difference: $\cos(0 - x) = \cos 0 \cos x + \sin 0 \sin x = \cos x$.

(b) Put $a = \frac{\pi}{2}$ and $b = x$: $\cos\left(\frac{\pi}{2} - x\right) = 0 \cdot \cos x + 1 \cdot \sin x = \sin x$. This holds for every $x$, so it holds for $\frac{\pi}{2} - x$ in place of $x$: $\cos\left(\frac{\pi}{2} - \left(\frac{\pi}{2} - x\right)\right) = \sin\left(\frac{\pi}{2} - x\right)$. The left side is $\cos x$.
:::

For acute angles, part (b) is the rule of Chapter 1: the sine of an angle is the cosine of its complement. Now it holds for all angles.

::: pitfall pit:afm-open-bracket (The sine is not a bracket)
It is wrong to write $\sin(a + b) = \sin a + \sin b$ or $\cos(a - b) = \cos a - \cos b$. The sine and the cosine are functions, not numbers that multiply a bracket. Test any rule of this kind with two angles whose values you know. For $a = b = 45^\circ$, $\sin(a + b) = \sin 90^\circ = 1$, but $\sin a + \sin b = \sqrt2 \approx 1.41$.
:::

::: check chk:afm-difference
1. Find $\cos 15^\circ$ again, now from $15^\circ = 60^\circ - 45^\circ$.
2. Use @eq:afm-cos-difference to show that $\cos(x - \pi) = -\cos x$ for every $x$.
3. Let $a = 100^\circ$ and $b = 40^\circ$. Check @eq:afm-cos-difference with a calculator.
:::
