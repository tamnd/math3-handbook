---
title: Sums of arctangents
---

The tangent of a sum has a formula, @eq:afm-tan-sum of Chapter 9:
$$ \tan(a + b) = \frac{\tan a + \tan b}{1 - \tan a \tan b} . $$
If we put $a = \arctan x$ and $b = \arctan y$, we get a rule for the sum of two arctangents. We must check one thing: the arctangent gives an angle in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, but $a + b$ can be outside this interval.

## The rule for the sum

::: theorem thm:atr-arctan-sum (Sum of arctangents)
Let $x$ and $y$ be real numbers with $xy < 1$. Then
$$ \arctan x + \arctan y = \arctan\frac{x + y}{1 - xy} . $$ {#eq:atr-arctan-sum}
:::

::: proof
Let $a = \arctan x$ and $b = \arctan y$. Then $-\pi < a + b < \pi$, and $\cos a > 0$, $\cos b > 0$. By the addition formula of Chapter 9,
$$ \cos(a + b) = \cos a \cos b - \sin a \sin b = \cos a \cos b \,(1 - \tan a \tan b) = \cos a \cos b \,(1 - xy) . $$
Since $xy < 1$, this is positive. An angle in $(-\pi, \pi)$ with a positive cosine lies in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$. By @thm:afm-tangent, $\tan(a + b) = \frac{x + y}{1 - xy}$. So $a + b$ is the angle in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ with this tangent, which is the arctangent of it.
:::

::: example ex:atr-grid (A sum on squared paper)
By @thm:atr-arctan-sum, with $xy = \frac16 < 1$,
$$ \arctan\frac12 + \arctan\frac13 = \arctan\frac{\frac12 + \frac13}{1 - \frac16} = \arctan 1 = \frac{\pi}{4} . $$
@fig:atr-grid shows this on squared paper. The angle $a$ at $O$ to the point $P = (6, 2)$ is $\arctan\frac13$. At $P$ we turn by a right angle to $Q = (5, 5)$. Then $PQ = \frac12 OP$, so the angle $b$ at $O$ between $OP$ and $OQ$ is $\arctan\frac12$. The point $Q$ lies on the line $y = x$, so $a + b = \frac{\pi}{4}$.
:::

::: figure fig:atr-grid {fig=s19-atr-grid width=0.55}
The angles $a = \arctan\frac13$ and $b = \arctan\frac12$ at $O$. The triangle $OPQ$ has a right angle at $P$, and $Q$ lies on the line $y = x$. So $a + b = \frac{\pi}{4}$.
:::

::: pitfall pit:atr-sum-branch (Check the condition)
The formula gives $\arctan 2 + \arctan 3 = \arctan\frac{5}{1 - 6} = \arctan(-1) = -\frac{\pi}{4}$. This is wrong: both arctangents are positive, so the sum is positive. Here $xy = 6 > 1$, and the theorem does not apply. The true sum is $\pi - \frac{\pi}{4} = \frac{3\pi}{4}$, as @exr:atr-arctan-sum-cases shows.
:::

## The formula of Machin

In 1706 John Machin used sums of arctangents to compute 100 digits of $\pi$. His formula is
$$ \frac{\pi}{4} = 4\arctan\frac15 - \arctan\frac{1}{239} . $$ {#eq:atr-machin}
In @exr:dha-double-tan of Chapter 10 we found the main step. Let $a = \arctan\frac15$. Then $\tan 2a = \frac{5}{12}$, $\tan 4a = \frac{120}{119}$ and $\tan\left(4a - \frac{\pi}{4}\right) = \frac{1}{239}$.

From the tangent we get the angle only if the angle lies in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$. Since $0 < a < \arctan 1 = \frac{\pi}{4}$, we have $0 < 4a < \pi$, and so $-\frac{\pi}{4} < 4a - \frac{\pi}{4} < \frac{3\pi}{4}$. The tangent of $4a - \frac{\pi}{4}$ is positive and the angle is larger than $-\frac{\pi}{4}$, so the angle lies in $\left(0, \frac{\pi}{2}\right)$. Thus $4a - \frac{\pi}{4} = \arctan\frac{1}{239}$, which is the formula. A calculator gives $4a - \frac{\pi}{4} \approx 0.00418$.

Why is this useful? For small $x$, the arctangent of $x$ is close to $x$, and N1 gives a series that computes it. The series is fast when $x$ is small, such as $\frac15$ and $\frac{1}{239}$. Formulas of this kind were the main method to compute $\pi$ until computers arrived [@maor1998].

::: check chk:atr-sums
1. Show that $\arctan\frac14 + \arctan\frac35 = \frac{\pi}{4}$.
2. Find $\arctan\frac{1}{2} + \arctan\frac{1}{4}$ as one arctangent.
3. Does @thm:atr-arctan-sum apply to $\arctan(-2) + \arctan(-3)$? Find the sum.
:::
