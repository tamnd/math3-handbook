---
title: The fundamental theorem of Galois theory
---

The field $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ has four automorphisms over $\mathbb{Q}$, and it has five fields between $\mathbb{Q}$ and $L$. The group of four automorphisms has five subgroups. This is no accident. Each subgroup fixes some elements of $L$, and these elements form one of the five fields. Each field is fixed by some of the automorphisms, and these form one of the five subgroups. The two maps are inverse to each other, and they turn the picture of the subgroups upside down (@fig:ftgt-opening).

::: figure fig:ftgt-opening {fig=a5-ftgt-opening width=0.95}
Left: the five subgroups of $V_4 = \operatorname{Gal}(\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q})$, with the trivial group at the top. Right: the five fields between $\mathbb{Q}$ and $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, with $L$ at the top. A subgroup $H$ goes to the field $L^H$ of the elements it fixes, and a field $E$ goes to the group $\operatorname{Gal}(L/E)$ of automorphisms that fix it. Each edge is marked 2, an index on the left and a degree on the right.
:::

The fundamental theorem says that the same happens for every finite extension that is normal and separable. These extensions are the Galois extensions, and their groups of automorphisms are the Galois groups. The intermediate fields of a Galois extension then match the subgroups of a finite group, one to one. Degrees become indices, and the fields that are Galois over the base become the normal subgroups. A question about fields, such as "is there a field of degree 2 over $\mathbb{Q}$ inside $L$?", becomes a question about a finite group. One can settle it by listing subgroups.

The proof needs two tools. The first is Dedekind's theorem that distinct automorphisms are linearly independent. The second is Artin's theorem that a finite group $H$ of automorphisms of $L$ fixes a field $L^H$ with $[L : L^H] = \lvert H\rvert$. With them, Chapter 4's count of automorphisms becomes four equivalent definitions of a Galois extension, and the fundamental theorem follows in a page.

Then come the examples. The fields of $\mathbb{Q}(\sqrt 2, \sqrt 3)$ and of $\mathbb{Q}(\sqrt[3]{2}, \omega)$, with $\omega = e^{2\pi i/3}$, are listed with a generator and a minimal polynomial for each, found by a sum over an orbit. The splitting field of $x^4 - 2$, of degree 8 with the dihedral group as its Galois group, has ten intermediate fields, and we find all ten. The chapter ends with three consequences. It proves the fundamental theorem of algebra from Sylow's theorem, and it finishes the criterion for constructible numbers that Chapter 3 left open. Last, it computes the Galois groups of composite fields.

## Goals

After this chapter you can:

- compute the Galois group of a splitting field as a group of permutations of the roots, and tell whether it acts transitively;
- find the fixed field of a subgroup, and use Artin's theorem to find its degree;
- decide whether a finite extension is Galois by any of four equivalent conditions;
- state and prove the fundamental theorem, and use it to list all the intermediate fields of a Galois extension;
- find a generator and a minimal polynomial for each intermediate field by a sum over an orbit;
- decide which intermediate fields are Galois over the base, and find their Galois groups as quotients;
- prove the fundamental theorem of algebra, and the criterion for constructible numbers, from the fundamental theorem.

## Prerequisites

From Chapter 1 you need [[intermediate-field|intermediate fields]], the tower law (@cor:fext-degree-divides) and the [[compositum]] (@def:fext-compositum). From Chapter 2 you need [[splitting-field|splitting fields]], the extension of isomorphisms (@thm:splf-extension) and the automorphism group $\operatorname{Aut}(L/K)$ with its bound (@thm:splf-aut-bound). From Chapter 3 you need the towers of square roots of @thm:rcc-tower, the degree of $\zeta_p$ (@lem:rcc-prime-power) and the heptagon (@prop:rcc-heptagon). From Chapter 4 you need [[normal-extension|normal]] and [[separable-extension|separable extensions]], the count of automorphisms in @prop:sepn-aut-equality, the primitive element theorem (@thm:sepn-primitive-element) and the normal closure (@def:sepn-normal-closure). From Chapter 5 you need the Frobenius automorphism of a finite field. From A3 you need [[normal-subgroup|normal subgroups]], [[subgroup-lattice|subgroup lattices]], Lagrange's theorem (@thm:cos-lagrange), the first isomorphism theorem (@thm:hom-first-isomorphism), [[transitive-action|transitive actions]], conjugation (@def:hom-conjugation), the dihedral groups (@def:grp-dihedral), the Sylow theorems (@thm:syl-first) and the series of a [[p-group]] (@prop:jh-p-group-series). From N1 you need the intermediate value theorem (@thm:intermediate-value), and S23 states the fundamental theorem of algebra (@thm:fta-fundamental). From linear algebra you need that $n$ homogeneous linear equations in more than $n$ unknowns have a solution that is not zero.
