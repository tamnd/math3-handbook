---
title: Notes
---

## History

Stiefel studied systems of $m$ direction fields on a closed manifold in his thesis of 1935 [@stiefel1935]. He measured the obstruction to such a system by homology classes, and these classes are the duals of the classes of this chapter. He also showed that each closed orientable manifold of dimension $3$ is parallelizable. In the same years Whitney defined classes of sphere bundles over complexes, and he found the product formula for a sum, which @thm:swhc-axioms calls the Whitney formula. Whitney later proved that each smooth $n$-manifold with $n \geq 2$ immerses in $\mathbb{R}^{2n-1}$ [@whitney1944b]. For $n = 2^r$ the classes show that this bound is the best one, as in @prop:swhc-immersion.

Stiefel and Hopf proved, in two separate papers of about 1940, that a real division algebra of finite dimension has a dimension that is a power of $2$. Stiefel's proof uses vector fields on projective spaces, as @prop:swhc-division does. Adams proved in 1960 that a map of Hopf invariant one exists only in a few dimensions, and so only the dimensions $1$, $2$, $4$ and $8$ occur [@adams1960]. Chapter 9 proves this with the Adams operations of K-theory.

Pontryagin proved that the Stiefel-Whitney numbers of a boundary are $0$, as in @prop:swhc-boundary. Thom proved the converse in 1954, and he computed the ring $\mathfrak{N}_*$ [@thom1954]. Dold built the manifolds $P(m, n)$ of @exr:swhc-dold, and he showed that they give generators of $\mathfrak{N}_*$ also in the odd dimensions [@dold1956]. Wall found the ring of oriented cobordism with its torsion. He showed that the Stiefel-Whitney numbers and the Pontryagin numbers together decide the class of a closed oriented manifold [@wall1960b].

## Where it goes

Chapter 3 builds the Thom class and the Euler class of an oriented bundle, with the relative form @prop:swhc-relative of the theorem of Leray and Hirsch as a tool. There the top class $w_k$ is the Euler class modulo $2$, and $w_n[M]$ is the Euler characteristic of $M$ modulo $2$. Chapter 4 repeats this chapter for complex bundles. There the space $P(E)$ of the complex lines, the line bundle $\ell_E$ and the class $x_E$ define the Chern classes, and the splitting principle gives the Chern roots. Chapter 5 defines the Pontryagin classes from the Chern classes of $E \otimes \mathbb{C}$. Chapter 5 also finds limits for immersions from the Pontryagin classes, as @prop:swhc-dual-classes does here. Chapter 7 computes the oriented cobordism ring up to torsion with the Pontryagin numbers, and it states Thom's theorem that the numbers of @def:swhc-numbers decide the class in $\mathfrak{N}_*$. Chapter 9 proves the theorem of Adams on division algebras with K-theory.

This chapter leaves out the Steenrod squares. With them, Wu's formula gives the classes of a closed manifold from its cohomology ring, and Chapter 3 states it. So the classes of a closed manifold do not change under a homotopy equivalence, although the tangent bundle can change. Milnor and Stasheff [@milnorstasheff1974] define the classes with the Steenrod squares and the Thom isomorphism, and they prove Wu's formula.

Mathlib [@mathlib2026] has no singular cohomology with its cup product, and so it has no Stiefel-Whitney classes and no fundamental class. It has the algebra of this chapter. The Frobenius rule $(x + y)^{p^n} = x^{p^n} + y^{p^n}$ in a ring of characteristic $p$ is `add_pow_char_pow`, and the solution of @exr:swhc-lean uses it. The elementary symmetric polynomials are `MvPolynomial.esymm`, and `MvPolynomial.esymmAlgEquiv` states @lem:swhc-symmetric for a commutative ring.

## Other books

Hatcher [@hatcher2017, Section 3.1, p. 79] defines the classes by the route of this chapter, with the theorem of Leray and Hirsch for the bundle of projective spaces. He computes the cohomology of the Grassmannian in his Theorem 3.9. His Proposition 3.10 shows that $w_1$ is a homomorphism on line bundles. His Proposition 3.11 shows that a bundle is orientable exactly if $w_1 = 0$ [@hatcher2017, Proposition 3.11, p. 87]. Milnor and Stasheff [@milnorstasheff1974] state the classes by four axioms, as in @thm:swhc-axioms. Their book computes the classes of projective spaces and of the Grassmannians, and it treats the Stiefel-Whitney numbers and the theorem of Thom.
