---
title: Exercises
---

::: exercise exr:uni-list {level=1}
Write the roots of unity in the form $a + bi$, and draw each set in the plane.

(a) The sixth roots of unity. (b) The eighth roots of unity. (c) The twelfth roots of unity with $a \ge 0$ and $b \ge 0$.
:::

::: exercise exr:uni-powers {level=1}
Let $n = 7$ and $\omega = \cos\frac{2\pi}{7} + i\sin\frac{2\pi}{7}$. Write each number as $\omega^k$ with $0 \le k \le 6$.

(a) $\omega^{15}$ (b) $\omega^{-3}$ (c) $\omega^{50}$ (d) $\overline{\omega^5}$ (e) $\omega^4\,\omega^6$
:::

::: exercise exr:uni-cube-roots {level=1}
Find all cube roots of each number. Give the roots of (a) and (b) in the form $a + bi$, and the roots of (c) in polar form.

(a) $27$ (b) $-i$ (c) $1 + i$
:::

::: exercise exr:uni-square-roots {level=1}
Find the square roots in the form $a + bi$, with the method of @ex:uni-square-root.

(a) $-3 - 4i$ (b) $8 - 6i$ (c) $2i$
:::

::: exercise exr:uni-is-root {level=1}
Which of these numbers are roots of unity? For each one that is, give the smallest $n \ge 1$ with $z^n = 1$.

(a) $-1$ (b) $i$ (c) $\frac{1 + i}{\sqrt{2}}$ (d) $1 + i$ (e) $\frac{-1 + \sqrt{3}\,i}{2}$ (f) $\frac{1 + i}{2}$
:::

::: exercise exr:uni-quadratic {level=2}
Solve the equations, and check one solution of each by substitution.

(a) $z^2 - (3 + i)\,z + (2 + 2i) = 0$ (b) $z^2 + iz + 2 = 0$
:::

::: exercise exr:uni-z6 {level=2}
Solve $z^6 + 7z^3 - 8 = 0$. Give all six solutions in the form $a + bi$. (Put $u = z^3$ first.)
:::

::: exercise exr:uni-sum-cos7 {level=2}
Prove that $\cos\frac{2\pi}{7} + \cos\frac{4\pi}{7} + \cos\frac{6\pi}{7} = -\frac{1}{2}$.
:::

::: exercise exr:uni-power-sums {level=2}
Let $\omega = \cos 60^\circ + i\sin 60^\circ$. Compute, with reasons:

(a) $1 + \omega^2 + \omega^4$ (b) $\omega + \omega^3 + \omega^5$ (c) $\sum_{k = 0}^{5} \omega^{3k}$ (d) $(1 + \omega)(1 + \omega^5)$
:::

::: exercise exr:uni-primitive-list {level=2}
For $n = 6$, $n = 8$ and $n = 10$, list the numbers $k$ with $0 \le k \le n - 1$ for which $\omega^k$ is a primitive $n$-th root of unity. How many primitive roots are there in each case? Write the primitive sixth roots of unity in the form $a + bi$.
:::

::: exercise exr:uni-hexagon {level=2}
A regular hexagon has the centre $2 + i$ and the vertex $4 + i$. Find its other five vertices in the form $a + bi$, with exact values.
:::

::: exercise exr:uni-third-vertex {level=2}
Let $a = 1 + i$ and $b = 4 + 2i$. Find the two points $c$ for which $a$, $b$, $c$ are the vertices of an equilateral triangle.
:::

::: exercise exr:uni-z4-real {level=2}
(a) Solve $z^4 = -4$.

(b) Multiply out $(z - (1 + i))(z - (1 - i))$ and $(z + 1 - i)(z + 1 + i)$. Show that the product of the two results is $z^4 + 4$. So $z^4 + 4$ is a product of two quadratic factors with real coefficients.
:::

::: exercise exr:uni-cos-sum-alpha {level=3}
Let $n \ge 2$ and let $\alpha$ be a real number. Prove that
$$ \sum_{k = 0}^{n - 1} \cos\left(\alpha + \frac{2\pi k}{n}\right) = 0 \quad\text{and}\quad \sum_{k = 0}^{n - 1} \sin\left(\alpha + \frac{2\pi k}{n}\right) = 0. $$
:::

::: exercise exr:uni-golden {level=3}
(a) In the regular pentagon of the fifth roots of unity, the diagonal from $1$ to $\omega^2$ has the length $|1 - \omega^2|$. Prove that the diagonal divided by the side is $\frac{1 + \sqrt{5}}{2}$.

(b) Deduce that $\cos 36^\circ = \frac{1 + \sqrt{5}}{4}$.
:::

::: exercise exr:uni-order-divides {level=3}
Let $\zeta$ be an $n$-th root of unity, and let $d$ be the smallest whole number $d \ge 1$ with $\zeta^d = 1$. Prove that $d$ divides $n$, and that $\zeta$ is a primitive $d$-th root of unity. Check the count $12 = 1 + 1 + 2 + 2 + 2 + 4$ for the twelfth roots of unity of @fig:unity-primitive.
:::

::: exercise exr:uni-circle-triangle {level=3}
Let $a$, $b$, $c$ lie on the unit circle, with $a + b + c = 0$. Prove that the triangle $abc$ is equilateral.
:::

::: exercise exr:uni-sum-squares {level=3}
Let $n \ge 2$, and let $z$ be a point of the unit circle. Prove that the sum of the squares of the distances from $z$ to the $n$ vertices $1, \omega, \dots, \omega^{n - 1}$ is $2n$. The answer does not depend on $z$.
:::

::: exercise exr:uni-binomial {level=4 source=andreescu2005}
Let $n \ge 1$. Prove that
$$ \binom{n}{0} + \binom{n}{3} + \binom{n}{6} + \dots = \frac{1}{3}\left(2^n + 2\cos\frac{n\pi}{3}\right), $$
where the sum on the left runs over the binomial coefficients $\binom{n}{k}$ with $k$ a multiple of 3.
:::

::: exercise exr:uni-napoleon {level=4 source=coxeter1967}
On each side of a triangle, draw an equilateral triangle outside it. Prove that the centres of the three equilateral triangles are the vertices of an equilateral triangle.
:::

## Talk about it

1. A friend writes $i = \sqrt{-1}$ and then $\sqrt{-1}\,\sqrt{-1} = \sqrt{1} = 1$. Find the error with @pit:uni-root-sign, and agree on a way to write square roots of negative numbers.
2. Explain to a friend why the $n$-th roots of unity are the vertices of a regular polygon. Use the turn by $\omega$, and no formulas for sines and cosines.
3. The real equation $x^n = 1$ has one or two solutions, and the complex equation $z^n = 1$ has $n$. Why does the graph of $y = x^n - 1$ not show the other solutions, and what picture does show them?
4. Project: mark the twelfth roots of unity on a circle. For each $m$ from 1 to 6, start at $1$ and join each point to the point $m$ steps further on. For which $m$ does one closed path pass through all twelve points? Compare with @prop:uni-primitive.
