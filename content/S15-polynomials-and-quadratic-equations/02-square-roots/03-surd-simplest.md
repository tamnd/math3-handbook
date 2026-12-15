---
title: Simplifying surds
---

Is $\sqrt{8} + \sqrt{18}$ equal to $\sqrt{50}$? A calculator gives $2.828 + 4.243 = 7.071$ and $\sqrt{50} = 7.071$. So it seems so. But $\sqrt{8} + \sqrt{18}$ is not $\sqrt{8 + 18} = \sqrt{26} \approx 5.10$. To see what happens, we take the largest square factor out of each root: $\sqrt{8} = \sqrt{4 \cdot 2} = 2\sqrt{2}$, $\sqrt{18} = \sqrt{9 \cdot 2} = 3\sqrt{2}$ and $\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}$. Now the sum is $2\sqrt{2} + 3\sqrt{2} = 5\sqrt{2}$, as 2 apples and 3 apples make 5 apples.

@fig:surd-multiples shows these numbers as lengths. The diagonal of a grid square has the length $\sqrt{2}$. A diagonal across 2 squares has the length $\sqrt{2^2 + 2^2} = \sqrt{8}$, and it is made of 2 small diagonals. So $\sqrt{8} = 2\sqrt{2}$ can be seen.

::: figure fig:surd-multiples {fig=s15-surd-multiples width=0.85}
Diagonals on a grid. The diagonal of one square has the length $\sqrt{2}$. The diagonal of a 2 by 2 square passes through a grid point in its middle and is made of 2 such pieces, so $\sqrt{8} = 2\sqrt{2}$. The diagonals of the 3 by 3 and 5 by 5 squares give $\sqrt{18} = 3\sqrt{2}$ and $\sqrt{50} = 5\sqrt{2}$.
:::

## The simplest form

::: definition def:surd-simplest (Simplest surd form)
A surd $k\sqrt{n}$, with a rational number $k$ and a whole number $n \ge 2$, is in **simplest surd form** when $n$ has no square factor larger than 1. That is, no square $4, 9, 16, 25, \ldots$ divides $n$. Also, no fraction is under the root sign, and no root is in a denominator.
:::

So $5\sqrt{2}$, $3\sqrt{10}$ and $\frac{1}{2}\sqrt{3}$ are in simplest surd form. The surds $\sqrt{50}$, $2\sqrt{12}$ and $\sqrt{\frac{1}{2}}$ are not: 25 divides 50, 4 divides 12, and $\sqrt{\frac{1}{2}}$ has a fraction under the root.

To bring $\sqrt{n}$ to simplest form, write $n$ as a product of primes. Each pair of equal primes gives a square, and it leaves the root as one factor.

::: example ex:surd-simplify
(a) $\sqrt{72} = \sqrt{2^3 \cdot 3^2} = \sqrt{2^2 \cdot 3^2} \cdot \sqrt{2} = 2 \cdot 3 \cdot \sqrt{2} = 6\sqrt{2}$.

(b) $\sqrt{300} = \sqrt{100 \cdot 3} = 10\sqrt{3}$.

(c) $\sqrt{252} = \sqrt{2^2 \cdot 3^2 \cdot 7} = 6\sqrt{7}$.

(d) $5\sqrt{48} = 5\sqrt{16 \cdot 3} = 5 \cdot 4\sqrt{3} = 20\sqrt{3}$.

(e) $\sqrt{\dfrac{3}{4}} = \dfrac{\sqrt{3}}{\sqrt{4}} = \dfrac{\sqrt{3}}{2}$.
:::

::: example ex:surd-not-simplest
The surd $2\sqrt{18}$ is not in simplest surd form, because 9 divides 18. The first step $2\sqrt{18} = 2\sqrt{9}\sqrt{2}$ is correct, but some students stop at $2 \cdot 9\sqrt{2}$. The correct form is $2 \cdot 3\sqrt{2} = 6\sqrt{2}$, because $\sqrt{9} = 3$, not 9.
:::

A good habit is to look for the largest square factor first. If you take a smaller one, you must go on: $\sqrt{72} = \sqrt{4 \cdot 18} = 2\sqrt{18} = 2 \cdot 3\sqrt{2} = 6\sqrt{2}$. The result is the same, with more steps.

## Like surds

::: definition def:surd-like (Like surds)
Two surds in simplest surd form are **like surds** when they have the same number under the root sign. So $k\sqrt{n}$ and $m\sqrt{n}$ are like surds.
:::

So $2\sqrt{3}$ and $-7\sqrt{3}$ are like surds, and $\sqrt{8}$ and $\sqrt{50}$ become like surds after we simplify them. The surds $\sqrt{2}$ and $\sqrt{3}$ are not like surds.

