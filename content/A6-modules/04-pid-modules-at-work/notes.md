---
title: Notes
---

## History

Hermite reduced a matrix of integers to a triangular form by unimodular row operations in 1851, in a paper on the reduction of quadratic forms [@hermite1851]. Smith found the diagonal form ten years later, in a study of systems of linear equations and congruences in integers, and he gave the invariant factors as quotients of gcds of minors [@smith1861]. Frobenius proved the same theorem for matrices of polynomials in 1879 and used it to decide when two matrices are similar [@frobenius1879], which is the method of @sec:pidm-canonical. Kaplansky asked in 1949 over which rings every matrix has a diagonal form of this kind [@kaplansky1949]; principal ideal domains are among them, but they are not all of them.

Baer proved in 1937 that the group of all integer sequences is not free [@baer1937], and Specker found in 1950 that its countable subgroups are free and that its homomorphisms to $\mathbb{Z}$ see only finitely many terms [@specker1950].

The critical group came from physics. Dhar studied in 1990 a model of a sandpile in which a site with too many grains topples onto its neighbours [@dhar1990]. He proved the abelian property, found the burning test of @def:pidm-recurrent, and showed that the recurrent configurations form a group whose order is the determinant of the reduced Laplacian. Biggs gave the group its name and its study by the Smith normal form in 1999, and computed it for the wheels of @exr:pidm-compute [@biggs1999].

## Where it goes

Chapter 5 computes tensor products of abelian groups from their invariant factors. A7 proves @thm:proj-steinitz for every Dedekind domain, which completes the picture of @sec:pidm-beyond, and T2 uses it for rings of integers. D3 proves the matrix-tree theorem, which the last section of this chapter joins to the critical group.

In Mathlib [@mathlib2026], `Module.Basis.SmithNormalForm` and `Submodule.smithNormalForm` give a basis of a free module over a principal ideal domain that is adapted to a submodule, the content of @thm:snf-smith. `ZMod.chineseRemainder` is the ring isomorphism of @exr:pidm-lean, and `Matrix.aeval_self_charpoly` is the Cayley-Hamilton theorem. The Hermite normal form and the critical group of a graph are not in Mathlib yet.

## Other books

[@dummitfoote2004, Chapter 12] proves the structure theorem and derives the rational and Jordan forms from it, with many worked matrices. [@godsil2001, Chapter 14] treats chip firing, recurrent states and the critical group of a graph.
