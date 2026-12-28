---
title: Rules for the inverse functions
---

The inverse functions obey rules that come from the rules of the sine, the cosine and the tangent. In this section we prove two of them and learn to simplify expressions such as $\cos(\arcsin x)$.

## The arcsine and the arccosine together

For $x = \frac12$ we have $\arcsin\frac12 = \frac{\pi}{6}$ and $\arccos\frac12 = \frac{\pi}{3}$. The sum is $\frac{\pi}{2}$. This is true for every $x$.

::: theorem thm:atr-complement (Complementary angles)
For every $x$ in $[-1, 1]$,
$$ \arcsin x + \arccos x = \frac{\pi}{2} . $$ {#eq:atr-complement}
:::

::: proof
Let $a = \arcsin x$, so $-\frac{\pi}{2} \le a \le \frac{\pi}{2}$ and $\sin a = x$. Then $0 \le \frac{\pi}{2} - a \le \pi$, and $\cos\left(\frac{\pi}{2} - a\right) = \sin a = x$ by @thm:uci-symmetry. So $\frac{\pi}{2} - a$ is the angle in $[0, \pi]$ whose cosine is $x$. That is, $\arccos x = \frac{\pi}{2} - a$.
:::

For $0 < x < 1$ the rule has a picture. In a right triangle the two acute angles add to $\frac{\pi}{2}$. The sine of one is the cosine of the other.

## A triangle for compositions

How do we find $\cos(\arcsin x)$? Let $\theta = \arcsin x$, so $\sin\theta = x$. For $0 < x < 1$, draw a right triangle with the hypotenuse 1 and the leg $x$ opposite to the angle $\theta$, as in @fig:atr-triangle. By the theorem of Pythagoras the other leg is $\sqrt{1 - x^2}$.

::: figure fig:atr-triangle {fig=s19-atr-triangle width=0.5}
The angle $\theta = \arcsin x$ in a right triangle with the hypotenuse 1. The opposite leg is $x$, and the adjacent leg is $\sqrt{1 - x^2}$.
:::

From the triangle we read
$$ \cos(\arcsin x) = \sqrt{1 - x^2} , \qquad \tan(\arcsin x) = \frac{x}{\sqrt{1 - x^2}} . $$ {#eq:atr-cos-arcsin}

The triangle shows only the case $0 < x < 1$. The first rule holds for every $x$ in $[-1, 1]$. The proof: $\cos^2\theta = 1 - \sin^2\theta = 1 - x^2$ by the rule $\sin^2\theta + \cos^2\theta = 1$ of Chapter 8. Since $\theta$ lies in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, $\cos\theta \ge 0$, and so we take the positive root. The second rule holds for $-1 < x < 1$.

::: proposition prop:atr-compositions (Compositions)
$$ \begin{aligned} \sin(\arccos x) &= \sqrt{1 - x^2} \quad (-1 \le x \le 1), \\ \cos(\arctan x) &= \frac{1}{\sqrt{1 + x^2}} , \\ \sin(\arctan x) &= \frac{x}{\sqrt{1 + x^2}} . \end{aligned} $$
:::

::: proof
Let $\phi = \arccos x$. Then $\sin^2\phi = 1 - x^2$, and $\sin\phi \ge 0$ since $0 \le \phi \le \pi$. This gives the first rule.

Let $\theta = \arctan x$, with $-\frac{\pi}{2} < \theta < \frac{\pi}{2}$, so $\cos\theta > 0$. Divide $\sin^2\theta + \cos^2\theta = 1$ by $\cos^2\theta$ to get $\tan^2\theta + 1 = \frac{1}{\cos^2\theta}$. So $\cos^2\theta = \frac{1}{1 + x^2}$ and $\cos\theta = \frac{1}{\sqrt{1 + x^2}}$. Finally $\sin\theta = \tan\theta \cos\theta = \frac{x}{\sqrt{1 + x^2}}$.
:::

::: example ex:atr-compose (Two compositions)
Find $\sin\left(\arccos\frac35\right)$ and $\cos\left(2\arcsin\frac13\right)$.

By @prop:atr-compositions, $\sin\left(\arccos\frac35\right) = \sqrt{1 - \frac{9}{25}} = \frac45$. This is the triangle with the sides 3, 4 and 5.

For the second, let $a = \arcsin\frac13$. The double angle formula of Chapter 10 (@eq:dha-double) gives $\cos 2a = 1 - 2\sin^2 a = 1 - \frac29 = \frac79$. Here we do not need $\cos a$.
:::

::: pitfall pit:atr-sign (The sign of the root)
In $\sin(\arccos x) = \sqrt{1 - x^2}$ the root is positive also when $x$ is negative. For example, $\sin\left(\arccos\left(-\frac35\right)\right) = \frac45$, since $\arccos\left(-\frac35\right)$ is an angle in the second quadrant. A triangle drawn with a negative side does not tell us the sign. The range of the inverse function does.
:::

## The arctangent of a reciprocal

For $x > 0$, draw a right triangle with the legs 1 and $x$. Its acute angles are $\arctan x$ and $\arctan\frac1x$, and they add to $\frac{\pi}{2}$. So
$$ \arctan x + \arctan\frac1x = \frac{\pi}{2} \qquad (x > 0) . $$ {#eq:atr-reciprocal}
For $x < 0$ the sum is $-\frac{\pi}{2}$, since the arctangent is odd. @exr:atr-reciprocal-pair asks for a proof without a triangle.

::: check chk:atr-rules
1. Find $\arcsin\frac{2}{7} + \arccos\frac{2}{7}$ without a calculator.
2. Simplify $\tan\left(\arccos\frac{5}{13}\right)$ and $\cos\left(\arctan\frac{3}{4}\right)$.
3. Show that $\cos(2\arctan x) = \frac{1 - x^2}{1 + x^2}$.
:::
