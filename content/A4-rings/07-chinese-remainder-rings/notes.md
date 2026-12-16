---
title: Notes
---

## History

The oldest known problem of this kind is in the Sunzi Suanjing, the mathematical manual of Sunzi. Its date is uncertain, and modern estimates range from the third to the fifth century. Problem 26 of its third chapter asks for a number that leaves $2$ when counted in threes, $3$ in fives and $2$ in sevens. Its rule multiplies the remainders by $70$, $21$ and $15$ and subtracts multiples of $105$ [@oconnor2003sz]. These are the elements $e_i$ of @thm:rcrt-crt for this case (@exr:rcrt-sunzi).

Qin Jiushao gave a general method in his Mathematical Treatise in Nine Sections of 1247. The treatise opens with the remainder problem. Qin first replaced moduli that are not pairwise coprime by pairwise coprime moduli with the same solutions, as in @exr:rcrt-qin [@oconnor2003qj; @knuth1997, Section 4.3.2]. In Europe, Gauss treated congruences of the first degree and systems of them in Section 2 of the *Disquisitiones Arithmeticae* [@gauss1801].

The form for ideals came with the abstract rings of the twentieth century. Garner proposed in 1959 to compute with the residues of numbers modulo several moduli, and gave a way to convert the result back [@garner1959]. Multi-modular methods are now standard in computer algebra, for products, determinants and greatest common divisors of polynomials [@knuth1997, Section 4.3.2].

## Where it goes

Chapter 9 uses the theorem for the structure of finitely generated modules over a PID. A cyclic module $R/(a)$ with $a = p_1^{k_1} \cdots p_r^{k_r}$ splits as the product of the modules $R/(p_i^{k_i})$. This is the step from the invariant factors to the elementary divisors, for abelian groups and for the rational canonical form of a matrix. A5 uses the theorem to split $F[x]/(f)$ into fields when $f$ has no repeated factor. Commutative algebra uses idempotents to split a ring into pieces that cannot be split further.

## Other books

[@dummitfoote2004, Section 7.6] proves the theorem for coprime ideals of a commutative ring in the same way, and applies it to $\mathbb{Z}/n$ and to $F[x]$. [@knuth1997, Section 4.3.2] treats modular arithmetic as a method of computation, with Garner's conversion, its history, and the choice of moduli for a computer.
