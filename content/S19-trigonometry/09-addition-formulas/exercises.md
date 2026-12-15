---
title: Exercises
---

::: exercise exr:afm-exact {level=1}
Find the exact values.

(a) $\sin 105^\circ$ (b) $\cos 105^\circ$ (c) $\tan 105^\circ$ (d) $\sin 165^\circ$
:::

::: exercise exr:afm-one-term {level=1}
Write each expression as the sine or the cosine of one angle.

(a) $\sin 3x \cos x + \cos 3x \sin x$ (b) $\cos 5x \cos 2x + \sin 5x \sin 2x$

(c) $\sin 70^\circ \cos 25^\circ - \cos 70^\circ \sin 25^\circ$ (d) $\cos\frac{\pi}{3} \cos x - \sin\frac{\pi}{3} \sin x$
:::

::: exercise exr:afm-reduce {level=1}
Use the addition formulas to show these rules for every $x$.

(a) $\sin(\pi - x) = \sin x$ (b) $\cos(\pi - x) = -\cos x$ (c) $\sin\left(\frac{3\pi}{2} + x\right) = -\cos x$ (d) $\tan(\pi + x) = \tan x$, where $\cos x \ne 0$
:::

::: exercise exr:afm-quadrants {level=1}
Let $\sin a = \frac45$ with $\frac{\pi}{2} < a < \pi$, and $\cos b = -\frac{5}{13}$ with $\pi < b < \frac{3\pi}{2}$. Find $\sin(a + b)$ and $\cos(a - b)$.
:::

::: exercise exr:afm-half-third {level=1}
Let $a$ and $b$ be acute angles with $\tan a = \frac12$ and $\tan b = \frac13$. Find $\tan(a + b)$, and then $a + b$.
:::

::: exercise exr:afm-harmonic-basic {level=1}
Write in the form $R\sin(x + \varphi)$ with $R > 0$. In (c), give $\varphi$ in radians to two decimal places.

(a) $\sin x + \sqrt3 \cos x$ (b) $2\sin x - 2\cos x$ (c) $6\sin x + 8\cos x$
:::

::: exercise exr:afm-prove {level=2}
Prove these identities.

(a) $\sin(a + b) + \sin(a - b) = 2\sin a \cos b$

(b) $\cos(a + b)\cos(a - b) = \cos^2 a - \sin^2 b$

(c) $\sin(a + b)\sin(a - b) = \sin^2 a - \sin^2 b$
:::

::: exercise exr:afm-products {level=2}
(a) Add and subtract the formulas for $\cos(a - b)$ and $\cos(a + b)$ to show that
$$ \cos a \cos b = \tfrac12\left(\cos(a - b) + \cos(a + b)\right), \qquad \sin a \sin b = \tfrac12\left(\cos(a - b) - \cos(a + b)\right). $$
(b) Find $\cos 75^\circ \cos 15^\circ$ and $\sin 75^\circ \sin 15^\circ$ exactly.
:::

::: exercise exr:afm-line-angles {level=2}
(a) Find the angle between the lines $2x - y = 3$ and $x + 3y = 1$.

(b) Find the slopes of the two lines through the origin that make the angle $45^\circ$ with the line $y = 2x$.
:::

::: exercise exr:afm-range {level=2}
Find the largest and the smallest value of each expression.

(a) $2\sin x + \cos x$ (b) $\sin x + \cos\left(x + \frac{\pi}{3}\right)$
:::

::: exercise exr:afm-triangle {level=2}
(a) Let $A$, $B$ and $C$ be the angles of a triangle. Show that $\sin C = \sin A \cos B + \cos A \sin B$.

(b) A triangle has the angles $A = 45^\circ$ and $B = 60^\circ$. Find $\sin C$ and $\cos C$ exactly.
:::

::: exercise exr:afm-cos-picture {level=2}
Look at @fig:afm-rectangle again. Find the horizontal distance of $Q$ from $O$ in two ways, and so prove $\cos(a + b) = \cos a \cos b - \sin a \sin b$ for acute angles with an acute sum.
:::

