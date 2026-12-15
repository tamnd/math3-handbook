---
title: Other roots
---

Is $\sqrt{3}$ a fraction? The proof for $\sqrt{2}$ used even numbers, that is, multiples of 2. For $\sqrt{3}$ we need multiples of 3, and the prime factors give a proof that works for every root at once.

Recall that a whole number $n > 1$ has a prime factorization, and that every factor tree of $n$ gives the same primes with the same exponents. A square $m^2$ has the factorization of $m$ written twice. So in the factorization of a square, every exponent is even, and a number with only even exponents is a square. @fig:irr-pairs shows this with cards for the prime factors.

::: figure fig:irr-pairs {fig=s12-irr-pairs width=0.8}
(a) The primes of $36 = 2 \cdot 2 \cdot 3 \cdot 3$ make pairs, so 36 is the square of $2 \cdot 3 = 6$. (b) The primes of $40 = 2 \cdot 2 \cdot 2 \cdot 5$ leave a 2 and a 5 with no partner, so 40 is not a square.
:::

::: theorem thm:irr-whole-root (The root of a whole number)
Let $n$ be a whole number. If $n$ is a square number, then $\sqrt{n}$ is a whole number. If $n$ is not a square number, then $\sqrt{n}$ is irrational.
:::

::: proof
If $n = m^2$ with a whole number $m$, then $\sqrt{n} = m$. Now let $n$ be a whole number that is not a square, so $n > 1$. Suppose that $\sqrt{n}$ is rational. It is positive, so $\sqrt{n} = \frac{p}{q}$ with whole numbers $p$ and $q \ge 1$. Then $p^2 = n q^2$. Take a prime $r$, and count how often it is a factor on each side. In $p^2$ and in $q^2$, the number of factors $r$ is even. On the right side, the number of factors $r$ is the number in $n$ plus the even number in $q^2$. The two sides are the same number, with the same factorization, so the number of factors $r$ in $n$ is even too. This is true for every prime $r$, so $n$ is a square. This contradicts the choice of $n$. So $\sqrt{n}$ is not a fraction, and it is irrational.
:::

::: example ex:irr-roots (Rational or irrational?)
1. $\sqrt{40}$ is irrational, because $40 = 2^3 \cdot 5$ has odd exponents. This is why its decimals never stop in @sec:sqr-between.
2. $\sqrt{9} = 3$ and $\sqrt{144} = 12$ are rational.
3. $\sqrt{72}$ is irrational, because $72 = 2^3 \cdot 3^2$ has the odd exponent 3.
4. $\sqrt{0.25} = 0.5 = \frac{1}{2}$ is rational, because $0.25 = \frac{1}{4}$ and $\left(\frac{1}{2}\right)^2 = \frac{1}{4}$.
:::

So among the roots $\sqrt{1}, \sqrt{2}, \ldots, \sqrt{20}$, only $\sqrt{1}$, $\sqrt{4}$, $\sqrt{9}$ and $\sqrt{16}$ are rational. The other sixteen are irrational.

## Sums and products

From one irrational number we can make many more.

::: proposition prop:irr-sum (Rational plus irrational)
Let $r$ be a rational number and $x$ an irrational number. Then $r + x$ is irrational, and for $r \ne 0$, $r \cdot x$ is irrational.
:::

::: proof
Suppose that $r + x = s$ is rational. Then $x = s - r$, and a difference of two rational numbers is rational. This contradicts the fact that $x$ is irrational. For the product, suppose that $r \cdot x = s$ is rational. Then $x = s \div r$, and this is rational too, which is impossible.
:::

So $1 + \sqrt{2}$, $3\sqrt{2}$ and $\frac{\sqrt{2}}{2}$ are irrational. But two irrational numbers can give a rational result.

::: pitfall pit:irr-product (Irrational times irrational)
It is false that the product of two irrational numbers is always irrational. The number $\sqrt{2}$ is irrational, but $\sqrt{2} \cdot \sqrt{2} = 2$. Also $\sqrt{2} \cdot \sqrt{8} = \sqrt{16} = 4$. In the same way, $\sqrt{2} + \left(-\sqrt{2}\right) = 0$ is a sum of two irrational numbers.
:::

## The number pi

The [[pi-ratio|number pi]], $\pi$, is the circumference of a circle divided by its diameter. You met it with the value $\pi \approx 3.14$. It is also irrational: no fraction is equal to $\pi$. The fraction $\frac{22}{7} \approx 3.1429$ is close, but it is not equal. The proof of this fact needs much more than this book has, so we state it without proof.

::: pitfall pit:irr-calculator (A long decimal on the screen)
A calculator shows $\frac{1}{7} = 0.142857143$ and $\sqrt{2} = 1.414213562$. Both look like long decimals with no pattern. But $\frac{1}{7}$ is rational: its digits repeat with the cycle 142857, and the screen is too short to show it. You cannot tell from the screen whether a number is rational. You need a proof.
:::

::: check chk:irr-other-roots
1. Which of these numbers are rational: $\sqrt{49}$, $\sqrt{50}$, $\sqrt{121}$, $\sqrt{200}$?
2. Is $5 + \sqrt{3}$ rational? Give a reason.
3. Find two irrational numbers whose product is 3.
:::
