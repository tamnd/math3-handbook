---
title: Square roots and quadratic equations
---

The equation $z^2 = -9$ has no real solution. In $\mathbb{C}$ it has two: $(3i)^2 = 9i^2 = -9$ and $(-3i)^2 = 9i^2 = -9$. There are no others. If $z^2 = -9$, then $z^2 - (3i)^2 = 0$, so $(z - 3i)(z + 3i) = 0$. A product of two complex numbers is 0 only when one of them is 0. Indeed, if $uv = 0$ and $u \ne 0$, then $v = \frac{1}{u}\,uv = 0$. So $z = 3i$ or $z = -3i$.

## Square roots of negative numbers

::: definition def:cx-sqrt-negative (Square root of a negative number)
For a real number $a > 0$,
$$ \sqrt{-a} = i\sqrt{a}. $$
:::

::: lean def:cx-sqrt-negative
:::

So $\sqrt{-9} = 3i$, $\sqrt{-121} = 11i$ and $\sqrt{-2} = i\sqrt{2}$. The number $\sqrt{-a}$ is one solution of $z^2 = -a$, and $-\sqrt{-a} = -i\sqrt{a}$ is the other one. This is the same choice as for positive numbers: $\sqrt{9}$ is 3, and the other solution of $x^2 = 9$ is $-3$.

The rule $\sqrt{a}\sqrt{b} = \sqrt{ab}$ from earlier volumes is proved only for $a, b \ge 0$. It also holds when one of the two numbers is negative. When both are negative, it fails.

::: pitfall pit:cx-root-product (The product of two square roots of negative numbers)
$\sqrt{-4} \cdot \sqrt{-9}$ is $-6$, not $6$. By @def:cx-sqrt-negative,
$$ \sqrt{-4} \cdot \sqrt{-9} = 2i \cdot 3i = 6i^2 = -6, \qquad \text{but} \qquad \sqrt{(-4)(-9)} = \sqrt{36} = 6. $$
So $\sqrt{a}\sqrt{b} = \sqrt{ab}$ is false when $a$ and $b$ are both negative. Before you compute with $\sqrt{-a}$, write it as $i\sqrt{a}$.
:::

## Quadratic equations

The quadratic formula of earlier volumes solves $az^2 + bz + c = 0$ when the [discriminant]{.idx} $D = b^2 - 4ac$ is 0 or positive. With complex numbers it works for negative $D$ too.

