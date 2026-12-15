---
title: Products and quotients of roots
---

Compute $\sqrt{4} \cdot \sqrt{9}$ and $\sqrt{4 \cdot 9}$. The first is $2 \cdot 3 = 6$, and the second is $\sqrt{36} = 6$. They agree. Try $\sqrt{2} \cdot \sqrt{8}$ on a calculator: it shows $1.41421\ldots \times 2.82842\ldots = 4.0000\ldots$, and $\sqrt{16} = 4$. Again they agree. This section proves that this always happens, and it gives the same rule for quotients.

All the proofs rest on one fact. Two numbers that are not negative and have the same square are equal.

::: lemma lem:surd-unique (Equal squares)
Let $x \ge 0$ and $y \ge 0$ with $x^2 = y^2$. Then $x = y$.
:::

::: proof
Suppose that $x < y$. Then $y > 0$, because $y > x \ge 0$. From $x < y$ we get $x \cdot x \le x \cdot y < y \cdot y$, so $x^2 < y^2$. This is false. In the same way $y < x$ gives $y^2 < x^2$, which is also false. So $x = y$.
:::

The lemma gives a test for square roots. To show that a number $x$ is equal to $\sqrt{c}$, we show two things: $x \ge 0$, and $x^2 = c$. Then $x$ and $\sqrt{c}$ are both not negative and have the same square $c$, so they are equal.

## The product rule

::: proposition prop:surd-product (The root of a product)
Let $a \ge 0$ and $b \ge 0$. Then $\sqrt{a} \cdot \sqrt{b} = \sqrt{ab}$.
:::

::: proof
We use the test with $x = \sqrt{a} \cdot \sqrt{b}$ and $c = ab$.

| Step | Reason |
| --- | --- |
| $\sqrt{a} \ge 0$ and $\sqrt{b} \ge 0$ | meaning of the root, @rem:surd-sqrt |
| $x = \sqrt{a}\sqrt{b} \ge 0$ | a product of two numbers that are not negative |
| $x^2 = \left(\sqrt{a}\right)^2 \left(\sqrt{b}\right)^2$ | power of a product, Chapter 1 |
| $x^2 = ab$ | $\left(\sqrt{a}\right)^2 = a$ and $\left(\sqrt{b}\right)^2 = b$ |
| $x = \sqrt{ab}$ | @lem:surd-unique, since $\sqrt{ab} \ge 0$ and $\left(\sqrt{ab}\right)^2 = ab$ |
:::

@fig:surd-product shows the example $\sqrt{2} \cdot \sqrt{8} = 4$ as an area. A rectangle with the sides $\sqrt{2}$ and $\sqrt{8}$ is drawn on a grid. Its sides are diagonals, and its area can be counted from the grid.

::: figure fig:surd-product {fig=s15-surd-product width=0.85}
(a) A tilted rectangle on a grid of unit squares. One side goes 1 right and 1 up, so its length is $\sqrt{2}$. The other side goes 2 right and 2 down, so its length is $\sqrt{8}$. (b) Its area: the 3 by 3 square around it, with the area 9, minus four right triangles with the areas $\frac{1}{2}, \frac{1}{2}, 2, 2$. So the area is $9 - 5 = 4$, and $\sqrt{2} \cdot \sqrt{8} = 4 = \sqrt{16}$.
:::

::: example ex:surd-product
(a) $\sqrt{3} \cdot \sqrt{12} = \sqrt{36} = 6$.

(b) $\sqrt{5} \cdot \sqrt{7} = \sqrt{35}$.

(c) $\sqrt{2} \cdot \sqrt{3} \cdot \sqrt{6} = \sqrt{6} \cdot \sqrt{6} = 6$.

(d) $\left(2\sqrt{3}\right)\left(5\sqrt{6}\right) = 10\sqrt{18}$. In the next section we simplify $\sqrt{18}$ to $3\sqrt{2}$, so the product is $30\sqrt{2}$.

(e) $\left(\sqrt{7}\right)^3 = \sqrt{7} \cdot \sqrt{7} \cdot \sqrt{7} = 7\sqrt{7}$.
:::

The rule also works from right to left: $\sqrt{ab} = \sqrt{a}\sqrt{b}$. This direction splits a root into a product, and it is the main step in simplifying a surd.