We add like surds by the distributive law, as we add like terms in algebra: $k\sqrt{n} + m\sqrt{n} = (k + m)\sqrt{n}$. Surds that are not like stay as they are. The sum $\sqrt{2} + \sqrt{3}$ cannot be written as one surd $k\sqrt{n}$ (@exr:surd-sum-not-one).

::: example ex:surd-add
(a) $3\sqrt{5} + 4\sqrt{5} - \sqrt{5} = (3 + 4 - 1)\sqrt{5} = 6\sqrt{5}$.

(b) $\sqrt{12} + \sqrt{27} = 2\sqrt{3} + 3\sqrt{3} = 5\sqrt{3}$.

(c) $\sqrt{50} - \sqrt{18} + \sqrt{3} = 5\sqrt{2} - 3\sqrt{2} + \sqrt{3} = 2\sqrt{2} + \sqrt{3}$.

(d) $\sqrt{20} + \sqrt{\dfrac{1}{5}}$. First, $\sqrt{20} = 2\sqrt{5}$. Next, $\sqrt{\dfrac{1}{5}} = \dfrac{1}{\sqrt{5}} = \dfrac{\sqrt{5}}{5}$, by the method of the next section. So the sum is $2\sqrt{5} + \frac{1}{5}\sqrt{5} = \frac{11}{5}\sqrt{5}$.
:::

## Products of sums

The distributive law expands products of sums with surds, as for letters. Then the product rule turns $\sqrt{a}\sqrt{b}$ into $\sqrt{ab}$, and $\sqrt{a}\sqrt{a}$ into $a$.

::: example ex:surd-expand
(a) $\sqrt{2}\left(3 + \sqrt{2}\right) = 3\sqrt{2} + 2$.

(b) $\left(2 + \sqrt{3}\right)\left(1 + \sqrt{3}\right) = 2 + 2\sqrt{3} + \sqrt{3} + 3 = 5 + 3\sqrt{3}$.

(c) $\left(1 + \sqrt{2}\right)^2 = \left(1 + \sqrt{2}\right)\left(1 + \sqrt{2}\right) = 1 + \sqrt{2} + \sqrt{2} + 2 = 3 + 2\sqrt{2}$.

(d) $\left(\sqrt{5} - \sqrt{2}\right)\left(\sqrt{5} + \sqrt{2}\right) = 5 + \sqrt{10} - \sqrt{10} - 2 = 3$.
:::

In (d) the surds cancel and a whole number is left. This is the idea of the next section.

## A sum of roots is not the root of the sum

::: pitfall pit:surd-sum (Is $\sqrt{a} + \sqrt{b} = \sqrt{a + b}$?)
No. For $a = 9$ and $b = 16$ we get $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$, but $\sqrt{9 + 16} = \sqrt{25} = 5$. The product rule $\sqrt{a}\sqrt{b} = \sqrt{ab}$ is true, but there is no such rule for sums. In the same way, $\sqrt{x^2 + 9}$ is not $x + 3$.
:::

The example $3 + 4 > 5$ is a right triangle with the sides 3, 4 and 5. @fig:surd-triangle shows that the same picture works for all positive $a$ and $b$.

::: figure fig:surd-triangle {fig=s15-surd-triangle width=0.6}
A right triangle with the short sides $\sqrt{a}$ and $\sqrt{b}$ has the long side $\sqrt{a + b}$, by the theorem of Pythagoras. The path along the two short sides is longer than the straight long side, so $\sqrt{a} + \sqrt{b} > \sqrt{a + b}$. Here $a = 9$ and $b = 16$.
:::

The picture uses the fact that the straight path is the shortest. Here is a proof with numbers only.

::: proposition prop:surd-sum (A sum of roots)
Let $a > 0$ and $b > 0$. Then $\sqrt{a} + \sqrt{b} > \sqrt{a + b}$.
:::

::: proof
Let $s = \sqrt{a} + \sqrt{b}$, a positive number. By expanding,
$$ s^2 = \left(\sqrt{a} + \sqrt{b}\right)^2 = a + 2\sqrt{a}\sqrt{b} + b = a + b + 2\sqrt{ab}. $$
Since $ab > 0$, the number $2\sqrt{ab}$ is positive, so $a + b < s^2$. Both numbers are positive, so @prop:surd-increasing gives $\sqrt{a + b} < \sqrt{s^2}$. Finally $\sqrt{s^2} = s$ by @prop:surd-sqrt-square, because $s > 0$. So $\sqrt{a + b} < \sqrt{a} + \sqrt{b}$.
:::

::: check chk:surd-simplest
1. Write in simplest surd form: $\sqrt{45}$, $\sqrt{98}$, $3\sqrt{24}$, $\sqrt{\dfrac{7}{9}}$.
2. Compute $\sqrt{27} + \sqrt{75} - \sqrt{48}$.
3. Expand $\left(3 - \sqrt{2}\right)^2$.
4. Is $\sqrt{16 + 9} = 4 + 3$? Give a reason.
:::
