---
title: Notes
---

## History

Otto Toeplitz began to study the forms $\sum_{j, k} a_{j-k} x_j y_k$ in Göttingen in his work of 1907. He wanted concrete examples for David Hilbert's theory of forms with infinitely many variables. He called them L-forms, because their coefficients come from a Laurent series [@deiftitskrasovsky2013]. A longer paper followed in 1911 [@toeplitz1911a].

Szegő proved the first limit theorem for continuous positive symbols in 1915 [@szego1915]. George Pólya had conjectured it. In 1920 Szegő found the distribution of the eigenvalues. The book [@grenanderszego1958] collects this theory with its uses in statistics.

The strong theorem has its origin in the theory of magnets (@sec:tplz-link-magnet). Lars Onsager and Bruria Kaufman needed the limit of a Toeplitz determinant for the magnetization. Through Shizuo Kakutani the question came to Szegő, and he answered it for positive symbols with a derivative that satisfies a Hölder condition [@szego1952]. Mark Kac gave a proof in 1954 that also works for complex symbols [@kac1954]. Many authors then made the condition on the symbol weaker. The survey [@deiftitskrasovsky2013] tells this history in detail.

The operators came later into the subject. Philip Hartman and Aurel Wintner studied the spectrum of Toeplitz matrices as operators in 1950 and found it completely for real symbols in 1954 [@hartmanwintner1950; @hartmanwintner1954]. Their second paper also has a proof that only bounded symbols give bounded operators [@axler2010]. Arlen Brown and Paul Halmos wrote the paper that began the study of the algebra of these operators [@brownhalmos1964]. The equation $S^* A S = A$ and the theorem on products are from there. The theorems on Hankel operators are of 1957 and 1958 [@nehari1957; @hartman1958].

Harold Widom proved the strong limit theorem in 1976 with operators, also for symbols whose values are matrices [@widom1976]. The trace of a commutator and the determinant of four exponentials belong to the work of Helton and Howe [@heltonhowe1973]. Borodin and Okounkov found their formula in 2000 as an answer to a question of Alexander Its and Percy Deift [@borodinokounkov2000]. It turned out that Geronimo and Case had it in 1979 [@geronimocase1979].

## Where it goes

Chapter 9 factors a symbol on the line in the same way as @eq:tplz-factors does it on the circle, and solves integral equations on the half line with it. Chapter 11 asks for which continuous symbols $T(a)$ is invertible up to a finite dimension. The answer is: exactly when $a$ has no zero on the circle. The index is then the number of turns of the curve $a(\mathbb{T})$ around 0 with the opposite sign. The compact operator $H(a) H(\tilde b)$ of @cor:tplz-product-error is the reason why such a theorem is possible.

The quotients $D_{n+1}/D_n$ and their best polynomials are the beginning of the theory of orthogonal polynomials on the circle. The book [@simon2005b] starts from there and has six proofs of the strong limit theorem. Toeplitz determinants also describe the eigenvalues of random unitary matrices: $D_n(a)$ is the mean value of $\prod_j a(z_j)$ over the eigenvalues $z_1, \dots, z_n$ of such a matrix.

## Other books

[@bottchersilbermann2006] is the standard book on Toeplitz operators and determinants. It has all theorems of this chapter, also those that we only state, and many others for symbols that are not smooth. [@douglas1998] is a course on operators in Hilbert spaces whose last two chapters are on Hardy spaces and Toeplitz operators. [@grenanderszego1958] is older and uses only classical analysis. [@mccoywu1973] derives the determinants for the plane magnet.

In Mathlib [@mathlib2026] Fourier coefficients on the circle are `fourierCoeff`. Parseval's identity is `tsum_sq_fourierCoeff`, with `hasSum_sq_fourierCoeff` for the convergence. The adjoint of an operator is `ContinuousLinearMap.adjoint`. For matrices the rule $\det(I + UV) = \det(I + VU)$ is `Matrix.det_one_add_mul_comm`. Mathlib has no Hardy space on the circle, no Toeplitz and Hankel operators and no determinant of the identity plus a trace class operator.
