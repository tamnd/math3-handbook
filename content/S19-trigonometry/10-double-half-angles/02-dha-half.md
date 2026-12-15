---
title: Squares and half angles
---

The formula $\cos 2a = 2\cos^2 a - 1$ gives $\cos 2a$ from $\cos a$. Read backwards, it gives $\cos^2 a$ from $\cos 2a$. This turns a square into a first power, and it gives the cosine of half an angle.

## Power reduction

::: proposition prop:dha-power (Squares of the sine and the cosine)
For every angle $a$,
$$ \cos^2 a = \frac{1 + \cos 2a}{2} , \qquad \sin^2 a = \frac{1 - \cos 2a}{2} . $$ {#eq:dha-power}
:::

::: proof
Solve $\cos 2a = 2\cos^2 a - 1$ for $\cos^2 a$, and solve $\cos 2a = 1 - 2\sin^2 a$ for $\sin^2 a$.
:::

To replace a square of a sine or a cosine by the cosine of the double angle is called **power reduction**. It makes the graphs of $\cos^2 x$ and $\sin^2 x$ easy to draw. By @eq:dha-power, $\cos^2 x$ is the wave $\cos 2x$, made half as high and lifted by $\frac12$. So it is a wave of period $\pi$ between 0 and 1, as @fig:dha-squares shows.

::: figure fig:dha-squares {fig=s19-dha-squares width=1}
The graphs of $y = \cos^2 x$ and $y = \sin^2 x$. Both are waves of period $\pi$ about the dashed line $y = \frac12$. Their sum is 1 for every $x$.
:::

::: example ex:dha-fourth (A sum of fourth powers)
Find the largest and the smallest value of $\sin^4 x + \cos^4 x$.

The square of a sum gives $\left(\sin^2 x + \cos^2 x\right)^2 = \sin^4 x + \cos^4 x + 2\sin^2 x \cos^2 x$. The left side is 1, and $2\sin^2 x \cos^2 x = \frac12 \sin^2 2x$. By @eq:dha-power with $a = 2x$,
$$ \sin^4 x + \cos^4 x = 1 - \frac12 \sin^2 2x = 1 - \frac{1 - \cos 4x}{4} = \frac{3 + \cos 4x}{4} . $$
The value of $\cos 4x$ runs from $-1$ to 1. So the expression runs from $\frac12$ to 1. It is 1 at $x = 0$ and $\frac12$ at $x = \frac{\pi}{4}$.
:::

## Half angles

Now put $a = \frac{x}{2}$ in @eq:dha-power. Then $\cos^2 \frac{x}{2} = \frac{1 + \cos x}{2}$. To find $\cos\frac{x}{2}$ we take a square root, and we must choose its sign.

::: theorem thm:dha-half (The half angle formulas)
For every angle $x$,
$$ \cos\frac{x}{2} = \pm\sqrt{\frac{1 + \cos x}{2}} , \qquad \sin\frac{x}{2} = \pm\sqrt{\frac{1 - \cos x}{2}} . $$ {#eq:dha-half}
The sign is the sign of $\cos\frac{x}{2}$ or of $\sin\frac{x}{2}$. It depends on the quarter of the circle in which the angle $\frac{x}{2}$ lies.
:::

::: proof
By @eq:dha-power with $a = \frac{x}{2}$, the squares of the two sides are equal. Two numbers with equal squares are equal or opposite.
:::

These are the **half angle formulas**. They give exact values for half of each angle whose cosine we know.

::: example ex:dha-15 (The cosine of $15^\circ$ again)
The angle $15^\circ$ is half of $30^\circ$, and it is acute, so its cosine is positive:
$$ \cos 15^\circ = \sqrt{\frac{1 + \frac{\sqrt3}{2}}{2}} = \sqrt{\frac{2 + \sqrt3}{4}} = \frac{\sqrt{2 + \sqrt3}}{2} . $$
Chapter 2 (@prop:spa-fifteen) and Chapter 9 (@ex:afm-cos-15) found $\cos 15^\circ = \frac{\sqrt6 + \sqrt2}{4}$. The two numbers are equal: the square of $\frac{\sqrt6 + \sqrt2}{4}$ is $\frac{6 + 2\sqrt{12} + 2}{16} = \frac{2 + \sqrt3}{4}$, and both numbers are positive.
:::

::: example ex:dha-sign (Choosing the sign)
Let $\cos x = -\frac{7}{25}$ with $\pi < x < \frac{3\pi}{2}$. Find $\sin\frac{x}{2}$ and $\cos\frac{x}{2}$.

Halve the bounds: $\frac{\pi}{2} < \frac{x}{2} < \frac{3\pi}{4}$. So $\frac{x}{2}$ is in the second quarter, where the sine is positive and the cosine is negative:
$$ \sin\frac{x}{2} = \sqrt{\frac{1 + \frac{7}{25}}{2}} = \sqrt{\frac{16}{25}} = \frac45 , \qquad \cos\frac{x}{2} = -\sqrt{\frac{1 - \frac{7}{25}}{2}} = -\sqrt{\frac{9}{25}} = -\frac35 . $$
Check: $2\cos^2\frac{x}{2} - 1 = \frac{18}{25} - 1 = -\frac{7}{25}$.
:::

::: pitfall pit:dha-half-sign (The sign of a half angle)
The value of $\cos x$ does not decide the sign of $\cos\frac{x}{2}$. For $x = 60^\circ$ and for $x = 300^\circ$, $\cos x = \frac12$. But $\cos 30^\circ = \frac{\sqrt3}{2}$ and $\cos 150^\circ = -\frac{\sqrt3}{2}$. You need to know where $x$ is, not only its cosine.
:::

## The tangent of a half angle

For the tangent of half an angle there is a formula with no square root and no sign to choose.

::: proposition prop:dha-tan-half (The tangent of a half angle)
If $\cos\frac{x}{2} \ne 0$, then
$$ \tan\frac{x}{2} = \frac{\sin x}{1 + \cos x} . $$ {#eq:dha-tan-half}
If also $\sin x \ne 0$, then $\tan\frac{x}{2} = \frac{1 - \cos x}{\sin x}$.
:::

::: proof
Write $b = \frac{x}{2}$. By @eq:dha-double, $\sin x = 2\sin b \cos b$, $1 + \cos x = 2\cos^2 b$ and $1 - \cos x = 2\sin^2 b$. So
$$ \frac{\sin x}{1 + \cos x} = \frac{2\sin b \cos b}{2\cos^2 b} = \frac{\sin b}{\cos b} = \tan b , \qquad \frac{1 - \cos x}{\sin x} = \frac{2\sin^2 b}{2\sin b \cos b} = \tan b . $$
In the first quotient $\cos b \ne 0$, and in the second also $\sin b \ne 0$, since $\sin x \ne 0$.
:::

@fig:dha-half shows the first formula in the unit circle, for $0 < x < \pi$. Let $P$ be the point of the angle $x$ and let $A = (-1, 0)$. The triangle $AOP$ is isosceles, since $OA = OP = 1$. The angle $x$ at $O$ is an exterior angle of this triangle, so it is the sum of the two equal angles at $A$ and $P$. So the segment $AP$ makes the angle $\frac{x}{2}$ with the $x$-axis. Its slope is the height $\sin x$ over the run $1 + \cos x$. This is the construction of @lem:spa-half in Chapter 2, now placed in the unit circle, where it works also for angles larger than $90^\circ$.

::: figure fig:dha-half {fig=s19-dha-half width=0.7}
The point $P$ of the angle $x$ and the point $A = (-1, 0)$. The segment $AP$ makes the angle $\frac{x}{2}$ with the $x$-axis. In the right triangle $AHP$, the legs are $AH = 1 + \cos x$ and $PH = \sin x$.
:::

::: example ex:dha-tan-15 (Two tangents)
With $x = 30^\circ$ and the second formula, $\tan 15^\circ = \frac{1 - \frac{\sqrt3}{2}}{\frac12} = 2 - \sqrt3 \approx 0.268$. With $x = 45^\circ$, $\tan 22.5^\circ = \frac{1 - \frac{\sqrt2}{2}}{\frac{\sqrt2}{2}} = \sqrt2 - 1 \approx 0.414$. Both agree with Chapter 2 (@eq:spa-tan-22), and here no triangle had to be drawn.
:::

::: check chk:dha-half
1. Write $\sin^2 3x$ and $\cos^2\frac{x}{2}$ with first powers of cosines.
2. Find $\sin 22.5^\circ$ and $\cos 22.5^\circ$ exactly.
3. Let $\cos x = \frac{1}{9}$ with $\frac{3\pi}{2} < x < 2\pi$. Find $\sin\frac{x}{2}$ and $\cos\frac{x}{2}$.
:::
