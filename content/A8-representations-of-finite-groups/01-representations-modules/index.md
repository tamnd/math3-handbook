---
title: Representations and modules over the group algebra
---

An equilateral triangle has six symmetries: three rotations and three reflections. Each one is a linear map of the plane, so each has a $2 \times 2$ matrix, and the product of two symmetries has the product of their matrices. @fig:rgal-opening shows the six matrices. The same six symmetries also permute the three vertices, and so they act on $\mathbb{R}^3$ by $3 \times 3$ permutation matrices. In how many ways can a group act by matrices, and what do these actions tell us about the group?

::: figure fig:rgal-opening {fig=a8-rgal-opening width=0.95}
The six symmetries of the triangle with vertices $1, 2, 3$. Each panel shows where the symmetry sends the labeled vertices, and the $2 \times 2$ matrix of the symmetry in the standard basis. The top row holds the rotations $1, r, r^2$, and the bottom row holds the reflections $s_1, s_2, s_3$, where $s_i$ keeps the vertex $i$.
:::

This chapter sets up the language of the book. A representation of a group $G$ is a homomorphism from $G$ to the invertible linear maps of a vector space. We see many examples: permutation matrices, the regular representation, roots of unity for the cyclic groups, the square, the quaternions, and the rotations of a tetrahedron and a cube. Intertwining maps compare two representations, and irreducible representations are those with no smaller part. Then we show that a representation is the same as a module over the group algebra, so that the results of A6 apply. We build new representations from old ones, find the vectors that the group keeps, and find all the irreducible representations of a few small groups by hand. A Go package builds a group from its generators and checks whether matrices define a representation.

## Goals

After this chapter you can:

- write a representation of a small group as matrices, check it, and change the basis;
- give the trivial, sign, permutation, regular and standard representations, and the representations of $C_n$, $D_4$, $Q_8$, $A_4$ and $S_4$ of this chapter;
- decide whether a map is an intertwining map and whether a subspace is a subrepresentation, and prove that a representation is irreducible;
- pass between representations of $G$ over $k$ and modules over $k[G]$, and use Schur's lemma;
- build the dual, the tensor product and the representation on $\operatorname{Hom}(V, W)$, and find the invariant vectors and the linear characters;
- list all the irreducible representations of $C_n$, $C_2 \times C_2$, $S_3$ and $D_4$ over $\mathbb{C}$.

## Prerequisites

From A6 you need the [[group-algebra|group algebra]] $k[G]$ and its modules (Chapter 1), the [[dual-module|dual module]] (Chapter 6), and [[simple-module|simple modules]] with [[schur-lemma|Schur's lemma]] (Chapter 10). From A3 you need [[group-action|group actions]], orbits and stabilizers (Chapter 4), the [[dihedral-group|dihedral groups]] (Chapter 1), the [[quaternion-group|quaternion group]] (Chapter 2) and the [[commutator-subgroup|commutator subgroup]] (Chapter 3). From A2 you need [[dual-space|dual spaces]] (Chapter 3) and the [[tensor-product|tensor product]] with the [[kronecker-product|Kronecker product]] (Chapter 11).
