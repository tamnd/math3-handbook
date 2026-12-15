---
title: Matrix analysis
---

The earlier chapters asked exact questions: is there an eigenvector, what is the Jordan form. This chapter asks how large things are and how far they move. How much can a matrix stretch a vector? How fast do its powers grow or decay? If the entries of $A$ change a little, how far can the solution of $Ax = b$ or an eigenvalue of $A$ move? You can often answer these questions without computing the eigenvalues. @fig:man-opening shows the main example: six discs, drawn from the entries of a matrix, that hold its six eigenvalues.

::: figure fig:man-opening {fig=a2-man-opening width=0.95}
The Gershgorin discs of a complex $6 \times 6$ matrix. The disc $D_i$ has the centre $a_{ii}$, and its radius is the sum of the sizes of the other entries of row $i$. The six eigenvalues (dots) lie in the union of the discs. The union has four parts, and they hold 2, 2, 1 and 1 eigenvalues, one for each disc of the part.
:::

The tools are norms. A norm of matrices measures the stretch of a matrix, and the spectral radius, the largest size of an eigenvalue, controls the powers $A^k$ for large $k$. With them we bound the error of a linear system by the condition number, locate eigenvalues in discs, and compare the eigenvalues of Hermitian matrices by the min-max principle. The last two sections prove the theorem of Perron and Frobenius on nonnegative matrices, which A1 used for Markov chains without proof, and find the rate at which a chain approaches its steady state.

## Goals

After this chapter you can:

- compute the norms $\lVert A \rVert_1$, $\lVert A \rVert_2$ and $\lVert A \rVert_\infty$ of a matrix, and use them to bound the spectral radius;
- decide from $\rho(A)$ whether $A^k \to 0$, and invert $I - A$ by a series;
- bound the error of a computed solution of $Ax = b$ by the condition number and the residual;
- locate eigenvalues with Gershgorin discs, and bound their motion under a perturbation;
- use the min-max principle to compare the eigenvalues of Hermitian matrices;
- find the Perron root and vector of an irreducible nonnegative matrix, and the rate of convergence of a Markov chain.

## Prerequisites

From N1 you need sequences, limits and series, with the geometric series and the comparison test. From A1 you need the [[spectral-norm|spectral norm]] and the [[frobenius-norm|Frobenius norm]] with their formulas in singular values (@def:spectral-norm, @def:frobenius-norm, @thm:norm-sigma), the [[condition-number|condition number]] (@def:condition-number), the [[rayleigh-quotient|Rayleigh quotient]] (@thm:rayleigh), and [[markov-chain|Markov chains]] with the theorem of Perron (@def:stochastic-matrix, @def:regular-chain, @thm:perron-positive).

From Chapter 6 you need the Jordan form and the powers of a Jordan block (@prop:jor-power). From Chapters 8 and 9 you need the conjugate transpose $A^*$, Hermitian matrices and their real eigenvalues (@def:cip-self-adjoint, @thm:cip-self-adjoint-real), the Schur form (@thm:spec-schur), and the spectral theorem (@thm:spec-complex).
