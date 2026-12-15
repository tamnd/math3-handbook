---
title: Square roots again
---

Which number has the square 49? Both 7 and $-7$ do, since $7^2 = 49$ and $(-7)^2 = 49$. A length cannot be negative, so for the side of a square we want the positive one. The square root sign picks this number.

::: remark rem:surd-sqrt (What $\sqrt{a}$ means)
Let $a \ge 0$. The square root $\sqrt{a}$ is the number that is 0 or positive and whose square is $a$. So $\sqrt{a} \ge 0$ and $\left(\sqrt{a}\right)^2 = a$. S12, Chapter 7 shows that there is exactly one such number for each $a \ge 0$. For $a < 0$ there is no such number among the numbers of this book, because the square of every number is 0 or positive (Chapter 1).
:::

So $\sqrt{49} = 7$, $\sqrt{0} = 0$, $\sqrt{\frac{9}{25}} = \frac{3}{5}$ and $\sqrt{0.01} = 0.1$. In each case we check two things: the number is not negative, and its square is the number under the root sign. The expression $\sqrt{-4}$ has no meaning here, because no number has the square $-4$.

## Surds

Some square roots are whole numbers or fractions, as $\sqrt{49} = 7$. Most are not. The side $\sqrt{2}$ of the small squares of @fig:surd-opening is not a fraction (@thm:surd-root2 below). Its decimal digits $1.41421356\ldots$ go on for ever with no repeating block. Such roots have a name.

::: definition def:surd-surd (Surd)
A **surd** is a square root $\sqrt{a}$ of a rational number $a \ge 0$ that is not itself a rational number. More widely, we also call an expression such as $3\sqrt{2}$ or $1 + \sqrt{5}$ a surd, when it is made from such roots and rational numbers.
:::

So $\sqrt{2}$, $\sqrt{3}$, $\sqrt{50}$ and $\sqrt{\frac{1}{2}}$ are surds. British books say "surd", and American books often say "radical". The sign $\sqrt{\phantom{a}}$ is the radical sign, and the number under it is the radicand.

::: example ex:surd-not-surd
The roots $\sqrt{16} = 4$, $\sqrt{\frac{4}{9}} = \frac{2}{3}$ and $\sqrt{1.44} = 1.2$ are not surds, because their values are rational. The expression $\sqrt{-3}$ is not a surd either: it has no meaning among our numbers.
:::

How do we know that $\sqrt{2}$ is not a fraction? S12, Chapter 8 gives the proof. We repeat it here, because the same idea shows that many other roots are surds.

::: theorem thm:surd-root2 ($\sqrt{2}$ is not a fraction)
There is no fraction $\frac{p}{q}$ with whole numbers $p$ and $q \ge 1$ such that $\left(\frac{p}{q}\right)^2 = 2$.
:::

::: proof
Suppose that there is such a fraction. We can cancel common factors, so we may suppose that $\frac{p}{q}$ is in lowest terms: $p$ and $q$ have no common factor larger than 1. From $\frac{p^2}{q^2} = 2$ we get $p^2 = 2q^2$. So $p^2$ is even. Then $p$ is even too, because the square of an odd number is odd: $(2k + 1)^2 = 4k^2 + 4k + 1$. Write $p = 2m$. Then $4m^2 = 2q^2$, so $q^2 = 2m^2$, and $q^2$ is even. As before, $q$ is even. Now $p$ and $q$ have the common factor 2, and this is false for a fraction in lowest terms. So the fraction cannot exist.
:::

The same proof, with 3 in place of 2, shows that $\sqrt{3}$ is a surd (@exr:surd-root3). In general, @exr:surd-whole-or-surd shows that for a whole number $n$, the root $\sqrt{n}$ is either a whole number or a surd. It is never a fraction such as $\frac{7}{2}$.

## A spiral of roots

The theorem of Pythagoras (S12, Chapter 9) gives a way to draw each root $\sqrt{n}$ as a length. Start with a right triangle with two sides of length 1. Its long side is $\sqrt{1 + 1} = \sqrt{2}$. On this side, put a second right triangle with the other short side 1. Its long side is $\sqrt{2 + 1} = \sqrt{3}$. Go on in this way (@fig:surd-spiral).

::: figure fig:surd-spiral {fig=s15-surd-spiral width=0.7}
The spiral of Theodorus. Each triangle has a right angle and an outer side of length 1. The long sides from the centre have the lengths $\sqrt{2}, \sqrt{3}, \sqrt{4} = 2, \sqrt{5}, \ldots, \sqrt{17}$. One more triangle would overlap the first one.
:::

At each step, the square of the long side grows by $1^2 = 1$. So after $n - 1$ triangles the long side is $\sqrt{n}$. The Greek mathematician Theodorus showed that $\sqrt{3}, \sqrt{5}, \ldots, \sqrt{17}$ are not fractions, and the spiral carries his name (see the notes).

## The root of a square

