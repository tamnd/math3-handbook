---
title: Modules over a principal ideal domain and the Smith normal form
---

The earlier volumes reduce matrices to a diagonal form twice. A2, Chapter 7 reduces a matrix over $F[x]$, the matrix $xI - A$ of an operator, and reads off the rational canonical form. A3, Chapter 8 reduces a matrix of integers, the relations of an abelian group, and reads off the structure of the group. The two proofs are almost word for word the same. Both divide with remainder, and both end with a diagonal matrix whose entries divide one another. @fig:snf-opening shows such a reduction for a matrix of integers.

::: figure fig:snf-opening {fig=a4-snf-opening width=0.95}
A matrix of integers on its way to its Smith normal form. Each frame comes from the one before it by row and column operations with integer coefficients. The first frame is the matrix $A$, the second has its first row and column cleared, the third has its second row and column cleared, and the last is $\operatorname{diag}(1, 2, 12)$, with $1 \mid 2 \mid 12$.
:::

This chapter proves the common theorem once, for every principal ideal domain $R$. Chapter 8 gave the language. A finitely generated module $M$ over $R$ is a quotient $R^n / K$, and $K$ is spanned by the columns of a presentation matrix. Row and column operations change the matrix and keep the module. Over a principal ideal domain they bring the matrix to the form $\operatorname{diag}(d_1, \dots, d_r, 0, \dots, 0)$ with $d_1 \mid d_2 \mid \dots \mid d_r$. Then
$$ M \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r} , $$
and the elements $d_i$ that are not units, together with the number $n - r$, are determined by $M$. This is the structure theorem for finitely generated modules over a principal ideal domain. For $R = \mathbb{Z}$ it is the structure theorem for abelian groups of A3. For $R = F[x]$ and the module $V_T$ of an operator it gives the rational and Jordan forms of A2, as Chapter 10 shows.

The chapter first proves that a submodule of $R^n$ is free. It then proves the Smith normal form with a new step, the Bézout step, which works where division with remainder does not. It finds bases of $R^n$ and of a submodule that fit together, and proves the structure theorem in two forms and its uniqueness. It ends with the consequences for torsion, for cyclic modules and for abelian groups. A Go package computes the Smith normal form over $\mathbb{Z}$ and over $\mathbb{Q}[x]$, with the matrices $P$ and $Q$ of the change of bases.

## Goals

After this chapter you can:

- explain why the Smith forms of A2 and A3 are two cases of one theorem;
- prove that a submodule of $R^n$ over a principal ideal domain is free of rank at most $n$;
- reduce a matrix over a principal ideal domain to Smith normal form, with Bézout steps where division with remainder fails;
- compute the Smith normal form from the gcds of the minors, and use it to check a reduction;
- find stacked bases for a submodule of $R^n$;
- write a finitely generated module over a principal ideal domain in invariant factor form and in elementary divisor form, and pass between the two;
- prove that the rank, the invariant factors and the elementary divisors are determined by the module;
- decide whether a finitely generated module is free, torsion or cyclic;
- list the abelian groups of a given order, and count the subgroups of finite index in $\mathbb{Z}^2$.

## Prerequisites

From Chapter 4 you need [[principal-ideal-domain|principal ideal domains]], [[euclidean-domain|Euclidean domains]], gcds and Bézout's identity in a principal ideal domain (@prop:ufd-pid-bezout), and unique factorization (@thm:ufd-pid-ufd). From Chapter 7 you need the [[ring-chinese-remainder|Chinese remainder theorem]] for rings (@thm:rcrt-crt). From Chapter 8 you need [[module|modules]], [[quotient-module|quotient modules]], [[module-direct-sum|direct sums]], [[free-module|free modules]] and their [[module-rank|rank]], [[torsion-element|torsion elements]] and the torsion submodule and [[module-presentation|presentation matrices]]. From A2, Chapter 7 you need the [[smith-form|Smith form]] over $F[x]$, and from A3, Chapter 8 the [[integer-smith-form|Smith form over the integers]] and the [[abelian-invariant-factors|invariant factors]] of an abelian group.
