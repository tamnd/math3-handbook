---
title: Common divisors
---

The tiles of the opening need a side that divides 12 and divides 18. List the divisors of each number. The divisors of 12 are 1, 2, 3, 4, 6 and 12. The divisors of 18 are 1, 2, 3, 6, 9 and 18. The numbers in both lists are 1, 2, 3 and 6. These are the common divisors of 12 and 18, and the largest is 6. @fig:gcl-divisors shows the two lists in two circles that overlap.

::: figure fig:gcl-divisors {fig=s10-gcl-divisors width=0.55}
The divisors of 12 and the divisors of 18. The common divisors are in the overlap, and the largest of them is 6.
:::

::: definition def:gcl-gcd (Greatest common divisor) {lean="none: the school definition as the largest common divisor; Mathlib defines Nat.gcd by Euclid's method and proves Nat.dvd_gcd"}
A common divisor of two numbers is a number that divides both. The **greatest common divisor** of two numbers $a$ and $b$ is the largest of their common divisors. We write it $\gcd(a, b)$.
:::

So $\gcd(12, 18) = 6$. Every two numbers have the common divisor 1, so the greatest common divisor is always at least 1. When it is exactly 1, the numbers have a special name.

::: definition def:gcl-coprime (Coprime) {lean="none: the school definition; Mathlib has Nat.Coprime a b, which means Nat.gcd a b = 1"}
Two numbers $a$ and $b$ are **coprime** when $\gcd(a, b) = 1$. In other words, their only common divisor is 1.
:::

::: example ex:gcl-gcd (Greatest common divisors)
1. $\gcd(8, 12) = 4$: the common divisors are 1, 2 and 4.
2. $\gcd(15, 25) = 5$.
3. $\gcd(7, 21) = 7$, because 7 divides 21. When $a$ divides $b$, $\gcd(a, b) = a$.
4. $\gcd(8, 9) = 1$, so 8 and 9 are coprime.
5. Two different primes are always coprime. For example, $\gcd(5, 7) = 1$.
:::

::: example ex:gcl-gcd-non (A non-example)
Leo says that 8 and 9 are not coprime, because neither of them is prime. But "coprime" is about the pair, not about each number. The divisors of 8 are 1, 2, 4, 8, and the divisors of 9 are 1, 3, 9. The only common divisor is 1, so 8 and 9 are coprime. On the other hand, 6 and 15 are not coprime, because 3 divides both.
:::

## Fractions in simplest form

A fraction is in simplest form when its numerator and denominator are coprime. To put a fraction in simplest form, divide the numerator and the denominator by their greatest common divisor. For example, $\gcd(12, 18) = 6$, so $\tfrac{12}{18} = \tfrac{12 \div 6}{18 \div 6} = \tfrac{2}{3}$.

::: proposition prop:gcl-simplest (Dividing by the gcd gives the simplest form)
Let $g = \gcd(a, b)$. Then $a \div g$ and $b \div g$ are coprime.
:::

::: proof
Suppose that $a \div g$ and $b \div g$ have a common divisor $d$ larger than 1. Then $a \div g = d \times m$ and $b \div g = d \times n$ for some numbers $m$ and $n$. So $a = (d \times g) \times m$ and $b = (d \times g) \times n$. Then $d \times g$ is a common divisor of $a$ and $b$, and it is larger than $g$. This is not possible, because $g$ is the greatest. So $a \div g$ and $b \div g$ are coprime.
:::

## A method for the simplest form

::: example ex:gcl-method-simplest (Simplifying a fraction)
Put $\tfrac{84}{126}$ in simplest form.

Step 1. List the divisors of 84: 1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42 and 84.

Step 2. Find the largest of them that also divides 126. Try from the largest: 84 does not divide 126, but $126 = 3 \times 42$. So $\gcd(84, 126) = 42$.

Step 3. Divide: $84 \div 42 = 2$ and $126 \div 42 = 3$.

Step 4. So $\tfrac{84}{126} = \tfrac{2}{3}$, and 2 and 3 are coprime.
:::

::: pitfall pit:gcl-greatest (Greatest, not just common)
3 is a common divisor of 12 and 18, but it is not the greatest. If you divide $\tfrac{12}{18}$ by 3, you get $\tfrac{4}{6}$, which is not in simplest form. Look for the largest common divisor, or simplify again until the numerator and the denominator are coprime.
:::

::: check chk:gcl-common-divisors
1. List the common divisors of 24 and 36, and find $\gcd(24, 36)$.
2. Are 14 and 25 coprime? Are 14 and 21 coprime?
3. Put $\tfrac{24}{36}$ and $\tfrac{45}{60}$ in simplest form.
4. A rectangle of 20 by 30 units is covered with equal square tiles. What is the largest possible tile?
:::
