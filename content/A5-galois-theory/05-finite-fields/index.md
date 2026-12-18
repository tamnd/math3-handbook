---
title: Finite fields
---

A finite field is the smallest place where all of Galois theory happens at once. Every finite field has $p^n$ elements for a prime $p$. For each such number there is one field, up to isomorphism, written $\mathbb{F}_{p^n}$. Its subfields are easy to list, its automorphisms form a cyclic group, and every finite extension of it is simple. This chapter proves these facts by hand, and Chapter 6 then reads them as the first full case of the fundamental theorem.

A first example with a full table is $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$. Its seven nonzero elements are the powers $1, \alpha, \alpha^2, \dots, \alpha^6$ of the class $\alpha$ of $x$. So multiplication in $\mathbb{F}_8$ is addition of exponents modulo 7, and the multiplication table is a shifted pattern (@fig:ffld-opening).

::: figure fig:ffld-opening {fig=a5-ffld-opening width=0.95}
The multiplication table of $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$. Rows and columns are $0, 1, \alpha, \dots, \alpha^6$, and each entry shows the product as a power of $\alpha$. Since $\alpha^i\alpha^j = \alpha^{i + j \bmod 7}$, equal entries lie on the anti-diagonals, and the colours run along them.
:::

The facts come from one polynomial. In a field with $q$ elements every element satisfies $a^q = a$, so the field is the set of roots of $x^q - x$. This single remark gives existence, uniqueness, the subfields and the factorization of $x^q - x$ into irreducible polynomials. The Frobenius map $a \mapsto a^p$ of A4 then turns out to generate the whole automorphism group.

The last section turns to computation. A linear feedback shift register is multiplication by $x$ in $\mathbb{F}_2[x]/(f)$, and its period is the order of $x$. The field $\mathbb{F}_{256}$ is the arithmetic inside the AES cipher.

## Goals

After this chapter you can:

- build $\mathbb{F}_4$, $\mathbb{F}_8$, $\mathbb{F}_9$ and $\mathbb{F}_{16}$ from irreducible polynomials, and compute in them;
- prove that a field with $p^n$ elements exists and is unique up to isomorphism;
- find a generator of $\mathbb{F}_q^\times$ and use it to compute discrete logarithms;
- list the subfields of $\mathbb{F}_{p^n}$ and draw their lattice;
- describe the automorphisms of $\mathbb{F}_{p^n}$ and the conjugates of an element;
- factor $x^{p^n} - x$ into irreducible polynomials, and test a polynomial for irreducibility by Rabin's test;
- find the period of a linear feedback shift register, and compute in the field of AES.

## Prerequisites

From Chapter 1 you need the [[element-minimal-polynomial|minimal polynomial of an element]] and the tower law with its corollary (@cor:fext-degree-divides). From Chapter 2 you need [[splitting-field|splitting fields]] and their uniqueness (@thm:splf-uniqueness), and the bound on automorphisms (@thm:splf-aut-bound). From Chapter 4 you need the [[formal-derivative|formal derivative]] and the fact that finite fields are perfect (@thm:sepn-perfect-fields). From A4 you need the [[frobenius-map|Frobenius map]] (@prop:idom-frobenius-hom), the [[quotient-ring|quotient ring]] $F[x]/(f)$ and the count of irreducible polynomials (@thm:irrt-count). From A3 you need the [[order-of-element|order of an element]], Lagrange's theorem and the fact that a finite subgroup of $F^\times$ is a [[cyclic-group|cyclic group]] (@prop:fab-field-cyclic).
