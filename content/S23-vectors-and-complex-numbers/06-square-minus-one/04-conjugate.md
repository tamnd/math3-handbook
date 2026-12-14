---
title: The conjugate and division
---

Division by a real number is easy: $\frac{6 + 4i}{2} = 3 + 2i$. To divide by a number such as $1 - 2i$, we first make the denominator real. You know a trick of the same kind for square roots:
$$ \frac{1}{2 + \sqrt{3}} = \frac{2 - \sqrt{3}}{(2 + \sqrt{3})(2 - \sqrt{3})} = \frac{2 - \sqrt{3}}{4 - 3} = 2 - \sqrt{3}. $$
The product $(2 + \sqrt{3})(2 - \sqrt{3})$ has no square root in it. For complex numbers the same idea works with $a + bi$ and $a - bi$.

::: definition def:cx-conjugate (Conjugate)
The **conjugate** of the complex number $z = a + bi$ is the complex number
$$ \overline{z} = a - bi. $$
:::

::: lean def:cx-conjugate
:::

We read $\overline{z}$ as "z bar". The conjugate keeps the real part and changes the sign of the imaginary part. For example $\overline{3 + 4i} = 3 - 4i$, $\overline{-2i} = 2i$ and $\overline{5} = 5$. The numbers $z$ and $\overline{z}$ are a pair: each is the conjugate of the other.

::: proposition prop:cx-conj-rules (Rules of the conjugate)
Let $z = a + bi$ and $w$ be complex numbers. Then

(a) $z + \overline{z} = 2\operatorname{Re} z$ and $z - \overline{z} = 2i\operatorname{Im} z$;

(b) $z\overline{z} = a^2 + b^2$, a real number that is not negative, and $z\overline{z} = 0$ only for $z = 0$;

(c) $\overline{z + w} = \overline{z} + \overline{w}$ and $\overline{zw} = \overline{z}\,\overline{w}$;

(d) $\overline{\overline{z}} = z$, and $\overline{z} = z$ exactly when $z$ is real.
:::

::: proof
(a) $(a + bi) + (a - bi) = 2a$ and $(a + bi) - (a - bi) = 2bi$.

(b) By the rule $(x + y)(x - y) = x^2 - y^2$,
$$ z\overline{z} = (a + bi)(a - bi) = a^2 - b^2 i^2 = a^2 + b^2. $$ {#eq:cx-norm}
A sum of two squares of real numbers is not negative, and it is 0 only when $a = 0$ and $b = 0$.

(c) The rule for sums holds part by part. For products let $w = c + di$. By @eq:cx-product, $zw = (ac - bd) + (ad + bc)i$, so $\overline{zw} = (ac - bd) - (ad + bc)i$. Also by @eq:cx-product,
$$ \overline{z}\,\overline{w} = (a - bi)(c - di) = (ac - bd) + (-ad - bc)i. $$
The two results are equal.

(d) $\overline{z} = z$ means $-b = b$, that is $b = 0$.
:::

::: lean prop:cx-conj-rules
:::

@fig:cx-conj-grid shows rule (b) as a table. The two cells with $i$ cancel, and the cell with $i^2$ gives $+b^2$.

::: figure fig:cx-conj-grid {fig=s23-cx-conj-grid width=0.85}
The product of a complex number and its conjugate. (a) The cells $-abi$ and $abi$ cancel, and $-b^2 i^2 = b^2$, so the product is the real number $a^2 + b^2$. (b) $(3 + 4i)(3 - 4i) = 9 + 16 = 25$.
:::

## Division

Let $w \ne 0$. The quotient $\frac{z}{w}$ is the number $q$ with $qw = z$. To find it, multiply the numerator and the denominator by $\overline{w}$:
$$ \frac{z}{w} = \frac{z\,\overline{w}}{w\,\overline{w}}. $$ {#eq:cx-divide}
By @prop:cx-conj-rules (b) the denominator $w\overline{w}$ is a positive real number, and we divide both parts of $z\overline{w}$ by it. The result $q$ has $qw = z$, because $\frac{z\overline{w}}{w\overline{w}}\,w = z\,\frac{\overline{w}w}{w\overline{w}} = z$. For $z = 1$ and $w = a + bi$ we get the inverse:
$$ \frac{1}{a + bi} = \frac{a - bi}{a^2 + b^2} = \frac{a}{a^2 + b^2} - \frac{b}{a^2 + b^2}\,i. $$ {#eq:cx-inverse}

::: example ex:cx-divide
$$ \frac{3 + 4i}{1 - 2i} = \frac{(3 + 4i)(1 + 2i)}{(1 - 2i)(1 + 2i)} = \frac{3 + 6i + 4i + 8i^2}{1 + 4} = \frac{-5 + 10i}{5} = -1 + 2i. $$
Check: $(-1 + 2i)(1 - 2i) = -1 + 2i + 2i - 4i^2 = 3 + 4i$. Also $\frac{1}{2 + i} = \frac{2 - i}{5} = \frac{2}{5} - \frac{1}{5}i$, and $\frac{1}{i} = \frac{-i}{1} = -i$, as in Section 3.
:::

::: example ex:cx-linear
Solve $(1 + i)z = 3 - i$. Divide by $1 + i$:
$$ z = \frac{3 - i}{1 + i} = \frac{(3 - i)(1 - i)}{(1 + i)(1 - i)} = \frac{3 - 3i - i + i^2}{2} = \frac{2 - 4i}{2} = 1 - 2i. $$
Check: $(1 + i)(1 - 2i) = 1 - 2i + i - 2i^2 = 3 - i$.
:::

So each complex number other than 0 has an inverse, and the four operations of arithmetic work in $\mathbb{C}$ as in $\mathbb{R}$, with no division by 0. In later volumes a set of numbers with these properties is called a [field]{.idx}.

::: pitfall pit:cx-divide-parts (Do not divide part by part)
$\frac{6 + 8i}{2 + 4i}$ is not $3 + 2i$. Check by multiplication: $(3 + 2i)(2 + 4i) = 6 + 12i + 4i + 8i^2 = -2 + 16i$, not $6 + 8i$. Division part by part is correct only when the denominator is real. The correct quotient is $\frac{(6 + 8i)(2 - 4i)}{20} = \frac{44 - 8i}{20} = \frac{11}{5} - \frac{2}{5}i$.
:::

::: check chk:cx-conjugate
1. Give the conjugates of $4 - 7i$, $-3i$ and $6$.
2. Compute $(5 + 2i)(5 - 2i)$.
3. Compute $\frac{2 + 3i}{1 + i}$ and $\frac{1}{3 - 4i}$, and check the first one by multiplication.
:::
