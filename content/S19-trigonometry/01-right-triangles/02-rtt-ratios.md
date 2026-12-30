---
title: "Sine, cosine and tangent"
---

The right triangle with the legs 3 and 4 has the hypotenuse 5. Look at its smaller acute angle $A$, opposite the leg 3. The three ratios of @thm:rtt-ratios are $\frac{3}{5}$, $\frac{4}{5}$ and $\frac{3}{4}$, and every right triangle with the angle $A$ has the same three ratios. The ratios are numbers that belong to the angle, so they deserve names.

## The three ratios

::: definition def:rtt-trig (Sine, cosine and tangent of an acute angle)
Let $A$ be an acute angle of a right triangle. Then
$$ \sin A = \frac{\text{opposite side}}{\text{hypotenuse}}, \qquad \cos A = \frac{\text{adjacent side}}{\text{hypotenuse}}, \qquad \tan A = \frac{\text{opposite side}}{\text{adjacent side}} . $$
We read $\sin A$ as "the sine of $A$", $\cos A$ as "the cosine of $A$" and $\tan A$ as "the tangent of $A$".
:::

The **sine**, the **cosine** and the **tangent** of $A$ do not depend on the triangle that we choose, by @thm:rtt-ratios. Any right triangle with the angle $A$ gives the same three numbers. This is why the definition is allowed: it gives one value for each acute angle.

In a triangle $ABC$ with the right angle at $C$ and the usual letters $a$, $b$ and $c$,
$$ \sin A = \frac{a}{c}, \quad \cos A = \frac{b}{c}, \quad \tan A = \frac{a}{b}, \qquad \sin B = \frac{b}{c}, \quad \cos B = \frac{a}{c}, \quad \tan B = \frac{b}{a} . $$ {#eq:rtt-abc}

::: example ex:rtt-345 (The triangle 3, 4, 5)
In the right triangle with the legs $a = 3$ and $b = 4$, the hypotenuse is $c = 5$. By @eq:rtt-abc, $\sin A = \frac35$, $\cos A = \frac45$ and $\tan A = \frac34$. For the other acute angle, $\sin B = \frac45$, $\cos B = \frac35$ and $\tan B = \frac43$. The sine of one angle is the cosine of the other. Section 3 explains why.
:::

## Values from a calculator

A calculator gives the three ratios for any angle. Set it to degrees first. Most calculators show DEG on the screen in degree mode. The table gives the values for some angles, rounded to four digits.

| $A$ | $10^\circ$ | $20^\circ$ | $30^\circ$ | $40^\circ$ | $50^\circ$ | $60^\circ$ | $70^\circ$ | $80^\circ$ |
|---|---|---|---|---|---|---|---|---|
| $\sin A$ | 0.1736 | 0.3420 | 0.5000 | 0.6428 | 0.7660 | 0.8660 | 0.9397 | 0.9848 |
| $\cos A$ | 0.9848 | 0.9397 | 0.8660 | 0.7660 | 0.6428 | 0.5000 | 0.3420 | 0.1736 |
| $\tan A$ | 0.1763 | 0.3640 | 0.5774 | 0.8391 | 1.1918 | 1.7321 | 2.7475 | 5.6713 |

The calculator does not measure drawings. It computes the values with formulas that you will meet in later books. For now, a calculator value is a fact that you can check with a careful drawing, as in @ex:rtt-measure: the calculator gives $\tan 35^\circ \approx 0.7002$, and the drawing gave 0.70.

::: pitfall pit:rtt-sin-times (The sine is not a product)
$\sin A$ is one number, the sine of the angle $A$. It is not "sin" times $A$, and "sin" with no angle means nothing. So you cannot cancel: $\frac{\sin A}{A}$ is not "sin", and $\sin 2A$ is not $2 \sin A$. For example, $\sin 60^\circ \approx 0.866$, but $2 \sin 30^\circ = 1$.
:::

## A triangle with the hypotenuse 1

When the hypotenuse is 1, the definition becomes short: the opposite side is $\sin A$ and the adjacent side is $\cos A$. For a hypotenuse $c$, the triangle is $c$ times larger, so the legs are $c \sin A$ and $c \cos A$. @fig:rtt-unit shows both triangles. We use these lengths all through the book.

::: figure fig:rtt-unit {fig=s19-rtt-unit width=1}
(a) A right triangle with the hypotenuse 1 and the acute angle $A$ has the legs $\sin A$ and $\cos A$. (b) A right triangle with the hypotenuse $c$ and the angle $A$ has the legs $c \sin A$ and $c \cos A$.
:::

The rules $\text{opposite} = c \sin A$, $\text{adjacent} = c \cos A$ and $\text{opposite} = \text{adjacent} \cdot \tan A$ are the three definitions, multiplied out.

## Three facts about the ratios

We write $\sin^2 A$ for $(\sin A)^2$, and $\cos^2 A$ for $(\cos A)^2$. This is a convention of all books on trigonometry.

::: proposition prop:rtt-basic (Three facts)
For every acute angle $A$:

(a) $0 < \sin A < 1$ and $0 < \cos A < 1$, and $\tan A > 0$;

(b) $\tan A = \dfrac{\sin A}{\cos A}$;

(c) $\sin^2 A + \cos^2 A = 1$.
:::

::: proof
Take a right triangle with the angle $A$, with the legs $a$ and $b$ and the hypotenuse $c$. All three lengths are positive, so all three ratios are positive. By the theorem of Pythagoras (@thm:pyt-similar), $c^2 = a^2 + b^2 > a^2$, so $c > a$ and $\sin A = \frac{a}{c} < 1$. In the same way $c > b$ and $\cos A < 1$. This proves (a).

For (b), $\dfrac{\sin A}{\cos A} = \dfrac{a/c}{b/c} = \dfrac{a}{b} = \tan A$.

For (c), $\sin^2 A + \cos^2 A = \dfrac{a^2}{c^2} + \dfrac{b^2}{c^2} = \dfrac{a^2 + b^2}{c^2} = 1$, again by the theorem of Pythagoras.
:::

The tangent has no upper bound: $\tan 80^\circ \approx 5.67$, and the tangent of an angle close to $90^\circ$ is larger still. The equation (c) is the theorem of Pythagoras for the triangle with the hypotenuse 1 in @fig:rtt-unit. Chapter 8 proves it for all angles.

## One ratio gives the other two

By @prop:rtt-basic, one of the three ratios fixes the other two.

::: example ex:rtt-from-sine (From the sine to the cosine and the tangent)
An acute angle $A$ has $\sin A = \frac{5}{13}$. Find $\cos A$ and $\tan A$.

By (c), $\cos^2 A = 1 - \frac{25}{169} = \frac{144}{169}$. The cosine is positive, so $\cos A = \frac{12}{13}$. By (b), $\tan A = \frac{5/13}{12/13} = \frac{5}{12}$.

A second way: draw a right triangle with the opposite side 5 and the hypotenuse 13. The theorem of Pythagoras gives the adjacent side $\sqrt{169 - 25} = 12$, and the definitions give the same answers.
:::

::: check chk:rtt-ratios
1. A right triangle has the legs 8 and 15. Find the sine, the cosine and the tangent of the angle opposite the leg 8.
2. An acute angle has $\cos A = 0.6$. Find $\sin A$ and $\tan A$.
3. Can an acute angle have $\tan A = 3$? Can it have $\sin A = 1.2$? Give reasons.
:::
