---
title: Induction and Frobenius reciprocity
---

The group $S_3$ permutes the three vertices $1, 2, 3$ of a triangle. The subgroup $H = \{1, (1\ 2)\}$, a copy of $C_2$, fixes the vertex $3$. Two elements $g$ and $g'$ send $3$ to the same vertex exactly when $gH = g'H$. So the vertices match the three left cosets $H$, $(1\ 3)H$ and $(2\ 3)H$, and $S_3$ permutes the cosets as it permutes the vertices (@fig:indr-opening). The permutation representation on $\mathbb{C}^3$ is built from the trivial representation of $H$, one copy for each coset. A representation of degree $1$ of a group of order $2$ gives a representation of degree $3$ of a group of order $6$. Can every representation of a subgroup grow in this way, and what is the character of the result?

::: figure fig:indr-opening {fig=a8-indr-opening width=0.95}
Left: the triangle with the vertices $1, 2, 3$, and the coset of $H = \{1, (1\ 2)\}$ that sends $3$ to each vertex. Right: the action of $(1\ 3)$ and of $(1\ 2\ 3)$ on the three cosets, which is their action on the vertices. Below each element is the number of cosets that it fixes.
:::

This chapter builds the induced representation of A6 in coordinates and computes its character without matrices. Frobenius reciprocity then says that inducing and restricting are adjoint for the inner product of characters. With it, a character induced from a small subgroup is decomposed by a few inner products. Permutation characters are induced from the trivial character, and the norm of one of them counts the orbits on pairs of points. Induction gives the tables of $A_4$, $S_4$, the dihedral groups and the group $F_{20}$ of order $20$. The theorems of Artin and Brauer show that every character comes from characters of small subgroups. A Go package computes induced characters, permutation characters and ranks.

## Goals

After this chapter you can:

- restrict a representation and its character to a subgroup;
- write the block matrices of an induced representation and compute an induced character by the formula of Frobenius;
- use Frobenius reciprocity to decompose an induced character and to bound the degrees of the irreducible characters;
- compute a permutation character and the rank of an action, and test double transitivity with characters;
- build character tables by inducing from abelian subgroups;
- state the induction theorems of Artin and Brauer, and prove the theorem of Artin.

## Prerequisites

From Chapter 1 you need representations (@def:rgal-representation), the permutation and regular representations (@def:rgal-permutation, @def:rgal-regular), and linear characters (@def:rgal-linear-character). From Chapter 3 you need characters (@def:chor-character), the inner product of class functions (@def:chor-inner-product), the orthogonality relations (@thm:chor-orthogonality), the test $\langle \chi, \chi \rangle = 1$ (@thm:chor-irreducibility), the identity $\dim \operatorname{Hom}_G(V, W) = \langle \chi_V, \chi_W \rangle$ (@prop:chor-hom-dim), and virtual characters (@def:chor-virtual). From A6 you need the [[induced-module|induced module]] and Frobenius reciprocity for modules (Chapter 6). From A3 you need [[coset|cosets]] (Chapter 2), [[group-action|group actions]], the orbit-stabilizer theorem and [[burnside-lemma|Burnside's lemma]] (Chapter 4), and the Sylow theorems (Chapter 5).
