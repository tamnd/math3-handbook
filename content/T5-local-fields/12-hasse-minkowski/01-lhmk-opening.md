---
title: Is there a rational zero?
---

We look for solutions of
$$ 5x^2 + 7y^2 = 13z^2 $$ {#eq:lhmk-opening}
in rational numbers that are not all zero. We can multiply by a common denominator, so rational solutions and whole solutions are the same question. We go through the places.

*The real numbers.* The two sides can both be positive, so there is a zero in $\mathbb{R}$.

*Primes that do not divide $2 \cdot 5 \cdot 7 \cdot 13$.* At such a prime $p$ the form $\langle 5, 7, -13 \rangle$ is a unit form of rank $3$. By @prop:lqfm-unimodular it has a zero in $\mathbb{Q}_p$. So infinitely many places need no work.

*The prime $5$.* A zero needs $7y^2 \equiv 13z^2 \pmod 5$. After multiplication by $7$ this says that $7 \cdot 13 = 91$ is a square modulo $5$. It is, since $91 \equiv 1$.

*The prime $7$.* Now $5 \cdot 13 = 65$ must be a square modulo $7$, and $65 \equiv 2 \equiv 3^2$.

*The prime $13$.* Here $5x^2 + 7y^2 \equiv 0$, so $-35$ must be a square modulo $13$, and $-35 \equiv 4 = 2^2$.

At the three odd primes the congruence has a solution, and Hensel's lemma lifts it to $\mathbb{Z}_p$. What is left is the prime $2$. By @eq:lqfm-ternary the sign at $2$ is $(5 \cdot 13, 7 \cdot 13)_2 = (65, 91)_2$, and this is $1$, because $65 \equiv 1 \pmod 8$ is a square in $\mathbb{Q}_2$.

So there is a zero at each place. By @thm:padl-ternary there is one in $\mathbb{Q}$, and in this case it is small: $5 \cdot 9 + 7 \cdot 1 = 52 = 13 \cdot 4$.

::: example ex:lhmk-opening-more (More solutions from one)
Divide by $z^2$. The solutions become rational points on the curve $5X^2 + 7Y^2 = 13$ of @fig:lhmk-opening, and $(3, 1, 2)$ becomes $P = (\frac32, \frac12)$. A line through $P$ with a rational slope $m$ meets the curve in a second point. This point is rational, since the sum of the two roots of a quadratic equation is rational. With $X = \frac32 + s$ and $Y = \frac12 + ms$ the equation becomes
$$ s \bigl( (5 + 7m^2)s + 15 + 7m \bigr) = 0 . $$
So $s = -\frac{15 + 7m}{5 + 7m^2}$. The slope $m = -1$ gives $s = -\frac8{12} = -\frac23$ and the point $(\frac56, \frac76)$. This is the solution $(5, 7, 6)$. The slope $m = \frac12$ gives $s = -\frac{74}{27}$ and the point $(-\frac{67}{54}, -\frac{47}{54})$. Each rational point other than $P$ is on one line through $P$ with a rational slope or on the vertical line. So we have all solutions.
:::

One zero of a form of rank $3$ or more gives infinitely many. So the hard question is if there is one at all.

::: example ex:lhmk-no-zero (An equation without a zero)
For $3x^2 + 5y^2 = 7z^2$ the bad places are $3$ and $7$, by @ex:lqfm-ternary-signs. For example $5y^2 \equiv 7z^2 \pmod 3$ says $2y^2 \equiv z^2$, and this forces $y \equiv z \equiv 0$. Then $9$ divides $3x^2$, so $3$ divides $x$, and we can divide the solution by $3$ again and again. No search is necessary.
:::

## Is the prime 2 free?

In the first example the prime $2$ was good, and we checked it at the end. In T2 the algorithm of Legendre never looks at $2$ (@alg:padl-legendre). It can do so because of a law that connects the places. In Chapter 11 we saw it in the examples: the number of bad places of a conic was always even. If this is a theorem, then the last place needs no check. If $\mathbb{R}$, $5$, $7$ and $13$ are good, then at most one place is left, and one is an odd number.

With more variables a single bad place is possible.

::: example ex:lhmk-one-bad-place (One bad place in four variables)
The equation $x^2 + y^2 + z^2 = 7w^2$ has a zero in $\mathbb{R}$. It has one in $\mathbb{Q}_p$ for each odd prime $p$, because $\langle 1, 1, 1 \rangle$ is a unit form of rank $3$ and has a zero with $w = 0$. At $p = 2$ there is none. In fact let $(x, y, z, w)$ be a primitive zero. If $w$ is odd, then $x^2 + y^2 + z^2 \equiv 7 \pmod 8$, and this is not possible with squares $0, 1, 4$. If $w$ is even, then $x^2 + y^2 + z^2 \equiv 0 \pmod 4$, so $x$, $y$ and $z$ are even too, and the zero is not primitive.
:::

So the law must be a statement about conics, that is, about the Hilbert symbol. We prove it next.

::: check chk:lhmk-opening
1. Find the point of $5X^2 + 7Y^2 = 13$ that the line through $(\frac32, \frac12)$ with the slope $1$ gives. Which solution of @eq:lhmk-opening is it?
2. Which places must you check for $6x^2 + 5y^2 = 11z^2$? Find a small solution.
3. Show directly that $x^2 + y^2 + z^2 = 15w^2$ has no zero in $\mathbb{Q}_2$.
:::
