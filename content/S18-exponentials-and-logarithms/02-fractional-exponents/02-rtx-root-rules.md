---
title: "Rules for roots"
---

Take a cube with the edge $s$ and the volume $V = s^3$. Make each edge twice as long. The new cube is built from 8 copies of the old one, as @fig:rtx-scale shows, so its volume is $8V$. Its edge is $2s$. So $\sqrt[3]{8V} = 2\sqrt[3]{V} = \sqrt[3]{8} \cdot \sqrt[3]{V}$. The cube root of a product is the product of the cube roots. This section proves this rule and three more.

::: figure fig:rtx-scale {fig=s18-rtx-scale width=0.85}
(a) A cube with the edge $s$ and the volume $V$. (b) The cube with the edge $2s$ is built from 8 copies, so its volume is $8V$ and $\sqrt[3]{8V} = 2\sqrt[3]{V}$.
:::

All proofs use one idea. To show that a number $x$ is $\sqrt[n]{a}$, check that $x^n = a$, and for even $n$ also that $x \ge 0$. By @prop:rtx-power-order no other number passes this test. In this section the numbers under a root sign of even index are 0 or positive.

## Products and quotients

::: proposition prop:rtx-product (The root of a product)
Let $n \ge 2$. For $a \ge 0$ and $b \ge 0$, and for all real $a$ and $b$ when $n$ is odd,

$$\sqrt[n]{ab} = \sqrt[n]{a} \cdot \sqrt[n]{b}.$$
:::

::: proof
Let $x = \sqrt[n]{a} \cdot \sqrt[n]{b}$. By the law $(uv)^n = u^n v^n$ of S15, $x^n = \left(\sqrt[n]{a}\right)^n \left(\sqrt[n]{b}\right)^n = ab$. For even $n$ both roots are 0 or positive, so $x \ge 0$. So $x$ is the $n$-th root of $ab$.
:::

::: proposition prop:rtx-quotient (The root of a quotient)
Under the same conditions, and with $b \ne 0$, $\sqrt[n]{\dfrac{a}{b}} = \dfrac{\sqrt[n]{a}}{\sqrt[n]{b}}$.
:::

::: proof
Let $x = \frac{\sqrt[n]{a}}{\sqrt[n]{b}}$. Then $x^n = \frac{a}{b}$ by the law $\left(\frac{u}{v}\right)^n = \frac{u^n}{v^n}$, and $x \ge 0$ for even $n$.
:::

These are @prop:surd-product and @prop:surd-quotient of S15 for every index. We use them as there, to take a perfect power out of the root.

::: example ex:rtx-simplify
Simplify (a) $\sqrt[3]{54}$, (b) $\sqrt[4]{48}$, (c) $\sqrt[3]{-250}$ and (d) $\sqrt[3]{16} + \sqrt[3]{54}$.

(a) $54 = 27 \cdot 2$, so $\sqrt[3]{54} = \sqrt[3]{27} \cdot \sqrt[3]{2} = 3\sqrt[3]{2}$.

(b) $48 = 16 \cdot 3$, so $\sqrt[4]{48} = 2\sqrt[4]{3}$.

(c) $-250 = (-125) \cdot 2$, so $\sqrt[3]{-250} = -5\sqrt[3]{2}$.

(d) $\sqrt[3]{16} = 2\sqrt[3]{2}$ and $\sqrt[3]{54} = 3\sqrt[3]{2}$. These are like radicals, with the same index and the same number under the root, so the sum is $5\sqrt[3]{2}$.
:::

As in S15, a radical is in its simplest form when no factor under the root sign is an $n$-th power other than 1, and no root stays in a denominator.

::: example ex:rtx-denominator
Write $\dfrac{6}{\sqrt[3]{2}}$ with no root in the denominator.

