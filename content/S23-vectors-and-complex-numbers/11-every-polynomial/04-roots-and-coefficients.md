---
title: Roots and coefficients
---

In earlier volumes you met the sum and the product of the roots of a quadratic equation. The factorization @eq:fta-linear-factors gives the same rules for every degree, and over $\mathbb{C}$ they hold without exceptions.

## Quadratics and cubics

Multiply out two factors:
$$ (z - z_1)(z - z_2) = z^2 - (z_1 + z_2)\,z + z_1 z_2. $$
So for $z^2 + bz + c = (z - z_1)(z - z_2)$, compare the coefficients: $z_1 + z_2 = -b$ and $z_1 z_2 = c$. In @ex:fta-quadratic the roots $2 + i$ and $-i$ have the sum $2$ and the product $(2 + i)(-i) = 1 - 2i$, and the polynomial is $z^2 - 2z + (1 - 2i)$.

For three factors, multiply once more:
$$ (z - z_1)(z - z_2)(z - z_3) = z^3 - (z_1 + z_2 + z_3)\,z^2 + (z_1 z_2 + z_1 z_3 + z_2 z_3)\,z - z_1 z_2 z_3. $$ {#eq:fta-cubic}
Each coefficient is a sum of products of roots, and the signs alternate.

## The general rule

::: theorem thm:fta-vieta (Vieta's formulas)
Let $p(z) = a_n z^n + a_{n - 1} z^{n - 1} + \dots + a_0$ with $a_n \ne 0$ have the roots $z_1, \dots, z_n$, each counted with its multiplicity. For $k = 1, \dots, n$ let $e_k$ be the sum of all products of $k$ roots with different indices. Then
$$ e_k = (-1)^k\,\frac{a_{n - k}}{a_n}. $$
In particular,
$$ z_1 + z_2 + \dots + z_n = -\frac{a_{n - 1}}{a_n}, \qquad z_1 z_2 \cdots z_n = (-1)^n\,\frac{a_0}{a_n}. $$ {#eq:fta-vieta}
:::

::: proof
By @cor:fta-linear-factors, $p(z) = a_n (z - z_1) \cdots (z - z_n)$. To multiply out the product of the $n$ brackets, choose from each bracket either $z$ or $-z_j$, and add the results of all choices. A choice that takes $-z_j$ from exactly $k$ brackets gives $(-1)^k$ times a product of $k$ roots times $z^{n - k}$. So the coefficient of $z^{n - k}$ in the product of the brackets is $(-1)^k e_k$. The same coefficient in $p$ is $a_{n - k}$. Thus $a_n (-1)^k e_k = a_{n - k}$. Multiply by $\frac{(-1)^k}{a_n}$, and use $(-1)^{2k} = 1$.
:::

::: lean thm:fta-vieta
:::

The sum of the roots divided by $n$ is the centroid of the roots, their average point. By @eq:fta-vieta it is $-\frac{a_{n - 1}}{n\,a_n}$, and we can read it from two coefficients without solving the equation (@fig:fta-vieta).

::: figure fig:fta-vieta {fig=s23-fta-vieta width=0.95}
The centroid of the roots (open dot) is $-\frac{a_{n - 1}}{n\,a_n}$. (a) The roots $3$, $i$, $-i$ of $z^3 - 3z^2 + z - 3$ have the centroid $\frac{3}{3} = 1$. (b) The roots of $z^3 - z + 1$ have the centroid $0$, because the coefficient of $z^2$ is $0$.
:::

::: example ex:fta-unity-vieta
For $n \ge 2$, apply @eq:fta-vieta to $z^n - 1$, whose roots are the $n$-th roots of unity. The coefficient of $z^{n - 1}$ is $0$, so the sum of the roots is $0$. The constant term is $-1$, so the product of the roots is $(-1)^n \cdot (-1) = (-1)^{n + 1} = (-1)^{n - 1}$. These are the sum and the product of Chapter 10, found here without angles.
:::

::: example ex:fta-sum-squares
Let $z_1, z_2, z_3$ be the roots of $z^3 - z + 1$. Compute $z_1^2 + z_2^2 + z_3^2$.

The roots are not nice numbers, but we do not need them. By @eq:fta-cubic, $e_1 = z_1 + z_2 + z_3 = 0$ and $e_2 = z_1 z_2 + z_1 z_3 + z_2 z_3 = -1$. Now
$$ (z_1 + z_2 + z_3)^2 = z_1^2 + z_2^2 + z_3^2 + 2\,e_2, $$
so $z_1^2 + z_2^2 + z_3^2 = e_1^2 - 2e_2 = 0 + 2 = 2$. A check with the approximate roots $-1.3247$ and $0.6624 \pm 0.5623\,i$ gives $1.7549 + 2(0.4387 - 0.3162) = 2.0000$.
:::

::: example ex:fta-build
Find the polynomial with real coefficients, the leading coefficient $1$ and the smallest degree that has the roots $2$ and $1 + i$.

By @thm:fta-conjugate-roots, $1 - i$ is also a root. The three roots have the sum $e_1 = 4$, the sum of products $e_2 = 2(1 + i) + 2(1 - i) + (1 + i)(1 - i) = 4 + 2 = 6$, and the product $e_3 = 2 \cdot 2 = 4$. By @eq:fta-cubic the polynomial is $z^3 - 4z^2 + 6z - 4$.
:::

::: pitfall pit:fta-vieta-signs (Signs and the leading coefficient)
The signs in @thm:fta-vieta alternate, and each formula divides by $a_n$. For $2z^3 + 4z^2 - 6$ the sum of the roots is $-\frac{4}{2} = -2$, not $4$, and the product is $(-1)^3\,\frac{-6}{2} = 3$. The formulas also count each root with its multiplicity: the roots of $(z - 1)^2(z + 2)$ have the sum $1 + 1 - 2 = 0$.
:::

::: check chk:fta-vieta
1. Give the sum and the product of the roots of $z^4 - 2z^3 + iz + 5$.
2. Find the polynomial with the leading coefficient $1$ and the roots $1$, $-1$ and $2i$.
3. The roots of $z^2 + bz + c$ are $3 + i$ and $1 - 2i$. Find $b$ and $c$.
:::
