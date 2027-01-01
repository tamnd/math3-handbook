---
title: Where to go next
---

You can now write the Hopf algebra of a classical group and find its Lie algebra. You can find the Jordan decomposition, the tori, the Borel subgroups and the Weyl group of a linear algebraic group. You can compute the root datum of a reductive group and write a matrix in its Bruhat cell. You have proved that the root datum fixes a connected reductive group over an algebraically closed field, and that each reduced root datum comes from such a group. You can name the simple modules by their highest weights, and count the forms of a group over a field by Galois cohomology. These skills open several roads. None of the volumes below has a link here, since none of them is in the closure of this book.

## A12 Geometric Representation Theory

Chapter 5 makes $G/B$ a projective variety, and Chapter 8 cuts it into the Bruhat cells, one affine space for each element of $W$. A12 studies this variety as geometry: the closures of the cells, which are the Schubert varieties, their singularities, and the sheaves on them. With this geometry the conjectures of Kazhdan and Lusztig on the characters of modules were proved. A12 also has the geometric Satake equivalence, which builds the Langlands dual group of Chapter 12 from the geometry of a group over a field of Laurent series. Chapters 5, 8 and 11 of this book are the ones that help most. A12 needs G14 Cohomology of Schemes as well.

## A15 Finite Group Theory and A26 Representations of Finite Groups of Lie Type

Chapter 10 counts the points of the Chevalley groups over $\mathbb{F}_q$. It proves that for $q \ge 4$ and an irreducible root system they are simple modulo their centres, and it states the four exceptions for $q = 2$ and $q = 3$. Section 10.9 names the classification of the finite simple groups, in which these groups and their twisted forms are most of the families. A15 treats finite groups as finite groups, with their Sylow subgroups, their extensions and the simple groups of small order. A26 finds the characters of the finite groups $G(\mathbb{F}_q)$ by the theory of Deligne and Lusztig. It uses the Frobenius morphism and Lang's theorem of Chapter 12 and the tori of Chapter 4 over $\mathbb{F}_q$, and it uses cohomology of varieties as well. Chapters 8, 10 and 12 are the ones that help most.

## A21 Representations of p-adic Groups and T5 Local Fields

Chapter 12 works over any field, and Section 12.9 names the theory of Bruhat and Tits for a group over a local field. T5 treats the local fields themselves: the $p$-adic numbers, their extensions and their Galois groups. A21 studies the representations of a group such as $\mathrm{GL}_n(\mathbb{Q}_p)$ on spaces of infinite dimension. It uses the building of Bruhat and Tits, the isomorphism of Satake, and the dual group of Chapter 12, and it states the local Langlands correspondence. Chapters 8, 9 and 12 of this book are the ones that help most.

## A31 Quantum Groups and A20 Kac-Moody Algebras

Chapter 10 builds the Chevalley groups from a $\mathbb{Z}$-form of an enveloping algebra, and Chapter 11 finds simple modules in characteristic $p$ through the Frobenius twist. A31 deforms the enveloping algebra with a parameter $q$. At a root of unity the deformed algebra behaves like a group in characteristic $p$, and the analogue of Steinberg's tensor product theorem holds there. A20 builds a Lie algebra from a generalized Cartan matrix, which need not give a finite root system. Its Weyl group is infinite, and its Bruhat order is the order of Chapter 8 for this group. Chapters 10 and 11 are the ones that help most.

## G12 Lie Groups, G13 Schemes and G25 Incidence Geometry and Buildings

A connected compact Lie group has a maximal torus, a Weyl group and a root datum, as in Chapter 7, and its complexification is a reductive group over $\mathbb{C}$. G12 treats these groups with the exponential map and with integration, and Section 4.9 of this book compares the two views of a torus. G13 treats group schemes over any base. Over a ring such as $\mathbb{Z}$ the Chevalley groups of Chapter 10 are group schemes. The isomorphism and existence theorems of Chapters 9 and 10 hold over every base, by the work of Demazure and Grothendieck in SGA 3. G25 treats groups with a BN-pair and their buildings. Chapter 8 proves the axioms of Tits for $(B, N_G(T))$ in a reductive group, and G25 builds a geometry from these axioms only. Chapters 1, 7 and 8 are the ones that help most.

## Proofs in Lean

In the version that we use, Mathlib has Hopf algebras, the matrix groups, root pairings and root data, and a construction of a Lie algebra from a root system. It has no linear algebraic group as a variety, no Borel subgroup, no quotient of an algebraic group, no Bruhat decomposition of a reductive group and no Chevalley group. The root datum of $\mathrm{GL}_n$, the Bruhat decomposition of $\mathrm{GL}_n$ by Gaussian elimination, and the order of $\mathrm{SL}_2(\mathbb{F}_q)$ are projects for a reader who has finished F1 and this book.

## Books

Milne, Algebraic Groups, treats algebraic groups as group schemes of finite type over a field, and goes on to reductive groups over any field [@milne2017]. Waterhouse, Introduction to Affine Group Schemes, is a short book on affine group schemes as functors and as Hopf algebras [@waterhouse1979]. Steinberg, Lectures on Chevalley Groups, builds the Chevalley groups and their twisted forms, and gives their orders and their presentations [@steinberg2016]. Springer, Linear Algebraic Groups (second edition, 1998), Borel, Linear Algebraic Groups (second edition, 1991), and Humphreys, Linear Algebraic Groups (1975), are the classical books on groups over an algebraically closed field. Springer also treats groups over any field. Jantzen, Representations of Algebraic Groups (second edition, 2003), is the reference for modules in characteristic $p$, and this book takes its signs for $H^0(\lambda)$. Conrad, Gabber and Prasad, Pseudo-reductive Groups (2010), treats the groups over a field that is not perfect, where "reductive" is not the right notion.
