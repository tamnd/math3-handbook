---
title: Exercises
---

::: exercise exr:sqs-write {level=1}
Write 97, 221 and 1000 as sums of two squares, in every way with $x \geq y \geq 0$. Then write 31 and 60 as sums of four squares.
:::

::: exercise exr:sqs-criterion {level=1}
Decide with @thm:sqs-two-squares which of 98, 99, 125, 147 and 1001 are sums of two squares. For each one that is, find a representation.
:::

::: exercise exr:sqs-factor {level=1}
Factor 2, 5, 13 and 65 into Gaussian primes. Use the factorization of 65 to find all its representations as $x^2 + y^2$ with $x \geq y \geq 0$.
:::

::: exercise exr:sqs-r2-325 {level=2}
Compute $r_2(325)$ with @prop:sqs-r2. Then list the representations $325 = x^2 + y^2$ with $x \geq y \geq 0$, and check the count.
:::

::: exercise exr:sqs-gcd {level=2}
Compute a gcd of $5 + 12i$ and $3 + 4i$ with @alg:sqs-gaussian-gcd. Explain the result with the factorizations $5 + 12i = (3 + 2i)^2$ and $3 + 4i = (2 + i)^2$.
:::

::: exercise exr:sqs-rational {level=2}
Let $n$ be a positive integer that is a sum of two squares of rational numbers. Prove that $n$ is a sum of two squares of integers.
:::

::: exercise exr:sqs-hypotenuse {level=2}
Let $p \equiv 1 \pmod 4$ be prime. Prove that $p$ is the hypotenuse of a right triangle with integer sides. Find the triangle for $p = 13$ and $p = 29$. Is 7 the hypotenuse of such a triangle?
:::

::: exercise exr:sqs-uniqueness {level=3}
Let $p$ be a prime with $p = a^2 + b^2 = c^2 + d^2$. Prove that $\{a^2, b^2\} = \{c^2, d^2\}$, so $r_2(p) = 8$ for $p \equiv 1 \pmod 4$. Give two proofs: one with @thm:sqs-gaussian-primes, and one by computing $(ac + bd)(ac - bd)$ modulo $p$.
:::

::: exercise exr:sqs-x2-2y2 {level=3}
Prove that an odd prime $p$ has the form $x^2 + 2y^2$ if and only if $p \equiv 1$ or $3 \pmod 8$. Use @thm:qres-supplements for $\left(\frac{-2}{p}\right)$ and follow the proof of @thm:sqs-two-squares-prime with Thue's lemma.
:::

::: exercise exr:sqs-sqrt-minus-5 {level=3}
Let $\mathbb{Z}[\sqrt{-5}]$ be the set of numbers $a + b\sqrt{-5}$ with $a, b \in \mathbb{Z}$, with the norm $N(a + b\sqrt{-5}) = a^2 + 5b^2$. Show that $2$, $3$, $1 + \sqrt{-5}$ and $1 - \sqrt{-5}$ have no divisors other than $\pm 1$ and $\pm$ themselves. Deduce that $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ are two different factorizations, so unique factorization fails. Which step of @prop:sqs-gaussian-division fails here?
:::

::: exercise exr:sqs-descent {level=3}
Prove that $x^2 + y^2 + z^2 = 2xyz$ has no solution in integers other than $x = y = z = 0$. Look at the equation modulo 4, and use descent as in the proof of @thm:sqs-four-squares.
:::

::: exercise exr:sqs-zagier {level=4 source=zagier1990}
Prove that Zagier's map $\iota$ of @prop:sqs-zagier-involution maps the first case into the third, the third case into the first and the second case into itself, and that $\iota(\iota(s)) = s$ for every $s \in S$. Then draw the windmills of $S$ for $p = 29$ and find the fixed point of the swap.
:::

::: exercise exr:sqs-liouville {level=4 source=hardy2008}
Check Liouville's identity
$$
6 (a_1^2 + a_2^2 + a_3^2 + a_4^2)^2 = \sum_{1 \leq i < j \leq 4} \bigl( (a_i + a_j)^4 + (a_i - a_j)^4 \bigr) .
$$
Deduce from it and @thm:sqs-four-squares that every positive integer is a sum of at most 53 fourth powers, so $g(4) \leq 53$. Write $n = 6N + r$ with $0 \leq r \leq 5$.
:::

::: exercise exr:sqs-count {level=2 compute=true}
Count the $n \leq 10^6$ that are sums of two squares, in two ways: by marking all $x^2 + y^2 \leq 10^6$, and with the criterion of @thm:sqs-two-squares and a sieve for the smallest prime factor. Compare the count with $x / \sqrt{\log x}$ at $x = 10^6$.
:::
