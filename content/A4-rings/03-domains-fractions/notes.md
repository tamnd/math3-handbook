---
title: Notes
---

## History

The rule $(a + b)^p \equiv a^p + b^p$ modulo a prime $p$ is old. Gauss proved in article 51 of the *Disquisitiones Arithmeticae* that $(a + b + c + \cdots)^p \equiv a^p + b^p + c^p + \cdots \pmod p$, and he deduced Fermat's theorem from it [@gauss1801]. @exr:idom-gauss-fermat follows his proof. The Frobenius map of @sec:idom-frobenius is the same rule, read as a ring homomorphism.

The norm of $a + b\sqrt d$ is older still. Brahmagupta knew the identity of @exr:idom-norm-mult in the seventh century, and he used it to make new solutions of $x^2 - dy^2 = \pm 1$ from old ones. Fermat set the case $d = 61$ as a challenge in 1657, and Lagrange gave the first published proof that a solution always exists [@lenstra2002]. In the language of this chapter, these are questions about the units of $\mathbb{Z}[\sqrt d]$.

Rings of algebraic integers such as $\mathbb{Z}[\sqrt{-5}]$ came from number theory in the nineteenth century. Kummer found that unique factorization fails in some of them, and he repaired it with his ideal numbers. Dedekind replaced the ideal numbers by ideals [@kleiner1998]. The opening example $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ is the standard first case.

Steinitz wrote the first abstract theory of fields in 1910 [@steinitz1910]. He defined the characteristic and the prime field, and he showed that every field contains either $\mathbb{Q}$ or some $\mathbb{F}_p$.

## Where it goes

Chapter 4 asks when an element of a domain factors into primes in only one way. It uses the norm and the package `quadint` to show that $\mathbb{Z}[i]$ has unique factorization and that $\mathbb{Z}[\sqrt{-5}]$ does not. Chapter 5 proves Gauss's lemma, which compares factorization in $R[x]$ and in $(\operatorname{Frac} R)[x]$. So the field of fractions of this chapter is the tool that moves a problem from $\mathbb{Z}[x]$ to $\mathbb{Q}[x]$.

The Frobenius map returns in A5. There it is an automorphism of every finite field, and it generates the Galois group of $\mathbb{F}_{p^n}$ over $\mathbb{F}_p$. The rings of fractions of @sec:idom-localization are the start of localization, which A7 develops for all commutative rings and for modules.

## Other books

[@dummitfoote2004, Section 7.5] builds rings of fractions $D^{-1}R$ for a commutative ring $R$ and a multiplicative set $D$ of non zero divisors, and it proves the universal property that @exr:idom-universal-localization asks for. The field of fractions of a domain is its main example. [@dummitfoote2004, Section 7.1] defines integral domains and proves that a finite domain is a field.
