---
title: Notes
---

## History

Cartier defined an algebraic group as a representable functor from commutative algebras to groups in his lecture at the colloquium of Brussels in 1962 [@cartier1962]. In the same lecture he described a duality between commutative algebraic groups and commutative formal groups, of which the Cartier duality of Section 1.8 is the finite case. Cartier also announced the theorem of Section 1.6, in a footnote of this lecture: a group scheme of finite type over a field of characteristic $0$ is reduced [@milne2015a, Aside 3.45]. Milne sketches the proof that Cartier had in mind, which uses the graded ring at $e$ as our proof does [@milne2015a, Aside 3.44].

The language of functors became the standard frame through the seminar of Demazure and Grothendieck on group schemes, held from 1962 to 1964 and published in 1970 [@demazuregrothendieck1970], and through the book of Demazure and Gabriel of 1970 [@demazuregabriel1970]. In both books a group scheme need not be smooth, and nilpotent functions are part of the theory from the start.

## Where it goes

From Chapter 2 on the field is algebraically closed, and by @thm:agsc-points the groups are varieties. The comodules of Section 1.4 give the embedding into $\mathrm{GL}_n$ in Chapter 2 and the quotients in Chapter 5. Cartier's theorem gives $\operatorname{Lie}(H \cap K) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ in characteristic $0$ in Chapter 2. The Frobenius morphism and its kernels return with the Frobenius twist in Chapter 11, and Hopf algebras over a field that is not algebraically closed return with the forms in Chapter 12.

In Mathlib [@mathlib2026] a Hopf algebra is `HopfAlgebra`, the category of commutative Hopf algebras is `CommHopfAlgCat`, and `AlgebraicGeometry.hopfSpec` sends a commutative Hopf algebra to its group scheme. The Hopf algebra of a group algebra is `MonoidAlgebra.instHopfAlgebra`, and that of the Laurent polynomials, $\mathcal{O}(\mathbb{G}_m)$, is `LaurentPolynomial.instHopfAlgebra`. Mathlib has no Lie algebra of a group scheme, no Frobenius kernel and no Cartier dual.

## Other books

[@milne2017] is a full modern account of algebraic groups as group schemes of finite type over a field, and its preliminary version [@milne2015a] is free on the author's page. The preliminary version treats Cartier duality and the groups of order $p$ in Chapter 13, and the existence of quotients in Chapter 7. [@demazuregabriel1970] develops algebraic groups in the language of functors that this chapter uses. [@demazuregrothendieck1970] is the first volume of the seminar SGA 3 on group schemes over a base scheme.
