---
title: "Computing with exact values"
---

A number such as $\frac{\sqrt3}{2}$ is exact, and a number such as 0.8660 is rounded. In this section we compute with the exact values of Section 1. We simplify expressions, solve triangles, and test formulas.

## Exact values and approximations

An **exact value** is a number written with whole numbers, fractions and roots, with no rounding. The numbers $\frac12$, $\sqrt3$ and $\frac{\sqrt2}{2}$ are exact values. A decimal such as 0.8660 is an approximation of $\frac{\sqrt3}{2}$: it agrees with the exact value to four digits, and the error is less than 0.00005.

Exact values follow the rules of square roots from S15. For example, $\left(\frac{\sqrt3}{2}\right)^2 = \frac{3}{4}$ exactly, but $0.8660^2 = 0.74995600$, which is not $\frac34$. Errors of rounding grow when we compute with approximations. With exact values there are no such errors, and we round only once, at the end, if we need a decimal.

::: example ex:spa-expressions (Three expressions)
Find the exact values.

(a) $\sin 30^\circ \cos 60^\circ + \cos 30^\circ \sin 60^\circ = \frac12 \cdot \frac12 + \frac{\sqrt3}{2} \cdot \frac{\sqrt3}{2} = \frac14 + \frac34 = 1$.

(b) $\tan^2 60^\circ - 2 \sin^2 45^\circ = (\sqrt3)^2 - 2 \cdot \left(\frac{\sqrt2}{2}\right)^2 = 3 - 2 \cdot \frac24 = 2$.

(c) $\dfrac{\sin 60^\circ}{1 + \cos 60^\circ} = \dfrac{\sqrt3 / 2}{3/2} = \dfrac{\sqrt3}{3}$.

The answer to (c) is $\tan 30^\circ$. This is the rule of @exr:rtt-half-tangent, $\tan \frac{A}{2} = \frac{\sin A}{1 + \cos A}$, for $A = 60^\circ$.
:::

As in (a) and (c), the answers are often simpler than the questions. Chapter 9 explains why (a) gives 1.

## Rationalizing the denominator

The tangent of $30^\circ$ came out as $\frac{1}{\sqrt3}$. We prefer $\frac{\sqrt3}{3}$, with no root in the denominator, as in S15 (@def:surd-rationalize). Both are the same number, and the second is easier to compare and to add. To remove a sum such as $a + \sqrt b$ from a denominator, multiply the top and the bottom by $a - \sqrt b$ (@prop:surd-conjugate-product).

::: example ex:spa-rationalize (A root in a sum)
Find $\dfrac{1}{1 + \tan 30^\circ}$ with a rational denominator.

First, $1 + \tan 30^\circ = 1 + \frac{\sqrt3}{3} = \frac{3 + \sqrt3}{3}$. So
$$ \frac{1}{1 + \tan 30^\circ} = \frac{3}{3 + \sqrt3} = \frac{3(3 - \sqrt3)}{(3 + \sqrt3)(3 - \sqrt3)} = \frac{3(3 - \sqrt3)}{9 - 3} = \frac{3 - \sqrt3}{2} . $$
A check with a calculator: both sides are about 0.6340.
:::

## Solving triangles exactly

When the angles of a right triangle are special, its sides are exact values. The rules of Chapter 1 still hold: the legs are $c \sin A$ and $c \cos A$, and the opposite side is the adjacent side times $\tan A$.

::: example ex:spa-hypotenuse-ten (The hypotenuse 10 and the angle 60°)
A right triangle has the hypotenuse 10 and an angle of $60^\circ$. The side opposite $60^\circ$ is $10 \sin 60^\circ = 5\sqrt3$, and the side adjacent to it is $10 \cos 60^\circ = 5$. The area is $\frac12 \cdot 5 \cdot 5\sqrt3 = \frac{25\sqrt3}{2}$.
:::

::: example ex:spa-hexagon (A regular hexagon)
A regular hexagon has the side 2. Find the distance between two opposite sides, and the area.

The lines from the centre to the six vertices cut the hexagon into six triangles. Each has the angle $\frac{360^\circ}{6} = 60^\circ$ at the centre, and two equal sides, so its other two angles are also $60^\circ$ (@thm:cgr-base-angles and @thm:pll-angle-sum). So the six triangles are equilateral with the side 2. The height of each is $2 \sin 60^\circ = \sqrt3$. The distance between two opposite sides is two such heights, $2\sqrt3$. The area is $6 \cdot \frac12 \cdot 2 \cdot \sqrt3 = 6\sqrt3 \approx 10.39$.
:::

The next example uses an isosceles triangle in a new way. Section 3 uses the same idea to halve an angle.

::: example ex:spa-two-angles (Two angles, one length)
A triangle $ABC$ has the right angle at $C$ and $\angle A = 30^\circ$. A point $D$ on the leg $CA$ has $\angle BDC = 60^\circ$ and $AD = 20$. Find $BC$.

The angle $ADB$ is $180^\circ - 60^\circ = 120^\circ$. The angles of the triangle $ABD$ add up to $180^\circ$, so $\angle ABD = 180^\circ - 30^\circ - 120^\circ = 30^\circ$. The triangle $ABD$ has two angles of $30^\circ$, so $BD = AD = 20$ (@thm:iso-converse). In the right triangle $BCD$, the side opposite $60^\circ$ is $BC = 20 \sin 60^\circ = 10\sqrt3 \approx 17.32$.
:::

In Chapter 3, $A$ and $D$ are two places on the ground, and $B$ is the top of a tower. The example then measures the height of the tower.

## Testing a formula

Exact values are a good test for a formula. Put a special angle into both sides. If the two sides do not agree, the formula is false. If they agree, the formula may be true, but one angle does not prove it.

::: pitfall pit:spa-add (The ratios do not add)
Is $\sin(A + B) = \sin A + \sin B$? Try $A = B = 30^\circ$. The left side is $\sin 60^\circ = \frac{\sqrt3}{2} \approx 0.866$, and the right side is $\frac12 + \frac12 = 1$. So the rule is false. In the same way, $\tan(30^\circ + 30^\circ) = \sqrt3$, but $2 \tan 30^\circ = \frac{2\sqrt3}{3} \approx 1.155$. Chapter 9 gives the true rules for $\sin(A + B)$ and $\tan(A + B)$.
:::

::: example ex:spa-test (A formula that passes the test)
Test the formula $\sin 2A = 2 \sin A \cos A$ for $A = 30^\circ$. The left side is $\sin 60^\circ = \frac{\sqrt3}{2}$. The right side is $2 \cdot \frac12 \cdot \frac{\sqrt3}{2} = \frac{\sqrt3}{2}$. They agree. The formula also passes for $A = 15^\circ$ and for $A = 22.5^\circ$ with the values of Section 3, and Chapter 10 proves it for all angles.
:::

::: check chk:spa-exact
1. Find the exact value of $\sin^2 60^\circ + \cos^2 45^\circ - \tan 45^\circ$.
2. Write $\dfrac{2}{\sqrt3 - 1}$ with a rational denominator.
3. A right triangle has the hypotenuse 8 and an angle of $45^\circ$. Find its legs and its area exactly.
4. Test the formula $\cos 2A = 2 \cos A - 1$ with $A = 30^\circ$. Is it true?
:::
