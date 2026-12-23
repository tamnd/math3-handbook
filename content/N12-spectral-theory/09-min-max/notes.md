---
title: Notes
---

## History

Rayleigh bounded the lowest frequency of a string above by that of a trial shape, and noted that constraints raise the frequencies and added mass lowers them [@rayleigh1877]. Ritz took the best combination of finitely many functions, the method of @sec:mmax-ritz [@ritz1909]. Fischer stated the min-max formula for a real quadratic form in 1905 [@fischer1905]. Weyl proved the asymptotic law for the Laplacian in 1912 [@weyl1912], and Courant made the min-max principle the tool for differential operators in 1920, with the comparison of regions behind @thm:mmax-bracketing [@courant1920]. Temple found the lower bound of @thm:mmax-temple in 1928 [@temple1928], and Kato gave two-sided bounds of the same kind in 1949 [@kato1949]. The counting lemma is named for Glazman. Simon proved in 1976 that weak attractive wells bind in one and two dimensions and found the leading term of the energy [@simon1976].

## Where it goes

Chapter 10 finds the eigenvalues of hydrogen behind @thm:mmax-coulomb-infinite. Chapter 11 proves the Weyl law for the Dirichlet Laplacian of a bounded region with the bracketing of @thm:mmax-bracketing. N11 Chapter 8 starts from the case of compact resolvent. Volume C3 computes eigenvalues by the Lanczos method, whose values are the Ritz values of @prop:mmax-ritz on Krylov subspaces.

## Other books

[@reedsimon1978, Sections XIII.1 and XIII.15] proves the min-max principle for operators bounded below and Dirichlet-Neumann bracketing for the Weyl law. [@teschl2014, Section 4.4] proves the min-max theorem in the same setting. [@liebloss2001, Chapters 11 and 12] treats the variational principle, the eigenvalues of Schrödinger operators and the hydrogen atom, and [@franklaptevweidl2022, Chapter 1] starts its study of Lieb-Thirring inequalities from the variational principle and the counting function.

Mathlib has the Rayleigh quotient `ContinuousLinearMap.rayleighQuotient`, eigenvectors at its extrema, `IsSelfAdjoint.hasEigenvector_of_isMaxOn`, and in finite dimension the statements `LinearMap.IsSymmetric.hasEigenvalue_iSup_of_finiteDimensional` and `LinearMap.IsSymmetric.hasEigenvalue_iInf_of_finiteDimensional`. It has no min-max formula for the $k$-th eigenvalue of an operator bounded below, no counting function and no Temple bound [@mathlib2026]. @exr:mmax-lean-top proves that the largest Rayleigh quotient of a symmetric map is an eigenvalue.
