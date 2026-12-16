---
title: Notes
---

## History

Camille Jordan found his canonical form in 1870, in his book on substitutions [@jordan1870]. He worked over the fields $\mathbb{Z}/p$, since he studied the groups of linear substitutions over them, and he reduced a substitution to blocks with one eigenvalue each. Karl Weierstrass had already classified pencils of bilinear forms over the complex numbers in 1868 by their elementary divisors [@weierstrass1868]. Jordan and Kronecker disputed in 1874 which of the two approaches was the right one [@brechenmacher2007]. @exr:canf-weierstrass treats Weierstrass's theorem for pencils with an invertible matrix.

Ferdinand Georg Frobenius brought the two together in 1879 [@frobenius1879]. He reduced matrices of integers and of polynomials to a diagonal form by elementary operations. He showed that $A$ and $B$ are similar exactly when $xI - A$ and $xI - B$ have the same invariant factors, and he wrote the rational form with companion blocks. His proof was matrix algebra, with no modules. @exr:canf-frobenius takes up his gcds of minors.

Emmy Noether and her school saw that the abelian groups and the matrices are two cases of one theory, the modules over a principal ideal domain [@noether1927]. With this view, the structure theorem of Chapter 9 gives the rational form, the Jordan form and the theorem of A3 at once. This chapter follows that view. Modern books on algebra present the canonical forms in this way [@lang2002].

## Where it goes

The method of @sec:canf-finite-fields counts the conjugacy classes of $\mathrm{GL}_n$ over a finite field for every $n$. The classes are the starting point for the characters of these groups, a topic of A8 Representations of Finite Groups. The module $V_T$ is also the first example of a module over a ring that is not $\mathbb{Z}$. A6 Modules studies modules over rings that are not commutative, such as the group rings of A8, where the structure theorem of Chapter 9 no longer holds in this form.

Numerical linear algebra avoids the Jordan form. A small change of the entries can change the blocks, so the form cannot be computed in floating point. Algorithms work with the Schur form of A2 instead, which is stable.

## Other books

[@dummitfoote2004, Chapter 12] proves the structure theorem in Section 12.1 and derives the rational canonical form in Section 12.2 and the Jordan form in Section 12.3, as this chapter does. [@hoffmankunze1971, Chapter 7] proves the cyclic decomposition theorem with vectors and subspaces, and computes the invariant factors from $xI - A$ at the end. [@lang2002, Chapter XIV] treats one endomorphism of a vector space through the module $V_T$, with the same dictionary.
