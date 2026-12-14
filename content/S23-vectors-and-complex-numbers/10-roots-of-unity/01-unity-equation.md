---
title: Roots of unity
---

The equation $z^2 = 1$ has the two solutions $1$ and $-1$. The equation $z^4 = 1$ has four: $1$, $i$, $-1$ and $-i$. For example $i^4 = (i^2)^2 = (-1)^2 = 1$. How many solutions does $z^n = 1$ have, and where are they in the plane?

## Solving with the polar form

A solution is not $0$, because $0^n = 0$. So we can write it in [[polar-form]], $z = r(\cos\theta + i\sin\theta)$ with $r > 0$. By [[de-moivre-formula|De Moivre's formula]],
$$ z^n = r^n(\cos n\theta + i\sin n\theta). $$
The number $1$ has the modulus $1$ and the argument $0$. Two numbers in polar form are equal exactly when they have the same modulus and their angles differ by a whole multiple of $2\pi$ (Chapter 8). So $z^n = 1$ exactly when
$$ r^n = 1 \quad\text{and}\quad n\theta = 2\pi k \text{ for a whole number } k. $$
The modulus $r$ is a positive real number, and the only positive real number with $r^n = 1$ is $r = 1$. The angle is $\theta = \frac{2\pi k}{n}$.

So all solutions lie on the unit circle, at the angles $0, \frac{2\pi}{n}, \frac{4\pi}{n}, \dots$. From one value of $k$ to the next the angle grows by $\frac{2\pi}{n}$. At $k = n$ the angle is $2\pi$, and we are back at the point $1$ of $k = 0$. Thus the values $k = 0, 1, \dots, n - 1$ give all solutions. They give $n$ different points, because their angles lie in the interval $[0, 2\pi)$ and are all different.

::: definition def:uni-root-of-unity (Root of unity)
Let $n \ge 1$ be a whole number. A complex number $z$ with $z^n = 1$ is an $n$-th **root of unity**.
:::

::: lean def:uni-root-of-unity
:::

The word "unity" is an old word for the number one. The first of the $n$-th roots of unity after $1$ has its own letter:
$$ \omega = \cos\frac{2\pi}{n} + i\sin\frac{2\pi}{n}. $$ {#eq:uni-omega}
By De Moivre's formula, the powers of $\omega$ are $\omega^k = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}$. These are exactly the solutions that we found. Each multiplication by $\omega$ turns the plane about $0$ by the angle $\frac{2\pi}{n}$ (@fig:unity-powers).

::: figure fig:unity-powers {fig=s23-unity-powers width=0.55}
The eighth roots of unity are the powers of $\omega = \cos\frac{2\pi}{8} + i\sin\frac{2\pi}{8}$. Each multiplication by $\omega$ turns by $\frac{2\pi}{8} = 45^\circ$, and after eight turns $\omega^8 = 1$.
:::

::: theorem thm:uni-roots-of-unity (The n-th roots of unity)
Let $n \ge 1$ be a whole number, and let $\omega$ be as in @eq:uni-omega. The equation $z^n = 1$ has exactly $n$ solutions,
$$ \omega^k = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}, \qquad k = 0, 1, \dots, n - 1. $$ {#eq:uni-roots}
They lie on the unit circle. For $n \ge 3$ they are the vertices of a regular polygon with $n$ sides and one vertex at $1$.
:::

::: proof
The computation before the definition shows that $z^n = 1$ exactly when $z = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}$ for a whole number $k$. It also shows that $k = 0, 1, \dots, n - 1$ give $n$ different numbers, and all of them. By De Moivre's formula these numbers are $\omega^k$.

For the polygon, multiplication by $\omega$ turns the plane about $0$ by $\frac{2\pi}{n}$ (Chapter 8). It takes $\omega^k$ to $\omega^{k + 1}$ for each $k$, and it takes $\omega^{n - 1}$ to $\omega^n = 1$. So it takes each side of the polygon $1, \omega, \dots, \omega^{n - 1}$ to the next side, and each angle to the next angle. A turn keeps lengths and angles. So all sides are equal, all angles are equal, and the polygon is regular (@fig:unity-polygons).
:::

::: lean thm:uni-roots-of-unity
:::

::: figure fig:unity-polygons {fig=s23-unity-polygons width=1.0}
The $n$-th roots of unity for $n = 3, 4, 5, 6$. In each panel they are the vertices of a regular polygon in the unit circle, with one vertex at $1$, and the next vertex is $\omega$.
:::

In the exponential form of Chapter 9, $\omega = e^{2\pi i/n}$ and $\omega^k = e^{2\pi i k/n}$. Both forms say the same thing: modulus $1$, angle $\frac{2\pi k}{n}$.

::: example ex:uni-cube
For $n = 3$, @eq:uni-roots gives
$$ 1, \qquad \omega = \cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3} = -\frac{1}{2} + \frac{\sqrt{3}}{2}\,i, \qquad \omega^2 = -\frac{1}{2} - \frac{\sqrt{3}}{2}\,i. $$
We can check this without angles. Since $z^3 - 1 = (z - 1)(z^2 + z + 1)$, the solutions are $1$ and the roots of $z^2 + z + 1 = 0$. The discriminant is $-3$, and $i\sqrt{3}$ is a square root of it. So the quadratic formula gives $z = \frac{-1 \pm i\sqrt{3}}{2}$, the same two numbers. They are the vertices of an equilateral triangle, as in the first panel of @fig:unity-polygons.
:::

::: example ex:uni-sixth
For $n = 6$, $\omega = \cos 60^\circ + i\sin 60^\circ = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$. The six sixth roots of unity are
$$ \pm 1, \qquad \pm\left(\frac{1}{2} + \frac{\sqrt{3}}{2}\,i\right), \qquad \pm\left(\frac{1}{2} - \frac{\sqrt{3}}{2}\,i\right). $$
Here $\omega^3 = \cos 180^\circ + i\sin 180^\circ = -1$, and $\omega^{k + 3} = -\omega^k$. The six points are the vertices of the hexagon of @fig:unity-opening.
:::

## Powers and conjugates

The powers of $\omega$ repeat: $\omega^n = 1$, so $\omega^{k + n} = \omega^k\,\omega^n = \omega^k$. Thus $\omega^k$ depends only on the remainder of $k$ on division by $n$. For $n = 6$, $\omega^{20} = \omega^{18}\,\omega^2 = \omega^2$, because $18 = 3 \cdot 6$.

::: proposition prop:uni-powers (Rules for roots of unity)
Let $n \ge 1$, and let $\omega$ be as in @eq:uni-omega.

1. $\omega^j = 1$ exactly when $n$ divides $j$.
2. The product of two $n$-th roots of unity is an $n$-th root of unity.
3. For each $n$-th root of unity $z$, $\frac{1}{z} = \overline{z}$, and this number is an $n$-th root of unity too. In particular $\overline{\omega^k} = \omega^{n - k}$.
:::

::: proof
1. By @eq:uni-roots, $\omega^j = \cos\frac{2\pi j}{n} + i\sin\frac{2\pi j}{n}$, and this is $1$ exactly when $\frac{2\pi j}{n}$ is a whole multiple of $2\pi$, that is when $\frac{j}{n}$ is a whole number.

2. If $z^n = 1$ and $w^n = 1$, then $(zw)^n = z^n w^n = 1$.

3. A root of unity has modulus $1$, so $z\overline{z} = |z|^2 = 1$ and $\frac{1}{z} = \overline{z}$. Also $\overline{z}^{\,n} = \overline{z^n} = \overline{1} = 1$. Finally $\omega^k\,\omega^{n - k} = \omega^n = 1$, so $\omega^{n - k} = \frac{1}{\omega^k} = \overline{\omega^k}$.
:::

::: lean prop:uni-powers
:::

Part 3 says that the $n$-th roots of unity come in pairs of conjugates, mirror images in the real axis. A root of unity that is its own conjugate is real. The real ones are $1$, and $-1$ when $n$ is even.

::: pitfall pit:uni-real-root (Do not take a real root of both sides)
From $z^4 = 1$ it does not follow that $z = 1$ or $z = -1$. Those are the real solutions only. The rule "take the fourth root of both sides" comes from the real numbers, where $x^4 = 1$ has two solutions. Over the complex numbers $z^4 = 1$ has four solutions, and $i$ and $-i$ are lost by that rule.
:::

::: pitfall pit:uni-count (Count the roots once)
The angles $\frac{2\pi k}{n}$ for $k = 0, 1, \dots, n$ are $n + 1$ values, but $k = n$ gives the same point as $k = 0$. There are $n$ roots, not $n + 1$. A drawing helps: the polygon has $n$ vertices.
:::

::: check chk:uni-roots
1. Write the eighth roots of unity in the form $a + bi$.
2. For $n = 5$, write $\omega^{12}$, $\omega^{-1}$ and $\overline{\omega^2}$ as $\omega^k$ with $0 \le k \le 4$.
3. Is $-i$ a sixth root of unity? Is it a twelfth root of unity?
:::
