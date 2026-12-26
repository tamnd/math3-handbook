---
title: The law and how to use it
---

Chapter 3 computed $\left(\frac{a}{p}\right)$ with one power of $a$. That costs about $2 \log_2 p$ multiplications modulo $p$, and it tells us nothing about the pattern: for which primes $p$ is 3 a square? @fig:qres-pattern shows no clear rule by rows. The law of this section gives the rule.

::: theorem thm:rcp-reciprocity (Quadratic reciprocity)
Let $p$ and $q$ be distinct odd primes. Then
$$
\left(\frac{p}{q}\right) \left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}.
$$
So $\left(\frac{q}{p}\right) = \left(\frac{p}{q}\right)$ when $p \equiv 1$ or $q \equiv 1 \pmod 4$, and $\left(\frac{q}{p}\right) = -\left(\frac{p}{q}\right)$ when $p \equiv q \equiv 3 \pmod 4$.
:::

::: lean thm:rcp-reciprocity
:::

This statement is the **law of quadratic reciprocity**. The exponent $\frac{p-1}{2} \cdot \frac{q-1}{2}$ is odd exactly when both factors are odd, that is, when $p \equiv q \equiv 3 \pmod 4$. This gives the second form. @sec:rcp-lattice and @sec:rcp-gauss-proof prove the law in two ways. Here we use it. @fig:rcp-table shows the symbols $\left(\frac{p}{q}\right)$ for the primes below 50: the table is symmetric, except at the pairs of primes $\equiv 3 \pmod 4$, where it changes sign.

::: figure fig:rcp-table {fig=t1-rcp-table width=0.75}
The symbol $\left(\frac{p}{q}\right)$ for the odd primes $p$ (row) and $q$ (column) below 50: a dark square for $+1$, a light one for $-1$. Mirrored in the diagonal, the table keeps its values, except in the cells with $p \equiv q \equiv 3 \pmod 4$ (outlined), where they change.
:::

A short form is often useful. For an odd prime $q$ put $q^* = (-1)^{(q-1)/2} q$, so $q^* = q$ for $q \equiv 1 \pmod 4$ and $q^* = -q$ for $q \equiv 3 \pmod 4$. Then $q^* \equiv 1 \pmod 4$ in both cases, and
$$
\left(\frac{q^*}{p}\right) = \left(\frac{-1}{p}\right)^{\frac{q-1}{2}} \left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}} \left(\frac{q}{p}\right) = \left(\frac{p}{q}\right).
$$

## Computing with the law

To compute $\left(\frac{a}{p}\right)$, reduce $a$ modulo $p$, factor it, and use @prop:qres-multiplicative. The factors $-1$ and $2$ are given by @thm:qres-supplements. For each odd prime factor $q$, the law replaces $\left(\frac{q}{p}\right)$ by $\pm\left(\frac{p}{q}\right)$, and $p$ can be reduced modulo the smaller $q$. Repeat until the numbers are small.

::: example ex:rcp-219
Is 219 a square modulo the prime 383? Here $219 = 3 \cdot 73$. Since $383 \equiv 3 \pmod 4$ and $3 \equiv 3 \pmod 4$, the law gives
$$
\left(\frac{3}{383}\right) = -\left(\frac{383}{3}\right) = -\left(\frac{2}{3}\right) = 1.
$$
Since $73 \equiv 1 \pmod 4$, and $383 = 5 \cdot 73 + 18$,
$$
\left(\frac{73}{383}\right) = \left(\frac{383}{73}\right) = \left(\frac{18}{73}\right) = \left(\frac{2}{73}\right)\left(\frac{3}{73}\right)^2 = 1,
$$
as $73 \equiv 1 \pmod 8$. So $\left(\frac{219}{383}\right) = 1$, and 219 is a square modulo 383. The law does not say which number is its root; the Tonelli-Shanks algorithm finds one.
:::

The method needs the factors of $a$. @sec:rcp-jacobi removes this need with the Jacobi symbol.

## Which primes have a as a square

The law turns a question about $p$ modulo many numbers into a question about $p$ modulo one number.

::: proposition prop:rcp-three-five (When 3 and 5 are squares)
Let $p$ be a prime.

1. For $p > 3$, $\left(\frac{3}{p}\right) = 1$ exactly when $p \equiv \pm 1 \pmod{12}$.
2. For $p \neq 2, 5$, $\left(\frac{5}{p}\right) = 1$ exactly when $p \equiv \pm 1 \pmod 5$.
:::

::: proof
1. Since $3^* = -3$, $\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)$, which is 1 exactly when $p \equiv 1 \pmod 3$. Then $\left(\frac{3}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{p}{3}\right)$. This is 1 when $p \equiv 1 \pmod 4$ and $p \equiv 1 \pmod 3$, or $p \equiv 3 \pmod 4$ and $p \equiv 2 \pmod 3$. By the Chinese remainder theorem these are $p \equiv 1$ and $p \equiv 11 \pmod{12}$.
2. Since $5 \equiv 1 \pmod 4$, $\left(\frac{5}{p}\right) = \left(\frac{p}{5}\right)$. The squares modulo 5 are 1 and 4.
:::

The same argument works for every $a$. Write $a$ as $\pm 2^e q_1 \cdots q_r$ with odd primes $q_i$. The factor $\left(\frac{\pm 1}{p}\right)$ depends on $p$ modulo 4, the factor $\left(\frac{2}{p}\right)$ on $p$ modulo 8, and $\left(\frac{q_i}{p}\right) = \left(\frac{-1}{p}\right)^{(q_i-1)/2} \left(\frac{p}{q_i}\right)$ on $p$ modulo $4 q_i$. So $\left(\frac{a}{p}\right)$ depends only on the class of $p$ modulo $4|a|$. Euler found the law in this form, from tables of the primes that divide $x^2 - a$.

## History

Euler found the law from tables in the 1740s, and stated it in a paper printed in 1783. Legendre stated it in 1785, and in his own symbol in his *Essai* of 1798 [@legendre1798]. His proofs assumed facts about primes in progressions that he could not prove. Gauss found the law for himself as a student. He proved it on 8 April 1796, at the age of eighteen, and printed the proof in his *Disquisitiones Arithmeticae* of 1801 [@gauss1801], where he called it the fundamental theorem. He gave a second proof in the same book, and six more in later years.

@fig:rcp-history shows some of the proofs. Eisenstein's proof of 1844 [@eisenstein1844] is the one with lattice points in @sec:rcp-lattice. The proof with Gauss sums in @sec:rcp-gauss-proof follows the idea of Gauss's fourth and sixth proofs. Lemmermeyer's book of 2000 lists 196 published proofs [@lemmermeyer2000], and his list passed 300 by 2015. Many of them differ only a little, but the law keeps attracting new ideas. Its generalizations to higher powers and to number fields lead to the class field theory of the twentieth century.

::: figure fig:rcp-history {fig=t1-rcp-history width=0.95}
A time line of the law of quadratic reciprocity, from Euler's statement to Lemmermeyer's count of the proofs.
:::

::: check chk:rcp-statement
1. Compute $\left(\frac{13}{17}\right)$, $\left(\frac{7}{19}\right)$ and $\left(\frac{-46}{17}\right)$ with the law.
2. Is 30 a square modulo the prime 71?
3. For which primes $p$ is $-3$ a square modulo $p$? Give the answer as a class of $p$.
:::
