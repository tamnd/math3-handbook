---
title: Multiple angles
---

De Moivre's formula gives the same number in two ways. Write $c = \cos\theta$ and $s = \sin\theta$. Then
$$ \cos n\theta + i\sin n\theta = (c + is)^n. $$
The left side is in Cartesian form. We expand the right side with the binomial theorem and compare the real parts and the imaginary parts. This gives formulas for $\cos n\theta$ and $\sin n\theta$ in terms of $c$ and $s$.

## Cosine and sine of $3\theta$

::: proposition prop:moivre-triple (Triple angles)
For every real $\theta$,
$$ \cos 3\theta = 4\cos^3\theta - 3\cos\theta, $$ {#eq:moivre-cos3}
$$ \sin 3\theta = 3\sin\theta - 4\sin^3\theta. $$ {#eq:moivre-sin3}
:::

::: proof
By @thm:moivre-formula and the binomial theorem, with $i^2 = -1$ and $i^3 = -i$,
$$ \cos 3\theta + i\sin 3\theta = (c + is)^3 = c^3 + 3c^2(is) + 3c(is)^2 + (is)^3 = (c^3 - 3cs^2) + i(3c^2 s - s^3). $$
Two complex numbers are equal when their real parts and imaginary parts are equal. So $\cos 3\theta = c^3 - 3cs^2$ and $\sin 3\theta = 3c^2 s - s^3$. With $s^2 = 1 - c^2$ the first gives $c^3 - 3c(1 - c^2) = 4c^3 - 3c$. With $c^2 = 1 - s^2$ the second gives $3(1 - s^2)s - s^3 = 3s - 4s^3$.
:::

::: lean prop:moivre-triple
:::

The same method works for every $n$. The expansion of $(c + is)^n$ has $n + 1$ terms, and the terms with even powers of $i$ are real.

::: example ex:moivre-cos4
For $n = 4$,
$$ (c + is)^4 = c^4 + 4ic^3 s - 6c^2 s^2 - 4ics^3 + s^4. $$
The real part is $\cos 4\theta = c^4 - 6c^2 s^2 + s^4$. With $s^2 = 1 - c^2$ this is
$$ c^4 - 6c^2(1 - c^2) + (1 - c^2)^2 = 8c^4 - 8c^2 + 1. $$
Check at $\theta = 0$: both sides are $1$. Check at $\theta = \pi/4$: $\cos\pi = -1$ and $8 \cdot \frac{1}{4} - 8 \cdot \frac{1}{2} + 1 = -1$.
:::

## An equation of degree three

@eq:moivre-cos3 turns a question about angles into a cubic equation.

::: example ex:moivre-cos20
Let $x = \cos 20^\circ$. Since $\cos 60^\circ = \frac{1}{2}$, @eq:moivre-cos3 with $\theta = 20^\circ$ gives $4x^3 - 3x = \frac{1}{2}$, so
$$ 8x^3 - 6x - 1 = 0. $$
The angles $100^\circ$ and $140^\circ$ also satisfy $\cos 3\theta = \frac{1}{2}$, since $300^\circ$ and $420^\circ$ point in the same directions as $-60^\circ$ and $60^\circ$. So the three roots of this cubic are $\cos 20^\circ$, $\cos 100^\circ$ and $\cos 140^\circ$ (@fig:moivre-triple-angle). They are three different real numbers.
:::

::: figure fig:moivre-triple-angle {fig=s23-moivre-triple-angle width=0.7}
The curve $y = 4x^3 - 3x$ and the line $y = \frac{1}{2}$. They meet at $x = \cos 20^\circ$, $\cos 100^\circ$ and $\cos 140^\circ$, the three real roots of $8x^3 - 6x - 1 = 0$.
:::

This cubic has three real roots. Chapter 6 told how the formula for cubic equations gives such real roots only by a detour through complex numbers. Here we found the roots with a cosine instead.

## Powers of cosines

We can also go the other way, and write $\cos^n\theta$ with the cosines of $n\theta$, $(n - 2)\theta$, and so on. Such formulas help to integrate $\cos^n\theta$ in calculus. The tool is the next proposition.

::: proposition prop:moivre-z-plus-inverse (Sums with the inverse)
Let $z = \cos\theta + i\sin\theta$. For every integer $n$,
$$ z^n + \frac{1}{z^n} = 2\cos n\theta \quad\text{and}\quad z^n - \frac{1}{z^n} = 2i\sin n\theta. $$ {#eq:moivre-z-plus-inverse}
:::

::: proof
By @thm:moivre-formula, $z^n = \cos n\theta + i\sin n\theta$ and $z^{-n} = \cos(-n\theta) + i\sin(-n\theta) = \cos n\theta - i\sin n\theta$. Add and subtract these two equations.
:::

::: lean prop:moivre-z-plus-inverse
:::

So $z^n$ and $z^{-n}$ are mirror images in the real axis, and their sum is real (@fig:moivre-z-plus-inverse).

::: figure fig:moivre-z-plus-inverse {fig=s23-moivre-z-plus-inverse width=0.55}
For $|z| = 1$ the points $z$ and $1/z = \bar z$ are mirror images in the real axis. Their sum is the fourth corner of a rhombus, the real number $2\cos\theta$.
:::

::: example ex:moivre-cos-cubed
Let $z = \cos\theta + i\sin\theta$, so $2\cos\theta = z + z^{-1}$. By the binomial theorem,
$$ (z + z^{-1})^3 = z^3 + 3z + 3z^{-1} + z^{-3} = (z^3 + z^{-3}) + 3(z + z^{-1}). $$
By @eq:moivre-z-plus-inverse this says $8\cos^3\theta = 2\cos 3\theta + 6\cos\theta$, so
$$ \cos^3\theta = \tfrac{1}{4}(\cos 3\theta + 3\cos\theta). $$
In the same way, $(z + z^{-1})^4 = (z^4 + z^{-4}) + 4(z^2 + z^{-2}) + 6$ gives
$$ \cos^4\theta = \tfrac{1}{8}(\cos 4\theta + 4\cos 2\theta + 3). $$
:::

::: check chk:moivre-multiple
1. If $\cos\theta = \frac{1}{3}$, what is $\cos 3\theta$?
2. Use @eq:moivre-sin3 to compute $\sin 3\theta$ for $\theta = \pi/6$, and compare with $\sin(\pi/2)$.
3. Expand $(z - z^{-1})^3$ to show $\sin^3\theta = \frac{1}{4}(3\sin\theta - \sin 3\theta)$.
:::
