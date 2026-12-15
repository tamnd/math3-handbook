---
title: Proofs of irrationality
---

In F1 we proved that $\sqrt{2}$ is irrational (@thm:no-rational-square-two). The proof used even and odd numbers, and it works for the number 2 only. Now look at $\sqrt{2}$ in another way. It is a root of the polynomial $x^2 - 2$, which is monic with integer coefficients. By @cor:rrt-monic, a rational root of $x^2 - 2$ is an integer that divides 2, so it is $\pm 1$ or $\pm 2$. The squares of these numbers are 1 and 4, not 2. So $x^2 - 2$ has no rational root, and $\sqrt{2}$ is irrational.

This proof has three lines, and it works for many numbers. To show that a number is irrational, we find a polynomial with integer coefficients that has the number as a root. Then we check that no candidate is a root.

## Algebraic numbers

::: definition def:rrt-algebraic (Algebraic number)
A real number $\alpha$ is an **algebraic number** when it is a root of a polynomial with integer coefficients that is not the zero polynomial.
:::

The letter $\alpha$ is the Greek letter alpha. Each rational number $\frac{p}{q}$ is algebraic, since it is a root of $qx - p$. The numbers $\sqrt{2}$ and $\sqrt[3]{5}$ are algebraic, as roots of $x^2 - 2$ and $x^3 - 5$. In the next examples we see that $\sqrt{2} + \sqrt{3}$ and $1 + \sqrt{2}$ are algebraic too. There are real numbers that are not algebraic. For example, it is a theorem that $\pi$ is not algebraic, but its proof is far beyond this book.

So for an algebraic number we have a test: if a polynomial with integer coefficients has the number as a root, and no candidate of this polynomial is a root, then the number is irrational.

## Roots of whole numbers

::: theorem thm:rrt-roots (Roots of whole numbers)
Let $m \ge 2$ and $n \ge 1$ be whole numbers. Then the positive number $\sqrt[m]{n}$ is an integer or it is irrational.
:::

::: proof
The number $\alpha = \sqrt[m]{n}$ has $\alpha^m = n$, so it is a root of $x^m - n$. This polynomial is monic with integer coefficients. If $\alpha$ is rational, then by @cor:rrt-monic it is an integer. So $\alpha$ is an integer or it is not rational.
:::

So to decide whether $\sqrt[m]{n}$ is rational, we only check whether $n$ is the $m$-th power of a whole number.

::: example ex:rrt-roots-examples (Square roots and cube roots)
(a) $\sqrt{5}$ is irrational. We have $2^2 = 4 < 5 < 9 = 3^2$, so $2 < \sqrt{5} < 3$, and $\sqrt{5}$ is not an integer. By @thm:rrt-roots it is irrational.

(b) $\sqrt[3]{10}$ is irrational, since $2^3 = 8 < 10 < 27 = 3^3$.

(c) $\sqrt{49} = 7$ and $\sqrt[3]{64} = 4$ are integers, so they are rational.

(d) The square roots $\sqrt{2}, \sqrt{3}, \ldots, \sqrt{17}$ are irrational, except $\sqrt{4} = 2$, $\sqrt{9} = 3$ and $\sqrt{16} = 4$. There are only three squares from 2 to 17.
:::

@fig:rrt-roots shows the idea with graphs. A parabola $y = x^2 - n$ crosses the $x$-axis at whole numbers only when $n$ is a square. The graph of $x^3 - 2$ crosses the axis once, between the candidates 1 and 2.

::: figure fig:rrt-roots {fig=s17-rrt-roots width=1}
(a) The parabolas $y = x^2 - n$ for $n = 2, 3, 4, 5$. Only the parabola for $n = 4$ crosses the $x$-axis at integers, at $\pm 2$. (b) The graph of $y = x^3 - 2$, with the values at the candidates $\pm 1$ and $\pm 2$. None is 0, and the only real root $\sqrt[3]{2}$ is irrational.
:::

## Sums of roots

For a sum such as $\sqrt{2} + \sqrt{3}$ we first need a polynomial. We remove the square roots one at a time, by moving terms and squaring.

