---
title: Notes
---

## History

Smith studied systems of linear equations and congruences in integers [@smith1861]. He showed that a matrix of integers can be brought to a diagonal form by unimodular changes of rows and columns, and that the gcds of its minors of each order do not change. These are the $\Delta_k$ of @prop:snf-minors, and the diagonal form carries his name.

Frobenius took up the same question for matrices of integers and of polynomials [@frobenius1879]. He showed that two matrices are equivalent exactly when they have the same invariant factors, and he used the polynomial case to decide when two square matrices are similar. This is the route of Chapter 10.

Kaplansky asked which commutative rings allow the diagonal reduction of every matrix, and called them elementary divisor rings [@kaplansky1949]. A principal ideal domain is one, by @thm:snf-smith, and an elementary divisor domain is a Bézout domain, by @exr:snf-kaplansky1949. The proof of this chapter uses only Bézout steps and a measure of size that falls, which is why it works over every principal ideal domain.

## Where it goes

Chapter 10 applies the structure theorem to $R = F[x]$ and the module $V_A$, presented by $xI - A$. The invariant factors give the rational canonical form, and the elementary divisors give the Jordan form of A2. Chapter 11 replaces principal ideals by finitely generated ones, where submodules of finitely generated modules are still finitely generated but need not be free. A6 Modules studies modules over Dedekind domains, where ideals need not be principal and the structure theorem takes a new form. T2 Algebraic Number Theory uses stacked bases for lattices in number fields, such as an ideal inside its ring of integers.

## Other books

[@dummitfoote2004, Chapter 12] proves the same theorems. Section 12.1 gives the structure theorem with the invariant factor and the elementary divisor forms, through stacked bases. Section 12.2 treats the rational canonical form, and Section 12.3 the Jordan form, which are the subject of Chapter 10.