What is $\sqrt{a^2}$? For $a = 5$ we get $\sqrt{25} = 5$. For $a = -5$ we get $\sqrt{(-5)^2} = \sqrt{25} = 5$ too, not $-5$. The answer is the absolute value of $a$.

::: proposition prop:surd-sqrt-square (The root of a square)
For every number $a$, $\sqrt{a^2} = |a|$.
:::

::: proof
The number $|a|$ is 0 or positive. Its square is $|a|^2 = a^2$: for $a \ge 0$ this is $a \cdot a$, and for $a < 0$ it is $(-a)(-a) = a^2$. So $|a|$ is the number that is 0 or positive and has the square $a^2$. By @rem:surd-sqrt this number is $\sqrt{a^2}$.
:::

@fig:surd-abs shows the two sides as graphs. For $x \ge 0$ the graph of $\sqrt{x^2}$ is the line $y = x$, and for $x < 0$ it is the line $y = -x$.

::: figure fig:surd-abs {fig=s15-surd-abs width=0.6}
The graph of $y = \sqrt{x^2}$ is the graph of $y = |x|$, a V with its corner at the origin. The dashed line $y = x$ agrees with it only for $x \ge 0$.
:::

::: pitfall pit:surd-sqrt-square (Is $\sqrt{a^2}$ always $a$?)
No. It is $a$ only when $a \ge 0$. For $a = -3$ we get $\sqrt{(-3)^2} = \sqrt{9} = 3 = -a$. So "the root undoes the square" is true only for numbers that are 0 or positive. The other order is safe: $\left(\sqrt{a}\right)^2 = a$ for every $a \ge 0$.
:::

::: example ex:surd-root-square
(a) $\sqrt{(-7)^2} = |-7| = 7$.

(b) $\sqrt{x^2 - 6x + 9} = \sqrt{(x - 3)^2} = |x - 3|$. We check the first step by expanding: $(x - 3)^2 = x^2 - 6x + 9$. For $x = 1$ the value is $|1 - 3| = 2$, and $\sqrt{1 - 6 + 9} = \sqrt{4} = 2$ agrees.

(c) $\sqrt{x^4} = \sqrt{\left(x^2\right)^2} = \left|x^2\right| = x^2$, because $x^2 \ge 0$.
:::

## Larger numbers have larger roots

From $4 < 9$ we expect $\sqrt{4} < \sqrt{9}$, and indeed $2 < 3$. @fig:surd-graph shows the graph of $y = \sqrt{x}$: it rises from left to right.

::: figure fig:surd-graph {fig=s15-surd-graph width=0.8}
The graph of $y = \sqrt{x}$ for $0 \le x \le 10$. It goes through $(1, 1)$, $(4, 2)$ and $(9, 3)$, and it rises everywhere. The roots $\sqrt{2} \approx 1.41$ and $\sqrt{3} \approx 1.73$ lie between 1 and 2.
:::

::: proposition prop:surd-increasing (Square roots keep the order)
Let $0 \le a < b$. Then $\sqrt{a} < \sqrt{b}$.
:::

::: proof
Write $x = \sqrt{a}$ and $y = \sqrt{b}$, so $x \ge 0$, $y \ge 0$, $x^2 = a$ and $y^2 = b$. Suppose that $y \le x$. Then $y \cdot y \le x \cdot y \le x \cdot x$: the first step multiplies $y \le x$ by $y \ge 0$, and the second multiplies it by $x \ge 0$. So $b = y^2 \le x^2 = a$. This is false, because $a < b$. So $y \le x$ is impossible, and $x < y$.
:::

The proposition lets us place a root between two whole numbers. Since $36 < 40 < 49$, we get $6 < \sqrt{40} < 7$. To find the first decimal place, we try $6.3^2 = 39.69$ and $6.4^2 = 40.96$. So $6.3 < \sqrt{40} < 6.4$.

::: example ex:surd-compare
Which is larger, $3\sqrt{5}$ or $5\sqrt{2}$? Both are positive, so we can compare their squares, by Chapter 1 and @prop:surd-increasing. We get $\left(3\sqrt{5}\right)^2 = 9 \cdot 5 = 45$ and $\left(5\sqrt{2}\right)^2 = 25 \cdot 2 = 50$. Since $45 < 50$, we have $3\sqrt{5} < 5\sqrt{2}$.
:::

The step "compare the squares" is safe only for numbers that are 0 or positive. For $-3$ and $2$ we have $-3 < 2$, but $(-3)^2 = 9 > 4 = 2^2$.

::: check chk:surd-roots
1. Find $\sqrt{121}$, $\sqrt{\frac{16}{49}}$, $\sqrt{0.09}$ and $\sqrt{(-11)^2}$.
2. Which of these are surds: $\sqrt{8}$, $\sqrt{\frac{25}{4}}$, $\sqrt{0.4}$, $\sqrt{0.04}$?
3. Between which two whole numbers is $\sqrt{90}$?
4. Which is larger, $2\sqrt{7}$ or $3\sqrt{3}$?
:::
