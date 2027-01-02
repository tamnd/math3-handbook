---
title: Notes
---

## History

Hermann Grassmann built quantities of many dimensions from independent pieces in 1844 [@grassmann1844]. His language was hard to read, and the direct sum became a standard tool only with the abstract vector spaces of the twentieth century.

Issai Schur proved in 1909 that every complex square matrix is similar to a triangular one by a unitary matrix [@schur1909]. His proof is the deflation of @sec:inv-triangularization: an eigenvector first, then the same step on the rest. Schur used the triangular form to compare the sum of the squares $|\lambda_j|^2$ of the eigenvalues with the sum of the squares of the entries. Paul Halmos wrote the theory of this chapter in the language of operators, without matrices, with projections and invariant subspaces [@halmos1958].

On an infinite-dimensional space, an operator need not have an invariant subspace other than $\{0\}$ and the whole space, even if we ask only for closed subspaces. Per Enflo built such an operator on a Banach space; the work was done in the 1970s and printed in 1987 [@enflo1987]. Whether each bounded operator on a separable complex Hilbert space of infinite dimension has a closed invariant subspace other than these two is the invariant subspace problem. It was open until 2026. A preprint of that year builds a bounded operator on the space $\ell^2$ of square-summable complex sequences whose only closed invariant subspaces are $\{0\}$ and $\ell^2$, so the answer is no. It comes with a formal proof in Lean [@claude2026isp]. Terence Tao explains how one can arrive at the construction [@tao2026isp]. Neither text was refereed when this chapter was written.

## Where it goes

Chapter 5 brings in the minimal polynomial and splits a space into invariant subspaces by the factors of a polynomial, with projections that are polynomials in $T$. Chapter 6 refines the triangular form of @thm:inv-triangularization into the Jordan form, and Chapter 7 builds the rational canonical form from the cyclic subspaces of @prop:inv-smallest-invariant. Chapter 9 adds an inner product: the triangular basis can be orthonormal, and commuting normal operators have a common orthonormal basis of eigenvectors. In differential equations, an invariant subspace of the matrix $A$ of $x' = Ax$ is a set of starting points whose solutions stay in it, and the stable and unstable subspaces are of this kind. Eigenvalue programs use deflation: once they have found an eigenvalue, they go on with a smaller matrix.

## Other books

[@axler2024, Chapters 1 and 5] treats direct sums, invariant subspaces, upper triangular matrices and commuting operators without determinants. [@roman2008, Chapter 1] gives internal and external direct sums for any family of subspaces. [@hoffmankunze1971, Chapter 6] proves triangularization and simultaneous triangularization through the minimal polynomial and projections. [@hornjohnson2013, Chapter 2] starts from Schur's unitary triangularization and draws many consequences for matrices. [@treil2026, Chapter 6] is free online and proves the triangular form with an orthonormal basis.
