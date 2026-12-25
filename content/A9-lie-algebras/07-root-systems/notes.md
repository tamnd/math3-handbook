---
title: Notes
---

## History

Killing classified the simple Lie algebras in a series of papers that began in 1888 [@killing1888]. The integers that we write $\langle\beta, \alpha\rangle$ are in the second paper [@killing1888b], and so is the algebra $G_2$, the first one outside the classical series. @exr:rsys-killing-g2 treats rank $2$ with these integers. Hawkins tells the history in [@hawkins2000].

The reflections became a subject of their own later. Coxeter studied the discrete groups that reflections generate in all dimensions [@coxeter1934], and @exr:rsys-coxeter is the case of the plane. The axioms of a root system in the form of @def:rsys-root-system are those of Bourbaki [@bourbaki1968]. Bourbaki does not assume (R2) at the start, and calls the root systems with (R2) reduced. The numbering of the simple roots, with $\alpha_1$ short in $G_2$, is also from this book. The letters for the types are older. They go back to Killing, and Cartan changed his notation a little [@coleman1989]. For example, $G_2$ was IIC in the notation of Killing.

## Where it goes

Chapter 8 studies the group that the reflections $s_\alpha$ generate. It acts on the chambers, and this explains their number. Chapter 9 collects the integers $\langle\alpha_i, \alpha_j\rangle$ of a base in a matrix, classifies the irreducible root systems and returns to the Lie algebras. In Chapters 11 and 12 the fundamental chamber and the root lattice describe the weights of all modules.

In Mathlib [@mathlib2026] a `RootPairing` has roots and coroots in two modules, over any commutative ring. The conditions `RootPairing.IsRootSystem`, `RootPairing.IsCrystallographic` and `RootPairing.IsReduced` correspond to the spanning part of (R1), for roots and coroots, to (R4) and to (R2). The roots of a Lie algebra are `LieAlgebra.IsKilling.rootSystem`, and @thm:rsys-simple-irreducible is `LieAlgebra.IsKilling.isSimple_iff_isIrreducible`. Bases are `RootPairing.Base`, and `RootPairing.nonempty_base` says that they exist. The correspondence of bases with chambers and the list of rank $2$ in the form of @thm:rsys-rank-two are not yet in Mathlib.

## Other books

[@humphreys1972, Chapter III] has the same axioms and treats in one chapter the subjects of our Chapters 7, 8 and 9. [@erdmannwildon2006, Chapter 11] treats the same material slowly, with pictures of the plane. [@serre1966] is short, and it starts from the reflections without an inner product.
