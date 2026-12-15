---
title: Everything from the tangent of the half angle
---

The sine and the cosine of an angle are tied together by $\sin^2 x + \cos^2 x = 1$, and to find one from the other we take a square root. In this section we write both of them with one number $t$, with no square roots. Then we use this to find all the right triangles with whole sides.

## Sine and cosine as fractions in $t$

::: theorem thm:dha-t (The sine and the cosine from $t$)
Let $x$ be an angle with $\cos\frac{x}{2} \ne 0$, and let $t = \tan\frac{x}{2}$. Then
$$ \sin x = \frac{2t}{1 + t^2} , \qquad \cos x = \frac{1 - t^2}{1 + t^2} , $$ {#eq:dha-t}
and if also $\cos x \ne 0$, then $\tan x = \frac{2t}{1 - t^2}$.
:::

::: proof
Write $b = \frac{x}{2}$. By @eq:dha-double, and since $\cos^2 b + \sin^2 b = 1$,
$$ \sin x = \frac{2\sin b \cos b}{\cos^2 b + \sin^2 b} , \qquad \cos x = \frac{\cos^2 b - \sin^2 b}{\cos^2 b + \sin^2 b} . $$
Divide the top and the bottom of each fraction by $\cos^2 b$, which is not 0. Then $\frac{\sin b}{\cos b} = t$ gives the two formulas. The formula for $\tan x$ is @eq:dha-tan-double with $a = b$.
:::

These are the **tangent half-angle formulas**. The angles $x$ with $\cos\frac{x}{2} = 0$ are the odd multiples of $\pi$, such as $\pi$ and $-\pi$. For all other angles, the three functions of $x$ are fractions with polynomials in $t$ on top and below. Chapter 12 uses this to turn some trigonometric equations into equations for $t$.

::: example ex:dha-t-2 (From $t$ to the three functions)
Let $\tan\frac{x}{2} = 2$. Then
$$ \sin x = \frac{4}{5} , \qquad \cos x = \frac{1 - 4}{5} = -\frac35 , \qquad \tan x = \frac{4}{1 - 4} = -\frac43 . $$
No square root was needed, and no sign had to be chosen.
:::

::: pitfall pit:dha-lost-pi (The angle that $t$ misses)
The value $t = \tan\frac{x}{2}$ does not exist for $x = \pi$. So a method that works with $t$ cannot find the solution $x = \pi$ of an equation. For example, $\sin x + \cos x = -1$ becomes $2t + 1 - t^2 = -1 - t^2$, so $t = -1$ and $x = -\frac{\pi}{2}$. But $x = \pi$ is a solution too. Always test $x = \pi$ on its own.
:::

## Points of the circle with rational coordinates

The point $\left(\frac35, \frac45\right)$ is on the unit circle, since $\frac{9}{25} + \frac{16}{25} = 1$. Both of its coordinates are fractions. We now find all such points. The idea is in @fig:dha-rational: draw lines through the point $A = (-1, 0)$ with fractions as slopes.

::: figure fig:dha-rational {fig=s19-dha-rational width=0.7}
Lines through $A = (-1, 0)$ with the slopes $t = \frac13$, $\frac12$ and $\frac23$ meet the unit circle again at points whose coordinates are fractions.
:::

::: proposition prop:dha-rational-points (The rational points of the unit circle)
For every rational number $t$, the point
$$ P_t = \left( \frac{1 - t^2}{1 + t^2} , \frac{2t}{1 + t^2} \right) $$
is on the unit circle, and its coordinates are rational. Every point of the unit circle with rational coordinates, other than $A = (-1, 0)$, is $P_t$ for one rational number $t$.
:::

::: proof
The coordinates of $P_t$ are fractions of rational numbers, so they are rational. The point is on the circle, since $\left(1 - t^2\right)^2 + (2t)^2 = 1 + 2t^2 + t^4 = \left(1 + t^2\right)^2$.

Now let $(x, y)$ be a point of the circle with rational coordinates, other than $A$. Then $x \ne -1$, since $A$ is the only point of the circle with $x = -1$. Put $t = \frac{y}{x + 1}$, a rational number. Then $y = t(x + 1)$, and $x^2 + y^2 = 1$ becomes $x^2 + t^2(x + 1)^2 = 1$. Move the 1 to the left and factor:
$$ (x + 1)\left( \left(1 + t^2\right)x - \left(1 - t^2\right) \right) = 0 . $$
The first factor is not 0, so $x = \frac{1 - t^2}{1 + t^2}$, and then $y = t(x + 1) = \frac{2t}{1 + t^2}$. So $(x, y) = P_t$.
:::

The proof found $t$ as the slope of the line $AP$. By @fig:dha-half, this slope is $\tan\frac{x}{2}$ when $P$ is the point of the angle $x$. Let $x$ be an angle that is not an odd multiple of $\pi$. Then @prop:dha-rational-points says that $\cos x$ and $\sin x$ are both rational exactly when $\tan\frac{x}{2}$ is rational. It is @thm:dha-t read in the circle.

## Pythagorean triples

A Pythagorean triple (@def:pyth-triple) is a list $a$, $b$, $c$ of whole numbers with $a^2 + b^2 = c^2$. Divide by $c^2$: then $\left(\frac{a}{c}, \frac{b}{c}\right)$ is a point of the unit circle with rational coordinates. So the triples and the rational points are two forms of the same thing.

::: example ex:dha-triples (Triples from fractions)
Let $m$ and $n$ be whole numbers with $0 < n < m$, and take $t = \frac{n}{m}$. Multiply the top and the bottom of both coordinates of $P_t$ by $m^2$:
$$ P_t = \left( \frac{m^2 - n^2}{m^2 + n^2} , \frac{2mn}{m^2 + n^2} \right) , \qquad \text{so} \qquad \left(m^2 - n^2\right)^2 + (2mn)^2 = \left(m^2 + n^2\right)^2 . $$
So $m^2 - n^2$, $2mn$, $m^2 + n^2$ is a Pythagorean triple for every such $m$ and $n$:

| $m$, $n$ | 2, 1 | 3, 2 | 4, 1 | 4, 3 | 5, 2 | 5, 4 |
| --- | --- | --- | --- | --- | --- | --- |
| triple | 3, 4, 5 | 5, 12, 13 | 15, 8, 17 | 7, 24, 25 | 21, 20, 29 | 9, 40, 41 |

The triple 8, 15, 17 of S12 appears here with its legs in the other order.
:::

Every triple $a$, $b$, $c$ gives a rational point $\left(\frac{a}{c}, \frac{b}{c}\right)$ in the first quarter, and by @prop:dha-rational-points this point is $P_t$ for a fraction $t = \frac{n}{m}$ between 0 and 1. So every right triangle with whole sides has the same shape as a triangle from the table rule. For the triangle 3, 4, 5 with the angle $x$ opposite to the side 4, we get $\tan\frac{x}{2} = \frac{4/5}{1 + 3/5} = \frac12$.

::: check chk:dha-tangent-half
1. Let $\tan\frac{x}{2} = \frac13$. Find $\sin x$, $\cos x$ and $\tan x$.
2. Find the triple for $m = 6$ and $n = 1$, and check it.
3. Which value of $t$ gives the point $\left(\frac{5}{13}, \frac{12}{13}\right)$?
:::
