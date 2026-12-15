---
title: The four formulas
---

With the formula for $\cos(a - b)$ in hand, the other formulas need only a few lines each. We replace $b$ by $-b$, or an angle by its complement, and use the symmetries of @prop:afm-even-complement.

## The sine is odd

We first need the rule for $\sin(-x)$. Chapter 5 found it from a mirror in the $x$-axis. Here it follows from the formula.

::: proposition prop:afm-sine-odd (The sine is odd)
For every angle $x$, $\sin(-x) = -\sin x$.
:::

::: proof
By @prop:afm-even-complement (b) with $-x$ in place of $x$, $\sin(-x) = \cos\left(\frac{\pi}{2} + x\right) = \cos\left(x - \left(-\frac{\pi}{2}\right)\right)$. By @eq:afm-cos-difference this is $\cos x \cos\left(-\frac{\pi}{2}\right) + \sin x \sin\left(-\frac{\pi}{2}\right)$. The angle $-\frac{\pi}{2}$ has the point $(0, -1)$, so $\cos\left(-\frac{\pi}{2}\right) = 0$ and $\sin\left(-\frac{\pi}{2}\right) = -1$. So $\sin(-x) = -\sin x$.
:::

## The formulas

::: theorem thm:afm-addition (The addition formulas)
For all angles $a$ and $b$,
$$ \begin{aligned} \cos(a + b) &= \cos a \cos b - \sin a \sin b , \\ \cos(a - b) &= \cos a \cos b + \sin a \sin b , \\ \sin(a + b) &= \sin a \cos b + \cos a \sin b , \\ \sin(a - b) &= \sin a \cos b - \cos a \sin b . \end{aligned} $$ {#eq:afm-addition}
:::

::: proof
The second line is @thm:afm-cos-difference. For the first line, write $a + b = a - (-b)$ and use the second line with $-b$:
$$ \cos(a + b) = \cos a \cos(-b) + \sin a \sin(-b) = \cos a \cos b - \sin a \sin b , $$
by @prop:afm-even-complement (a) and @prop:afm-sine-odd. For the third line, use @prop:afm-even-complement (b) twice:
$$ \sin(a + b) = \cos\left(\left(\tfrac{\pi}{2} - a\right) - b\right) = \cos\left(\tfrac{\pi}{2} - a\right)\cos b + \sin\left(\tfrac{\pi}{2} - a\right)\sin b = \sin a \cos b + \cos a \sin b . $$
For the last line, use the third line with $-b$ in place of $b$, and the two symmetries again.
:::

The four formulas are the **addition formulas**. Learn them in pairs. The cosine formulas keep the cosines together and the sines together, and the sign in the middle is the opposite of the sign in the angle. The sine formulas mix a sine with a cosine, and the sign in the middle is the sign in the angle.

::: example ex:afm-sin-75 (The sine of $75^\circ$)
By the third formula,
$$ \sin 75^\circ = \sin 45^\circ \cos 30^\circ + \cos 45^\circ \sin 30^\circ = \frac{\sqrt2}{2} \cdot \frac{\sqrt3}{2} + \frac{\sqrt2}{2} \cdot \frac12 = \frac{\sqrt6 + \sqrt2}{4} \approx 0.966 . $$
This is the same number as $\cos 15^\circ$ in @ex:afm-cos-15, as it must be, since $75^\circ$ and $15^\circ$ are complements. The question of the opening has its answer.
:::

::: example ex:afm-shift-pi (Shifts by $\pi$ and by $\frac{\pi}{2}$)
For every $x$,
$$ \sin(x + \pi) = \sin x \cos\pi + \cos x \sin\pi = -\sin x , \qquad \cos\left(x + \tfrac{\pi}{2}\right) = \cos x \cdot 0 - \sin x \cdot 1 = -\sin x . $$
The second rule says that the graph of the cosine, moved $\frac{\pi}{2}$ to the left, is the graph of the sine reflected in the $x$-axis. You can check it on the graphs of Chapter 7.
:::

::: example ex:afm-from-values (A sum from given values)
Let $a$ and $b$ be acute angles with $\sin a = \frac35$ and $\cos b = \frac{5}{13}$. Find $\sin(a + b)$ and $\cos(a + b)$.

For an acute angle the sine and the cosine are positive. So $\cos a = \sqrt{1 - \frac{9}{25}} = \frac45$ and $\sin b = \sqrt{1 - \frac{25}{169}} = \frac{12}{13}$. Then
$$ \sin(a + b) = \frac35 \cdot \frac{5}{13} + \frac45 \cdot \frac{12}{13} = \frac{63}{65} , \qquad \cos(a + b) = \frac45 \cdot \frac{5}{13} - \frac35 \cdot \frac{12}{13} = -\frac{16}{65} . $$
The cosine is negative, so $a + b$ is larger than $90^\circ$. Check: $\left(\frac{63}{65}\right)^2 + \left(\frac{16}{65}\right)^2 = \frac{3969 + 256}{4225} = 1$.
:::

## A picture for acute angles

The proof above holds for all angles. For two acute angles with an acute sum, there is also a picture that shows the formula for $\sin(a + b)$ at once. It is in @fig:afm-rectangle.

::: figure fig:afm-rectangle {fig=s19-afm-rectangle width=0.8}
A right triangle $OPQ$ with the hypotenuse $OQ = 1$ and the angle $b$ at $O$ sits on a right triangle $ORP$ with the angle $a$ at $O$. Then $OP = \cos b$ and $PQ = \sin b$. The height of $Q$ is $\sin(a + b)$, and it is the sum of the two heights $\sin a \cos b$ and $\cos a \sin b$.
:::

In the triangle $OPQ$, $OP = \cos b$ and $PQ = \sin b$. The point $P$ has the height $OP \sin a = \sin a \cos b$. The segment $PQ$ makes the angle $a$ with the vertical, because $PQ$ is perpendicular to $OP$ and the vertical is perpendicular to the $x$-axis. So $Q$ is higher than $P$ by $PQ \cos a = \cos a \sin b$. The height of $Q$ is $\sin(a + b)$, since $OQ = 1$ and $OQ$ makes the angle $a + b$ with the $x$-axis. This gives the formula again.

::: check chk:afm-sum
1. Find $\cos 75^\circ$ and $\sin 15^\circ$ exactly.
2. Simplify $\sin 50^\circ \cos 10^\circ + \cos 50^\circ \sin 10^\circ$ and $\cos 80^\circ \cos 20^\circ + \sin 80^\circ \sin 20^\circ$.
3. Show that $\sin\left(x + \frac{\pi}{2}\right) = \cos x$ and $\cos(x + \pi) = -\cos x$.
:::
