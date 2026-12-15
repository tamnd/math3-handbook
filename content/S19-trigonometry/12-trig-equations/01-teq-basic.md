---
title: The basic equations
---

A **trigonometric equation** is an equation in which the unknown appears inside the sine, the cosine or the tangent, as in $\sin x = 0.3$ or $\cos 2x = \sin x$. In this section we solve the three basic equations
$$ \sin x = a , \qquad \cos x = a , \qquad \tan x = a . $$
In this chapter, $x$ is in radians, and $k$ always stands for a whole number: $k = 0, \pm1, \pm2, \ldots$

## The sine

On the unit circle, the angles with the sine $a$ are the angles whose points lie on the line $y = a$. For $-1 < a < 1$ this line meets the circle at two points, which are mirror images in the $y$ axis. One of them is the point of $\alpha = \arcsin a$, and the other is the point of $\pi - \alpha$. @fig:teq-circle (a) shows the two points.

::: figure fig:teq-circle {fig=s19-teq-circle width=0.9}
(a) The line $y = a$ meets the unit circle at the points of $\alpha$ and $\pi - \alpha$. (b) The line $x = a$ meets it at the points of $\beta$ and $-\beta$.
:::

::: theorem thm:teq-sine (All the solutions of $\sin x = a$)
Let $-1 \le a \le 1$, and let $\alpha = \arcsin a$. Then $\sin x = a$ exactly when
$$ x = \alpha + 2k\pi \qquad \text{or} \qquad x = \pi - \alpha + 2k\pi $$ {#eq:teq-sine}
for a whole number $k$. If $a > 1$ or $a < -1$, the equation has no solution.
:::

::: proof
The numbers in @eq:teq-sine are solutions, since $\sin(\pi - \alpha) = \sin\alpha = a$ and the sine has the period $2\pi$.

Now let $x$ be any solution. There is a whole number $k$ such that $y = x - 2k\pi$ lies in the interval $\left[-\frac{\pi}{2}, \frac{3\pi}{2}\right)$, and $\sin y = a$. If $y \le \frac{\pi}{2}$, then $y = \alpha$ by the definition of the arcsine. If $y > \frac{\pi}{2}$, then $\pi - y$ lies in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ and $\sin(\pi - y) = \sin y = a$. So $\pi - y = \alpha$, and $y = \pi - \alpha$. In both cases $x = y + 2k\pi$ has the form in @eq:teq-sine.
:::

The two lists of solutions are the **general solution** of the equation: one formula, with a whole number $k$, that gives every solution and nothing else.

::: example ex:teq-half (The equation $\sin x = \frac12$)
Here $\alpha = \arcsin\frac12 = \frac{\pi}{6}$. So the general solution is
$$ x = \frac{\pi}{6} + 2k\pi \qquad \text{or} \qquad x = \frac{5\pi}{6} + 2k\pi . $$
For $k = 0$ we get the two solutions $\frac{\pi}{6}$ and $\frac{5\pi}{6}$ in $[0, 2\pi)$. For $k = -1$ we get $-\frac{11\pi}{6}$ and $-\frac{7\pi}{6}$.
:::

::: example ex:teq-calculator (A value from a calculator)
Solve $\sin x = 0.3$. A calculator gives $\alpha = \arcsin 0.3 \approx 0.3047$. So $x \approx 0.3047 + 2k\pi$ or $x \approx 2.8369 + 2k\pi$. In degrees, $x \approx 17.46^\circ + 360^\circ k$ or $x \approx 162.54^\circ + 360^\circ k$.
:::

::: pitfall pit:teq-one-family (The second list)
The calculator gives only $\alpha$. The solutions $\pi - \alpha + 2k\pi$ are lost if you stop there. A sketch of the sine and the line $y = a$ shows two solutions in each period, unless $a = \pm1$.
:::

For $a = 1$, $a = 0$ and $a = -1$ the two lists can be written as one:
$$ \sin x = 1 \iff x = \frac{\pi}{2} + 2k\pi , \qquad \sin x = 0 \iff x = k\pi , \qquad \sin x = -1 \iff x = -\frac{\pi}{2} + 2k\pi . $$

## The cosine

The angles with the cosine $a$ have their points on the line $x = a$. This line is vertical, and its two points on the circle are mirror images in the $x$ axis, as in @fig:teq-circle (b). So the second solution is $-\beta$ instead of $\pi - \beta$.

::: theorem thm:teq-cosine (All the solutions of $\cos x = a$)
Let $-1 \le a \le 1$, and let $\beta = \arccos a$. Then $\cos x = a$ exactly when
$$ x = \beta + 2k\pi \qquad \text{or} \qquad x = -\beta + 2k\pi , $$ {#eq:teq-cosine}
which we write as $x = \pm\beta + 2k\pi$. If $a > 1$ or $a < -1$, the equation has no solution.
:::

::: proof
The cosine is even, so $\cos(-\beta) = \cos\beta = a$, and its period is $2\pi$. So the numbers in @eq:teq-cosine are solutions. Let $x$ be any solution, and choose $k$ such that $y = x - 2k\pi$ lies in $(-\pi, \pi]$. If $y \ge 0$, then $y = \beta$ by the definition of the arccosine. If $y < 0$, then $-y$ lies in $(0, \pi)$ and $\cos(-y) = a$, so $-y = \beta$.
:::

::: example ex:teq-cos (The equation $\cos x = -\frac12$)
Here $\beta = \arccos\left(-\frac12\right) = \frac{2\pi}{3}$, and $x = \pm\frac{2\pi}{3} + 2k\pi$. In $[0, 2\pi)$ the solutions are $\frac{2\pi}{3}$ and $-\frac{2\pi}{3} + 2\pi = \frac{4\pi}{3}$.
:::

## The tangent

The tangent has the period $\pi$, and on $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ it takes each value once (@thm:wav-tangent). So one list is enough.

::: theorem thm:teq-tangent (All the solutions of $\tan x = a$)
For every real number $a$, $\tan x = a$ exactly when $x = \arctan a + k\pi$ for a whole number $k$.
:::

::: proof
These numbers are solutions, since the tangent has the period $\pi$. If $\tan x = a$, choose $k$ such that $y = x - k\pi$ lies in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right]$. The value $y = \frac{\pi}{2}$ is not possible, since $\tan x$ exists. So $y$ lies in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ and $\tan y = a$, and so $y = \arctan a$.
:::

::: example ex:teq-tan (The equation $\tan x = -1$)
The general solution is $x = -\frac{\pi}{4} + k\pi$. In $[0, 2\pi)$ the solutions are $\frac{3\pi}{4}$ and $\frac{7\pi}{4}$, for $k = 1$ and $k = 2$.
:::

::: check chk:teq-basic
1. Find the general solution of $\cos x = \frac{\sqrt2}{2}$ and of $\tan x = \sqrt3$.
2. Find the general solution of $\sin x = -\frac{\sqrt3}{2}$, and the solutions in $[0, 2\pi)$.
3. Why has $\cos x = 1.5$ no solution? How does a sketch show this?
:::
