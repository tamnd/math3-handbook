---
title: Notes
---

## History

Fields of numbers came before the abstract notion of a field. Dedekind's word for a field was Körper, a set of complex numbers closed under the four operations. His memoir of 1877, now in English as [@dedekind1996], studies the fields of finite degree over $\mathbb{Q}$ and the integers in them. He proved that sums and products of algebraic integers are again algebraic integers. The argument is that of @exr:fext-sum-module: a finitely generated module that is closed under multiplication by an element forces that element to satisfy a monic polynomial.

Kronecker took the opposite view in 1887 [@kronecker1887]. He did not want to assume that a root of a polynomial exists as a complex number. He computed with polynomials modulo the irreducible polynomial instead, which is the construction $K[x]/(m)$ of @thm:fext-simple-structure and @exr:fext-kronecker. In this way a root is a residue class, and the same rules hold whichever complex root one has in mind.

Steinitz built the abstract theory in 1910 [@steinitz1910]. His fields need not lie in $\mathbb{C}$, and they may have a prime characteristic. He defined the degree of an extension as the dimension of a vector space and proved the tower law in that form. He split elements into algebraic and transcendental ones, and proved that algebraic over algebraic is algebraic. He also characterized the finite extensions that are simple, the result of @exr:fext-steinitz.

Hermite proved in 1873 that $e$ is transcendental [@hermite1873]. It was the first number that had arisen elsewhere in mathematics to be proved transcendental. Lindemann adapted Hermite's method to $\pi$ in 1882 [@lindemann1882]. Since a number that can be constructed with ruler and compass is algebraic, his theorem ended the ancient problem of squaring the circle.

## Where it goes

Chapter 2 adjoins all the roots of a polynomial at once and builds splitting fields, with Kronecker's construction of this chapter as the step. Chapter 3 applies the tower law to constructions with ruler and compass: every constructible number has degree a power of 2 over $\mathbb{Q}$, so $\sqrt[3]{2}$ is not constructible. Chapter 5 builds every finite field as $\mathbb{F}_p[x]/(m)$, as $\mathbb{F}_4$ was built here. Chapter 6 shows that the intermediate fields of $\mathbb{Q}(\sqrt 2, \sqrt 3)$ and $\mathbb{Q}(\sqrt[3]{2}, \omega)$ found in this chapter are all of them. Chapter 11 returns to transcendental elements and to $\overline{\mathbb{Q}}$. The norm and the trace come back in Chapter 10, where they help compute Galois groups, and in algebraic number theory, where the norm of an ideal extends the norm of an element.

The package `numfield` is used by every later chapter of this volume. In Mathlib [@mathlib2026], an extension is a pair of fields with `Algebra K L`, an intermediate field is `IntermediateField K L`, the field $K(S)$ is `IntermediateField.adjoin K S`, the minimal polynomial is `minpoly K α`, and the degree is `Module.finrank K L`. The theorem that a finite extension is algebraic is `Algebra.IsAlgebraic.of_finite`, and the norm and the trace are `Algebra.norm K` and `Algebra.trace K L`.

## Other books

[@dummitfoote2004, Chapter 13] covers the same ground in its first two sections: field extensions, $K(\alpha) \cong K[x]/(m_\alpha)$, the tower law, algebraic extensions and composita, with ruler and compass constructions right after. Its Section 14.2 treats the norm and the trace in exercises. [@dedekind1996] is still a good first reading on fields of algebraic numbers, with Stillwell's introduction to the history.