::: pitfall pit:surd-negative (Is $\sqrt{-4} \cdot \sqrt{-9} = \sqrt{36}$?)
No. The rule holds only for $a \ge 0$ and $b \ge 0$. The roots $\sqrt{-4}$ and $\sqrt{-9}$ have no meaning among our numbers, so their product has none either. In S23 the roots of negative numbers get a meaning as complex numbers, and there the rule fails: the product is $-6$, not 6.
:::

## The quotient rule

::: proposition prop:surd-quotient (The root of a quotient)
Let $a \ge 0$ and $b > 0$. Then $\dfrac{\sqrt{a}}{\sqrt{b}} = \sqrt{\dfrac{a}{b}}$.
:::

::: proof
Let $x = \frac{\sqrt{a}}{\sqrt{b}}$. Since $b > 0$, we have $\sqrt{b} > 0$, so the quotient exists. It is not negative, as the quotient of a number that is not negative by a positive number. By the power of a quotient (Chapter 1), $x^2 = \frac{\left(\sqrt{a}\right)^2}{\left(\sqrt{b}\right)^2} = \frac{a}{b}$. By @lem:surd-unique, $x = \sqrt{\frac{a}{b}}$.
:::

::: example ex:surd-quotient
(a) $\dfrac{\sqrt{75}}{\sqrt{3}} = \sqrt{25} = 5$.

(b) $\sqrt{\dfrac{9}{16}} = \dfrac{\sqrt{9}}{\sqrt{16}} = \dfrac{3}{4}$.

(c) $\sqrt{\dfrac{5}{36}} = \dfrac{\sqrt{5}}{6}$.

(d) $\sqrt{0.0002} = \sqrt{\dfrac{2}{10\,000}} = \dfrac{\sqrt{2}}{100} \approx 0.0141$.
:::

Part (d) shows a use of the rule: a power of ten with an even exponent comes out of the root as a power of ten with half the exponent. In the same way, $\sqrt{2\,000\,000} = \sqrt{2 \cdot 10^6} = 10^3\sqrt{2} \approx 1414$.

## Roots of powers

The product rule and the laws of exponents combine. For $a \ge 0$ and a whole number $n \ge 1$, the number $a^n$ is not negative and $\left(a^n\right)^2 = a^{2n}$. So $\sqrt{a^{2n}} = a^n$ by @lem:surd-unique. For example, $\sqrt{3^4} = 3^2 = 9$ and $\sqrt{x^6} = |x|^3$.

The last example needs the absolute value. If $x < 0$, then $x^3 < 0$, and a root is never negative. With $|x|$ in place of $x$ all is safe: $|x|^6 = x^6$ and $|x|^3 \ge 0$. When we know that the letters stand for positive numbers, we can drop the absolute values.

::: example ex:surd-letters
Let $x > 0$ and $y > 0$. Then

(a) $\sqrt{x^3} = \sqrt{x^2 \cdot x} = \sqrt{x^2}\sqrt{x} = x\sqrt{x}$;

(b) $\sqrt{18x^2y^5} = \sqrt{9x^2y^4} \cdot \sqrt{2y} = 3xy^2\sqrt{2y}$;

(c) $\dfrac{\sqrt{12x^5}}{\sqrt{3x}} = \sqrt{\dfrac{12x^5}{3x}} = \sqrt{4x^4} = 2x^2$.
:::

::: pitfall pit:surd-cancel (Can we cancel inside and outside a root?)
No. In $\frac{\sqrt{12}}{3}$ we cannot cancel the 3 with the 12, because 12 is under the root and 3 is not. First bring both numbers to the same side of the root sign: $\frac{\sqrt{12}}{3} = \frac{2\sqrt{3}}{3}$, or $\frac{\sqrt{12}}{3} = \frac{\sqrt{12}}{\sqrt{9}} = \sqrt{\frac{4}{3}}$. Both are correct, and neither is $\sqrt{4} = 2$.
:::

::: check chk:surd-rules
1. Compute $\sqrt{2} \cdot \sqrt{32}$, $\sqrt{6} \cdot \sqrt{15} \cdot \sqrt{10}$ and $\dfrac{\sqrt{98}}{\sqrt{2}}$.
2. Write $\sqrt{\dfrac{7}{25}}$ and $\sqrt{0.03}$ with a whole number under the root.
3. Let $x > 0$. Simplify $\sqrt{25x^8}$ and $\sqrt{x^5}$.
4. Why is $\sqrt{-2} \cdot \sqrt{-8} = 4$ not a correct use of the product rule?
:::
