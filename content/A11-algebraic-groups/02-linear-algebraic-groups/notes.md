---
title: Notes
---

## History

Chevalley's Theory of Lie Groups of 1946 treats Lie groups as global manifolds, and it defines a tangent vector at a point as a derivation of the functions at that point [@chevalley1946]. Its second volume of 1951, in French, is about algebraic groups [@chevalley1951].

Kolchin's paper of 1948 on algebraic matrix groups came from the Galois theory of linear differential equations [@kolchin1948]. Its first chapter treats the groups of matrices defined by polynomial equations over an algebraically closed field of any characteristic. There the identity component is a normal subgroup of finite index, as in @thm:lnag-identity-component.

Borel's paper of 1956 has the title Groupes linéaires algébriques [@borel1956], and his book of 1991 has the same title in English [@borel1991].

## Mathlib

In Mathlib [@mathlib2026] the groups of points are `Matrix.GeneralLinearGroup`, `Matrix.SpecialLinearGroup` and `Matrix.symplecticGroup`. Each ring, in particular `Matrix n n R`, has the bracket `Ring.instBracket` with `Ring.lie_def`: `⁅X, Y⁆ = X * Y - Y * X`. The definition `LieRing.ofAssociativeRing` makes a Lie ring of it, and the Lie algebra files of Mathlib use it as a local instance. The Lie algebras $\mathfrak{sl}_n$, $\mathfrak{sp}_{2m}$ and $\mathfrak{so}$ are `LieAlgebra.SpecialLinear.sl`, `LieAlgebra.Symplectic.sp` and `LieAlgebra.Orthogonal.so`. Mathlib has no linear algebraic group as a variety with a group law, no identity component of it, and no map from such a group to its Lie algebra. So the lean tag of every result of this chapter starts with `none:` and gives the reason.

## Other books

[@humphreys1975], [@springer1998] and [@borel1991] treat linear algebraic groups as varieties over an algebraically closed field, as this chapter does. The criterion of @thm:lnag-equivariant is Theorem 5.3.2(iii) of [@springer1998]. [@milne2017] treats algebraic groups as group schemes of finite type over a field, as Chapter 1 does, and the smooth ones are the groups of this chapter.
