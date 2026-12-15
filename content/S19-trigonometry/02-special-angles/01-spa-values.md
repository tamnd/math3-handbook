---
title: "The angles 30°, 45° and 60°"
---

In Chapter 1 we found $\sin 45^\circ = \frac{\sqrt2}{2}$ with no calculator (@ex:rtt-forty-five). Two more angles, $30^\circ$ and $60^\circ$, have values of the same kind. We read all three from the two special triangles of S16.

## Two triangles with known sides

The angles $30^\circ$, $45^\circ$ and $60^\circ$ are the **special angles** of this chapter. Each of them is an angle of a right triangle whose sides we know exactly. @fig:spa-special shows the two triangles. We choose the smallest side lengths that avoid fractions.

::: figure fig:spa-special {fig=s19-spa-special width=0.9}
(a) A diagonal cuts a square with the side 1 into two right triangles. Each has two angles of $45^\circ$, the legs 1 and the hypotenuse $\sqrt2$. (b) A height cuts an equilateral triangle with the side 2 into two right triangles. Each has the angles $30^\circ$ and $60^\circ$, the hypotenuse 2 and the legs 1 and $\sqrt3$.
:::

In (a), the theorem of Pythagoras gives the diagonal $\sqrt{1 + 1} = \sqrt2$. In (b), the height of an equilateral triangle meets the base at its midpoint (@cor:cgr-isosceles-half), so the short leg is 1. The theorem of Pythagoras gives the height $\sqrt{4 - 1} = \sqrt3$. The angle at the top of the half triangle is half of $60^\circ$, and the short leg 1 lies opposite it. These are the facts of @prop:pyt-special with $s = 1$.

::: proposition prop:spa-values (The ratios of the special angles)
$$ \sin 30^\circ = \frac12, \qquad \cos 30^\circ = \frac{\sqrt3}{2}, \qquad \tan 30^\circ = \frac{1}{\sqrt3} = \frac{\sqrt3}{3}, $$
$$ \sin 45^\circ = \frac{\sqrt2}{2}, \qquad \cos 45^\circ = \frac{\sqrt2}{2}, \qquad \tan 45^\circ = 1, $$
$$ \sin 60^\circ = \frac{\sqrt3}{2}, \qquad \cos 60^\circ = \frac12, \qquad \tan 60^\circ = \sqrt3 . $$
:::

::: proof
For $45^\circ$, use the triangle (a) of @fig:spa-special. The opposite side and the adjacent side are both 1, and the hypotenuse is $\sqrt2$. So $\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt2}$ and $\tan 45^\circ = \frac11 = 1$. Multiply the top and the bottom of $\frac{1}{\sqrt2}$ by $\sqrt2$ to get $\frac{\sqrt2}{2}$.

For $30^\circ$, use the triangle (b). The side opposite $30^\circ$ is 1, the adjacent side is $\sqrt3$ and the hypotenuse is 2. So $\sin 30^\circ = \frac12$, $\cos 30^\circ = \frac{\sqrt3}{2}$ and $\tan 30^\circ = \frac{1}{\sqrt3} = \frac{\sqrt3}{3}$.

For $60^\circ$, use the same triangle, seen from the other acute angle. Now the opposite side is $\sqrt3$ and the adjacent side is 1. So $\sin 60^\circ = \frac{\sqrt3}{2}$, $\cos 60^\circ = \frac12$ and $\tan 60^\circ = \sqrt3$.
:::

The values for $60^\circ$ are the values for $30^\circ$ with the sine and the cosine exchanged. This agrees with @prop:rtt-complement, since $30^\circ$ and $60^\circ$ are complements. You can check the numbers with the table of Chapter 1: $\frac{\sqrt3}{2} \approx 0.8660$ and $\sqrt3 \approx 1.7321$.

## The table to remember

The nine values fit in one table. Read a column to get the three ratios of one angle.

