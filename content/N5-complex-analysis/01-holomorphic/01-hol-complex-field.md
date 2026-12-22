---
title: The field of complex numbers
---

The equation $x^2 + 1 = 0$ has no real solution, since a square of a real number is never negative. We build a larger field in which it has a solution. The construction uses nothing but pairs of real numbers, so it rests on the real numbers of N1 and needs no new axiom.

## The definition

::: definition def:hol-complex-field (Complex numbers)
The **field of complex numbers** $\mathbb{C}$ is the set $\mathbb{R}^2$ of pairs of real numbers with the sum and the product
$$ (a, b) + (c, d) = (a + c, \; b + d), \qquad (a, b)(c, d) = (ac - bd, \; ad + bc) . $$ {#eq:hol-product}
An element of $\mathbb{C}$ is a complex number.
:::

::: lean def:hol-complex-field
:::

The pairs $(a, 0)$ add and multiply as the real numbers $a$ do, by @eq:hol-product. So we write $a$ for $(a, 0)$, and $\mathbb{R}$ becomes a subset of $\mathbb{C}$. We write $i$ for the pair $(0, 1)$. Then @eq:hol-product gives $i^2 = (0, 1)(0, 1) = (-1, 0) = -1$, and $(a, b) = a + bi$. To multiply, we multiply out and replace $i^2$ by $-1$. For $z = a + bi$ we call $a = \operatorname{Re} z$ the real part and $b = \operatorname{Im} z$ the imaginary part. Both are real numbers. A number with real part $0$ is purely imaginary.

::: theorem thm:hol-field (The complex numbers form a field)
With the operations @eq:hol-product, $\mathbb{C}$ is a [[field]] (@def:field). It contains $\mathbb{R}$ as a subfield, and $i^2 = -1$. Each $z = a + bi \neq 0$ has the inverse
$$ \frac{1}{z} = \frac{a - bi}{a^2 + b^2} . $$ {#eq:hol-inverse}
:::

::: proof
The sum is the sum of vectors in $\mathbb{R}^2$, so it is associative and commutative, with $0 = (0, 0)$ and $-(a, b) = (-a, -b)$. The product is commutative, since $ac - bd$ and $ad + bc$ do not change when we exchange $(a, b)$ and $(c, d)$. The number $1 = (1, 0)$ is neutral. Associativity and the distributive law are identities between polynomials in six real variables; we expand both sides and compare. For example, both $((a + bi)(c + di))(e + fi)$ and $(a + bi)((c + di)(e + fi))$ have the real part $ace - bde - adf - bcf$. For $z \neq 0$ we have $a^2 + b^2 > 0$, and $(a + bi)(a - bi) = a^2 + b^2$, so @eq:hol-inverse is an inverse.
:::

::: lean thm:hol-field
:::

::: example ex:hol-quotient (A quotient)
To divide by $1 - i$, multiply above and below by $1 + i$:
$$ \frac{2 + 3i}{1 - i} = \frac{(2 + 3i)(1 + i)}{(1 - i)(1 + i)} = \frac{-1 + 5i}{2} = -\frac12 + \frac52 i . $$
:::

## Conjugate and modulus

::: definition def:hol-conjugate (Complex conjugation)
For $z = a + bi$, the number $\bar z = a - bi$ is the conjugate of $z$. The map $z \mapsto \bar z$ is **complex conjugation**.
:::

::: lean def:hol-conjugate
:::

Conjugation is the reflection of $\mathbb{R}^2$ in the real axis. It keeps sums and products: $\overline{z + w} = \bar z + \bar w$ and $\overline{zw} = \bar z \, \bar w$, by @eq:hol-product. It is its own inverse, and it fixes exactly the real numbers. The real and imaginary parts are
$$ \operatorname{Re} z = \frac{z + \bar z}{2}, \qquad \operatorname{Im} z = \frac{z - \bar z}{2i} . $$ {#eq:hol-re-im}

::: definition def:hol-modulus (Modulus)
The **modulus of a complex number** $z = a + bi$ is the real number $|z| = \sqrt{a^2 + b^2}$.
:::

::: lean def:hol-modulus
:::

The modulus is the Euclidean length of the vector $(a, b)$, and $|z - w|$ is the distance of the points $z$ and $w$ of the plane. For a real number the modulus is the [[absolute-value]] of N1. The proof of @thm:hol-field showed the rule
$$ z \bar z = |z|^2 , $$ {#eq:hol-z-zbar}
which gives $1/z = \bar z / |z|^2$ and is the source of most computations with moduli.

::: theorem thm:hol-triangle (Rules of the modulus)
For all $z, w \in \mathbb{C}$:

1. $|z| \ge 0$, with equality only for $z = 0$, and $|\bar z| = |z|$;
2. $|zw| = |z| \, |w|$;
3. $|\operatorname{Re} z| \le |z|$ and $|\operatorname{Im} z| \le |z|$;
4. $|z + w| \le |z| + |w|$ (the triangle inequality), and $\big| |z| - |w| \big| \le |z - w|$.
:::

::: proof
Part 1 follows from the definition. For part 2, @eq:hol-z-zbar gives $|zw|^2 = zw \, \overline{zw} = z \bar z \, w \bar w = |z|^2 |w|^2$, and both moduli are at least $0$. Part 3 holds since $a^2 \le a^2 + b^2$. For part 4, expand with @eq:hol-z-zbar and @eq:hol-re-im:
$$ |z + w|^2 = (z + w)(\bar z + \bar w) = |z|^2 + 2 \operatorname{Re}(z \bar w) + |w|^2 \le |z|^2 + 2|z||w| + |w|^2 , $$
by parts 2 and 3. The right side is $(|z| + |w|)^2$. The second inequality follows from the first applied to $z = (z - w) + w$ and to $w = (w - z) + z$.
:::

::: lean thm:hol-triangle
:::

The identity in the proof of part 4 is the law of cosines, since $\operatorname{Re}(z \bar w)$ is the dot product of the vectors $z$ and $w$ of $\mathbb{R}^2$.

## No order

The field $\mathbb{R}$ is an [[ordered-field]] (@def:reals-ordered-field). The field $\mathbb{C}$ is larger, and it pays for the square root of $-1$ with its order.

::: proposition prop:hol-no-order (The complex numbers have no order)
No order on $\mathbb{C}$ makes it an ordered field.
:::

::: proof
In an ordered field each square is at least $0$, and $1 = 1^2 > 0$. So $-1 = i^2 \ge 0$, and adding $1$ gives $0 \ge 1$, which is false.
:::

::: lean prop:hol-no-order
:::

So each inequality in this book is between real numbers: moduli, real parts, imaginary parts or arguments.

::: pitfall
The number $i$ is not "the" square root of $-1$ in any sense that a formula can use. The number $-i$ is a second root, and complex conjugation exchanges the two and keeps all the operations. A rule such as $\sqrt{zw} = \sqrt z \sqrt w$ fails for this reason: with $\sqrt{-1} = i$ it would give $1 = \sqrt{(-1)(-1)} = i \cdot i = -1$. @sec:hol-polar makes the choice of a root precise.
:::

::: check chk:hol-complex-field
1. Compute $(1 + 2i)(3 - i)$, $(1 + i)^4$ and $1/(3 + 4i)$.
2. Show that $|z| = 1$ exactly when $1/z = \bar z$.
3. When does equality hold in $|z + w| \le |z| + |w|$?
:::
