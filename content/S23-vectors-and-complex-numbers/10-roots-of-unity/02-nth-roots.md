---
title: The n-th roots of any number
---

Which numbers $z$ have $z^3 = 8i$? Over the real numbers the question makes no sense, because $8i$ is not real. Over the complex numbers it has three answers, and the polar form finds them in the same way as in Section 1.

::: definition def:uni-nth-root (n-th root)
Let $w$ be a complex number and let $n \ge 1$ be a whole number. A complex number $z$ with $z^n = w$ is an **n-th root** of $w$. For $n = 2$ and $n = 3$ we also say square root and cube root.
:::

::: lean def:uni-nth-root
:::

For a positive real number $\rho$ we write $\rho^{1/n}$ for its positive real $n$-th root, as in earlier volumes. So $8^{1/3} = 2$ and $16^{1/4} = 2$.

::: theorem thm:uni-nth-roots (The n-th roots of a complex number)
Let $w \ne 0$ have the polar form $w = \rho(\cos\varphi + i\sin\varphi)$, and let $n \ge 1$. Then $w$ has exactly $n$ different $n$-th roots,
$$ z_k = \rho^{1/n}\left(\cos\frac{\varphi + 2\pi k}{n} + i\sin\frac{\varphi + 2\pi k}{n}\right), \qquad k = 0, 1, \dots, n - 1. $$ {#eq:uni-nth-roots}
They are $z_k = z_0\,\omega^k$. For $n \ge 3$ they are the vertices of a regular polygon with centre $0$ on the circle of radius $\rho^{1/n}$.
:::

::: proof
By De Moivre's formula, $z_0^n = \rho\,(\cos\varphi + i\sin\varphi) = w$. So $z_0$ is an $n$-th root of $w$, and $z_0 \ne 0$. For each complex number $z$,
$$ z^n = w \iff z^n = z_0^n \iff \left(\frac{z}{z_0}\right)^n = 1. $$
By @thm:uni-roots-of-unity the last equation holds exactly when $\frac{z}{z_0} = \omega^k$ for one $k$ in $0, 1, \dots, n - 1$. So the $n$-th roots of $w$ are the $n$ different numbers $z_0\,\omega^k$.

To multiply in polar form, multiply the moduli and add the angles (Chapter 8). So $z_0\,\omega^k$ has the modulus $\rho^{1/n}$ and the angle $\frac{\varphi}{n} + \frac{2\pi k}{n}$, and it is the number $z_k$ of @eq:uni-nth-roots. Multiplication by $z_0$ turns the plane about $0$ and stretches it. It takes the regular polygon of the roots of unity to a regular polygon of the same shape.
:::

::: lean thm:uni-nth-roots
:::

The number $0$ has only one $n$-th root, $0$ itself, because $z^n = 0$ forces $|z|^n = 0$. Thus @thm:uni-nth-roots and this remark cover all complex numbers.

The theorem gives a short method: find one $n$-th root $z_0$, and multiply it by the $n$-th roots of unity to get the others (@fig:unity-copy).

::: figure fig:unity-copy {fig=s23-unity-copy width=0.9}
(a) The fourth roots of unity. (b) The fourth roots of $-16$ are the same square multiplied by $z_0 = \sqrt{2} + \sqrt{2}\,i$: it is turned by $\frac{\pi}{4}$ and stretched by $2$.
:::

::: example ex:uni-cube-roots-8i
Find all cube roots of $8i$.

The number $8i$ has the modulus $8$ and the argument $\frac{\pi}{2}$. By @eq:uni-nth-roots the cube roots have the modulus $8^{1/3} = 2$ and the angles $\frac{\pi/2 + 2\pi k}{3}$, that is $\frac{\pi}{6}$, $\frac{5\pi}{6}$ and $\frac{3\pi}{2}$. So
$$ z_0 = 2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right) = \sqrt{3} + i, \quad z_1 = -\sqrt{3} + i, \quad z_2 = -2i. $$
Check the last one: $(-2i)^3 = -8\,i^3 = -8 \cdot (-i) = 8i$. The three roots are the vertices of an equilateral triangle in the circle of radius $2$ (@fig:unity-cube-roots-8i).
:::

::: figure fig:unity-cube-roots-8i {fig=s23-unity-cube-roots-8i width=0.55}
The cube roots of $8i$. The first has the angle $\frac{\pi}{6}$, a third of the angle $\frac{\pi}{2}$ of $8i$, and the others follow at steps of $\frac{2\pi}{3}$.
:::

