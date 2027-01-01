---
title: Perturbation of eigenvalues and eigenvectors
---

A matrix that comes from a measurement or from a computation is never exact. So we must know how far its eigenvalues and eigenvectors can move when its entries change a little. For a Hermitian matrix the answer is good: by Weyl's inequalities, a change of norm $\varepsilon$ moves each eigenvalue by at most $\varepsilon$. For a matrix that is not normal, the move can be much larger than the change. @fig:pert-rates compares the two cases on logarithmic scales.

::: figure fig:pert-rates {fig=a17-pert-rates width=0.95}
The move of the eigenvalues under a change of norm $\varepsilon$, on logarithmic scales. The three colored lines belong to the $n \times n$ matrix $N$ with ones above the diagonal and the change $\varepsilon E$ of Section 6.1. There each eigenvalue moves by $\varepsilon^{1/n}$, for $n = 2$, $4$ and $10$. The dashed line is Weyl's bound $\varepsilon$ for Hermitian matrices. The two dots mark the example of Section 6.1 with $\varepsilon = 10^{-10}$: a move of $10^{-1}$ for $N$, and a move of at most $10^{-10}$ for the symmetric matrix $S$. The smaller $\varepsilon$ is, the larger the ratio of the two moves.
:::

The chapter has two parts. Sections 6.2 to 6.5 bound the move of the eigenvalues. They prove that the eigenvalues always move continuously. Then they give the bound of Bauer and Fike by a condition number, the inequality of Hoffman and Wielandt for normal matrices, and Elsner's bound with the exponent $1/n$ for any two matrices. Sections 6.6 to 6.8 turn to the eigenvectors. The equation $AX - XB = Y$ controls how far a space of eigenvectors turns, and it gives the theorem of Davis and Kahan. The last section differentiates a simple eigenvalue and its eigenvector.

## Goals

After this chapter you can:

- measure the distance between two lists of eigenvalues with the matching distance, and prove that the eigenvalues of a matrix depend continuously on its entries;
- bound the move of the eigenvalues with the theorem of Bauer and Fike, the inequality of Hoffman and Wielandt and Elsner's bound, and choose the bound that fits the matrices at hand;
- solve the equation $AX - XB = Y$ and bound its solution in every unitarily invariant norm when the spectra of $A$ and $B$ are apart;
- measure the distance between two subspaces by principal angles, and bound the turn of a space of eigenvectors with the theorem of Davis and Kahan;
- compute the derivative of a simple eigenvalue and of its eigenvector, and show by an example that the eigenvalues near a double eigenvalue can have no differentiable choice when the matrix depends on two parameters.

## Prerequisites

From A1 you need [[singular-value|singular values]] (@def:singular-value), the [[frobenius-norm|Frobenius norm]], the [[gram-schmidt|Gram-Schmidt process]] and the link of the trace and the determinant with the eigenvalues (@thm:trace-det-eigenvalues). From A2 you need the complex spectral theorem (@thm:spec-complex), the Gram-Schmidt algorithm over $\mathbb{C}$ (@alg:cip-gram-schmidt) and the determinant of a block triangular matrix (@lem:inv-block-det). You also need the characteristic polynomial of @prop:jor-perturbation, Weyl's inequalities (@cor:man-weyl), the invertible matrices near an invertible matrix (@lem:man-near-invertible) and Gershgorin's theorem (@thm:man-gershgorin). The existence of a solution of $AX - XB = Y$ comes from the [[kronecker-product|Kronecker product]] (@cor:tp-sylvester). From N1 you need the intermediate value theorem (@thm:intermediate-value) and the theorem of Bolzano and Weierstrass (@thm:bolzano-weierstrass). From N3 you need the equivalence of all norms on a space of finite dimension (@prop:nsp-norms-equivalent) and the implicit function theorem (@thm:bder-implicit-function).

From Chapter 3 you need Birkhoff's theorem in the form of @cor:majz-linear. From Chapter 5 you need the unitarily invariant norms $\lVert \cdot \rVert_\Phi$ of Section 5.2, their extension to rectangular matrices at the end of that section, and the inequality $\lVert XAY \rVert_\Phi \le \lVert X \rVert \, \lVert A \rVert_\Phi \, \lVert Y \rVert$ (@prop:uinv-ideal). One exercise uses [[lidskii-theorem|Lidskii's theorem]] (@thm:shor-lidskii) and @cor:majz-convex-interval.

Sections 6.1 to 6.3, 6.6 and 6.7 are the core. Section 6.4 needs only Section 6.2 and Chapter 3, and Section 6.5 needs only Section 6.2. Section 6.8 needs only Section 6.2 and the implicit function theorem. On a first reading you can miss the stated results at the ends of Sections 6.4, 6.6 and 6.8 without loss, since no proof uses them.
