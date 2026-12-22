---
title: Cyclotomic fields and Fermat's last theorem for regular primes
---

On 1 March 1847 Gabriel Lamé told the Academy of Sciences in Paris that he had proved Fermat's last theorem [@lame1847; @oconnor1996fl]. His idea was to factor. With the fifth roots of unity $1, \zeta, \dots, \zeta^4$, the number $33 = 2^5 + 1^5$ is the product of the five numbers $2 + \zeta^i$ of @fig:cyfd-opening. If the five factors have nothing in common and their product is a fifth power, then each factor is a fifth power, as for ordinary integers. Joseph Liouville spoke after Lamé, and he asked why this last step should be true for such numbers. Is it true?

::: figure fig:cyfd-opening {fig=t2-cyfd-opening width=0.95}
The five factors $2 + \zeta^i$ of $33 = 2^5 + 1^5$ in the plane, with $\zeta = e^{2\pi i/5}$. They stand on the circle with center $2$ and radius $1$. The real factor is $3$, and the product of the other four is $11$.
:::

The step is true for some exponents and false for others, and the exponent $23$ is the first for which unique factorization fails. In this chapter we follow the question to the theorem of Kummer. We determine the ring of integers of $\mathbb{Q}(\zeta_n)$, the splitting of all primes in it, and a rule for its units. Then we prove that $x^p + y^p = z^p$ has no solution with $p \nmid xyz$ when $p$ is a regular prime, and that the exponent $3$ has no solution at all. The last sections show how one finds the irregular primes, how Jacobi sums count points on a cubic curve, and where the theory goes after Kummer.

## Goals

After this chapter you can:

- prove that $\mathbb{Z}[\zeta_n]$ is the ring of integers of $\mathbb{Q}(\zeta_n)$, and compute the discriminant of this field;
- find $e$, $f$ and $g$ for every prime number in $\mathbb{Q}(\zeta_n)$, also for the primes that divide $n$;
- write each unit of $\mathbb{Z}[\zeta_p]$ as a power of $\zeta_p$ times a real unit;
- show that $\mathbb{Z}[\zeta_3]$ and $\mathbb{Z}[\zeta_5]$ have unique factorization and that $\mathbb{Z}[\zeta_{23}]$ does not have it;
- prove the first case of Fermat's last theorem for a regular prime, and the whole theorem for the exponent $3$;
- find the irregular primes up to a bound from Bernoulli numbers modulo $p$;
- compute Jacobi sums, and count the points of $x^3 + y^3 = 1$ over $\mathbb{F}_p$.

## Prerequisites

You need Chapters 1 to 4 of this volume. From Chapter 1 we use the [[ring-of-integers|ring of integers]] and Kronecker's theorem on conjugates, and from Chapter 2 the discriminant and the composite of two fields. From Chapter 3 we use the [[norm-of-ideal|norm of an ideal]] and unique factorization, and from Chapter 4 the numbers $e$, $f$, $g$ and the [[frobenius-element|Frobenius element]]. From A5 you need [[cyclotomic-field|cyclotomic fields]] and their Galois groups, with [[gauss-period|Gauss periods]] (Chapter 7). From A4 you need [[euclidean-domain|Euclidean domains]] (Chapter 4), from A7 the [[ideal-class-group|ideal class group]] (Chapter 10), and from T1 Gauss sums. Section 8 uses the Bernoulli numbers of N5.

In this chapter $\zeta_n = e^{2\pi i/n}$, and $\sigma_a$ is the automorphism of $\mathbb{Q}(\zeta_n)$ with $\sigma_a(\zeta_n) = \zeta_n^a$. The letter $p$ is a prime number. From Section 4 on it is odd, and then we write $\zeta$ for $\zeta_p$ and $\lambda$ for $1 - \zeta$. The complex conjugate of $x$ is $\bar x$.