| | $30^\circ$ | $45^\circ$ | $60^\circ$ |
|---|---|---|---|
| $\sin$ | $\frac12$ | $\frac{\sqrt2}{2}$ | $\frac{\sqrt3}{2}$ |
| $\cos$ | $\frac{\sqrt3}{2}$ | $\frac{\sqrt2}{2}$ | $\frac12$ |
| $\tan$ | $\frac{\sqrt3}{3}$ | 1 | $\sqrt3$ |

You can rebuild the table in a few seconds when you forget it. Write the sines as
$$ \sin 30^\circ = \frac{\sqrt1}{2}, \qquad \sin 45^\circ = \frac{\sqrt2}{2}, \qquad \sin 60^\circ = \frac{\sqrt3}{2} . $$ {#eq:spa-pattern}
The numbers under the root count up 1, 2, 3. The cosines are the same three numbers in the opposite order, by @prop:rtt-complement. The tangent is the sine divided by the cosine (@prop:rtt-basic).

@fig:spa-quarter shows the pattern in one picture. Put the three triangles with the hypotenuse 1 on top of each other, with the angle at the same point $O$. The ends of the hypotenuses lie on a circle with the radius 1. The heights are the sines, and they grow with the angle, as @prop:rtt-increasing says.

::: figure fig:spa-quarter {fig=s19-spa-quarter width=0.55}
A quarter circle with the radius 1 and the centre $O$. The radii at $30^\circ$, $45^\circ$ and $60^\circ$ are the hypotenuses of three right triangles. Their heights are $\frac{\sqrt1}{2}$, $\frac{\sqrt2}{2}$ and $\frac{\sqrt3}{2}$, the sines of the three angles.
:::

The rule of the pattern does not continue in a simple way to other angles. The angle $75^\circ$ does not have the sine $\frac{\sqrt4}{2} = 1$. Section 3 finds its true value.

::: pitfall pit:spa-half-root (Which ratio is one half)
Students often mix up $\sin 30^\circ$ and $\cos 30^\circ$. Use the picture, not the memory: in the half of an equilateral triangle, the shortest side is opposite the smallest angle (@thm:iso-larger-side). So the side opposite $30^\circ$ is the short leg 1, and $\sin 30^\circ = \frac12$. A sine that is less than $\frac12$ belongs to an angle less than $30^\circ$.
:::

## From an exact value back to the angle

By @cor:rtt-one-angle, an acute angle is fixed by any one of its three ratios. So when a ratio has one of the values of the table, we know the angle exactly.

::: example ex:spa-reverse (Angles from exact ratios)
Find the acute angle $A$ in each case.

(a) $\tan A = \sqrt3$. The table gives $\tan 60^\circ = \sqrt3$, so $A = 60^\circ$.

(b) $2 \cos A = \sqrt2$. Then $\cos A = \frac{\sqrt2}{2} = \cos 45^\circ$, so $A = 45^\circ$.

(c) $\sin A = \frac{1}{\sqrt{4}}$. This is $\frac12 = \sin 30^\circ$, so $A = 30^\circ$.

(d) $\sqrt3 \tan A = 1$. Then $\tan A = \frac{1}{\sqrt3} = \tan 30^\circ$, so $A = 30^\circ$.
:::

::: example ex:spa-roof (A roof with an exact angle)
A roof rises 3 m over a horizontal run of $3\sqrt3$ m. The angle $A$ of the roof with the horizontal has $\tan A = \frac{3}{3\sqrt3} = \frac{1}{\sqrt3}$. So $A = 30^\circ$ exactly. The sloping part of the roof is the hypotenuse, and it is $\frac{3}{\sin 30^\circ} = 6$ m long.
:::

::: check chk:spa-values
1. Write the table of the nine values from memory. Then check it with @fig:spa-special.
2. Find the acute angle $A$ with $\sqrt2 \sin A = 1$, and the acute angle $B$ with $\tan B = \frac{\sqrt3}{3}$.
3. Which is larger, $\sin 30^\circ$ or $\cos 30^\circ$? Answer with the table and with @prop:rtt-increasing.
:::
