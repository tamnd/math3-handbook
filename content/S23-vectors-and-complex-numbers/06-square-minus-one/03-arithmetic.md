---
title: Adding and multiplying
---

We compute with $a + bi$ as with an expression in a letter $i$, with one extra rule: each $i^2$ becomes $-1$. For sums nothing new happens. For products, the rule $i^2 = -1$ changes the result.

::: definition def:cx-operations (Sum and product)
Let $z = a + bi$ and $w = c + di$ be complex numbers. Their sum, their difference and their product are
$$ z + w = (a + c) + (b + d)i, \qquad z - w = (a - c) + (b - d)i, $$ {#eq:cx-sum}
$$ zw = (ac - bd) + (ad + bc)i. $$ {#eq:cx-product}
:::

::: lean def:cx-operations
:::

So we add the real parts and add the imaginary parts. The formula for the product comes from the four products of terms in $(a + bi)(c + di)$, as in @fig:cx-product-grid:
$$ (a + bi)(c + di) = ac + adi + bci + bdi^2 = (ac - bd) + (ad + bc)i. $$
You do not need to learn @eq:cx-product by heart. Expand the brackets and put $-1$ in place of $i^2$.

::: figure fig:cx-product-grid {fig=s23-cx-product-grid width=0.85}
The product of two brackets as a table. Each cell is the product of its row and its column. (a) The cell $bdi^2$ is the real number $-bd$, so it goes to the real part. (b) For $(2 + 3i)(4 - i)$ the cells add up to $8 + 3 + (-2 + 12)i = 11 + 10i$.
:::

::: example ex:cx-products
$$ (2 + 3i) + (4 - i) = 6 + 2i, \qquad (2 + 3i) - (4 - i) = -2 + 4i, $$
$$ (2 + 3i)(4 - i) = 8 - 2i + 12i - 3i^2 = 11 + 10i, $$
$$ (1 + i)^2 = 1 + 2i + i^2 = 2i, \qquad i\,(4 + 3i) = 4i + 3i^2 = -3 + 4i, \qquad 5\,(2 - i) = 10 - 5i. $$
A real number times $a + bi$ multiplies both parts. The product of two complex numbers that are not real can be real: $(3 + 2i)(3 - 2i) = 9 - 4i^2 = 13$.
:::

## The rules of arithmetic

The sum and the product of complex numbers obey the same rules as for real numbers.

::: proposition prop:cx-rules (Rules of arithmetic)
For all complex numbers $z$, $w$ and $u$:

(a) $z + w = w + z$ and $zw = wz$;

(b) $(z + w) + u = z + (w + u)$ and $(zw)u = z(wu)$;

(c) $z(w + u) = zw + zu$;

(d) $z + 0 = z$ and $1 \cdot z = z$, and for $z = a + bi$ the number $-z = -a - bi$ has $z + (-z) = 0$.
:::

::: proof
Each rule follows from @eq:cx-sum and @eq:cx-product and the rules of real numbers. We show the product in (a). Let $z = a + bi$ and $w = c + di$. Then
$$ wz = (ca - db) + (cb + da)i = (ac - bd) + (ad + bc)i = zw. $$
The rules for sums hold part by part. The other rules for products are longer computations of the same kind (@exr:cx-associative).
:::

::: lean prop:cx-rules
:::

The rules have a large consequence. Each identity of algebra that is proved only from these rules also holds for complex numbers. Examples are $(z + w)^2 = z^2 + 2zw + w^2$, $(z + w)(z - w) = z^2 - w^2$ and the expansion of $(z + w)^3$. So the computation of Bombelli in Section 1 is a correct computation with complex numbers. In our notation $\sqrt{-1}$ is $i$ and $\sqrt{-121}$ is $11i$, and
$$ (2 + i)^3 = (2 + i)^2 (2 + i) = (3 + 4i)(2 + i) = 6 + 3i + 8i + 4i^2 = 2 + 11i. $$

## Powers of i

The powers of $i$ repeat after four steps:
$$ i^1 = i, \qquad i^2 = -1, \qquad i^3 = i^2 \cdot i = -i, \qquad i^4 = i^2 \cdot i^2 = 1, \qquad i^5 = i^4 \cdot i = i. $$
Each multiplication by $i$ moves one step along the cycle of @fig:cx-powers. After four steps we are back at the start. So $i^n$ depends only on the remainder of $n$ after division by 4.

::: figure fig:cx-powers {fig=s23-cx-powers width=0.4}
The powers of $i$. Each arrow is a multiplication by $i$, and four arrows lead back to the start. In Chapter 7 the four numbers become four points of the plane, at these places.
:::

::: example ex:cx-powers-of-i
Since $2026 = 4 \cdot 506 + 2$, we get $i^{2026} = (i^4)^{506}\, i^2 = -1$. Since $i \cdot (-i) = -i^2 = 1$, the number $-i$ is the inverse of $i$: $\frac{1}{i} = -i$. Also $1 + i + i^2 + i^3 = 1 + i - 1 - i = 0$. With $(1 + i)^2 = 2i$ we get $(1 + i)^4 = (2i)^2 = -4$ and $(1 + i)^8 = 16$.
:::

## No order on the complex numbers

For real numbers we can say which of two numbers is larger. For complex numbers there is no such order.

::: pitfall pit:cx-no-order (No "less than" for complex numbers)
Do not write $z < w$ for complex numbers that are not real. Suppose that some order $<$ had the usual rules: of two different numbers, one is larger, and the product of two positive numbers is positive. If $i > 0$, then $i \cdot i > 0$, so $-1 > 0$. If $i < 0$, then $-i > 0$, and $(-i)(-i) = i^2 = -1 > 0$. Both cases give $-1 > 0$, which is false. In Chapter 7 we compare the sizes of complex numbers with the modulus, which is a real number.
:::

::: check chk:cx-arithmetic
1. Compute $(3 - 2i) + (-1 + 5i)$, $(3 - 2i) - (-1 + 5i)$ and $(3 - 2i)(-1 + 5i)$.
2. Compute $i^7$, $i^{100}$ and $i^{2027}$.
3. Compute $(1 - i)^2$ and $(1 - i)^4$.
:::
