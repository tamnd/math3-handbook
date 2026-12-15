---
title: Double angles and half angles
---

We know that $\sin 30^\circ = \frac12$. Is $\sin 60^\circ$ twice as much? Twice $\frac12$ is 1, but $\sin 60^\circ = \frac{\sqrt3}{2} \approx 0.866$. So doubling the angle does not double the sine. @fig:afm-opening of Chapter 9 showed the same thing for a sum of two different angles. @fig:dha-opening shows a triangle that gives the true rule for a double angle.

::: figure fig:dha-opening {fig=s19-dha-opening width=0.7}
The triangle $OAB$ has two sides of length 1 and the angle $2a$ between them. The line $OM$ to the midpoint of $AB$ halves the angle, so $OM = \cos a$ and $AM = \sin a$. The height of $B$ over $OA$ is $\sin 2a$.
:::

The area of the triangle $OAB$ is half the base $OA = 1$ times the height $\sin 2a$. The line $OM$ also cuts the triangle into two right triangles, each with the legs $\cos a$ and $\sin a$. So the area is also $2 \cdot \frac12 \sin a \cos a$. The two areas are equal, so $\sin 2a = 2\sin a \cos a$. The factor $\cos a$ is less than 1, and this is why $\sin 2a$ is less than $2\sin a$.

In this chapter we get this rule and its partners from the addition formulas of Chapter 9, for all angles. Then we turn them around and find the sine and the cosine of half an angle. Chapter 2 found exact values such as $\cos 15^\circ$ and $\cos 36^\circ$ with clever triangles. Here the same values come from formulas, with no figure, and we find all the right triangles with whole sides.

::: note {for=teachers}
Section 1 puts $b = a$ in the addition formulas. Section 2 reads the formula for $\cos 2a$ backwards: first as power reduction, then as the half angle formulas with their sign question. Section 3 gives the triple angle formulas and uses them for $\cos 36^\circ$, which Chapter 2 found from the golden triangle; compare the two proofs with the class. Section 4 writes the sine and the cosine as fractions in $t = \tan\frac{x}{2}$ and finds all the points of the unit circle with rational coordinates. Students often write $\sin 2x = 2\sin x$ and forget the sign in the half angle formulas; both errors show up with one test angle.
:::

## Goals

After this chapter you can:

1. write $\sin 2a$, $\cos 2a$ and $\tan 2a$ in terms of the functions of $a$, and use the three forms of $\cos 2a$;
2. replace $\sin^2 x$ and $\cos^2 x$ by expressions in $\cos 2x$, and find the sine, the cosine and the tangent of half an angle with the right sign;
3. use the triple angle formulas, and prove again with them that $\cos 36^\circ = \frac{1 + \sqrt5}{4}$;
4. write $\sin x$ and $\cos x$ in terms of $t = \tan\frac{x}{2}$, and use this to find Pythagorean triples.

## What you need

From Chapter 9 you need the addition formulas @thm:afm-addition, the formula for $\tan(a + b)$ in @thm:afm-tangent, and the harmonic form @thm:afm-harmonic. From Chapter 2 you need the exact values for $30^\circ$, $45^\circ$ and $60^\circ$ (@prop:spa-values), and it helps to know the values for $15^\circ$ and $36^\circ$ found there. From Chapter 5 you need the point $(\cos\theta, \sin\theta)$ of the angle $\theta$ (@def:uci-sin-cos), the symmetry rules (@thm:uci-symmetry) and the signs of the sine and the cosine in the four quarters of the circle. From Chapter 6 you need radians. From Chapter 8 you need $\sin^2\theta + \cos^2\theta = 1$. From S12 you need Pythagorean triples (@def:pyth-triple), and from S16 you need isosceles and similar triangles.
