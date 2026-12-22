---
title: Notes
---

## History

Élie Cartan classified the irreducible modules of finite dimension of the simple Lie algebras over $\mathbb{C}$ by their highest weights in 1913. He built the modules of the fundamental weights case by case, and he found the others inside tensor products. The first construction for all types at once uses the enveloping algebra. Harish-Chandra published it in 1951 [@harishchandra1951]. It takes the quotient of $U(\mathfrak{g})$ by a left ideal, as in @exr:hwm-harish-chandra.

The modules $M(\lambda)$ have their name from the thesis of Daya-Nand Verma, who announced its results in 1968 [@verma1968]. He proved that each nonzero homomorphism between two of them is injective (@prop:hwm-verma-injective), and he found many such homomorphisms. Bernstein, Gelfand and Gelfand showed in 1971 that there are no others [@bernstein1971]. Kostant's formula of 1959 for the multiplicities in $L(\lambda)$ uses the function $p$ of @def:hwm-partition-function.

## Where it goes

The modules of finite dimension are now known by name, but we have found their dimensions only in small cases. Chapter 12 proves the formulas of Weyl, Freudenthal and Kostant for the characters, dimensions and multiplicities.

The dominant weights also label the irreducible representations of compact Lie groups. The spin module of $\mathfrak{so}_5$ in @ex:hwm-b2 is a representation of the double cover of $SO(5)$. The orthogonal groups and their covers are in volume A20.

In Mathlib [@mathlib2026] the structure `LieModule.Weight` holds a function on a nilpotent Lie algebra $H$ with a nonzero generalized weight space in a given module. The instance `LieModule.Weight.instFinite` says that a Noetherian module without torsion has finitely many weights. The theorem `LieModule.iSupIndep_genWeightSpace` is the independence that @exr:hwm-lean uses. In the version that this handbook checks, we found no weight lattice of a semisimple Lie algebra, no Verma module and no theorem of the highest weight.

## Other books

Humphreys [@humphreys1972] builds $L(\lambda)$ as a quotient of a Verma module and proves the theorem of the highest weight as we do. Carter [@carter2005] gives a similar proof, and he describes the fundamental modules of the simple algebras one type at a time. The lecture notes of Etingof [@etingof2024] cover the subject together with Lie groups. The book [@humphreys2008] is about the category of modules that contains the Verma modules and their quotients. Kac [@kac1990] treats highest weight modules over algebras of infinite dimension, for which only parts of this chapter remain true.
