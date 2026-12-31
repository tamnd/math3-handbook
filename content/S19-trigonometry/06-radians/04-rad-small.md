---
title: "Small angles"
---

For the pendulum of @fig:rad-opening, the angle $\frac{\pi}{9} \approx 0.349$ and its sine $\sin\frac{\pi}{9} \approx 0.342$ are close. For smaller angles they are even closer. In this section we prove that the sine of a positive angle is smaller than the angle in radians, and we see how good the approximation $\sin x \approx x$ is.

## Three areas

::: theorem thm:rad-squeeze (Sine, angle and tangent)
For every real number $x$ with $0 < x < \frac{\pi}{2}$,
$$ \sin x < x < \tan x . $$
:::

::: proof
Let $A = (1, 0)$ and $P = P(x) = (\cos x, \sin x)$, which lies in the first quadrant. The ray $OP$ meets the line $x = 1$ at the point $T$. Multiply the coordinates of $P$ by $\frac{1}{\cos x}$; this gives $T = (1, \tan x)$. Look at the three shapes of @fig:rad-squeeze.

The triangle $OAP$ has the base $OA = 1$ and the height $\sin x$, so its area is $\frac12\sin x$. The sector $OAP$ of the unit circle has the area $\frac12 \cdot 1^2 \cdot x = \frac12 x$ by @prop:rad-arc-sector. The triangle $OAT$ has the base 1 and the height $\tan x$, so its area is $\frac12\tan x$.

The triangle $OAP$ lies inside the sector, and the sector lies inside the triangle $OAT$. Each shape is smaller than the next by a piece with a positive area. So $\frac12\sin x < \frac12 x < \frac12\tan x$. Multiply by 2.
:::

::: figure fig:rad-squeeze {fig=s19-rad-squeeze width=1}
(a) The triangle $OAP$ with the area $\frac12\sin x$. (b) The sector $OAP$ with the area $\frac12 x$. (c) The triangle $OAT$ with the area $\frac12\tan x$. Each shape lies inside the next one.
:::

The proof needs the angle in radians, because it uses the area $\frac12 x$ of the sector. In degrees the statement is false: $\tan 30^\circ \approx 0.577$, which is not larger than 30.

::: corollary cor:rad-sin-bound (The sine is at most the angle)
For every real number $x$, $|\sin x| \le |x|$, with equality only for $x = 0$.
:::

::: proof
For $x = 0$ both sides are 0. For $0 < x < \frac{\pi}{2}$ use @thm:rad-squeeze. For $x \ge \frac{\pi}{2}$ we have $|\sin x| \le 1 < \frac{\pi}{2} \le x$. For $x < 0$, $|\sin x| = |\sin(-x)|$ by @prop:rad-symmetry, and $-x > 0$.
:::

The cosine has a bound of the same kind. Let $0 < x < \pi$. The chord $AP$ of the unit circle is the base of the isosceles triangle $OAP$, with the angle $x$ at $O$. The bisector of this angle is perpendicular to $AP$ and cuts it in half. Each half is the side opposite the angle $\frac{x}{2}$ in a right triangle with the hypotenuse 1. So $AP = 2\sin\frac{x}{2}$, and this is less than $x$ by @thm:rad-squeeze. The distance formula @eq:pyt-distance gives $AP^2 = (\cos x - 1)^2 + \sin^2 x = 2 - 2\cos x$, because $\cos^2 x + \sin^2 x = 1$ for the point $P$ of the unit circle. So $2 - 2\cos x < x^2$.

::: proposition prop:rad-cos-bound (A bound for the cosine)
For every real number $x \ne 0$,
$$ 1 - \frac{x^2}{2} < \cos x \le 1 . $$
:::

::: proof
The right inequality holds because $\cos x$ is a coordinate of a point of the unit circle. For $0 < x < \pi$ the left inequality is the result $2 - 2\cos x < x^2$ above. For $x \ge \pi$, $1 - \frac{x^2}{2} \le 1 - \frac{\pi^2}{2} < -1 \le \cos x$. For $x < 0$ use $\cos(-x) = \cos x$.
:::

## The small-angle approximation

@thm:rad-squeeze puts $x$ between $\sin x$ and $\tan x$, and @fig:rad-small shows the three graphs near 0. The table shows how close they are.

| $x$ | $\sin x$ | $\tan x$ | $\cos x$ | $1 - \frac{x^2}{2}$ |
| --- | --- | --- | --- | --- |
| 0.5 | 0.479426 | 0.546302 | 0.877583 | 0.875000 |
| 0.2 | 0.198669 | 0.202710 | 0.980067 | 0.980000 |
| 0.1 | 0.099833 | 0.100335 | 0.995004 | 0.995000 |
| 0.05 | 0.049979 | 0.050042 | 0.998750 | 0.998750 |
| 0.01 | 0.010000 | 0.010000 | 0.999950 | 0.999950 |

::: figure fig:rad-small {fig=s19-rad-small width=0.45}
The graphs of $\sin x$, $x$ and $\tan x$ for $0 \le x \le 1.2$. The line $y = x$ lies between the two curves, and near 0 the three graphs almost coincide.
:::

For a small angle $x$ in radians we may use the **small-angle approximation**
$$ \sin x \approx x, \qquad \tan x \approx x, \qquad \cos x \approx 1 - \frac{x^2}{2} . $$
For $x = 0.1$ the error of $\sin x \approx x$ is less than 0.2 % of $x$, and for $x = 0.01$ it is less than 0.002 %. The table suggests that the error $x - \sin x$ is close to $\frac{x^3}{6}$. This is true, and N1 proves it.

::: example ex:rad-moon (The size of the Moon)
The Moon has the diameter 3474 km, and its distance from the Earth is about 384 400 km. From the Earth, the diameter is almost an arc of a circle with the radius 384 400 km. So the Moon fills the angle $\theta \approx \frac{3474}{384\,400} \approx 0.00904$, which is about $0.52^\circ$. The Sun fills almost the same angle. This is why the Moon can cover the Sun in an eclipse.
:::

::: example ex:rad-thumb (The width of a thumb)
A thumb is about 2 cm wide. At the distance of an arm, about 60 cm from the eye, it fills the angle $\frac{2}{60} = \frac{1}{30}$, about $1.9^\circ$. Suppose that a building 2 km away fills the same angle. Its width $w$ satisfies $\frac{w}{2000} \approx \frac{1}{30}$, so $w \approx 67$ m.
:::

These examples show why radians are the natural unit. In radians, $\frac{\sin x}{x}$ is close to 1 for small $x$. In degrees, $\sin 1^\circ \approx 0.017452$, which is close to $\frac{\pi}{180} \approx 0.017453$ but not to 1. In N1 this fact becomes the statement that the graph of $y = \sin x$ has the slope 1 at the origin, but only when $x$ is in radians.

::: pitfall pit:rad-small-large (The approximation for large angles)
The rule $\sin x \approx x$ holds only for small angles in radians. For $x = 1$ it gives 1, but $\sin 1 \approx 0.841$, an error of about 16 %. For $x = 3$ it gives 3, a value that the sine never takes.
:::

::: check chk:rad-small
1. Use the small-angle approximation to estimate $\sin 0.02$, $\tan 0.03$ and $\cos 0.1$. Check with a calculator.
2. A tower is 1 km away, and its top is seen $2^\circ$ above the horizontal. Estimate its height with $\tan x \approx x$.
3. Show that $\sin x < x$ for $x = 1$, $x = 2$ and $x = 10$ with @cor:rad-sin-bound, and check with a calculator.
:::
