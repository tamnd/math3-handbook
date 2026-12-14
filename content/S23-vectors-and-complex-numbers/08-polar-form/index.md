---
title: "Turn and stretch: the polar form"
---

Take the triangle with the corners $1$, $2$ and $2 + i$, and multiply each corner by $1 + i$. The new corners are $1 + i$, $2 + 2i$ and $1 + 3i$ (@fig:polar-opening). The new triangle has the same shape as the old one. It is the old triangle turned about $0$ through $\pi/4$, that is $45^\circ$, and stretched by the factor $\sqrt{2}$.

::: figure fig:polar-opening {fig=s23-polar-opening width=0.5}
The triangle $T$ and its image $(1 + i)T$. Multiplication by $1 + i$ turns each point about $0$ through $\pi/4$ and stretches its distance from $0$ by $\sqrt{2}$.
:::

In Chapter 7 the sum of two complex numbers was the sum of two vectors, as in Chapter 1. The product had no picture yet. This chapter gives it one. We describe each complex number by its distance from $0$ and its direction. In this description, multiplication turns and stretches, as the triangle shows.

## Goals

After this chapter you can:

1. find the arguments and the principal argument of a complex number that is not $0$;
2. write a complex number in polar form, and change a polar form back to the form $a + bi$;
3. multiply and divide complex numbers in polar form, and explain the product as a turn and a stretch;
4. turn a point about any centre through a given angle, and find the corners of squares and equilateral triangles;
5. avoid three traps of the principal argument: its range, the arctangent, and the argument of a product.

## What you need

You need Chapters 6 and 7: [[complex-number|complex numbers]], the [[complex-plane|complex plane]], the [[complex-conjugate|conjugate]] and the [[modulus|modulus]]. From earlier volumes you need the sine and the cosine of any angle, angles in radians, and the addition formulas
$$ \cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta, \qquad \sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta. $$ {#eq:polar-addition}
In this chapter angles are in radians, so $\pi$ is $180^\circ$. We sometimes give the degrees as well.

::: note {for=teachers}
Section 1 defines an argument as any angle of the direction, and then picks one value in $(-\pi, \pi]$. This is the convention of Mathlib and of most calculators, but some school books use $[0, 2\pi)$. Students who learnt the other range need @pit:polar-arg-range and @exr:polar-arg-traps. The arctangent of $b/a$ in the wrong quadrant is the most frequent error in tests. Section 3 is the centre of the chapter: the addition formulas prove that multiplication turns and stretches. Section 4 uses this for rotations, and it prepares the regular polygons of Chapter 10.
:::
