---
title: Notes
---

## History

Galois [@galois1830] wrote about finite fields two years before his death, in a short paper on the theory of numbers. He took an irreducible congruence $F(x) \equiv 0$ modulo $p$ of degree $\nu$ and adjoined an imaginary root $i$, much as $\sqrt{-1}$ is adjoined to the reals. He computed with the $p^\nu$ expressions in $i$, showed that they satisfy $x^{p^\nu} = x$, and claimed that one of them is a primitive root (@exr:ffld-galois-imaginaries). The fields $\mathbb{F}_{p^n}$ are still called Galois fields after this paper.

Moore [@moore1893] proved in 1893 that every finite field is one of Galois's fields, and that there is one for each prime power up to isomorphism (@exr:ffld-moore). He met them while building a family of simple groups, the groups now written $\operatorname{PSL}_2(\mathbb{F}_q)$. His notation $\operatorname{GF}[p^n]$ survives as $\operatorname{GF}(q)$ in coding theory.

Shift registers came with digital electronics. Golomb [@golomb1967] wrote the standard account of their sequences, with the period as the order of $x$ modulo $f$. Rabin [@rabin1980fields] gave the test of @prop:ffld-rabin, together with a fast probabilistic method that finds the roots of a polynomial over $\mathbb{F}_q$. Daemen and Rijmen [@daemen2002] chose $\mathbb{F}_{256}$ for their cipher because its inverse map is far from linear over $\mathbb{F}_2$, and the cipher became AES in 2001.

## Where it goes

Chapter 6 proves the fundamental theorem of Galois theory, and finite fields are its cleanest case: the subfield lattice of $\mathbb{F}_{p^n}$ is the subgroup lattice of $\mathbb{Z}/n$ turned upside down (@fig:ffld-lattices). Chapter 7 reduces cyclotomic polynomials modulo $p$, where they factor by the order of $p$. Chapter 10 uses the factorization of polynomials modulo $p$ to find elements of Galois groups over $\mathbb{Q}$, since the Frobenius map modulo $p$ gives a cycle type. Chapter 11 builds the algebraic closure of $\mathbb{F}_p$ as in @exr:ffld-closure. The shelves of number theory and cryptography build on the discrete logarithm and on $\mathbb{F}_{2^n}$, and coding theory builds the Reed-Solomon codes from polynomials over $\mathbb{F}_q$.

The package `gf` builds on `fpoly` from A4. In Mathlib [@mathlib2026], `GaloisField p n` is the field with $p^n$ elements, built as the splitting field of $x^{p^n} - x$, and `GaloisField.card` gives its size. `FiniteField.pow_card` is $a^q = a$, and `FiniteField.roots_X_pow_card_sub_X` is @prop:ffld-roots-xq. Uniqueness is `FiniteField.algEquivOfCardEq` and `GaloisField.algEquivGaloisField`. `FiniteField.nonempty_algHom_iff_finrank_dvd` says that one finite field embeds in another exactly when its degree divides the other's, the heart of @thm:ffld-subfields. The Frobenius automorphism over a finite base is `FiniteField.frobeniusAlgEquivOfAlgebraic`. Cyclicity of $\mathbb{F}_q^\times$ follows from `isCyclic_subgroup_units`, and `ZMod.card_units_eq_totient` counts the units of $\mathbb{Z}/n$.

## Other books

[@dummitfoote2004, Section 14.3] covers the same ground: existence and uniqueness, the subfields, the cyclic Galois group and the factorization of $x^{p^n} - x$, with the count of irreducible polynomials by Möbius inversion. Lidl and Niederreiter [@lidl1997] is the standard reference. Their Chapter 2 builds the fields, Chapter 3 studies the order of a polynomial and primitive polynomials, and Chapter 8 treats linear recurring sequences, the outputs of shift registers.