::: theorem thm:cx-quadratic (Quadratic equations with a negative discriminant)
Let $a$, $b$ and $c$ be real numbers with $a \ne 0$, and let $D = b^2 - 4ac < 0$. Then the equation $az^2 + bz + c = 0$ has exactly two complex solutions,
$$ z = \frac{-b + i\sqrt{-D}}{2a} \qquad \text{and} \qquad z = \frac{-b - i\sqrt{-D}}{2a}, $$ {#eq:cx-quadratic-formula}
and they are conjugates of each other.
:::

::: proof
Complete the square, as for real numbers:
$$ az^2 + bz + c = a\left[\left(z + \frac{b}{2a}\right)^2 - \frac{D}{4a^2}\right]. $$
Let $w = z + \frac{b}{2a}$ and $r = \frac{\sqrt{-D}}{2a}$, a real number. Then $\frac{D}{4a^2} = -r^2 = (ir)^2$. Since $a \ne 0$, the equation holds exactly when $w^2 - (ir)^2 = 0$, that is when $(w - ir)(w + ir) = 0$. So $w = ir$ or $w = -ir$, and $z = -\frac{b}{2a} \pm ir$. These are the two numbers of @eq:cx-quadratic-formula. They have the same real part $-\frac{b}{2a}$ and opposite imaginary parts, so they are conjugates. Since $r \ne 0$, they are different.
:::

::: lean thm:cx-quadratic
:::

So in $\mathbb{C}$ each quadratic equation with real coefficients has solutions: two real ones when $D > 0$, one double real solution when $D = 0$, and a pair of conjugates when $D < 0$ (@fig:cx-parabolas).

::: figure fig:cx-parabolas {fig=s23-cx-parabolas width=0.95}
The parabolas $y = x^2 - 2x + c$ with their vertices. (a) For $c = -3$ the graph meets the $x$-axis at $-1$ and $3$. (b) For $c = 1$ it touches the axis at $1$. (c) For $c = 5$ it does not meet the axis, and the solutions of $x^2 - 2x + 5 = 0$ are $1 \pm 2i$. The real part 1 is the $x$ of the vertex, and the vertex has height $4 = 2^2$.
:::

::: example ex:cx-quadratic
Solve $z^2 - 2z + 5 = 0$. Here $D = 4 - 20 = -16$ and $\sqrt{16} = 4$, so
$$ z = \frac{2 \pm 4i}{2} = 1 \pm 2i. $$
Check: $(1 + 2i)^2 - 2(1 + 2i) + 5 = (-3 + 4i) - 2 - 4i + 5 = 0$. For $2z^2 + 2z + 1 = 0$ we get $D = 4 - 8 = -4$ and $z = \frac{-2 \pm 2i}{4} = -\frac{1}{2} \pm \frac{1}{2}i$.
:::

The rules of Vieta also hold. If $z_1$ and $z_2$ are the solutions of $az^2 + bz + c = 0$, then $az^2 + bz + c = a(z - z_1)(z - z_2)$, so $z_1 + z_2 = -\frac{b}{a}$ and $z_1 z_2 = \frac{c}{a}$. For a pair of conjugates $p \pm qi$, the sum is $2p$ and the product is $p^2 + q^2$, by @prop:cx-conj-rules.

::: example ex:cx-from-roots
Find a quadratic equation with real coefficients and the solution $3 + i$. The other solution must be the conjugate $3 - i$. The sum is 6 and the product is $9 + 1 = 10$, so $z^2 - 6z + 10 = 0$.
:::

## Square roots of a complex number

Each complex number has square roots, not only the negative real numbers. We find them with @eq:cx-equal.

::: example ex:cx-sqrt-3-4i
Find all $z$ with $z^2 = 3 + 4i$. Let $z = x + yi$ with real $x$ and $y$. Then $z^2 = (x^2 - y^2) + 2xyi$, and we need
$$ x^2 - y^2 = 3, \qquad xy = 2. $$
The solutions are the points where two curves meet (@fig:cx-sqrt-curves). From the second equation, $x \ne 0$ and $y = \frac{2}{x}$. Put this in the first: $x^2 - \frac{4}{x^2} = 3$, so $x^4 - 3x^2 - 4 = 0$, and $(x^2 - 4)(x^2 + 1) = 0$. Since $x$ is real, $x^2 + 1 > 0$, so $x^2 = 4$. Then $x = 2$, $y = 1$ or $x = -2$, $y = -1$. The square roots of $3 + 4i$ are $2 + i$ and $-2 - i$. Check: $(2 + i)^2 = 4 + 4i + i^2 = 3 + 4i$.
:::

::: figure fig:cx-sqrt-curves {fig=s23-cx-sqrt-curves width=0.5}
The curves $x^2 - y^2 = 3$ and $xy = 2$ meet at two points, $(2, 1)$ and $(-2, -1)$. They give the two square roots $2 + i$ and $-2 - i$ of $3 + 4i$.
:::

The same method finds the two square roots of each complex number other than 0 (@exr:cx-sqrt-general). With them the quadratic formula also works for equations with complex coefficients (@exr:cx-complex-coefficients). Chapter 7 gives a faster way to find $x$ and $y$, and Chapter 11 shows that each polynomial equation of any degree has a complex solution ([[fundamental-theorem-of-algebra>]]).

::: check chk:cx-quadratics
1. Solve $z^2 = -25$ and $z^2 + 8 = 0$.
2. Solve $z^2 + 4z + 13 = 0$.
3. Find a quadratic equation with real coefficients and the solution $2 - 5i$.
4. Is $\sqrt{-2} \cdot \sqrt{-8}$ equal to 4?
:::