We need a cube under the root in the denominator. Multiply the top and the bottom by $\sqrt[3]{4}$: then $\sqrt[3]{2} \cdot \sqrt[3]{4} = \sqrt[3]{8} = 2$. So $\dfrac{6}{\sqrt[3]{2}} = \dfrac{6\sqrt[3]{4}}{2} = 3\sqrt[3]{4}$. Multiplying by $\sqrt[3]{2}$ is not enough, since $\sqrt[3]{2} \cdot \sqrt[3]{2} = \sqrt[3]{4}$ is not a whole number.
:::

## A root of a root, and a power of a root

What is the square root of the square root of 81? It is $\sqrt{9} = 3$, which is also $\sqrt[4]{81}$. @fig:rtx-root-root shows this as two machines in a row.

::: figure fig:rtx-root-root {fig=s18-rtx-root-root width=0.85}
Two square root machines in a row do the work of one fourth root machine: $81 \to 9 \to 3$ and $81 \to 3$. In the same way a square root after a cube root is a sixth root: $64 \to 4 \to 2$.
:::

::: proposition prop:rtx-root-root (A root of a root)
Let $m, n \ge 2$ be whole numbers and $a \ge 0$. Then $\sqrt[m]{\sqrt[n]{a}} = \sqrt[mn]{a}$.
:::

::: proof
Let $x = \sqrt[m]{\sqrt[n]{a}}$. Then $x \ge 0$, and $x^{mn} = \left(x^m\right)^n = \left(\sqrt[n]{a}\right)^n = a$. So $x$ is the $mn$-th root of $a$.
:::

::: proposition prop:rtx-power-root (A power of a root)
Let $n \ge 2$ be a whole number and $m$ an integer. Let $a \ge 0$, and $a > 0$ when $m \le 0$. Then $\left(\sqrt[n]{a}\right)^m = \sqrt[n]{a^m}$.
:::

::: proof
Let $x = \left(\sqrt[n]{a}\right)^m$. Then $x \ge 0$, and by the law $\left(u^m\right)^n = u^{mn} = \left(u^n\right)^m$ for integer exponents, $x^n = \left(\left(\sqrt[n]{a}\right)^n\right)^m = a^m$. So $x$ is the $n$-th root of $a^m$.
:::

So $\left(\sqrt[3]{8}\right)^2 = 2^2 = 4$ and $\sqrt[3]{8^2} = \sqrt[3]{64} = 4$. The first way is easier by hand: take the root first, while the number is small.

## Sums are different

::: pitfall pit:rtx-sum (Is $\sqrt[3]{8 + 27}$ equal to $\sqrt[3]{8} + \sqrt[3]{27}$?)
No. The rules are about products and quotients. Here $\sqrt[3]{8} + \sqrt[3]{27} = 2 + 3 = 5$, but $5^3 = 125$, not 35. In fact $\sqrt[3]{35} \approx 3.27$. @fig:rtx-sum-pitfall shows it: a cube that holds as much as two cubes together is much smaller than a cube with the sum of their edges.
:::

::: figure fig:rtx-sum-pitfall {fig=s18-rtx-sum-pitfall width=0.9}
(a) Two cubes with the edges 2 and 3, the volumes 8 and 27. (b) One cube with the volume $8 + 27 = 35$ has the edge $\sqrt[3]{35} \approx 3.27$, not $2 + 3 = 5$. The dashed square shows the edge 5.
:::

::: check chk:rtx-root-rules
1. Simplify $\sqrt[3]{40}$, $\sqrt[4]{162}$ and $\sqrt[5]{-64}$.
2. Compute $\sqrt[3]{4} \cdot \sqrt[3]{16}$ and $\dfrac{\sqrt[4]{48}}{\sqrt[4]{3}}$.
3. Write $\sqrt{\sqrt[3]{5}}$ as one root, and compute $\left(\sqrt[5]{32}\right)^3$.
4. Write $\dfrac{10}{\sqrt[3]{5}}$ with no root in the denominator.
:::