::: example ex:uni-fourth-roots
Solve $z^4 = -16$.

The number $-16$ has the modulus $16$ and the argument $\pi$. One fourth root is $z_0 = 2\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right) = \sqrt{2} + \sqrt{2}\,i$. The fourth roots of unity are $1, i, -1, -i$. So the four solutions are
$$ \sqrt{2} + \sqrt{2}\,i, \quad -\sqrt{2} + \sqrt{2}\,i, \quad -\sqrt{2} - \sqrt{2}\,i, \quad \sqrt{2} - \sqrt{2}\,i. $$
:::

## Square roots in the form a + bi

For square roots there is a second method, with no angles. It gives exact answers when the angle of $w$ is not a familiar angle.

::: example ex:uni-square-root
Find the square roots of $w = 3 + 4i$.

Let $z = a + bi$ with $a$ and $b$ real. Then $z^2 = a^2 - b^2 + 2abi$, so $z^2 = w$ means $a^2 - b^2 = 3$ and $2ab = 4$. A third equation comes from the modulus: $|z|^2 = |z^2| = |w| = 5$, so $a^2 + b^2 = 5$. Add the first and the third equation: $2a^2 = 8$, so $a = 2$ or $a = -2$. Then $b = \frac{2}{a}$ gives $b = 1$ or $b = -1$. The square roots are $2 + i$ and $-2 - i$.

The check is a short computation: $(2 + i)^2 = 4 + 4i + i^2 = 3 + 4i$. The root $2 + i$ has half the angle of $w$ (@fig:unity-square-root).
:::

::: figure fig:unity-square-root {fig=s23-unity-square-root width=0.55}
The square roots of $w = 3 + 4i$. The root $2 + i$ has half the angle $\varphi$ of $w$, and its modulus $\sqrt{5}$ is the square root of $|w| = 5$. The other root is $-2 - i$.
:::

## Quadratic equations with complex coefficients

Let $a \ne 0$, $b$ and $c$ be complex numbers. Completing the square works as for real numbers:
$$ az^2 + bz + c = 0 \iff \left(z + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}. $$
Let $s$ be one square root of the discriminant $D = b^2 - 4ac$. Then the right side has the two square roots $\pm\frac{s}{2a}$, and the solutions are
$$ z = \frac{-b \pm s}{2a}. $$ {#eq:uni-quadratic}
This is the quadratic formula, with $s$ in place of $\sqrt{D}$. Since each complex number has a square root, each quadratic equation has a solution in $\mathbb{C}$. It has two, and one when $D = 0$.

::: example ex:uni-quadratic
Solve $z^2 - 2z + (1 - 2i) = 0$.

Here $D = 4 - 4(1 - 2i) = 8i$. A square root of $8i$ is $s = 2 + 2i$, because $(2 + 2i)^2 = 4 + 8i - 4 = 8i$. By @eq:uni-quadratic, $z = \frac{2 \pm (2 + 2i)}{2}$, so $z = 2 + i$ or $z = -i$. Check the second one: $(-i)^2 - 2(-i) + 1 - 2i = -1 + 2i + 1 - 2i = 0$.

The two solutions are not conjugates of each other. Pairs of conjugate roots come from equations with real coefficients, as Chapter 11 shows.
:::

::: pitfall pit:uni-root-sign (The root sign)
For a positive real number $\rho$, $\sqrt{\rho}$ is the positive square root. For $a > 0$, Chapter 6 chose $\sqrt{-a} = i\sqrt{a}$ (@def:cx-sqrt-negative). For other complex numbers no square root is better than the other, and this book does not use the sign $\sqrt{\phantom{x}}$ for them. The rule $\sqrt{a}\,\sqrt{b} = \sqrt{ab}$ holds for positive $a$ and $b$ and fails in general: with $\sqrt{-1} = i$ it would give $i \cdot i = \sqrt{(-1)(-1)} = \sqrt{1} = 1$, but $i \cdot i = -1$.
:::

::: check chk:uni-nth-roots
1. Find the cube roots of $-8$.
2. Find the square roots of $-5 + 12i$ in the form $a + bi$.
3. One sixth root of a number $w$ is $1 + i$. Name two more sixth roots of $w$ without computing $w$.
:::