::: example ex:rrt-sqrt-sum (The sum of two square roots)
Let $\alpha = \sqrt{2} + \sqrt{3}$. Then
$$ \alpha^2 = 2 + 2\sqrt{6} + 3 = 5 + 2\sqrt{6}, \qquad \text{so} \qquad \alpha^2 - 5 = 2\sqrt{6}. $$
We square again: $\left(\alpha^2 - 5\right)^2 = 24$, so $\alpha^4 - 10\alpha^2 + 25 = 24$. Thus $\alpha$ is a root of
$$ f(x) = x^4 - 10x^2 + 1. $$
This polynomial is monic with integer coefficients. Its candidates are $\pm 1$, and $f(\pm 1) = 1 - 10 + 1 = -8$. So $f$ has no rational root, and $\sqrt{2} + \sqrt{3}$ is irrational. @fig:rrt-sqrt-sum shows the graph. The other roots are $\sqrt{2} - \sqrt{3}$, $-\sqrt{2} + \sqrt{3}$ and $-\sqrt{2} - \sqrt{3}$, and the same argument shows that they are irrational too.
:::

::: figure fig:rrt-sqrt-sum {fig=s17-rrt-sqrt-sum width=0.8}
The graph of $f(x) = x^4 - 10x^2 + 1$. It crosses the $x$-axis at the four numbers $\pm\sqrt{2} \pm \sqrt{3}$, near $\pm 0.32$ and $\pm 3.15$. The largest root is $\sqrt{2} + \sqrt{3}$. The only candidates are $\pm 1$, and the value there is $-8$.
:::

The squaring in the example can add roots, but it cannot lose one. If $\alpha$ is a root of the first equation, it is a root of the squared equation too. This is enough for the proof: we only need some polynomial that has $\alpha$ as a root.

For a sum of a rational and an irrational number we do not need a polynomial.

::: proposition prop:rrt-sum-rational (Rational and irrational together)
Let $\alpha$ be irrational and let $c$ be rational. Then $\alpha + c$ is irrational, and if $c \ne 0$, then $c\alpha$ is irrational.
:::

::: proof
Suppose that $\alpha + c = d$ is rational. Then $\alpha = d - c$ is a difference of two rational numbers, so it is rational. This is a contradiction. In the same way, if $c\alpha = d$ were rational, then $\alpha = \frac{d}{c}$ would be rational.
:::

For example, $3 - \sqrt{5}$ and $\frac{\sqrt{2}}{7}$ are irrational.

::: example ex:rrt-product-rational (A non-example: two irrational numbers)
The sum and the product of two irrational numbers can be rational. For example,
$$ \sqrt{2} \cdot \sqrt{2} = 2, \qquad \sqrt{2} + \left(-\sqrt{2}\right) = 0, \qquad \sqrt{8} \cdot \sqrt{2} = \sqrt{16} = 4. $$
So the fact that $\sqrt{2}$ and $\sqrt{3}$ are irrational does not prove that $\sqrt{2} + \sqrt{3}$ is irrational. We needed the polynomial of @ex:rrt-sqrt-sum. In @prop:rrt-sum-rational one of the two numbers must be rational.
:::

::: pitfall pit:rrt-integer-coeffs (The test needs integer coefficients)
The number $\sqrt{2}$ is a root of $x - \sqrt{2}$, and neither 1 nor $-1$ is a root of this polynomial. This does not prove anything, because the coefficient $-\sqrt{2}$ is not an integer. The rational root theorem needs integer coefficients. It also needs a test of every candidate. If the constant term is $-9$, a test of $\pm 1$ is not enough: the candidates $\pm 3$ and $\pm 9$ must be tested too.
:::

::: check chk:rrt-irrational
1. Which of $\sqrt{12}$, $\sqrt[3]{27}$, $\sqrt[3]{30}$ and $\sqrt[4]{16}$ are irrational?
2. Find a polynomial with integer coefficients that has the root $1 + \sqrt{3}$. Prove in two ways that $1 + \sqrt{3}$ is irrational.
3. Is $\sqrt{3} \cdot \sqrt{12}$ rational? Is $\sqrt{3} + \sqrt{12}$ rational?
:::
