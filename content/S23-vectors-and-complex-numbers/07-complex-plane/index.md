---
title: The complex plane
---

On the number line, multiplication by $-1$ takes 2 to $-2$, 3 to $-3$, and each number to its mirror image at 0. We can also see it as a half turn of the line about 0 (@fig:plane-opening (a)). Now look for a number $i$ with $i \cdot i = -1$. Multiplication by $i$, done twice, must be the half turn. Half of a half turn is a quarter turn, and a quarter turn takes 2 off the line to a point above 0 (@fig:plane-opening (b)). So the place of $i$ is not on the number line but in the plane.

::: figure fig:plane-opening {fig=s23-plane-opening width=0.8}
(a) Multiplication by $-1$ takes 2 to $-2$: a half turn about 0. (b) If multiplication by $i$ is a quarter turn, two of them make the half turn, and $i \cdot i = -1$. The number $2i$ lies off the line.
:::

This chapter draws each complex number $a + bi$ as the point $(a, b)$. Then the sum of two complex numbers is the sum of two vectors, the modulus $|z|$ is a distance, and the conjugate is a mirror image. Circles and other sets of points get short equations in $z$. At the end we prove the idea of the picture above: multiplication by $i$ is a quarter turn.

## Goals

After this chapter you can:

1. draw complex numbers as points and as arrows, and add and subtract them with the parallelogram rule;
2. compute the modulus of a complex number and the distance between two points, and use the rules $|zw| = |z|\,|w|$ and $|z + w| \le |z| + |w|$;
3. describe circles, discs and other regions with equations and inequalities in $z$;
4. read the conjugate and the opposite as reflections and a half turn, and multiplication by $i$ as a quarter turn.

## What you need

You need Chapter 6: complex numbers, their arithmetic and the conjugate. From Chapters 1 to 3 you need the parallelogram rule, vectors in components, the distance formula and the turn $(a, b) \mapsto (-b, a)$ by $90^\circ$. From earlier volumes you need the equation of a circle, $(x - p)^2 + (y - q)^2 = r^2$.

::: note {for=teachers}
The chapter joins the two halves of the volume. Much of it is a translation: a sum of complex numbers is a sum of vectors, and the modulus is the length of a vector. Students who see this early need less new work. The usual errors are $|3 + 4i| = \sqrt{9 - 16}$ (@pit:plane-modulus-i), the wrong sign of the centre of a circle such as $|z + 1 - 2i| = 1$ (@pit:plane-centre-sign), and a product of complex numbers computed part by part (@pit:plane-product). The proposition on multiplication by $i$ in Section 4 prepares Chapter 8, where each multiplication becomes a turn and a stretch.
:::
