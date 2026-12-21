---
title: Notes
---

## History

Sophus Lie studied continuous groups of transformations from the 1870s on. He worked with their infinitesimal transformations, the vector fields that generate them, and found that these close up under a bracket. The three volumes he wrote with Friedrich Engel set out the theory, with the bracket and its rules and the low dimensional cases [@lie1888]. Wilhelm Killing took the algebra of the infinitesimal transformations as the object of study, without the groups. In four papers from 1888 to 1890 he studied the structure of these algebras and found the simple ones over $\mathbb{C}$ [@killing1888]. The words "Lie algebra" came much later, in the 1930s. Before that the objects were called infinitesimal groups. Hawkins traces the growth of the subject from Lie and Killing to Cartan and Weyl [@hawkins2000]. Stillwell builds the theory from matrix groups and the exponential, as Section 1.8 does [@stillwell2008].

## Where it goes

Chapter 2 finds all modules of finite dimension of $\mathfrak{sl}_2$ over $\mathbb{C}$, using only the table @eq:lalg-sl2-table. Chapter 3 studies the opposite of the simple algebras: the solvable and nilpotent ones, such as $\mathfrak{b}_n$, $\mathfrak{n}_n$ and the Heisenberg algebra. Chapter 4 introduces the Killing form, proves that every derivation of a semisimple algebra is inner, and tells the real algebras $\mathfrak{so}_3$ and $\mathfrak{sl}_2(\mathbb{R})$ apart. Chapter 10 builds the universal enveloping algebra, whose left modules are the Lie modules of Section 1.7.

In Mathlib [@mathlib2026], a Lie algebra is a `LieRing` with a `LieAlgebra` structure over a commutative ring, and the Jacobi identity is `lie_jacobi`. The bracket of an associative ring is `Ring.lie_def`, which gives @prop:lalg-associative. The cross product is `crossProduct`, with `jacobi_cross`, `leibniz_cross`, `cross_anticomm` and the instance `Cross.lieRing`. The classical algebras are `LieAlgebra.SpecialLinear.sl`, `LieAlgebra.Orthogonal.so` and `LieAlgebra.Symplectic.sp`. Subalgebras and ideals are `LieSubalgebra` and `LieIdeal`, homomorphisms are `LieHom` with `LieHom.map_lie`, and the center is `LieAlgebra.center`. Derivations are `LieDerivation`, with the inner ones from `LieDerivation.ad`. Modules are `LieRingModule` and `LieModule`, and irreducible modules are `LieModule.IsIrreducible`. Simple algebras are `LieAlgebra.IsSimple`, and abelian ones `IsLieAbelian`. @thm:lalg-sl2-simple, @prop:lalg-dim-two and @prop:lalg-so4 are not in Mathlib in this form, and neither are the Heisenberg algebra and the structure constants.

## Other books

[@humphreys1972, Chapter 1] covers the definitions, the classical algebras, ideals, homomorphisms, derivations and representations in fourteen pages. [@erdmannwildon2006, Chapter 3] classifies the Lie algebras of dimension at most $3$ over $\mathbb{C}$, the subject of @exr:lalg-dim-three. [@fultonharris1991] starts from the groups and treats $\mathfrak{sl}_2$ and $\mathfrak{sl}_3$ at length before the general theory. [@hall2015, Chapter 3] defines the Lie algebra of a matrix Lie group by the exponential, as in Section 1.8, and proves that it is closed under the bracket.
