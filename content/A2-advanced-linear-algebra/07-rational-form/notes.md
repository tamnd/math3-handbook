---
title: Notes
---

## History

Henry Smith found the diagonal form of an integer matrix in 1861 [@smith1861]. He studied systems of linear equations with integer coefficients. He showed that row and column operations over $\mathbb{Z}$ bring each integer matrix to a diagonal matrix whose entries divide each other, and that these entries are quotients of the gcds of minors.

Ferdinand Georg Frobenius took the same steps over polynomials in 1879 [@frobenius1879]. He applied them to the matrix $xI - A$ and called the diagonal entries the invariant factors. He proved that $A$ and $B$ are similar exactly when $xI - A$ and $xI - B$ are equivalent, and he wrote the normal form with companion blocks. Many books call this form the Frobenius normal form. The word "rational" says that the form needs only the rational operations of the field, and no roots of polynomials.

The elementary divisors are older. Karl Weierstrass used them in 1868 for pencils of bilinear forms over the complex numbers [@weierstrass1868], as the notes to Chapter 6 tell. Frobenius showed how they come from the invariant factors over each field.

The module view came later. Emmy Noether and her school read a vector space with an operator as a module over $F[x]$, and they proved the structure theorem for modules over a principal ideal domain [@noether1927]. With this view the rational form, the Jordan form and the classification of finite abelian groups are three cases of one theorem. Most modern algebra books use it [@lang2002].

## Where it goes

The book A4 proves the structure theorem for finitely generated modules over a principal ideal domain, in Chapter 9. Its first example is the module $V_T$ of this chapter. The Smith form over $\mathbb{Z}$ of @exr:rcf-smith-integers classifies the finite abelian groups in A3. In C1, the roots of a polynomial $p$ are the eigenvalues of its companion matrix $C(p)$, and programs compute roots in this way. Chapter 9 of this book gives the Schur form, the form that numerical programs use in place of the Jordan form and the rational form.

## Other books

[@hoffmankunze1971, Chapter 7] proves the rational form with the cyclic decomposition theorem and admissible subspaces, and gets the invariant factors from it. [@roman2008, Chapter 7] works with modules over $F[x]$ from the start, as this chapter does. [@lang2002, Chapter XIV] gives the structure theorem over a principal ideal domain and applies it to matrices. [@hornjohnson2013, Section 3.3] treats the companion matrix and the minimal polynomial for complex matrices. In mathlib the structure theorem for modules over a principal ideal domain is in `Mathlib/Algebra/Module/PID.lean` [@mathlib2026].
