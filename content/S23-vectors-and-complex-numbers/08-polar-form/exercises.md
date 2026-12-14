---
title: Exercises
---

::: exercise exr:polar-args-basic {level=1}
Find the principal argument. Draw each number first.

(a) $4$ (b) $-4i$ (c) $-3 + 3i$ (d) $\sqrt{3} - i$ (e) $-1 - \sqrt{3}\,i$
:::

::: exercise exr:polar-to-cartesian {level=1}
Write in the form $a + bi$.

(a) $2\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$ (b) $3(\cos\pi + i\sin\pi)$ (c) $4\left(\cos\left(-\frac{\pi}{6}\right) + i\sin\left(-\frac{\pi}{6}\right)\right)$ (d) $\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}$
:::

::: exercise exr:polar-to-polar {level=1}
Write in polar form with the principal argument.

(a) $5i$ (b) $-2$ (c) $1 - i$ (d) $-1 + \sqrt{3}\,i$ (e) $-3\sqrt{3} - 3i$
:::

::: exercise exr:polar-multiply-basic {level=1}
Let $z = 2\left(\cos\frac{\pi}{12} + i\sin\frac{\pi}{12}\right)$ and $w = 4\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$. Compute $zw$ and $w/z$ in polar form, and then in the form $a + bi$.
:::

::: exercise exr:polar-times-i-basic {level=1}
Let $z = 2 + 5i$. Compute $iz$, $-z$ and $-iz$, and draw the four numbers. Describe each multiplication as a turn.
:::

::: exercise exr:polar-arg-traps {level=2}
This exercise practises @pit:polar-arg-range.

(a) Give $\arg(-i)$ and $\arg(-1 - i)$ in this book, and in a book that uses the range $[0, 2\pi)$.

(b) Sam computes $\arg(-2 - 2\sqrt{3}\,i) = \arctan\sqrt{3} = \pi/3$. Explain the error to Sam, and find the correct value.

(c) Let $z = w = -\sqrt{3} + i$. Compute $\arg z + \arg w$, the product $zw$, and $\arg(zw)$. Which multiple of $2\pi$ separates the two angles?

(d) For which $z \ne 0$ is $\arg \overline{z} \ne -\arg z$?
:::

::: exercise exr:polar-not-polar {level=2}
Each expression is not a polar form. Rewrite it as a polar form with the principal argument.

(a) $-3\left(\cos\frac{\pi}{5} + i\sin\frac{\pi}{5}\right)$ (b) $2\left(\cos\frac{\pi}{7} - i\sin\frac{\pi}{7}\right)$ (c) $4\left(\sin\frac{\pi}{3} + i\cos\frac{\pi}{3}\right)$
:::

::: exercise exr:polar-exact-cos {level=2}
Compute $(\sqrt{3} + i)(1 + i)$ in two ways: multiplied out, and in polar form. Deduce the exact values of $\cos\frac{5\pi}{12}$ and $\sin\frac{5\pi}{12}$.
:::

::: exercise exr:polar-modulus-product {level=2}
Without multiplying out, compute
$$ \left| \frac{(1 + 2i)^3 (3 - 4i)}{(2 - i)^2} \right|. $$
:::

::: exercise exr:polar-rotate-point {level=2}
Turn $z = 4 + i$ about $c = 1 + 2i$ through (a) $\pi/2$, (b) $\pi$, (c) $\pi/3$. Check each answer: the distance to $c$ must stay $\sqrt{10}$.
:::

::: exercise exr:polar-square {level=2}
The points $a = 1 + i$ and $b = 4 + 2i$ are neighbouring corners of a square. Find the other two corners of both squares with the side $ab$. Draw them.
:::

::: exercise exr:polar-region {level=2}
Shade the set of points $z$ in the complex plane.

(a) $\arg z = \pi/3$ (b) $\pi/4 \le \arg z \le 3\pi/4$ and $1 \le |z| \le 2$ (c) $\arg z > \pi/2$

In (a), explain why the set is a ray and not a whole line.
:::

::: exercise exr:polar-arg-sum-rule {level=3}
Let $\operatorname{Re} z > 0$ and $\operatorname{Re} w > 0$. Prove that $\arg(zw) = \arg z + \arg w$. Find an example with $\operatorname{Re} z > 0$ and $\operatorname{Re} w < 0$ where the rule fails.
:::

::: exercise exr:polar-two-rotations {level=3}
First turn the plane about $0$ through $\pi/2$, and then turn it about $1$ through $\pi/2$.

(a) Show that the two turns together send $z$ to $-z + (1 - i)$.

(b) Show that this is the half turn about one point, and find the point.
:::

::: exercise exr:polar-equilateral-test {level=3}
Let $z$ and $w$ be complex numbers that are not $0$. Prove that the triangle with the corners $0$, $z$, $w$ is equilateral exactly when $z^2 - zw + w^2 = 0$.
:::

::: exercise exr:polar-cosine-rule {level=3}
Let $z = r(\cos\alpha + i\sin\alpha)$ and $w = s(\cos\beta + i\sin\beta)$. Prove that
$$ |z + w|^2 = r^2 + s^2 + 2rs\cos(\alpha - \beta). $$
Which result of Chapter 3 is this?
:::

::: exercise exr:polar-arctan-sum {level=3}
Compute $(2 + i)(3 + i)$ and use @thm:polar-product to prove that
$$ \arctan\frac{1}{2} + \arctan\frac{1}{3} = \frac{\pi}{4}. $$
:::

::: exercise exr:polar-napoleon {level=4 source=coxeter1967}
On each side of a triangle, draw an equilateral triangle outside it. Prove that the centres of the three equilateral triangles are the corners of an equilateral triangle. This is Napoleon's theorem.
:::

## Talk about it

1. Your calculator gives angles in $(-180^\circ, 180^\circ]$, and a friend's calculator gives them in $[0^\circ, 360^\circ)$. Discuss when the two answers differ, and how to change one into the other.
2. Explain why the number $0$ has no argument, and why we must write $z \ne 0$ in each statement about $\arg z$.
3. Explain to a friend why multiplication by $i$ is a quarter turn. Give one reason with the polar form and one reason with the components $i(a + bi) = -b + ai$.
4. Project: draw a triangle on squared paper, multiply its corners by $1 + 2i$, and draw the image. Measure the angle of the turn and the factor of the stretch, and compare them with $\arg(1 + 2i)$ and $|1 + 2i|$.
