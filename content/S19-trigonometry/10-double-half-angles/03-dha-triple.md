---
title: Triple angles and the angle of 36 degrees
---

Chapter 2 found $\cos 36^\circ$ from the golden triangle. In this section we find it again with a formula for the triple angle, and with no figure. The same formula shows why $\cos 20^\circ$ is different.

## The triple angle formulas

::: proposition prop:dha-triple (The triple angle formulas)
For every angle $a$,
$$ \sin 3a = 3\sin a - 4\sin^3 a , \qquad \cos 3a = 4\cos^3 a - 3\cos a . $$ {#eq:dha-triple}
:::

::: proof
Write $3a = 2a + a$ and use the addition formula, then @eq:dha-double:
$$ \sin 3a = \sin 2a \cos a + \cos 2a \sin a = 2\sin a \cos^2 a + \left(1 - 2\sin^2 a\right)\sin a . $$
Replace $\cos^2 a$ by $1 - \sin^2 a$. This gives $2\sin a - 2\sin^3 a + \sin a - 2\sin^3 a = 3\sin a - 4\sin^3 a$. The formula for $\cos 3a$ follows in the same way from $\cos 3a = \cos 2a \cos a - \sin 2a \sin a$, with $\cos 2a = 2\cos^2 a - 1$ and $\sin^2 a = 1 - \cos^2 a$.
:::

We call these the **triple angle formulas**. Test them with $a = 30^\circ$. Then $\sin 90^\circ = 3 \cdot \frac12 - 4 \cdot \frac18 = 1$, and $\cos 90^\circ = 4 \cdot \frac{3\sqrt3}{8} - 3 \cdot \frac{\sqrt3}{2} = 0$. Both are correct.

## The angle of 36 degrees

::: theorem thm:dha-cos36 (The cosine of $36^\circ$)
$$ \cos 36^\circ = \frac{1 + \sqrt5}{4} , \qquad \sin 18^\circ = \frac{\sqrt5 - 1}{4} . $$ {#eq:dha-cos36}
:::

::: proof
Let $a = 36^\circ$, and write $s = \sin a$ and $c = \cos a$. Then $3a = 180^\circ - 2a$. Two angles with the sum $180^\circ$ have the same sine (@thm:uci-symmetry), so $\sin 3a = \sin 2a$. By the triple and double angle formulas,
$$ 3s - 4s^3 = 2sc . $$
Divide by $s$, which is not 0, and replace $s^2$ by $1 - c^2$. This gives $3 - 4\left(1 - c^2\right) = 2c$, so $4c^2 - 2c - 1 = 0$. The roots are $c = \frac{2 \pm \sqrt{4 + 16}}{8} = \frac{1 \pm \sqrt5}{4}$. Since $36^\circ$ is acute, $c > 0$, and so $c = \frac{1 + \sqrt5}{4}$. Last, $\sin 18^\circ = \cos 72^\circ = 2c^2 - 1$, and
$$ 2c^2 - 1 = \frac{2\left(6 + 2\sqrt5\right)}{16} - 1 = \frac{6 + 2\sqrt5 - 8}{8} = \frac{\sqrt5 - 1}{4} . $$
:::

These are the values of @cor:spa-golden-values. Compare the two proofs. Chapter 2 needed the golden triangle, a bisector and similar triangles. Here we needed the fact $3 \cdot 36^\circ + 2 \cdot 36^\circ = 180^\circ$ and an equation of degree 2. The golden ratio $\frac{1 + \sqrt5}{2}$ is $2\cos 36^\circ$, and it comes from the root of $4c^2 - 2c - 1 = 0$.

The same idea works for other angles $a$ for which a multiple of $a$ is a known angle. @exr:dha-golden-again uses only the double angle formula.

## An angle with no square roots

::: example ex:dha-cubic (An equation for $\cos 20^\circ$)
Put $a = 20^\circ$ in the formula for $\cos 3a$. Since $\cos 60^\circ = \frac12$, the number $c = \cos 20^\circ$ satisfies $4c^3 - 3c = \frac12$, that is,
$$ 8c^3 - 6c - 1 = 0 . $$
This is an equation of degree 3. Its roots cannot be written with whole numbers, the four operations of arithmetic and square roots. So $\cos 20^\circ$ has no formula of the kind we have for $\cos 15^\circ$ and $\cos 36^\circ$. The notes say more about this.
:::

For the same reason, the half angle formulas and the addition formulas reach the multiples of $3^\circ$, as Chapter 2 said, but they never reach $1^\circ$ or $20^\circ$.

::: check chk:dha-triple
1. Let $\sin a = \frac13$. Find $\sin 3a$.
2. Use the triple angle formula for the cosine with $a = 45^\circ$, and check the result.
3. Use @eq:dha-cos36 and $\sin 54^\circ = \cos 36^\circ$ to show that $\sin 54^\circ - \sin 18^\circ = \frac12$.
:::
