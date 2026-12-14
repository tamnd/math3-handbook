---
title: Roots of unity and regular polygons
---

Over the real numbers the equation $x^6 = 1$ has two solutions, $1$ and $-1$. Over the complex numbers it has six. They lie on the unit circle at equal steps, and they are the vertices of a regular hexagon (@fig:unity-opening).

::: figure fig:unity-opening {fig=s23-unity-opening width=0.5}
The six solutions of $z^6 = 1$. Each one is the one before it turned by $60^\circ$ about $0$, and together they are the vertices of a regular hexagon. Only $1$ and $-1$ are real.
:::

Chapter 9 gave a formula for the powers of a complex number in polar form. This chapter uses it the other way round, to solve $z^n = w$. The solutions of $z^n = 1$ are the $n$-th roots of unity. They are the vertices of a regular polygon with $n$ sides, and they are all powers of one number $\omega$. Questions about regular polygons then become computations with $\omega$, and some computations with $\omega$ give exact values such as $\cos 72^\circ$.

## Goals

After this chapter you can:

1. find all solutions of $z^n = 1$, and draw them as the vertices of a regular polygon;
2. find all $n$-th roots of a complex number from its polar form, and the square roots of $a + bi$ from its real and imaginary parts;
3. solve quadratic equations with complex coefficients;
4. compute sums and products of roots of unity, and decide which roots of unity are primitive;
5. compute the vertices of a regular polygon from its centre and one vertex, and test whether a triangle is equilateral.

## What you need

You need Chapters 6 to 9: the [[modulus]] and the [[argument]] of a complex number, the [[polar-form]] $r(\cos\theta + i\sin\theta)$, multiplication as a turn and a stretch, and [[de-moivre-formula|De Moivre's formula]] $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$. From earlier volumes you need the quadratic formula, the sum and the product of the roots of a quadratic equation, and the sum of a geometric sequence.

::: note {for=teachers}
Section 1 solves $z^n = 1$ with De Moivre's formula and names $\omega$. Section 2 moves the same polygon to the $n$-th roots of any number, and also gives square roots in the form $a + bi$ and the quadratic formula over $\mathbb{C}$. Section 3 proves that the roots of unity add up to 0 and uses it to compute $\cos 72^\circ$. Section 4 turns regular polygons into algebra. The usual difficulty is the count. Learners take a real root of both sides and lose solutions (@pit:uni-real-root). Or they list $k = 0, 1, \dots, n$ and get one point twice (@pit:uni-count). Ask the class to draw each answer as a polygon: a wrong count shows at once. Chapter 11 needs the factorization of a polynomial into factors $z - c$, and @exr:uni-z4-real prepares it.
:::
