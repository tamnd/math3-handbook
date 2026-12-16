---
title: Polynomial rings and Gauss's lemma
---

Take the two polynomials $f = 6x^2 + 10x + 15$ and $g = 10x + 3$ with integer coefficients. No prime divides all the coefficients of $f$: the prime $2$ misses $15$, the prime $3$ misses $10$, and the prime $5$ misses $6$. No prime divides both coefficients of $g$. Their product is
$$ fg = 60x^3 + 118x^2 + 180x + 45 , $$
and again no prime divides all four coefficients. This is no accident. Reduce modulo a prime $p$. The reductions $\bar f$ and $\bar g$ are not zero, and $\mathbb{F}_p[x]$ is a domain, so $\bar f \bar g \neq 0$. @fig:pring-opening shows the three reductions for $p = 2$, $3$ and $5$.

::: figure fig:pring-opening {fig=a4-pring-opening width=0.9}
The polynomials $f = 6x^2 + 10x + 15$, $g = 10x + 3$ and $fg$, read modulo $2$, $3$ and $5$, one row for each prime. Each cell holds a coefficient modulo the prime, and the shaded cells are not zero. Each prime leaves a shaded cell in $f$ and in $g$, so it leaves one in $fg$.
:::

This is Gauss's lemma: a product of two primitive polynomials is primitive. It is the main tool of this chapter. With it we compare the factorizations of a polynomial over $\mathbb{Z}$ and over $\mathbb{Q}$, and we prove that $R[x]$ has unique factorization when $R$ has it. So $\mathbb{Z}[x]$ and $F[x, y]$ are unique factorization domains, although they are not principal ideal domains.

The chapter starts with the polynomial ring $R[x]$ over a commutative ring $R$. It studies the degree, the units and the maps out of $R[x]$. Division with remainder works for a monic divisor over every commutative ring, and over a domain a polynomial has no more roots than its degree. Polynomials in several variables come next. The second half defines the content of a polynomial over a UFD, and proves Gauss's lemma and the theorem that $R[x]$ is a UFD. It ends with the rational root theorem of the school volumes in its general form.

## Goals

After this chapter you can:

- compute in $R[x]$ over a commutative ring $R$, and use the degree rule and its failure over rings with zero divisors;
- find the units of $R[x]$ for a domain $R$, and define a homomorphism out of $R[x]$ by the value at $x$;
- divide by a monic polynomial over any commutative ring, and use the remainder theorem and the factor theorem there;
- count the roots of a polynomial over a domain, and find more roots than the degree over $\mathbb{Z}/8$;
- work with polynomials in several variables, and show that the ideal $(x, y)$ of $F[x, y]$ is not principal;
- compute the content and the primitive part of a polynomial over a UFD;
- prove Gauss's lemma, and move a factorization from $(\operatorname{Frac} R)[x]$ back to $R[x]$;
- prove that $R[x]$ is a UFD when $R$ is a UFD, and find the rational roots of a polynomial with integer coefficients.

## Prerequisites

From Chapters 1 to 3 you need [[commutative-ring|commutative rings]], [[ring-unit|units]], [[nilpotent-element|nilpotent elements]], [[ring-homomorphism|ring homomorphisms]], [[ideal|ideals]], [[principal-ideal|principal ideals]], [[quotient-ring|quotient rings]], [[integral-domain|domains]] and the [[field-of-fractions|field of fractions]]. From Chapter 4 you need [[irreducible-element|irreducible]] and [[prime-element|prime elements]], [[associate-elements|associates]], the [[ring-gcd|greatest common divisor]] and [[unique-factorization-domain|unique factorization domains]]. From the school volumes you need the degree and the leading coefficient of a polynomial, long division, the factor theorem and the rational root theorem (S17). From A2, Chapter 5 you need [[irreducible-polynomial|irreducible polynomials]] over a field.
