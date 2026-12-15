---
title: Two waves make one wave
---

Two tuning forks with the same pitch sound at the same time. Each one makes the air move like a sine wave of the same period, but they may start at different moments. What does the sum sound like? In this section we prove that the sum is again one sine wave of the same period. The addition formulas tell us its amplitude and its shift.

## The harmonic form

Look at $y = 3\sin x + 4\cos x$ in @fig:afm-waves. Its graph looks like a sine wave with the amplitude 5, moved a little to the left. We now prove that it is exactly such a wave.

::: figure fig:afm-waves {fig=s19-afm-waves width=1}
The graphs of $y = 3\sin x$ and $y = 4\cos x$ (dotted) and of their sum $y = 3\sin x + 4\cos x$ (solid). The sum is a wave with the amplitude 5 and the period $2\pi$. Its highest point is at $x = \frac{\pi}{2} - \varphi \approx 0.64$, where $\cos\varphi = \frac35$ and $\sin\varphi = \frac45$.
:::

::: theorem thm:afm-harmonic (One wave from two)
Let $a$ and $b$ be numbers, not both 0, and let $R = \sqrt{a^2 + b^2}$. There is an angle $\varphi$ with
$$ \cos\varphi = \frac{a}{R} \quad \text{and} \quad \sin\varphi = \frac{b}{R} , $$
and for every $x$
$$ a\sin x + b\cos x = R\sin(x + \varphi) . $$ {#eq:afm-harmonic}
:::

::: proof
The point $\left(\frac{a}{R}, \frac{b}{R}\right)$ lies on the unit circle, since $\frac{a^2}{R^2} + \frac{b^2}{R^2} = \frac{a^2 + b^2}{R^2} = 1$. By Chapter 5, each point of the unit circle is the point of some angle. Let $\varphi$ be such an angle; then $\cos\varphi = \frac{a}{R}$ and $\sin\varphi = \frac{b}{R}$. By @thm:afm-addition,
$$ R\sin(x + \varphi) = R\sin x \cos\varphi + R\cos x \sin\varphi = a\sin x + b\cos x . $$
:::

The right side of @eq:afm-harmonic is the **harmonic form** of $a\sin x + b\cos x$. By Chapter 7, its graph is the graph of $y = \sin x$ moved $\varphi$ to the left and stretched by the factor $R$ in the direction of the $y$-axis. So the amplitude of the sum is $R = \sqrt{a^2 + b^2}$, and the period is $2\pi$.

::: example ex:afm-sin-plus-cos (Sine plus cosine)
For $\sin x + \cos x$ we have $a = b = 1$ and $R = \sqrt2$. The angle $\varphi$ has $\cos\varphi = \sin\varphi = \frac{1}{\sqrt2}$, so $\varphi = \frac{\pi}{4}$. So $\sin x + \cos x = \sqrt2 \sin\left(x + \frac{\pi}{4}\right)$. The largest value of $\sin x + \cos x$ is $\sqrt2$, at $x = \frac{\pi}{4}$.
:::

::: example ex:afm-root3 (A shift to the right)
Write $\sqrt3 \sin x - \cos x$ in harmonic form. Here $a = \sqrt3$, $b = -1$ and $R = \sqrt{3 + 1} = 2$. We need $\cos\varphi = \frac{\sqrt3}{2}$ and $\sin\varphi = -\frac12$. The point $\left(\frac{\sqrt3}{2}, -\frac12\right)$ is the point of $-\frac{\pi}{6}$. So
$$ \sqrt3 \sin x - \cos x = 2\sin\left(x - \frac{\pi}{6}\right) . $$
Check at $x = 0$: the left side is $-1$, and the right side is $2\sin\left(-\frac{\pi}{6}\right) = -1$.
:::

## The largest and the smallest value

::: proposition prop:afm-max (The range of $a\sin x + b\cos x$)
Let $a$ and $b$ be numbers, not both 0. The values of $a\sin x + b\cos x$ are exactly the numbers from $-\sqrt{a^2 + b^2}$ to $\sqrt{a^2 + b^2}$.
:::

::: proof
By @thm:afm-harmonic the expression is $R\sin(x + \varphi)$. As $x$ runs over all real numbers, so does $x + \varphi$, and the sine takes every value from $-1$ to 1 (Chapter 7). Multiply by $R > 0$.
:::

::: example ex:afm-largest (The largest value of a sum)
For $y = 3\sin x + 4\cos x$ we get $R = 5$, so $-5 \le y \le 5$. The largest value 5 is reached where $\sin(x + \varphi) = 1$, that is, at $x = \frac{\pi}{2} - \varphi$, plus any multiple of $2\pi$. Here $\cos\varphi = \frac35$ and $\sin\varphi = \frac45$, so $\varphi \approx 0.927$ and $x \approx 0.644$, as in @fig:afm-waves.

A guess of $3 + 4 = 7$ for the largest value is wrong: $\sin x$ and $\cos x$ never equal 1 at the same $x$.
:::

The same idea solves equations such as $3\sin x + 4\cos x = 2$: they become $5\sin(x + \varphi) = 2$, an equation of the kind that Chapter 12 solves.

::: pitfall pit:afm-phase-quadrant (The quadrant of $\varphi$)
The two conditions $\cos\varphi = \frac{a}{R}$ and $\sin\varphi = \frac{b}{R}$ fix the point of $\varphi$, so they fix its quadrant. The one condition $\tan\varphi = \frac{b}{a}$ does not. For $-\sin x - \cos x$ it gives $\tan\varphi = 1$, but $\varphi = \frac{\pi}{4}$ is wrong. The point $\left(-\frac{1}{\sqrt2}, -\frac{1}{\sqrt2}\right)$ is the point of $\frac{5\pi}{4}$, so $-\sin x - \cos x = \sqrt2 \sin\left(x + \frac{5\pi}{4}\right)$.
:::

::: check chk:afm-one-wave
1. Write $\sin x - \cos x$ in harmonic form.
2. Find the largest and the smallest value of $5\sin x - 12\cos x$.
3. Write $\cos x - \sqrt3 \sin x$ in the form $R\sin(x + \varphi)$ with $R > 0$.
:::