::: exercise exr:afm-equal-waves {level=2}
Two equal waves $\sin t$ and $\sin\left(t + \frac{2\pi}{3}\right)$ are added. Show that the sum is $\sin\left(t + \frac{\pi}{3}\right)$. What is the amplitude of the sum? Compare it with the amplitude of $\sin t + \sin t$.
:::

::: exercise exr:afm-two-forms {level=2}
Show that $\sin\left(x + \frac{\pi}{6}\right) + \cos\left(x - \frac{\pi}{3}\right) = 2\sin\left(x + \frac{\pi}{6}\right)$ for every $x$, in two ways: first by the addition formulas, and then with @prop:afm-even-complement.
:::

::: exercise exr:afm-solve-sum {level=2}
Find the angle $x$ with $0 \le x \le \frac{\pi}{2}$ such that $\sin x \cos\frac{\pi}{5} + \cos x \sin\frac{\pi}{5} = 1$.
:::

::: exercise exr:afm-tan-triangle {level=3}
Let $a$, $b$ and $c$ be angles with $a + b + c = \pi$, none of them equal to $\frac{\pi}{2}$. Prove that
$$ \tan a + \tan b + \tan c = \tan a \tan b \tan c . $$
Check the rule for the angles of an equilateral triangle.
:::

::: exercise exr:afm-three-squares {level=3}
Three equal squares stand in a row, and a point $O$ is the lower left corner of the first square. The segments from $O$ to the upper right corners of the three squares make the angles $a$, $b$ and $c$ with the bottom line. Show that $a + b + c = 90^\circ$.
:::

::: exercise exr:afm-turn-formula {level=3}
(a) A point $(x, y)$ at the distance $r$ from the origin can be written as $(r\cos\theta, r\sin\theta)$, as in Chapter 5. Prove that the turn about the origin through the angle $\varphi$ takes $(x, y)$ to
$$ (x\cos\varphi - y\sin\varphi, \; x\sin\varphi + y\cos\varphi) . $$
(b) Turn the point $(2, 1)$ about the origin through $60^\circ$.

(c) Check that the formula gives the quarter turn $(x, y) \mapsto (-y, x)$ of S12 (@prop:mov-quarter-turn).
:::

::: exercise exr:afm-three-phase {level=3}
Electric power often comes in three waves with equal amplitude, each one a third of a period behind the last. Prove that for every $x$,
$$ \sin x + \sin\left(x + \tfrac{2\pi}{3}\right) + \sin\left(x + \tfrac{4\pi}{3}\right) = 0 . $$
:::

::: exercise exr:afm-regiomontanus {level=4}
In 1471 Regiomontanus asked: from which point on the ground does a hanging rod look largest? A picture on a wall has its lower edge 2 m and its upper edge 3 m above the eyes of a viewer. The viewer stands at the distance $d$ from the wall.

(a) Show that the angle $\varphi$ under which the viewer sees the picture satisfies $\tan\varphi = \frac{d}{d^2 + 6}$.

(b) Show that $\frac{d}{d^2 + 6} \le \frac{1}{2\sqrt6}$, with equality only for $d = \sqrt6$. Hint: expand $\left(d - \sqrt6\right)^2 \ge 0$.

(c) At which distance does the picture look largest? Explain why the largest $\tan\varphi$ gives the largest $\varphi$.
:::

## Talk about it

1. The proof of @thm:afm-cos-difference uses a turn, the distance formula and $\sin^2 x + \cos^2 x = 1$. Which of these facts does the picture proof of @fig:afm-rectangle use? Why does the picture prove less?
2. Your friend writes $\sin 2x = 2\sin x$. Find a number that shows the error, and explain how to find such numbers fast.
3. Why is it natural that the sum of two waves of the same period is a wave of the same period? What could happen with two waves of different periods?
4. Project. Make a table of the sine for $0^\circ, 3^\circ, 6^\circ, \ldots, 90^\circ$ with exact values or with values to four decimal places. Start from $\sin 18^\circ = \frac{\sqrt5 - 1}{4}$ (Chapter 10 proves it), $\sin 15^\circ$ and the addition formulas. Ptolemy made a table of chords in this way.
